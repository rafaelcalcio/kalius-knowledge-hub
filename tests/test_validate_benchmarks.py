import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_benchmarks import validate

class BenchmarkValidationTests(unittest.TestCase):
    def check(self, cases):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tasks.json"
            path.write_text(json.dumps({"schema_version": 1, "cases": cases}), encoding="utf8")
            return validate(path)

    def test_valid(self):
        self.assertEqual(self.check([{"id":"KB-001","area":"math","prompt":"1+1","expected":"2","rubric":["Correct answer"],"risk":"low"}]), [])

    def test_duplicate(self):
        case = {"id":"KB-001","area":"math","prompt":"1+1","expected":"2","rubric":["Correct"],"risk":"low"}
        self.assertTrue(any("duplicate" in x for x in self.check([case, case])))

    def test_missing_rubric(self):
        self.assertTrue(any("rubric" in x for x in self.check([{"id":"KB-001","area":"math","prompt":"x","expected":"y","rubric":[],"risk":"low"}])))

    def test_bad_id(self):
        self.assertTrue(any("invalid id" in x for x in self.check([{"id":"oops","area":"math","prompt":"x","expected":"y","rubric":["x"],"risk":"low"}])))

if __name__ == "__main__":
    unittest.main()
