#!/usr/bin/env python3
"""Sequence and call structure checks.

Reads an outreach sequence, discovery plan or deal brief and
checks the beats sales work needs: account qualified, trigger
observed, problem named, proof consented, one small ask, exit
respected. Labelled lines Account:, Trigger:, Problem:, Proof:,
Ask:/Next:, Optout: are read as those beats.

Usage: python3 tools/beats.py sequence.txt
Exit code: 1 when a required beat is missing, 0 when READY, 2 on no input.
"""
import argparse, re, sys
BEATS = [
    ("account", r"^Account:\s*\S+", "name the qualified account and fit evidence"),
    ("trigger", r"^Trigger:\s*\S+", "state the observed, dated why-now trigger"),
    ("problem", r"^Problem:\s*\S+", "name the problem in the buyer's words"),
    ("proof", r"^Proof:\s*\S+", "attach consented, dated proof or none on purpose"),
    ("ask", r"^(Ask|Next):\s*\S+", "one small ask, or none on purpose"),
    ("exit", r"^Optout:\s*\S+|unsubscribe|close the loop|say no", "make no and opt-out easy"),
]
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try: text = open(args.file, encoding="utf-8").read()
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip(): print("error: empty input", file=sys.stderr); return 2
    missing = []
    for name, pattern, fix in BEATS:
        ok = bool(re.search(pattern, text, re.I | re.M))
        print("%-9s %s" % (name, "ok" if ok else "MISSING - " + fix))
        if not ok: missing.append(name)
    if "just checking in" in text.lower():
        print("WARN: 'just checking in' present; add value or stop the sequence")
        missing.append("empty-followup")
    print("READY" if not missing else "NOT READY: missing " + ", ".join(missing))
    return 1 if missing else 0
if __name__ == "__main__": sys.exit(main())
