"""Verify configured model access with a shipped local image."""
from pathlib import Path

from archive import Archive
from intelligence import MediaInspector, Model
from main import ROOT


def main():
    model = Model()
    if not model.name:
        raise SystemExit("Set ORCHESTRATE_MODEL before the smoke test.")
    archive = Archive(ROOT / "dataset")
    inspector = MediaInspector(archive)
    for ads in archive.tables["ads"].values():
        ad = ads[0]
        if any(path.suffix.lower() == ".jpg" for path in archive.media_paths(ad)):
            metadata, images = inspector.inspect(ad, [], decode=True)
            if not images:
                continue
            answer = model.ask(
                "Identify one visible concrete detail in the image. Return JSON with an observation string.",
                {"asset": Path(metadata[0]["asset"]).name}, images[:1])
            if not isinstance(answer.get("observation"), str) or not answer["observation"].strip():
                raise SystemExit(f"Vision smoke test failed. Error categories: {model.usage['errors']}.")
            print(f"{model.name}: {answer['observation']}")
            return
    raise SystemExit("No local catalog image could be decoded.")


if __name__ == "__main__":
    main()
