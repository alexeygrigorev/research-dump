import json
import tempfile
import unittest
from pathlib import Path
from datetime import date
from prepare import prepare

class PrepareTests(unittest.TestCase):
    def test_december(self):
        with tempfile.TemporaryDirectory() as d:
            dst = Path(d) / 'new'
            prepare(Path(__file__).parent, dst, date(2026,12,17))
            out=[json.loads(p.read_text(encoding="utf-8"))[0] for p in dst.glob("volume-*.json")]
            self.assertEqual(sorted(len(o["keywords"]) for o in out),[9,9,18])
            self.assertEqual({(o["location_code"],o["language_code"]) for o in out},{(2840,"en"),(2276,"en"),(2276,"de")})
            for o in out:
                self.assertEqual((o["date_from"],o["date_to"]),("2025-12-01","2026-11-30"))
            with self.assertRaises(FileExistsError):
                prepare(Path(__file__).parent, dst, date(2026,12,17))

    def test_leap_year(self):
        with tempfile.TemporaryDirectory() as d:
            dst = Path(d) / 'new'
            prepare(Path(__file__).parent, dst, date(2024,2,29))
            self.assertEqual(json.loads((dst/"volume-de-de.json").read_text(encoding="utf-8"))[0]["date_to"],"2024-01-31")
