import unittest

from checker import compare


class CompareTest(unittest.TestCase):
    def test_detects_all_changes(self):
        result = compare({"a": "1", "b": "2"}, {"a": "9", "c": "3"})
        self.assertEqual(result, {"MODIFIED": ["a"], "ADDED": ["c"], "DELETED": ["b"]})


if __name__ == "__main__":
    unittest.main()
