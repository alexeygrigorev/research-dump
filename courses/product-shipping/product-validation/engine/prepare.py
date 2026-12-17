"""Generate offline DataForSEO request files. No API calls or credentials."""
import argparse
import json
from pathlib import Path
from collections import defaultdict
from datetime import date, timedelta
from shutil import copyfile
from analyze import load

def prepare(source, target, today):
    qs, _ = load(source / "queries.csv", source / "serp.csv")
    batches = defaultdict(list)
    for item in qs.values():
        phrase = item["query"]
        if len(phrase) > 80 or len(phrase.split()) > 10:
            raise ValueError(f"Check provider limits for {phrase!r}")
        batches[(item["locale"], item["language"])].append(phrase)
    last = today.replace(day=1) - timedelta(days=1)
    first = today.replace(day=1, year=today.year - 1)
    codes = {"US": 2840, "DE": 2276}
    queries = {}
    for (country, language), phrases in sorted(batches.items()):
        if len(phrases) > 1000:
            raise ValueError("Split large keyword lists before use")
        queries[f"volume-{country.lower()}-{language}.json"] = [{
            "location_code": codes[country], "language_code": language, "keywords": phrases,
            "search_partners": False, "date_from": first.isoformat(), "date_to": last.isoformat()
        }]
    target.mkdir(mode=0o700, parents=True, exist_ok=False)
    for name in ("queries.csv", "serp.csv"):
        copyfile(source / name, target / name)
    for file, body in queries.items():
        (target/file).write_text(json.dumps(body, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"{len(qs)} queries, {len(batches)} volume batches, {first} to {last}. No API calls.")

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("out", type=Path, help="New, private directory outside the checkout")
    cli.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    args = cli.parse_args()
    prepare(Path(__file__).resolve().parent, args.out, args.as_of)
