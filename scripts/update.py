"""Haalt de recentste weken op en voegt ze toe aan data/history.csv.

Bestaande rijen worden nooit verwijderd; een week die al bestaat wordt vernieuwd.

Gebruik:
    python scripts/update.py --weeks 4       # laatste 4 weken (standaard)
    python scripts/update.py --backfill      # volledige historiek (history_years) opnieuw opbouwen

De FRED-sleutel wordt gelezen uit de omgevingsvariabele FRED_API_KEY (in GitHub Actions komt die uit
het repository-secret met dezelfde naam).
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tracker.config import history_path, load_config  # noqa: E402
from tracker.datasources import build_weekly_frame, fred_api_key  # noqa: E402
from tracker.history import load_history, merge_rows, save_history  # noqa: E402


def run_update(weeks: int = 4, backfill: bool = False) -> None:
    if not fred_api_key():
        print("WAARSCHUWING: geen FRED_API_KEY gevonden; terugval op de CSV-link, die op servers vaak 403 geeft.",
              file=sys.stderr)
    cfg = load_config()
    path = history_path(cfg)
    if backfill:
        start = dt.date.today() - dt.timedelta(days=int(365 * float(cfg.get("history_years", 1))) + 7)
    else:
        start = dt.date.today() - dt.timedelta(days=7 * weeks)
    new_rows = build_weekly_frame(cfg, start=start)
    merged = merge_rows(load_history(path), new_rows)
    save_history(merged, path)
    print(f"{len(new_rows)} week(en) verwerkt, totaal {len(merged)} weken -> {path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--weeks", type=int, default=4, help="aantal recente weken dat herberekend wordt")
    ap.add_argument("--backfill", action="store_true", help="volledige historiek opnieuw opbouwen")
    args = ap.parse_args()
    run_update(weeks=args.weeks, backfill=args.backfill)
