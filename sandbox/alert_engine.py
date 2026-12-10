#!/usr/bin/env python3
"""Synthetic transaction-monitoring sandbox. Python 3, standard library only.

Scans the three 30-day statements in ../cases and prints the alerts a simple
rule set would raise. All data is invented. Thresholds are teaching values,
not regulatory limits. Run:  python3 sandbox/alert_engine.py
"""
import csv
import os
from datetime import datetime, timedelta

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cases")

# Expected monthly credits taken from each case's 02_kyc_profile.md
CASES = [
    ("case-01-structuring", 300000),
    ("case-02-mule-pass-through", 8000),
    ("case-03-income-mismatch", 60000),
]

CASH_LOW, CASH_HIGH = 40000, 49999   # sub-50,000 cash band
CASH_MIN_COUNT = 3                   # deposits in the band within the window
CASH_WINDOW_DAYS = 3
VELOCITY_MULT = 3.0                  # x expected weekly turnover
VELOCITY_WINDOW_DAYS = 7
PASS_RATIO = 0.90                    # share of recent credits sent out
PASS_CAP = 1.25                      # above this, money is drawing down older funds, not passing through
PASS_WINDOW_DAYS = 5
PASS_MIN_CREDITS = 100000


def load(path):
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            rows.append({
                "date": datetime.strptime(r["date"], "%Y-%m-%d"),
                "narration": r["narration"],
                "channel": r["channel"],
                "debit": float(r["debit_inr"] or 0),
                "credit": float(r["credit_inr"] or 0),
            })
    return rows


def structuring(rows):
    hits = [r for r in rows if r["channel"] == "CASH" and r["credit"] and CASH_LOW <= r["credit"] <= CASH_HIGH]
    for i, first in enumerate(hits):
        end = first["date"] + timedelta(days=CASH_WINDOW_DAYS)
        grp = [r for r in hits[i:] if r["date"] <= end]
        if len(grp) >= CASH_MIN_COUNT:
            total = sum(r["credit"] for r in grp)
            return ["STRUCTURING: %d cash deposits of INR %s to %s within %d days "
                    "(%s to %s), total INR %s" % (len(grp), f"{CASH_LOW:,}", f"{CASH_HIGH:,}",
                    CASH_WINDOW_DAYS, grp[0]["date"].date(), grp[-1]["date"].date(), f"{total:,.0f}")]
    return []


def velocity(rows, monthly):
    weekly = monthly * 7 / 30.0
    best, best_start = 0.0, None
    for first in rows:
        end = first["date"] + timedelta(days=VELOCITY_WINDOW_DAYS - 1)
        total = sum(r["credit"] for r in rows if first["date"] <= r["date"] <= end)
        if total > best:
            best, best_start = total, first["date"]
    if best >= VELOCITY_MULT * weekly:
        return ["VELOCITY SPIKE: INR %s credited in 7 days from %s, %.1fx the expected weekly "
                "turnover of INR %s" % (f"{best:,.0f}", best_start.date(), best / weekly, f"{weekly:,.0f}")]
    return []


def passthrough(rows):
    out = []
    seen = set()
    for r in rows:
        if not r["debit"]:
            continue
        day = r["date"]
        start = day - timedelta(days=PASS_WINDOW_DAYS)
        credits = sum(x["credit"] for x in rows if start <= x["date"] <= day)
        debits = sum(x["debit"] for x in rows if start <= x["date"] <= day)
        if credits >= PASS_MIN_CREDITS and PASS_RATIO * credits <= debits <= PASS_CAP * credits and day not in seen:
            seen.add(day)
            out.append("PASS-THROUGH: by %s, INR %s of INR %s credited in the last %d days has gone out (%.0f%%)"
                       % (day.date(), f"{debits:,.0f}", f"{credits:,.0f}", PASS_WINDOW_DAYS, 100 * debits / credits))
    return out[:2]


def main():
    print("SYNTHETIC DATA ONLY. Teaching thresholds, not regulatory limits.\n")
    total = 0
    for name, monthly in CASES:
        rows = load(os.path.join(ROOT, name, "01_statement_30d.csv"))
        alerts = structuring(rows) + velocity(rows, monthly) + passthrough(rows)
        print("== %s (expected monthly credits INR %s, %d rows) ==" % (name, f"{monthly:,}", len(rows)))
        if alerts:
            for a in alerts:
                print("  ALERT  " + a)
        else:
            print("  no alerts")
        print()
        total += len(alerts)
    print("Total alerts: %d. An alert is a prompt to investigate, not a conclusion." % total)


if __name__ == "__main__":
    main()
