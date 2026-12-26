#!/usr/bin/env python3
"""AI-fingerprint detector: slop density and rhythm flatness.

Counts phrases from shared/knowledge/slop.json per 100 words and
measures sentence-length variance. A mirror for editing, not a
verdict on authorship and never a quality claim.

Usage: python3 tools/detector.py draft.txt
Exit code: 0, or 2 on no input.
"""
import argparse, json, os, re, statistics, sys
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try: text = open(args.file, encoding="utf-8").read()
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip(): print("error: empty input", file=sys.stderr); return 2
    slop = json.load(open(os.path.join(REPO, "shared/knowledge/slop.json"), encoding="utf-8"))["phrases"]
    low = text.lower(); words = re.findall(r"[a-z0-9']+", low)
    hits = {p: low.count(p) for p in slop if low.count(p)}
    total = sum(hits.values())
    density = round(100.0 * total / max(1, len(words)), 2)
    sentences = [len(s.split()) for s in re.split(r"[.!?]+", text) if s.split()]
    spread = round(statistics.pstdev(sentences), 1) if len(sentences) > 1 else 0.0
    print("Words: %d  Slop hits: %d  Density: %.2f per 100 words" % (len(words), total, density))
    for p, n in sorted(hits.items(), key=lambda x: -x[1]):
        print("  %dx %s" % (n, p))
    print("Sentence length spread (stdev): %.1f words over %d sentences" % (spread, len(sentences)))
    if density >= 1.0: print("Verdict: heavy fingerprint. Cut slop, add the observed trigger.")
    elif density > 0: print("Verdict: light fingerprint. Edit the hits above.")
    else: print("Verdict: no listed slop. Specificity still decides quality.")
    if spread and spread < 4: print("Rhythm is flat: vary sentence length like a person.")
    return 0
if __name__ == "__main__": sys.exit(main())
