import tempfile
import unittest
from pathlib import Path
from csv_key_diff import read, diff


class Tests(unittest.TestCase):
    def test_example(self):
        a, b = [read(f"examples/{name}.csv", "id")[1] for name in ("before", "after")]
        self.assertEqual(diff(a, b), {"added": ["03"], "removed": ["02"],
                                      "changed": {"01": ["stock"]}})

    def test_order(self):
        data = {"a": {"x": "1"}, "b": {"x": "2"}}
        self.assertFalse(any(diff(data, dict(reversed(data.items()))).values()))

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "bad.csv"
            for sample in ("id,id", "id,x\n1", "id\n1\n1", "id,x\n,y", "x"):
                file.write_text(sample, encoding="utf8")
                with self.assertRaises(ValueError):
                    read(file, "id")
