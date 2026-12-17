"""Offline, single-snapshot analysis of keyword and organic result CSVs."""
import argparse
import csv
import re
from collections import defaultdict
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit


QUERIES = "query_id,project,intent,query,locale,language,volume,volume_period,volume_source,volume_as_of"
SERP = "query_id,rank,url,kind,provider,observed_at,source"
KINDS = {"direct", "adjacent", "diy", "discussion", "other", "unknown"}
MONTH = r"[0-9]{4}-(?:0[1-9]|1[0-2])"


def read_rows(path, columns):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != columns.split(","):
            raise ValueError(f"{path} — ожидаются колонки {columns}")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}, строка {reader.line_num} — число полей")
            yield {k: v.strip() for k, v in row.items()}


def clean(value):
    return " ".join(value.casefold().split())


def check_date(value):
    if date.fromisoformat(value).isoformat() != value:
        raise ValueError(f"Ожидается дата YYYY-MM-DD, получено {value!r}")


def load(queries, serp):
    by_id, seen = {}, set()
    pages = defaultdict(dict)
    for row in read_rows(queries, QUERIES):
        key = row["query_id"]
        identity = row["locale"], row["language"], clean(row["query"])
        if not key or key in by_id or identity in seen or not all(identity):
            raise ValueError(f"{key} — пустой или повторный ID, запрос или рынок")
        if not (re.fullmatch("[A-Z]{2}", row["locale"]) and re.fullmatch("[a-z]{2}", row["language"])):
            raise ValueError(f"{key} — ожидаются коды страны и языка, например DE и de")
        if not row["project"] or row["intent"] not in {"symptom", "purchase", "alternative"}:
            raise ValueError(f"{key} — проверь проект и намерение")
        volume, period = row["volume"], row["volume_period"]
        if volume:
            if not re.fullmatch("[0-9]+", volume) or not row["volume_source"]:
                raise ValueError(f"{key} — нужен целый объём с источником")
            if not re.fullmatch(fr"{MONTH}\.\.{MONTH}", period) or period[:7] > period[-7:]:
                raise ValueError(f"{key} — проверь период измерения")
            check_date(row["volume_as_of"])
            if period[-7:] > row["volume_as_of"][:7]:
                raise ValueError(f"{key} — месяц за пределами снимка")
        elif row["volume_as_of"]:
            check_date(row["volume_as_of"])
        by_id[key] = row
        seen.add(identity)
    if not by_id:
        raise ValueError("Нет запросов")

    for result in read_rows(serp, SERP):
        key, kind = result["query_id"], result["kind"]
        if key not in by_id or not re.fullmatch(r"[1-9]|10", result["rank"]):
            raise ValueError(f"{key} — нужен известный ID и позиция 1–10")
        url = urlsplit(result["url"])
        if url.scheme not in {"http", "https"} or not url.hostname or url.username is not None:
            raise ValueError(f"{key} — нужен публичный URL без данных входа")
        if kind not in KINDS or (kind in {"direct", "adjacent"} and not result["provider"]):
            raise ValueError(f"{key} — проверь тип страницы и поставщика")
        check_date(result["observed_at"])
        page = pages[key]
        if result["rank"] in page or any(r["url"] == result["url"] for r in page.values()):
            raise ValueError(f"{key} — повторная позиция или URL")
        if not result["source"] or any(
            (v["source"], v["observed_at"]) != (result["source"], result["observed_at"])
            for v in page.values()
        ):
            raise ValueError(f"{key} — нужен единый источник и дата для выдачи")
        page[result["rank"]] = result
    return by_id, pages


def md(*values):
    def safe(value):
        s = escape(" ".join(str(value).split()))
        return s.replace("|", "&#124;").replace("[", "&#91;")
    return "| " + " | ".join(map(safe, values)) + " |"


def report(queries, serp):
    records, pages = load(queries, serp)
    groups = defaultdict(list)
    details = []
    for key, q in records.items():
        page = list(pages.get(key, {}).values())
        labeled = [r for r in page if r["kind"] != "unknown"]
        direct = [r for r in page if r["kind"] == "direct"]
        complete = len(labeled) == 10
        group = q["project"], q["locale"], q["language"]
        groups[group].append((q, labeled, direct))
        details.append(md(
            key, *group, q["intent"], q["query"], q["volume"] or "н/д",
            q["volume_period"], q["volume_source"], q["volume_as_of"],
            f"{len(page)}/10", len(labeled), f"{len(direct)}/10" if complete else "н/д",
            page[0]["observed_at"] if page else "", page[0]["source"] if page else ""
        ))
    yield "# Снимок поисковой выдачи"
    yield ""
    yield "Доля описывает позиции прямых конкурентов среди органических результатов."
    yield "Она не показывает долю рынка, спрос, число клиентов или сложность входа."
    yield "н/д — недостаточно данных. Объёмы разных фраз не суммируются."
    yield ""
    yield md("Проект", "Страна", "Язык", "Объём измерен", "Полные топ-10",
             "Прямые позиции", "Прямые поставщики в полных выдачах")
    yield "|" + "---|" * 7
    for group, items in sorted(groups.items()):
        size = len(items)
        volumes = sum(bool(q["volume"]) for q, _, _ in items)
        full = [direct for _, labeled, direct in items if len(labeled) == 10]
        names = {clean(r["provider"]) for direct in full for r in direct}
        methods = {(r["source"], r["observed_at"]) for _, labeled, _ in items for r in labeled}
        share = "н/д"
        if size >= 3 and len(full) == size and len(methods) == 1:
            count = sum(map(len, full))
            share = f"{count}/{10*size} ({count/(10*size):.1%})"
        vendors = f"{len(names)} — " + ", ".join(sorted(names)) if names else "0"
        yield md(*group, f"{volumes}/{size}", f"{len(full)}/{size}", share,
                 vendors if full else "н/д")
    yield ""
    yield "Групповая доля доступна для трёх и более запросов с полными, размеченными десятками из одного источника за одну дату."
    yield ""
    yield "## Разбивка по предполагаемому намерению"
    yield ""
    yield md("Проект", "Страна", "Язык", "Цель", "Полные топ-10", "Прямые позиции", "Смежные", "Свои решения", "Обсуждения", "Прочее")
    yield "|" + "---|" * 10
    for group, items in sorted(groups.items()):
        for intent in sorted({q["intent"] for q, _, _ in items}):
            results = [labeled for q, labeled, _ in items if q["intent"] == intent]
            n = sum(len(page) == 10 for page in results)
            rows = [r for page in results for r in page]
            counts = ["н/д"] * 5
            if n == len(results) and len({(r["source"], r["observed_at"]) for r in rows}) == 1:
                counts = [sum(r["kind"] == k for r in rows)
                          for k in ("direct", "adjacent", "diy", "discussion", "other")]
            yield md(*group, intent, f"{n}/{len(results)}", *counts)
    yield ""
    yield "## Отдельные запросы"
    yield ""
    yield md("ID", "Проект", "Страна", "Язык", "Цель", "Фраза", "В месяц",
             "Период", "Источник объёма", "Дата", "Строк", "Размечено",
             "Прямые", "Дата выдачи", "Источник выдачи")
    yield "|" + "---|" * 15
    yield from details


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--queries", default="queries.csv")
    cli.add_argument("--serp", default="serp.csv")
    args = cli.parse_args()
    try:
        print("\n".join(report(args.queries, args.serp)))
    except (ValueError, OSError, csv.Error) as error:
        cli.error(str(error))
