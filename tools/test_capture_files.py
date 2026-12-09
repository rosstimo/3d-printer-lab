import io
from pathlib import Path
import tempfile
import unittest
import tarfile
import json

from capture_files import capture, verify, add_bytes


class CaptureTests(unittest.TestCase):
    def test_capture_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            source.mkdir()
            (source / ".hidden").write_bytes(b"settings")
            (source / "large").write_bytes(b"x" * 20)
            (source / "link").symlink_to(source / ".hidden")
            (source / "dirlink").symlink_to(source, target_is_directory=True)
            archive = root / "capture.tar.gz"
            with archive.open("wb") as stream:
                capture(stream, [("config", str(source)), ("absent", str(root / "absent"))], 10)
            result = verify(archive)
            self.assertEqual(result["integrity"], "PASS")
            self.assertEqual(result["coverage"], "review")
            self.assertEqual(result["counts"]["captured"], 2)
            self.assertEqual(result["counts"]["missing"], 1)
            self.assertEqual(result["counts"]["skipped_size_limit"], 1)
            self.assertEqual(result["counts"]["skipped_symlink_directory"], 1)

    def test_invalid_labels(self):
        with self.assertRaises(ValueError):
            capture(io.BytesIO(), [("../bad", "/tmp")], 10)

    def test_corrupt_member(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.tar.gz"
            manifest = {"schema_version": 1, "kind": "file-capture", "entries": [
                {"member": "files/config", "status": "captured", "size": 1,
                 "sha256": "0" * 64}]}
            with tarfile.open(path, "w:gz") as archive:
                add_bytes(archive, "files/config", b"x")
                add_bytes(archive, "manifest.json", json.dumps(manifest).encode())
            with self.assertRaisesRegex(ValueError, "Hash mismatch"):
                verify(path)


if __name__ == "__main__":
    unittest.main()
