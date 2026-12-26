#!/usr/bin/env python3
"""Rank outreach variants by replies per 100 sent.

Input TSV with header: variant, sent, replies, meetings, optouts
(meetings and optouts optional). Raw counts sit beside every
winner, opt-outs are read beside replies, and small samples are
named small, because a rate on 30 sends is a coin flip wearing
a percentage.

Usage: python3 tools/swipe.py variants.tsv
Exit code: 0, or 2 on no usable rows.
"""
import argparse, csv, sys
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try:
        rows = list(csv.DictReader(open(args.file, encoding="utf-8"), delimiter="\t"))
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    parsed = []
    for r in rows:
        try:
            sent = float(r.get("sent") or 0); replies = float(r.get("replies") or 0)
            meetings = float(r.get("meetings") or 0); optouts = float(r.get("optouts") or 0)
        except ValueError:
            continue
        if sent <= 0: continue
        parsed.append({"variant": r.get("variant", "?"), "sent": sent,
                       "replies": replies, "meetings": meetings, "optouts": optouts,
                       "rate": 100.0 * replies / sent,
                       "mrate": 100.0 * meetings / sent,
                       "orate": 100.0 * optouts / sent})
    if not parsed: print("error: no usable rows", file=sys.stderr); return 2
    parsed.sort(key=lambda x: -x["rate"])
    rates = sorted(p["rate"] for p in parsed)
    median = rates[len(rates) // 2] if len(rates) % 2 else (rates[len(rates)//2 - 1] + rates[len(rates)//2]) / 2
    print("Median: %.1f replies per 100 sent over %d variants" % (median, len(parsed)))
    for p in parsed:
        flag = "  [small sample]" if p["sent"] < 100 else ""
        print("%6.1f/100  replies=%g meetings=%g optouts=%g sent=%g  %s%s" %
              (p["rate"], p["replies"], p["meetings"], p["optouts"], p["sent"], p["variant"], flag))
    worst = max(parsed, key=lambda x: x["orate"])
    if worst["optouts"] > 0:
        print("Highest opt-out cost: %s at %.1f per 100 sent. Read it beside the winner." %
              (worst["variant"], worst["orate"]))
    print("Copy the cause, not the surface: trigger truth and problem fit, not word count.")
    return 0
if __name__ == "__main__": sys.exit(main())
