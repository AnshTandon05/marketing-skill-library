#!/usr/bin/env python3
"""Triage a Google Ads search terms report export and propose negatives.

Export the report from Google Ads (Insights and reports > Search terms) as CSV for a
period with enough spend, at least 30 days. The script finds:
  - terms that spent more than --waste (in account currency) with zero conversions
  - terms matching consumer or job-seeker intent you never want (--intent-file or defaults)
  - single words that recur across wasted terms, as candidate phrase negatives
It never changes the account: it writes a list for you to review.

Usage:
  python search_terms_triage.py search_terms.csv --waste 1500
  python search_terms_triage.py search_terms.csv --waste 800 --protect "sd-wan" "firewall" --out negatives.csv

Column names are matched loosely: "Search term", "Cost", "Conversions", "Clicks", "Match type".
Google's export has two or more title rows before the header; they are skipped automatically.
"""
import argparse
import csv
import io
import re
import sys
from collections import Counter

DEFAULT_JUNK = ["free", "download", "pdf", "jobs", "job", "salary", "course", "training", "certification",
                "internship", "meaning", "what is", "wikipedia", "for home", "home wifi", "cheap", "crack",
                "login", "customer care", "tutorial", "interview questions", "syllabus", "resume"]
STOP = {"the", "a", "an", "for", "in", "of", "and", "to", "best", "india", "with", "vs", "on", "what", "is"}


def find_col(fields, *names):
    low = {f.lower().strip(): f for f in fields}
    for n in names:
        for k, f in low.items():
            if k == n or k.startswith(n):
                return f
    return None


def num(v):
    v = re.sub(r"[^\d.\-]", "", str(v or ""))
    try:
        return float(v) if v not in ("", "-", ".") else 0.0
    except ValueError:
        return 0.0


def read_report(path):
    raw = open(path, encoding="utf-8-sig").read().splitlines()
    for i, line in enumerate(raw):
        low = line.lower()
        if "search term" in low and "cost" in low:
            return list(csv.DictReader(io.StringIO("\n".join(raw[i:]))))
    raise ValueError("no 'Search term' header found")


def triage(rows, waste, junk=DEFAULT_JUNK, protect=()):
    f = rows[0].keys() if rows else []
    term_c, cost_c = find_col(f, "search term"), find_col(f, "cost")
    conv_c, clk_c = find_col(f, "conversions", "conv."), find_col(f, "clicks")
    if not (term_c and cost_c and conv_c):
        raise ValueError("need Search term, Cost and Conversions columns")
    out, wasted_words = [], Counter()
    for r in rows:
        term = (r.get(term_c) or "").strip().lower()
        if not term or term.startswith("total"):
            continue
        if any(p.lower() in term for p in protect):
            continue
        cost, conv, clicks = num(r.get(cost_c)), num(r.get(conv_c)), num(r.get(clk_c)) if clk_c else 0
        reason = None
        if any(re.search(r"(?<![a-z])" + re.escape(j) + r"(?![a-z])", term) for j in junk):
            reason = "unwanted intent"
        elif conv == 0 and cost >= waste:
            reason = f"spent {cost:,.0f} with no conversions"
        if reason:
            out.append({"term": term, "cost": cost, "clicks": clicks, "conversions": conv, "reason": reason,
                        "suggested_negative": f"[{term}]"})
            if conv == 0:
                wasted_words.update(w for w in re.findall(r"[a-z0-9\-]+", term) if w not in STOP and len(w) > 2)
    phrase = [(w, n) for w, n in wasted_words.most_common(15) if n >= 3 and not any(p.lower() in w for p in protect)]
    return sorted(out, key=lambda x: -x["cost"]), phrase


def main(argv=None):
    ap = argparse.ArgumentParser(description="Propose negative keywords from a search terms export.")
    ap.add_argument("csv")
    ap.add_argument("--waste", type=float, default=1000, help="spend with no conversions that counts as waste")
    ap.add_argument("--protect", nargs="*", default=[], help="words that must never become negatives")
    ap.add_argument("--intent-file", help="text file, one unwanted-intent word per line")
    ap.add_argument("--out", default="negatives-to-review.csv")
    a = ap.parse_args(argv)
    junk = [l.strip().lower() for l in open(a.intent_file)] if a.intent_file else DEFAULT_JUNK
    try:
        rows = read_report(a.csv)
        terms, phrase = triage(rows, a.waste, junk, a.protect)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["term", "cost", "clicks", "conversions", "reason", "suggested_negative"])
        w.writeheader()
        w.writerows(terms)
    total = sum(t["cost"] for t in terms)
    print(f"{len(terms)} terms to review, {total:,.0f} spent on them -> {a.out}")
    if phrase:
        print("Words that keep showing up in wasted terms (consider as phrase negatives):")
        for w_, n in phrase:
            print(f'  "{w_}"  in {n} terms')
    return 0


if __name__ == "__main__":
    sys.exit(main())
