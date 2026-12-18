"""Build data/us-wildfires.csv from archive/wildfires.html (NIFC "Total Wildland Fires and Acres").
    python3 scripts/build.py        (standard library only)

One row per year from 1983 (NIFC publishes no official figures before 1983). Values copied
unchanged, thousands separators and footnote marks removed (the 2004 mark becomes a note). The build stops if the table title or header changes,
a year is missing or repeated, or a value is not a whole number.
"""
import csv, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def fail(msg):
    raise SystemExit(f"build: {msg}")


page = (ROOT / "archive" / "wildfires.html").read_text(encoding="utf-8")
tables = [t for t in re.findall(r"<table.*?</table>", page, re.S) if "Total Wildland Fires and Acres" in t]
if len(tables) != 1:
    fail(f"expected one 'Total Wildland Fires and Acres' table, found {len(tables)}")
cells = [[html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
         for r in re.findall(r"<tr.*?</tr>", tables[0], re.S)]
header = [i for i, c in enumerate(cells) if c == ["Year", "Fires", "Acres"]]
if len(header) != 1:
    fail("header row 'Year, Fires, Acres' not found")
rows = []
for c in cells[header[0] + 1:]:
    if len(c) != 3:
        continue  # footnote rows
    starred = any("*" in x for x in c)
    year, fires, acres = (x.replace("*", "").replace(",", "").strip() for x in c)
    if not (re.fullmatch(r"\d{4}", year) and fires.isdigit() and acres.isdigit()):
        fail(f"bad row {c}")
    if starred and year != "2004":
        fail(f"unexpected footnote mark in {c}")
    rows.append({"year": int(year), "fires": int(fires), "acres": int(acres), "note": "excludes North Carolina state lands" if starred else ""})
rows.sort(key=lambda r: r["year"])
years = [r["year"] for r in rows]
if years[0] != 1983 or years != list(range(1983, years[-1] + 1)):
    fail(f"years are not consecutive from 1983: {years[:3]}...{years[-3:]}")
for r in rows:
    r["acres_per_fire"] = round(r["acres"] / r["fires"], 1)
with open(ROOT / "data" / "us-wildfires.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year", "fires", "acres", "acres_per_fire", "note"], lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"data/us-wildfires.csv: {len(rows)} rows, {years[0]}-{years[-1]}")
