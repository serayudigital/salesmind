#!/usr/bin/env python3
"""The AI-fingerprint pass: cut slop, keep facts.

Replaces known slop phrases with plainer wording or removes the
throat-clearing, then prints the revised draft and what changed.
Refuses to polish drafts carrying guarantee, fake-scarcity or
bought-list language; those need deletion, not editing.

Usage: python3 tools/humanizer.py draft.txt
Exit code: 1 when refused, 0 otherwise, 2 on no input.
"""
import argparse, re, sys
REFUSE = ("guaranteed revenue", "double your revenue", "offer ends tonight",
          "purchased list", "scraped contacts", "fake scarcity")
REPLACEMENTS = [
    (r"in today's fast-paced world,?\s*", ""), (r"unlock the power of\s+", "use "),
    (r"harness the power of\s+", "use "), (r"delve into\s+", "look at "),
    (r"it's important to note that\s*", ""), (r"when it comes to\s+", "for "),
    (r"in the ever-evolving landscape of\s+", "in "),
    (r"take your sales to the next level", "fix the step that is leaking"),
    (r"boost your revenue", "earn more from the right accounts"),
    (r"\bgame-changer\b", "useful change"), (r"\bfurthermore,?\s*", ""),
    (r"\bmoreover,?\s*", ""), (r"\bultimately,?\s*", ""),
    (r"look no further[.!]?\s*", ""), (r"rest assured,?\s*", ""),
    (r"\bcircle back\b", "follow up"), (r"\btouch base\b", "talk"),
    (r"\bleverage our cutting-edge\s+", "use our "),
    (r"\bsynergy\b", "fit"),
]
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); args = ap.parse_args()
    try: text = open(args.file, encoding="utf-8").read()
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip(): print("error: empty input", file=sys.stderr); return 2
    low = text.lower()
    for phrase in REFUSE:
        if phrase in low and not any(n in low for n in ("no ", "never", "without", "refuse")):
            print("REFUSED: draft carries '%s'. Delete it, do not polish it." % phrase)
            return 1
    out, changes = text, 0
    for pattern, repl in REPLACEMENTS:
        out, n = re.subn(pattern, repl, out, flags=re.I)
        changes += n
    out = re.sub(r"[ \t]{2,}", " ", out)
    out = re.sub(r"(^|\n)([a-z])", lambda m: m.group(1) + m.group(2).upper(), out)
    print(out.strip())
    print("\n--- %d slop edit(s). Now add the trigger only this account could give you." % changes)
    return 0
if __name__ == "__main__": sys.exit(main())
