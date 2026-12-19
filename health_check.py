#!/usr/bin/env python3
"""Validate the published hand-curated activities. Never claim fresh source verification."""
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

path = Path(__file__).resolve().parent / "data" / "activities.json"
data = json.loads(path.read_text(encoding="utf-8"))
rows = data.get("activities")
assert isinstance(rows, list) and rows, "No activity listings; review before publishing"
assert len(rows) == len({x["id"] for x in rows}), "Duplicate activity IDs"
for x in rows:
    for key in ("name", "city", "category", "description", "booking", "verified_date"):
        assert isinstance(x.get(key), str) and x[key].strip(), f"Missing {key}"
    date.fromisoformat(x["verified_date"])
    for key in ("reservation_url", "official_url"):
        url = x.get(key, "")
        assert not url or (urlsplit(url).scheme in ("http", "https") and urlsplit(url).netloc), f"Invalid {key}"
print(f"DATA VALIDATION OK: {len(rows)} activities; last human source check {data.get('curated_on')}")
print("NOTE: This does not check source website availability, booking inventory, or discover new activities.")
