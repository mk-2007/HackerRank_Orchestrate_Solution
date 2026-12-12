"""Replay sample cases from provider checkpoints, failing on any network attempt."""
import argparse
import json
import socket
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import ROOT, run


def replay(report_dir):
    import os
    os.environ.update(ORCHESTRATE_MODEL="gemini-3.5-flash-lite", ORCHESTRATE_MODEL_PROVIDER="Google Gemini",
                      ORCHESTRATE_MODEL_URL="https://generativelanguage.googleapis.com/v1beta/openai")
    report_dir.mkdir(parents=True, exist_ok=True)
    with patch.object(socket.socket, "connect", side_effect=AssertionError("Network disabled for replay")):
        run(ROOT / "dataset", "sample_marketing_requests.csv", report_dir / "output.csv", report_dir,
            True, ROOT / ".run/model-cache")
    for line in (report_dir / "scored_traces.jsonl").read_text(encoding="utf8").splitlines():
        trace = json.loads(line)
        if trace.get("requested_calculations"):
            print(trace["case_id"], trace["calculation_answers"])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("report_dir", type=Path)
    replay(cli.parse_args().report_dir)
