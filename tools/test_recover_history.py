import io
import tarfile
import tempfile
import unittest
from pathlib import Path

from recover_history import recover


class RecoveryTests(unittest.TestCase):
    def test_archive_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out = root / "out"
            out.mkdir()
            path = root / "archive.tar.gz"
            with tarfile.open(path, "w:gz") as tar:
                regular = tarfile.TarInfo("home/target")
                regular.size = 3
                tar.addfile(regular, io.BytesIO(b"abc"))
                for name, kind, target in [
                    ("home/hard", tarfile.LNKTYPE, "home/target"),
                    ("home/sym", tarfile.SYMTYPE, "/home/hard"),
                    ("home/bad", tarfile.SYMTYPE, "../../etc/passwd"),
                    ("home/cycle", tarfile.SYMTYPE, "cycle"),
                ]:
                    info = tarfile.TarInfo(name)
                    info.type = kind
                    info.linkname = target
                    tar.addfile(info)
            report = recover(path, out, {"home/sym": "good", "home/bad": "bad",
                                         "home/cycle": "cycle"})
            self.assertEqual((out / "good").read_bytes(), b"abc")
            self.assertEqual(len(report["files"]["home/sym"]["chain"]), 3)
            self.assertEqual(report["missing"], ["home/bad", "home/cycle"])
            self.assertFalse((out / "bad").exists())


if __name__ == "__main__":
    unittest.main()
