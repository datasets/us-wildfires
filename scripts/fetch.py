"""Download the NIFC wildfire statistics page into archive/.
    python3 scripts/fetch.py        (standard library only)

The National Interagency Fire Center publishes the national count of wildfires and acres burned
per year (from National Interagency Coordination Center annual reports) only as an HTML table at
https://www.nifc.gov/fire-information/statistics/wildfires. Writes archive/wildfires.html (as
downloaded) and archive/sources.json (URL, bytes, sha256, date). Requests carry an identified
User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.nifc.gov/fire-information/statistics/wildfires"

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=60) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
if b"Total Wildland Fires and Acres" not in body:
    raise SystemExit("fetch: the page no longer has the 'Total Wildland Fires and Acres' table")
(ARCHIVE / "wildfires.html").write_bytes(body)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "wildfires.html", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{URL}: {len(body)} bytes")
