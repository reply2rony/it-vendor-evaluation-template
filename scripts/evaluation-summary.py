#!/usr/bin/env python3
"""Starter learning template: score and rank IT vendors from a CSV.

Usage:
    python3 scripts/evaluation-summary.py it-vendor-evaluation-template.csv
    python3 scripts/evaluation-summary.py it-vendor-evaluation-template.csv --weights 30 25 20 15 10

Reads a CSV with columns: vendor_id, vendor, category,
product_service, evaluated_by, evaluation_date, price_score,
quality_score, support_score, delivery_score, security_score,
status, recommendation, note. Scores are 1-5 (blank = not scored).
Status must be one of: Evaluated, Shortlisted, Selected, Rejected.
Recommendation must be one of: Select, Shortlist, Reject, Undecided.
Weights are five numbers for price, quality, support, delivery,
security, in that order; default 30 25 20 15 10 (they must add to
100). The weighted total is out of 5. Sample data only; it is not a
production tool. Always verify the evaluation against the real
evidence before trusting it.
"""
import argparse
import csv
import sys
from collections import defaultdict

VALID_STATUSES = ("Evaluated", "Shortlisted", "Selected", "Rejected")
VALID_RECOMMENDATIONS = ("Select", "Shortlist", "Reject", "Undecided")
SCORE_FIELDS = ("price_score", "quality_score", "support_score",
                "delivery_score", "security_score")
DEFAULT_WEIGHTS = (30, 25, 20, 15, 10)


def parse_score(text, line_no, field):
    if not text.strip():
        return None
    try:
        value = int(text)
    except ValueError:
        print(f"Line {line_no}: bad {field} {text!r} (expected 1-5)",
              file=sys.stderr)
        return None
    if value < 1 or value > 5:
        print(f"Line {line_no}: {field} {value} out of range (1-5)",
              file=sys.stderr)
        return None
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the vendor evaluation CSV")
    parser.add_argument("--weights", nargs=5, type=int, default=None,
                        metavar=("PRICE", "QUALITY", "SUPPORT",
                                 "DELIVERY", "SECURITY"),
                        help="Five weights adding to 100 (default: 30 25 20 15 10)")
    args = parser.parse_args()

    weights = tuple(args.weights) if args.weights else DEFAULT_WEIGHTS
    if sum(weights) != 100 or any(w < 0 for w in weights):
        print(f"Weights {weights} must be five non-negative numbers adding to 100",
              file=sys.stderr)
        return 2

    rows = []
    errors = []
    with open(args.csv_file, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        expected = {"vendor_id", "vendor", "category",
                    "product_service", "evaluated_by", "evaluation_date",
                    "price_score", "quality_score", "support_score",
                    "delivery_score", "security_score", "status",
                    "recommendation", "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status {row['status']!r}")
            if row["recommendation"] not in VALID_RECOMMENDATIONS:
                errors.append(f"Line {line_no}: bad recommendation {row['recommendation']!r}")
            scores = {}
            for field in SCORE_FIELDS:
                scores[field] = parse_score(row[field], line_no, field)
            row["_scores"] = scores
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    scored = []
    for row in rows:
        scores = row["_scores"]
        if any(v is None for v in scores.values()):
            row["_total"] = None
        else:
            row["_total"] = sum(scores[f] * w for f, w in zip(SCORE_FIELDS, weights)) / 100.0
        scored.append(row)

    ranked = sorted([r for r in scored if r["_total"] is not None],
                    key=lambda r: r["_total"], reverse=True)
    incomplete = [r for r in scored if r["_total"] is None]

    print("IT vendor evaluation summary")
    print(f"Weights (price, quality, support, delivery, security): {weights}")
    print(f"Total vendors: {len(rows)}")
    by_status = defaultdict(int)
    for row in rows:
        by_status[row["status"]] += 1
    print("By status:")
    for status in VALID_STATUSES:
        print(f"  {status}: {by_status[status]}")
    print("Ranked by weighted score (out of 5):")
    for i, r in enumerate(ranked, start=1):
        s = r["_scores"]
        print(f"  {i}. {r['vendor_id']} — {r['vendor']} ({r['product_service']}): "
              f"{r['_total']:.2f} — price {s['price_score']}, quality {s['quality_score']}, "
              f"support {s['support_score']}, delivery {s['delivery_score']}, "
              f"security {s['security_score']} — {r['recommendation']}")
    if incomplete:
        print(f"Vendors not fully scored (no total): {len(incomplete)}")
        for r in incomplete:
            missing = [f for f in SCORE_FIELDS if r["_scores"][f] is None]
            print(f"  {r['vendor_id']} — {r['vendor']}: missing {', '.join(missing)}")
    weak = [r for r in ranked if min(r["_scores"].values()) <= 2]
    print(f"Vendors with a weak point (any score 2 or below): {len(weak)}")
    for r in weak:
        low = [f.replace("_score", "") for f in SCORE_FIELDS
               if r["_scores"][f] <= 2]
        print(f"  {r['vendor_id']} — {r['vendor']}: weak on {', '.join(low)}")
    selected = [r for r in rows if r["status"] == "Selected"]
    print(f"Selected vendors: {len(selected)}")
    for r in selected:
        total = f"{r['_total']:.2f}" if r["_total"] is not None else "not scored"
        print(f"  {r['vendor_id']} — {r['vendor']}: {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
