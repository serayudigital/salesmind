#!/usr/bin/env python3
"""Read a pipeline export back as decisions.

Input TSV with header: stage, deals, value, won, lost and
optionally probability (0 to 1, assigned by the team), days
(average days in stage) and score (draft score recorded when
the deal was worked). Reports totals, counted win rate, where
deals pile up, a weighted forecast from the team's own
probabilities, stale stages, and score-versus-outcome bands.
No benchmark is imported; every comparison is internal and
small samples are named.

Usage: python3 tools/analytics.py pipeline.tsv
Exit code: 0, or 2 on no usable rows.
"""
import argparse, csv, statistics, sys
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try:
        rows = list(csv.DictReader(open(args.file, encoding="utf-8"), delimiter="\t"))
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    parsed = []
    for r in rows:
        try:
            deals = float(r.get("deals") or 0); value = float(r.get("value") or 0)
            won = float(r.get("won") or 0); lost = float(r.get("lost") or 0)
            prob = float(r["probability"]) if r.get("probability") else None
            days = float(r["days"]) if r.get("days") else None
            score = float(r["score"]) if r.get("score") else None
        except ValueError:
            continue
        if deals <= 0 and won + lost <= 0: continue
        parsed.append({"stage": r.get("stage", "?"), "deals": deals, "value": value,
                       "won": won, "lost": lost, "prob": prob, "days": days,
                       "score": score})
    if not parsed: print("error: no usable rows", file=sys.stderr); return 2
    total_d = sum(p["deals"] for p in parsed); total_v = sum(p["value"] for p in parsed)
    total_w = sum(p["won"] for p in parsed); total_l = sum(p["lost"] for p in parsed)
    closed = total_w + total_l
    print("Stages: %d  Open deals: %g  Pipeline value: %g" % (len(parsed), total_d, total_v))
    if closed > 0:
        print("Counted win rate: %.1f%% over %g closed deals%s" %
              (100 * total_w / closed, closed,
               "  [small sample]" if closed < 20 else ""))
    if total_d > 0:
        print("Average open deal value: %.0f" % (total_v / total_d))
    pile = max(parsed, key=lambda x: x["deals"])
    print("\nLargest pile-up: %s with %g deals (%.0f%% of open pipeline)" %
          (pile["stage"], pile["deals"],
           100 * pile["deals"] / total_d if total_d else 0))
    for p in sorted(parsed, key=lambda x: -x["deals"]):
        share = 100 * p["deals"] / total_d if total_d else 0
        print("  %-16s deals=%g value=%g share=%.0f%% won=%g lost=%g" %
              (p["stage"], p["deals"], p["value"], share, p["won"], p["lost"]))
    weighted = [p for p in parsed if p["prob"] is not None]
    if weighted:
        forecast = sum(p["value"] * p["prob"] for p in weighted)
        print("\nWeighted forecast: %.0f from team-assigned probabilities "
              "(guesses until checked against counted stage history)" % forecast)
    dated = [p for p in parsed if p["days"] is not None]
    if len(dated) >= 2:
        med = statistics.median(p["days"] for p in dated)
        stale = [p for p in dated if p["days"] > 2 * med and med > 0]
        print("\nStale stages (average days over twice the own median %.0f):" % med)
        for p in stale:
            print("  %s averages %g days" % (p["stage"], p["days"]))
        if not stale: print("  none")
    scored = [p for p in parsed if p["score"] is not None and p["won"] + p["lost"] > 0]
    if scored:
        print("\nScore versus outcome (counted win rate by score band):")
        for lo, hi in ((80, 101), (65, 80), (50, 65), (0, 50)):
            band = [p for p in scored if lo <= p["score"] < hi]
            c = sum(p["won"] + p["lost"] for p in band)
            if band and c > 0:
                rate = 100 * sum(p["won"] for p in band) / c
                print("  score %d-%d: %g closed, %.1f%% won%s" %
                      (lo, hi - 1, c, rate, "  [small sample]" if c < 20 else ""))
    print("\nDecisions, not weather: fix the stall stage, kill storage deals, re-qualify the pile-up.")
    return 0
if __name__ == "__main__": sys.exit(main())
