#!/usr/bin/env python3
"""Rank accounts the team observed, with decay.

Input TSV with header: account, fit, problem, timing, access,
decay - each 0 to 10, judged by the team from its own CRM,
support queue and public pages read by hand. Fit and problem
evidence outweigh timing, because a fashionable trigger on an
account the offer cannot help is not an opportunity.

Usage: python3 tools/trend_analyzer.py accounts.tsv
Exit code: 0, or 2 on no usable rows.
"""
import argparse, csv, sys
WEIGHTS = {"fit": 0.30, "problem": 0.30, "timing": 0.20,
           "access": 0.10, "decay": -0.10}
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try:
        rows = list(csv.DictReader(open(args.file, encoding="utf-8"), delimiter="\t"))
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    parsed = []
    for r in rows:
        try:
            vals = {k: float(r.get(k) or 0) for k in WEIGHTS}
        except ValueError:
            continue
        if not r.get("account"): continue
        score = sum(vals[k] * w for k, w in WEIGHTS.items()) * 10
        weakest = min(("fit", "problem", "timing", "access"), key=lambda k: vals[k])
        parsed.append((score, r["account"], vals, weakest))
    if not parsed: print("error: no usable rows", file=sys.stderr); return 2
    parsed.sort(key=lambda x: -x[0])
    for score, account, vals, weakest in parsed:
        print("%5.1f  %s  (fit %g, problem %g, timing %g, access %g, decay %g) weakest: %s" %
              (score, account, vals["fit"], vals["problem"], vals["timing"],
               vals["access"], vals["decay"], weakest))
    print("Approach the top fit-and-problem rows first; timing without fit is somebody else's deal.")
    return 0
if __name__ == "__main__": sys.exit(main())
