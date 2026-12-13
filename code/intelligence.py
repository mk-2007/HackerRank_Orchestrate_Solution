"""Configurable multimodal interpretation and local asset inspection."""
import base64
import hashlib
from http.client import IncompleteRead
import io
import json
import os
from pathlib import Path
import re
from ssl import SSLCertVerificationError
import subprocess
from time import monotonic, sleep
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class ModelResponseError(ValueError):
    """A response error whose message contains no provider content."""


def response_object(result):
    choices = result.get("choices")
    if not isinstance(choices, list) or not choices:
        raise ModelResponseError("missing choices")
    choice = choices[0]
    content = (choice.get("message") or {}).get("content")
    if isinstance(content, list):
        content = "".join(part.get("text", "") for part in content
                          if isinstance(part, dict) and isinstance(part.get("text"), str))
    if not isinstance(content, str) or not content.strip():
        reason = choice.get("finish_reason")
        label = reason if reason in ("stop", "length", "content_filter", "tool_calls") else "unknown"
        raise ModelResponseError(f"empty content (finish reason: {label})")
    content = content.strip().lstrip("\ufeff").strip()
    fenced = re.fullmatch(r"```(?:json)?\s*([\s\S]*?)\s*```", content, re.IGNORECASE)
    if fenced:
        content = fenced[1]
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError as error:
        raise ModelResponseError("malformed JSON content") from error
    if not isinstance(parsed, dict):
        raise ModelResponseError("JSON content is not an object")
    return parsed


def http_retry(error, attempt):
    status = error.code
    retry = status in (429, 500, 502, 503, 504)
    label = f"HTTP {status}"
    header = (error.headers or {}).get("Retry-After", "")
    delay = int(header) if header.isdigit() else 2 ** (attempt + 1)
    if status != 429:
        return label, retry, delay
    try:
        details = json.loads(error.read(65536)).get("error", {}).get("details", [])
    except (OSError, ValueError, AttributeError):
        details = []
    details = [item for item in details if isinstance(item, dict)] if isinstance(details, list) else []
    for item in details:
        for violation in item.get("violations") or []:
            if not isinstance(violation, dict):
                continue
            quota_id = str(violation.get("quotaId", "")).casefold()
            metric = str(violation.get("quotaMetric", "")).casefold()
            if "perday" in quota_id or "per_day" in metric:
                return "HTTP 429: daily quota", False, 0
    hints = [re.fullmatch(r"(\d+(?:\.\d+)?)s", str(item.get("retryDelay", ""))) for item in details]
    hinted = [float(match[1]) for match in hints if match]
    delay = max(delay, *hinted) if hinted else max(delay, 30 * (attempt + 1))
    return "HTTP 429: rate limit", retry, delay


class Model:
    def __init__(self, cache_dir=None, *, rate_limit_stop=None, offline=False):
        self.name = os.getenv("ORCHESTRATE_MODEL", "")
        self.base_url = os.getenv("ORCHESTRATE_MODEL_URL", "https://api.openai.com/v1").rstrip("/")
        self.key = os.getenv("ORCHESTRATE_MODEL_KEY", "") or os.getenv("OPENAI_API_KEY", "")
        self.provider = os.getenv("ORCHESTRATE_MODEL_PROVIDER", "OpenAI-compatible")
        rpm = int(os.getenv("ORCHESTRATE_REQUESTS_PER_MINUTE", "0"))
        if rpm < 0:
            raise ValueError("ORCHESTRATE_REQUESTS_PER_MINUTE must be nonnegative")
        self.offline = offline
        self.rate_limit_stop = rate_limit_stop
        self.rate_limit_errors = 0
        self.request_interval = 60 / rpm if rpm else 0
        self.next_request = 0
        self.usage = {"calls": 0, "input_tokens": 0, "output_tokens": 0,
                      "failures": 0, "unresolved": 0, "errors": {}}
        self.reused = {"responses": 0, "input_tokens": 0, "output_tokens": 0}
        self.cache = {}
        self.last_failure = ""
        self.cache_dir = Path(cache_dir) if cache_dir and self.name else None
        if self.cache_dir:
            self.cache_dir.mkdir(parents=True, exist_ok=True)

    def ask(self, instruction, data, images=(), *, cache_only=False):
        if not self.name:
            return {}
        payload = json.dumps(data, ensure_ascii=False, default=str)
        signature = [self.base_url, self.name, self.provider, instruction, payload,
                     [hashlib.sha256(image).hexdigest() for image in images]]
        key = hashlib.sha256(json.dumps(signature).encode()).hexdigest()
        if key in self.cache:
            return self.cache[key]
        saved = self.cache_dir / f"{key}.json" if self.cache_dir else None
        if saved and saved.is_file():
            try:
                checkpoint = json.loads(saved.read_text(encoding="utf-8"))
                result = checkpoint["response"]
                if not isinstance(result, dict):
                    raise ValueError("Cached response must be an object")
                tokens = {name: int(checkpoint[name]) for name in ("input_tokens", "output_tokens")}
            except (OSError, KeyError, TypeError, ValueError):
                pass
            else:
                self.cache[key] = result
                self.reused["responses"] += 1
                for name, value in tokens.items():
                    self.reused[name] += value
                return result
        if cache_only:
            return None
        if self.offline:
            if images:
                self.usage["offline_visual_misses"] = self.usage.get("offline_visual_misses", 0) + 1
                return {}
            raise RuntimeError("Offline text checkpoint is missing. Replay with the original batch and model settings.")
        content = [{"type": "text", "text": payload}]
        for image in images:
            encoded = base64.b64encode(image).decode("ascii")
            content.append({"type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{encoded}"}})
        body = {"model": self.name, "temperature": 0, "response_format": {"type": "json_object"},
                "messages": [{"role": "system", "content": instruction},
                             {"role": "user", "content": content}]}
        headers = {"Content-Type": "application/json"}
        if self.key:
            headers["Authorization"] = f"Bearer {self.key}"
        transport_failures = 0
        other_failures = 0
        while True:
            attempt = transport_failures + other_failures
            connection_failure = False
            request = Request(f"{self.base_url}/chat/completions", json.dumps(body).encode(),
                              headers=headers)
            pause = self.next_request - monotonic()
            if pause > 0:
                sleep(pause)
            self.next_request = monotonic() + self.request_interval
            self.usage["calls"] += 1
            try:
                with urlopen(request, timeout=45) as response:
                    result = json.load(response)
                usage = result.get("usage") or {}
                self.usage["input_tokens"] += usage.get("prompt_tokens") or 0
                self.usage["output_tokens"] += usage.get("completion_tokens") or 0
                parsed = response_object(result)
                if saved:
                    checkpoint = {"response": parsed,
                                  "input_tokens": usage.get("prompt_tokens") or 0,
                                  "output_tokens": usage.get("completion_tokens") or 0}
                    temporary = saved.with_suffix(".tmp")
                    temporary.write_text(json.dumps(checkpoint), encoding="utf-8")
                    temporary.replace(saved)
                self.cache[key] = parsed
                return parsed
            except HTTPError as error:
                with error:
                    kind, retry, delay = http_retry(error, min(attempt, 3))
                    if error.code == 429 and self.rate_limit_stop is not None:
                        self.rate_limit_errors += 1
                        if self.rate_limit_errors >= self.rate_limit_stop:
                            retry = False
                    connection_failure = error.code in (500, 502, 503, 504)
            except (URLError, ConnectionError, TimeoutError, IncompleteRead) as error:
                cause = getattr(error, "reason", error)
                kind = f"transport: {type(cause).__name__}"
                retry = not isinstance(cause, SSLCertVerificationError)
                delay = 2 ** (min(attempt, 3) + 1)
                connection_failure = True
            except ModelResponseError as error:
                phase = "vision" if images else "text"
                kind = f"{phase}: {error}"
                retry, delay = True, 0
                body["messages"][0]["content"] = (
                    instruction + " Output exactly one valid JSON object. Use double quotes, "
                    "no Markdown or surrounding text, and keep all string values brief. "
                    "Return {} if you cannot verify an answer."
                )
            except (OSError, KeyError, IndexError, TypeError, ValueError) as error:
                kind = type(error).__name__
                retry, delay = False, 0
            self.usage["failures"] += 1
            errors = self.usage["errors"]
            errors[kind] = errors.get(kind, 0) + 1
            if connection_failure:
                transport_failures += 1
                if transport_failures >= 3:
                    delay = max(delay, min(120, 30 * 2 ** (transport_failures - 3)))
            else:
                other_failures += 1
            if not retry or transport_failures >= 6 or other_failures >= 3:
                self.usage["unresolved"] += 1
                self.last_failure = kind
                return {}
            if connection_failure and transport_failures >= 3:
                print(f"{kind}; reconnecting in {delay:g}s. Completed responses are saved.", flush=True)
            sleep(min(delay, 120))


def jpeg(image):
    image = image.convert("RGB")
    image.thumbnail((640, 640))
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=80)
    return buffer.getvalue()


class MediaInspector:
    def __init__(self, archive):
        self.archive = archive
        self.cache = {}

    def inspect(self, ad, segments, decode=False):
        timestamps = sorted({0.0, *(round((s["segment_start_ms"] + s["segment_end_ms"]) / 2000, 2)
                                     for s in segments)})
        observations, images = [], []
        for path in self.archive.media_paths(ad):
            key = (path, tuple(timestamps) if path.suffix == ".mp4" else (), decode)
            if key not in self.cache:
                self.cache[key] = self.read(path, timestamps, decode)
            observation, frames = self.cache[key]
            observations.append(observation)
            images.extend(frames)
        return observations, images

    def read(self, path, timestamps, decode):
        from PIL import Image
        digest = hashlib.file_digest
        with path.open("rb") as stream:
            checksum = digest(stream, "sha256").hexdigest()
        observation = {"asset": path.relative_to(self.archive.directory).as_posix(),
                       "sha256": checksum, "frames": []}
        if path.suffix != ".mp4":
            with Image.open(path) as image:
                observation["dimensions"] = image.size
                return observation, [jpeg(image)] if decode else []
        if not decode:
            return observation, []
        import imageio_ffmpeg
        frames = []
        for seconds in timestamps:
            options = [imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-ss", str(seconds),
                       "-i", str(path), "-frames:v", "1", "-f", "image2pipe", "-vcodec", "mjpeg", "-"]
            result = subprocess.run(options, capture_output=True, timeout=20, check=False)
            if result.returncode == 0 and result.stdout:
                with Image.open(io.BytesIO(result.stdout)) as image:
                    frames.append(jpeg(image))
                observation["frames"].append(seconds)
        return observation, frames
