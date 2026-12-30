import json
import unittest
from pathlib import Path

from main import analyze


class AnalysisTest(unittest.TestCase):
    def check_result(self, data, expected):
        result = json.loads(json.dumps(analyze(data), allow_nan=False))
        self.assertEqual(result, expected)

    def test_documented_example(self):
        example = Path(__file__).with_name("example.json").read_text(encoding="utf-8")
        self.check_result(json.loads(example), {'small_rows': [1], 'minimum': 1})

    def test_second_case(self):
        self.check_result({'keys': ['age'], 'k': 2, 'rows': [{'age': 20}, {'age': 20}]}, {'small_rows': [], 'minimum': 2})


if __name__ == "__main__":
    unittest.main()
