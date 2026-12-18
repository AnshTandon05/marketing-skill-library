#!/usr/bin/env python3
"""Clean a contact list before a WhatsApp broadcast or a Meta custom-audience upload.

For Indian numbers it:
  - strips spaces, dashes, brackets and leading zeros
  - normalises to E.164 (+91XXXXXXXXXX)
  - flags invalid numbers: wrong length, mobile numbers not starting 6-9,
    obvious fakes (all one digit, 1234567890-style runs)
  - flags landlines (they can't receive WhatsApp). A landline whose area code
    starts 6-9 looks like a mobile number and can't be caught here; the
    broadcast tool's "not on WhatsApp" report catches the rest.
  - removes duplicates, keeping the first row for each number
  - drops anyone on an opt-out list

Usage:
  python whatsapp_list_clean.py contacts.csv --phone-col phone --out clean.csv
  python whatsapp_list_clean.py contacts.csv --phone-col Mobile --optout stop.csv --rejects rejects.csv

Output keeps every original column and adds `phone_e164`. Rejects get a `reason` column.
"""
import argparse
import csv
import re
import sys


def normalise(raw, default_cc="91"):
    """Return (e164 or None, reason or None)."""
    if raw is None:
        return None, "empty"
    s = str(raw).strip()
    if not s:
        return None, "empty"
    if re.search(r"[A-Za-z]", s.replace("ext", "")):
        return None, "contains letters"
    plus = s.startswith("+")
    digits = re.sub(r"\D", "", s)
    if plus and not digits.startswith(default_cc):
        if 8 <= len(digits) <= 15:
            return "+" + digits, None          # a valid-looking foreign number, kept as is
        return None, "invalid foreign number"
    if digits.startswith("00" + default_cc):
        digits = digits[2:]
    if digits.startswith(default_cc) and len(digits) == len(default_cc) + 10:
        digits = digits[len(default_cc):]
    digits = digits.lstrip("0")
    if len(digits) != 10:
        return None, f"{len(digits)} digits after cleaning, expected 10"
    if len(set(digits)) == 1 or digits in ("1234567890", "0123456789", "9876543210"):
        return None, "looks fake"
    if digits[0] not in "6789":
        return None, "landline or invalid (Indian mobiles start 6-9)"
    return f"+{default_cc}{digits}", None


def clean(rows, phone_col, optout=frozenset()):
    seen, kept, rejects = set(), [], []
    for row in rows:
        e164, why = normalise(row.get(phone_col))
        if why:
            rejects.append({**row, "reason": why})
        elif e164 in optout:
            rejects.append({**row, "reason": "opted out"})
        elif e164 in seen:
            rejects.append({**row, "reason": "duplicate"})
        else:
            seen.add(e164)
            kept.append({**row, "phone_e164": e164})
    return kept, rejects


def read_optout(path, col=None):
    out = set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        col = col or r.fieldnames[0]
        for row in r:
            e, _ = normalise(row.get(col))
            if e:
                out.add(e)
    return frozenset(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Clean and dedupe a contact list for WhatsApp or Meta.")
    ap.add_argument("csv")
    ap.add_argument("--phone-col", default="phone")
    ap.add_argument("--out", default="clean.csv")
    ap.add_argument("--rejects", default="rejects.csv")
    ap.add_argument("--optout", help="CSV of numbers that must not be messaged")
    a = ap.parse_args(argv)
    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        if a.phone_col not in (r.fieldnames or []):
            print(f"error: no column '{a.phone_col}'. Columns: {', '.join(r.fieldnames or [])}", file=sys.stderr)
            return 2
        fields = r.fieldnames
        rows = list(r)
    kept, rejects = clean(rows, a.phone_col, read_optout(a.optout) if a.optout else frozenset())
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields + ["phone_e164"])
        w.writeheader()
        w.writerows(kept)
    with open(a.rejects, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields + ["reason"])
        w.writeheader()
        w.writerows(rejects)
    reasons = {}
    for x in rejects:
        reasons[x["reason"]] = reasons.get(x["reason"], 0) + 1
    print(f"{len(rows)} rows in, {len(kept)} kept, {len(rejects)} rejected")
    for k, v in sorted(reasons.items(), key=lambda kv: -kv[1]):
        print(f"  {v:5}  {k}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
