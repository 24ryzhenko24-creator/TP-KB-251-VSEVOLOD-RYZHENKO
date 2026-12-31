import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class FileTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "test.csv"

    def launch(self, text, keys="X\n"):
        self.path.write_text(text, encoding="utf-8-sig")
        script = Path(__file__).with_name("lab_03.py")
        result = subprocess.run([sys.executable, str(script), str(self.path)],
                                input=keys, text=True, capture_output=True, timeout=5)
        self.assertNotIn("Traceback", result.stderr)
        return result.returncode

    def test_bad_csv_unchanged(self):
        for text in ["name,phone,extra\nAlex,010,secret\n", "Name,phone,NAME\nAlex,010,Max\n",
                     'name,phone\nAlex,"050\n', "name,phone\n,010\n", "name,phone\nA,\n",
                     "name,phone\nAlex,020,more\n", "name,phone\nA\n", ""]:
            with self.subTest(text=text):
                self.assertEqual(self.launch(text), 1)
                self.assertEqual(self.path.read_text(encoding="utf-8-sig"), text)

    def test_same_names_survive_reopening(self):
        text = "Name,Phone\nBob,010\nbob,020\n"
        self.assertEqual(self.launch(text), 0)
        data = self.path.read_text(encoding="utf-8")
        self.assertEqual(self.launch(data, "U\nBOB\n2\nAda\nSmith\n030\na@b\nX\n"), 0)
        with self.path.open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual([(r["name"], r["phone"]) for r in rows], [("Ada", "030"), ("Bob", "010")])

    def test_duplicate_delete_and_cancel(self):
        text = "name,phone\nJon,01\nJon,02\n"
        self.assertEqual(self.launch(text, "D\nJon\n\nD\nJon\n2\nX\n"), 0)
        result = self.path.read_text(encoding="utf-8")
        self.assertIn("01", result)
        self.assertNotIn("02", result)

    def test_quoted_and_unicode(self):
        text = 'name,phone\n"Іван, син",001\n'
        self.assertEqual(self.launch(text), 0)
        self.assertIn('"Іван, син",,001,', self.path.read_text(encoding="utf-8"))
