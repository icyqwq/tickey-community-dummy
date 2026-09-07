import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from build_dummy import build

class DummyReleaseTests(unittest.TestCase):
    def test_deterministic_and_non_flashable(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp)/"a", Path(temp)/"b"
            build("0.1.0", "a"*40, a)
            build("0.1.0", "a"*40, b)
            self.assertEqual({p.name:p.read_bytes() for p in a.iterdir()}, {p.name:p.read_bytes() for p in b.iterdir()})
            manifest=json.loads((a/"dummy-release.json").read_text())
            self.assertIs(manifest["flashable"], False)
            self.assertIs(manifest["contains_sdk"], False)
            self.assertEqual(set(p.name for p in a.iterdir()), {"dummy.txt", "dummy-release.json", "SHA256SUMS.txt"})
            for line in (a/"SHA256SUMS.txt").read_text().splitlines():
                digest,name=line.split("  ")
                self.assertEqual(digest,hashlib.sha256((a/name).read_bytes()).hexdigest())
    def test_invalid_metadata_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            for version,commit in [("../bad", "a"*40), ("0.1.0", "main")]:
                with self.assertRaises(ValueError):build(version,commit,Path(temp)/"out")
    def test_existing_release_not_overwritten(self):
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/"release"
            build("0.1.0", "a"*40,out)
            with self.assertRaises(FileExistsError):build("0.1.0", "a"*40,out)

if __name__ == "__main__":unittest.main()
