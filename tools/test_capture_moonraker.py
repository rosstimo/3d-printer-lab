import io
import json
import unittest

from capture_moonraker import snapshot


class Response(io.BytesIO):
    status = 200


class FakeOpener:
    def __init__(self, missing=False):
        self.paths = []
        self.missing = missing

    def open(self, request, timeout):
        assert request.get_method() == "GET"
        path = request.full_url.split("7125", 1)[1]
        self.paths.append(path)
        result = {}
        if path == "/printer/objects/list":
            result = {"objects": ["configfile", "gcode_macro START_PRINT"]}
        elif path.startswith("/printer/objects/query?"):
            result = {"eventtime": 1.0, "status": {"configfile": {"settings": {}}}}
            if not self.missing:
                result["status"]["gcode_macro START_PRINT"] = {}
        return Response(json.dumps({"result": result}).encode())


class MoonrakerTests(unittest.TestCase):
    def test_all_objects(self):
        fake = FakeOpener()
        report = snapshot("http://127.0.0.1:7125", fake)
        self.assertEqual(report["coverage"], "complete_for_listed_objects")
        self.assertEqual(len(fake.paths), 6)
        self.assertIn("gcode_macro%20START_PRINT", fake.paths[-1])

    def test_missing_object(self):
        report = snapshot("http://127.0.0.1:7125", FakeOpener(missing=True))
        self.assertEqual(report["coverage"], "review")
        self.assertEqual(report["objects_missing"], ["gcode_macro START_PRINT"])

    def test_reject_non_origin(self):
        with self.assertRaises(ValueError):
            snapshot("http://127.0.0.1:7125/printer/restart", FakeOpener())


if __name__ == "__main__":
    unittest.main()
