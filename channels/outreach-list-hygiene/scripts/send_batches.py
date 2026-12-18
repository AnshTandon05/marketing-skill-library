#!/usr/bin/env python3
"""Turn a verified contact list into dated send batches.

Order of sending:
  1. "valid" addresses, most senior wave first
  2. "catch-all" addresses last, in small daily batches
  3. "invalid" and "unknown" are never scheduled (written to a hold file)

A batch file per day is written to the output folder. Stop rule: if a catch-all
day bounces more than --max-bounce percent, pause the remaining catch-all days.
This script only plans; it never sends.

Usage:
  python send_batches.py verified.csv --status-col status --wave-col wave \
      --start 2027-01-11 --daily 60 --catchall-daily 15 --out batches/

Statuses recognised (case-insensitive): valid, catch-all / catchall / accept_all, invalid, unknown.
"""
import argparse
import csv
import datetime as dt
import os
import sys

NORMAL = {"valid": "valid", "deliverable": "valid", "ok": "valid",
          "catch-all": "catch-all", "catchall": "catch-all", "accept_all": "catch-all", "accept-all": "catch-all",
          "invalid": "invalid", "undeliverable": "invalid", "bounce": "invalid",
          "unknown": "unknown", "unverified": "unknown", "": "unknown"}


def workdays(start, n):
    d, out = start, []
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d)
        d += dt.timedelta(days=1)
    return out


def plan(rows, status_col, wave_col=None, email_col="email", daily=60, catchall_daily=15):
    seen, buckets = set(), {"valid": [], "catch-all": [], "hold": []}
    for r in rows:
        e = (r.get(email_col) or "").strip().lower()
        if not e or e in seen:
            continue
        seen.add(e)
        s = NORMAL.get((r.get(status_col) or "").strip().lower(), "unknown")
        buckets["valid" if s == "valid" else "catch-all" if s == "catch-all" else "hold"].append({**r, "status_normalised": s})
    wave = (lambda r: int(r.get(wave_col) or 99)) if wave_col else (lambda r: 0)
    buckets["valid"].sort(key=wave)
    buckets["catch-all"].sort(key=wave)
    days = [buckets["valid"][i:i + daily] for i in range(0, len(buckets["valid"]), daily)]
    days += [buckets["catch-all"][i:i + catchall_daily] for i in range(0, len(buckets["catch-all"]), catchall_daily)]
    return days, buckets["hold"], len(buckets["valid"])


def main(argv=None):
    ap = argparse.ArgumentParser(description="Plan dated send batches from a verified list.")
    ap.add_argument("csv")
    ap.add_argument("--status-col", default="status")
    ap.add_argument("--email-col", default="email")
    ap.add_argument("--wave-col")
    ap.add_argument("--start", default=dt.date.today().isoformat())
    ap.add_argument("--daily", type=int, default=60)
    ap.add_argument("--catchall-daily", type=int, default=15)
    ap.add_argument("--max-bounce", type=float, default=3.0)
    ap.add_argument("--out", default="batches")
    a = ap.parse_args(argv)
    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        fields, rows = r.fieldnames, list(r)
    days, hold, n_valid = plan(rows, a.status_col, a.wave_col, a.email_col, a.daily, a.catchall_daily)
    os.makedirs(a.out, exist_ok=True)
    dates = workdays(dt.date.fromisoformat(a.start), len(days))
    cols = fields + ["status_normalised"]
    sent = 0
    for d, batch in zip(dates, days):
        kind = "valid" if sent < n_valid else "catch-all"
        sent += len(batch)
        path = os.path.join(a.out, f"{d.isoformat()}-{kind}.csv")
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(batch)
        print(f"{d.isoformat()}  {kind:9}  {len(batch):4} contacts  -> {path}")
    with open(os.path.join(a.out, "hold-do-not-send.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(hold)
    print(f"{len(hold)} invalid or unknown held back. Stop rule: pause catch-all days if bounces pass {a.max_bounce}%.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
