"""Restore the project media from GitHub Releases with SHA-256 verification."""
import hashlib
import json
import shutil
import tempfile
import urllib.request
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
BASE = "https://github.com/InfronAI/Magic-reveal/releases/download/media-20261219/"


def verify(path, info):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    if path.stat().st_size != info["size"] or digest.hexdigest() != info["sha256"]:
        raise ValueError(f"Checksum mismatch for {path}. Existing files are preserved.")


def restore():
    files = json.loads((ROOT / "media.json").read_text(encoding="utf-8"))
    for name, info in files.items():
        path = ROOT / name
        path.resolve().relative_to(ROOT)
        if path.exists():
            verify(path, info)
            continue
        print("Downloading", name, flush=True)
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as folder:
            temp = Path(folder) / "download"
            url = BASE + quote(info["asset"])
            with urllib.request.urlopen(url, timeout=120) as response, temp.open("wb") as out:
                shutil.copyfileobj(response, out)
            verify(temp, info)
            temp.rename(path)
    print(f"Verified {len(files)} files.")


if __name__ == "__main__":
    restore()
