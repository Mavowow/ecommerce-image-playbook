"""Run offline with python3 -m unittest."""

import csv
import tempfile
import unittest
from pathlib import Path

from check_review import COLUMNS, EN_COLUMNS, check


class LedgerTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.output = self.root / "output"
        self.output.mkdir()
        self.ledger = self.root / "review.csv"
        self.row = ["B01", "酒红色手袋", "选款图", "颜色正确", "货号A", "a.jpg", "通过", ""]
        # The checker reads file metadata only.
        (self.output / "a.jpg").write_bytes(b"fixture")

    def review(self, *rows, header=COLUMNS):
        with self.ledger.open("w", encoding="utf-8-sig", newline="") as stream:
            csv.writer(stream).writerows([header, *rows])
        return check(self.ledger, self.output)

    def test_ready(self):
        self.assertEqual(self.review(self.row), (1, []))

    def test_english_sheet(self):
        row = ["B01", "Bag", "SKU", "Correct color", "SKU A", "a.jpg", "Approved", ""]
        self.assertEqual(self.review(row, header=EN_COLUMNS), (1, []))
        for status in ["Rework", "Pending", "通过"]:
            with self.subTest(status=status):
                row[6] = status
                _, errors = self.review(row, header=EN_COLUMNS)
                self.assertIn("Not approved", errors[0])

    def test_same_ids_in_both_templates(self):
        here = Path(__file__).parent
        def read_ids(filename):
            with (here / filename).open(encoding="utf-8", newline="") as stream:
                rows = csv.reader(stream)
                next(rows)
                return [row[0] for row in rows]
        self.assertEqual(read_ids("review.csv"), read_ids("review.en.csv"))
        count, errors = check(here / "review.en.csv", self.output)
        self.assertEqual(count, 9)
        self.assertEqual(sum("Not approved" in item for item in errors), count)

    def test_duplicate(self):
        count, errors = self.review(self.row, self.row)
        self.assertEqual((count, len(errors)), (2, 2))

    def test_unchecked(self):
        self.row[4:7] = ["", "", "待审"]
        _, errors = self.review(self.row)
        self.assertIn("依据、结果文件", errors[0])
        self.assertIn("尚未通过", errors[1])

    def test_missing_empty_or_outside_file(self):
        (self.output / "empty.jpg").touch()
        for name in ["b.jpg", "empty.jpg", "../review.csv", "folder/a.jpg"]:
            with self.subTest(name=name):
                self.row[5] = name
                self.assertTrue(self.review(self.row)[1])

    def test_incomplete_ledger(self):
        with self.assertRaises(ValueError):
            self.review()
        self.assertTrue(self.review(["A01"])[1])

    def test_sample_rows_require_manual_review(self):
        ledger = Path(__file__).parent / "review.csv"
        count, errors = check(ledger, self.output)
        self.assertEqual(count, 9)
        self.assertEqual(sum("尚未通过" in item for item in errors), count)


if __name__ == "__main__":
    unittest.main()
