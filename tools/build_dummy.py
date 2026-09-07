"""Deterministic, non-flashable public test artifacts. Standard library only."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def build(version, commit, output):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?", version):
        raise ValueError("Invalid semantic version")
    if not re.fullmatch(r"[a-f0-9]{40}", commit):
        raise ValueError("Full source commit required")
    output.mkdir(parents=True, exist_ok=False)
    payload = ("TICKEY DUMMY: NOT FLASHABLE\nversion=" + version + "\n").encode()
    (output / "dummy.txt").write_bytes(payload)
    manifest = {"schema": "tickey-community-dummy/v1", "version": version,
                "source_commit": commit, "flashable": False, "contains_sdk": False,
                "assets": [{"file": "dummy.txt", "size": len(payload),
                            "sha256": hashlib.sha256(payload).hexdigest()}]}
    (output / "dummy-release.json").write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    sums = [hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name for p in sorted(output.iterdir())]
    (output / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(args.version, args.commit, args.output)
