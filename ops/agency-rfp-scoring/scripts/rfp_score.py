#!/usr/bin/env python3
"""Score agency or vendor proposals against weighted criteria, with evidence required.

Input: a CSV with one row per (vendor, criterion) holding a 1-5 score and the evidence for it.
  vendor,criterion,score,evidence
  Agency A,Voice authenticity,4,"Sample posts read like the founder; two clients' posts linked"

Criteria and weights come from --weights (JSON) or the defaults below. Weights must add to 100.
A score with no evidence is rejected: a number without a reason is an opinion.

Usage:
  python rfp_score.py scores.csv
  python rfp_score.py scores.csv --weights weights.json --markdown > ranking.md
"""
import argparse
import csv
import json
import sys

DEFAULT_WEIGHTS = {
    "Voice authenticity": 25,
    "Relevant proof": 20,
    "Technical fluency": 20,
    "Team and ownership": 15,
    "Process and cadence": 20,
}


def score(rows, weights):
    if round(sum(weights.values()), 6) != 100:
        raise ValueError(f"weights add to {sum(weights.values())}, not 100")
    vendors, problems = {}, []
    for i, r in enumerate(rows, 2):
        v, c = r["vendor"].strip(), r["criterion"].strip()
        if c not in weights:
            problems.append(f"row {i}: unknown criterion '{c}'")
            continue
        try:
            s = float(r["score"])
        except (TypeError, ValueError):
            problems.append(f"row {i}: score '{r['score']}' is not a number")
            continue
        if not 1 <= s <= 5:
            problems.append(f"row {i}: score {s} is outside 1-5")
        if not (r.get("evidence") or "").strip():
            problems.append(f"row {i}: {v} / {c} has no evidence")
        vendors.setdefault(v, {})[c] = s
    for v, cs in vendors.items():
        for c in weights:
            if c not in cs:
                problems.append(f"{v}: missing a score for '{c}'")
    ranking = []
    for v, cs in vendors.items():
        total = sum(cs.get(c, 0) / 5 * w for c, w in weights.items())
        weakest = min(weights, key=lambda c: cs.get(c, 0))
        ranking.append((v, round(total, 1), weakest, cs))
    ranking.sort(key=lambda x: -x[1])
    return ranking, problems


def main(argv=None):
    ap = argparse.ArgumentParser(description="Weighted proposal scoring.")
    ap.add_argument("csv")
    ap.add_argument("--weights")
    ap.add_argument("--markdown", action="store_true")
    a = ap.parse_args(argv)
    weights = json.load(open(a.weights)) if a.weights else DEFAULT_WEIGHTS
    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    try:
        ranking, problems = score(rows, weights)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.markdown:
        head = "| Rank | Vendor | Score /100 | " + " | ".join(f"{c} ({w})" for c, w in weights.items()) + " | Weakest |"
        print(head)
        print("|" + "---|" * (head.count("|") - 1))
        for i, (v, t, weak, cs) in enumerate(ranking, 1):
            print(f"| {i} | {v} | {t} | " + " | ".join(f"{cs.get(c, '-'):g}" if c in cs else "-" for c in weights) + f" | {weak} |")
    else:
        for i, (v, t, weak, _) in enumerate(ranking, 1):
            print(f"{i}. {v:30} {t:5}/100   weakest: {weak}")
    if problems:
        print("\nFix before sharing:", file=sys.stderr)
        for p in problems:
            print("  - " + p, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
