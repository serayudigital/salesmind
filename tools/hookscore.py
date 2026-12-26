#!/usr/bin/env python3
"""Rank subject lines and openings as promises a message must keep.

Families come from shared/knowledge/hooks.json. A line scores on
problem words, length fit for an inbox, specificity (trigger,
workflow, place) and family shape. Deceptive, guaranteed and
pressure language sinks a line.

Usage: python3 tools/hookscore.py subjects.txt --keywords "stock counts"
Exit code: 0, or 2 on no input.
"""
import argparse, re, sys
SINK = ("guaranteed", "double your", "last chance", "act now", "urgent",
        "you won't believe", "secret", "free money", "risk-free")
FAMILIES = [
    ("referral", re.compile(r"\bsuggested I ask\b|\bintroduced\b", re.I)),
    ("specific_observation", re.compile(r"\bopened\b|\bannounced\b|\bhiring\b|\blaunched\b|\bsecond\b", re.I)),
    ("problem_question", re.compile(r"^(how|what|when|where|why)\b.*\?$", re.I)),
    ("cost_truth", re.compile(r"\bcost|price|how much\b", re.I)),
    ("peer_proof", re.compile(r"\bpeer\b|\bsimilar\b|\bdistributor\b|\bteam your size\b", re.I)),
    ("small_offer", re.compile(r"\bone-pager\b|\bchecklist\b|\bmapped\b|\bwant the\b", re.I)),
]
def score_line(t, kw):
    low = t.lower(); s = 40.0; notes = []
    if kw and any(k in low for k in kw): s += 25; notes.append("problem words present")
    elif kw: notes.append("problem words missing")
    if 15 <= len(t) <= 60: s += 15; notes.append("length fits an inbox")
    elif len(t) > 60: s -= 10; notes.append("long for an inbox")
    if re.search(r"\d", t): s += 8; notes.append("number the message must deliver")
    if "," in t or ":" in t: s += 7; notes.append("qualifier present")
    fam = next((name for name, rx in FAMILIES if rx.search(t)), "plain")
    if fam != "plain": s += 5
    if re.match(r"^(re|fwd):", t.strip(), re.I):
        s -= 45; notes.append("deceptive subject prefix")
    for c in SINK:
        if c in low: s -= 35; notes.append("pressure/guarantee: " + c)
    return max(0.0, min(100.0, s)), fam, notes
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--keywords", default="")
    args = ap.parse_args()
    try: lines = [l.strip() for l in open(args.file, encoding="utf-8") if l.strip()]
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not lines: print("error: empty input", file=sys.stderr); return 2
    kw = [args.keywords.strip().lower()] if args.keywords.strip() else []
    ranked = sorted(((score_line(t, kw), t) for t in lines), key=lambda x: -x[0][0])
    for (s, fam, notes), t in ranked:
        print("%5.1f  [%s] %s" % (s, fam, t))
        if notes: print("       " + "; ".join(notes))
    print("Weakest fix: name the trigger or problem, keep the promise truthful and small.")
    return 0
if __name__ == "__main__": sys.exit(main())
