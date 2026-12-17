"""Only synthetic local data. Run with python3 -m unittest -v."""
import csv
import tempfile
import unittest
from pathlib import Path

from analyze import QUERIES, SERP, load, report


class SnapshotTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(temp.cleanup)
        self.q = Path(temp.name) / "q.csv"
        self.s = Path(temp.name) / "s.csv"
        self.queries = [[str(i), "lab", "purchase", f"phrase {i}", "US", "en", "", "", "", ""]
                        for i in range(3)]
        self.results = [[str(i), str(j), f"https://example.org/{j}", "direct" if j < 3 else "diy",
                         ("ACME" if j == 1 else "Acme") if j < 3 else "", "2026-03-01", "test"]
                        for i in range(3) for j in range(1, 11)]

    def render(self):
        for name, header, rows in [(self.q, QUERIES, self.queries), (self.s, SERP, self.results)]:
            with name.open("w", encoding="utf-8-sig", newline="") as stream:
                stream.write(header + "\n")
                csv.writer(stream).writerows(rows)
        return "\n".join(report(self.q, self.s))

    def test_seed(self):
        folder = Path(__file__).parent
        queries, pages = load(folder / "queries.csv", folder / "serp.csv")
        self.assertEqual(len(queries), 36)
        self.assertFalse(any(q["volume"] for q in queries.values()))
        self.assertFalse(pages)

    def test_zero_and_missing(self):
        self.queries[0][6:] = ["0", "2026-01..2026-02", "test", "2026-03-01"]
        self.results.clear()
        text = self.render()
        self.assertIn("1/3 | 0/3 | н/д | н/д", text)
        self.assertIn("phrase 0 | 0 |", text)
        self.assertIn("phrase 1 | н/д |", text)

    def test_full_snapshot(self):
        text = self.render()
        self.assertIn("6/30 (20.0%) | 1 — acme", text)
        self.assertIn("purchase | 3/3 | 6 | 0 | 24 | 0 | 0", text)

    def test_missing_and_unknown(self):
        self.results.pop()
        self.results[3][3] = "unknown"
        self.assertIn("0/3 | 1/3 | н/д", self.render())

    def test_mixed_dates(self):
        for r in self.results[:10]:
            r[5] = "2026-03-02"
        self.assertIn("0/3 | 3/3 | н/д", self.render())
        self.results[0][5] = "2026-03-01"
        with self.assertRaises(ValueError):
            self.render()

    def test_duplicate_query(self):
        self.queries[1][3] = "PHRASE   0"
        with self.assertRaises(ValueError):
            self.render()

    def test_duplicate_rank_or_url(self):
        for i in [1, 2]:
            with self.subTest(field=i):
                backup = self.results[0][i]
                self.results[0][i] = self.results[1][i]
                with self.assertRaises(ValueError):
                    self.render()
                self.results[0][i] = backup

    def test_invalid_volume(self):
        for values in [["-1", "", "", ""], ["10", "2026-03..2026-02", "test", "2026-04-01"],
                       ["5", "2026-01..2026-02", "", "2026-03-01"]]:
            self.queries[0][6:] = values
            with self.assertRaises(ValueError):
                self.render()

    def test_invalid_result(self):
        for i, bad in [(0, "X"), (1, "11"), (2, "data:text/html,test"),
                       (3, "bad"), (4, ""), (5, "2026-02-31"), (6, "")]:
            with self.subTest(field=i):
                original = self.results[0][i]
                self.results[0][i] = bad
                with self.assertRaises(ValueError):
                    self.render()
                self.results[0][i] = original

    def test_mixed_providers_and_sample_size(self):
        for r in self.results[:10]:
            r[6] = "another source"
        self.assertIn("0/3 | 3/3 | н/д", self.render())
        self.queries.pop(0)
        self.results = self.results[10:]
        self.assertIn("0/2 | 2/2 | н/д", self.render())
