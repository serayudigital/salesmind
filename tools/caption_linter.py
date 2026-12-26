#!/usr/bin/env python3
"""Message lint for a sales draft.

Checks subject truth and length, message length, one ask, links,
paragraph walls, placeholders, pressure language and, with
--cold, an opt-out or easy no; with --ad, disclosure. Labelled
lines Subject:/Optout:/Disclosure: are read as those parts.

Usage: python3 tools/caption_linter.py draft.txt --cold
       python3 tools/caption_linter.py offer.txt --ad
Exit code: 1 when a check fails, 0 when READY, 2 on no input.
"""
import argparse, re, sys
PRESSURE = ("offer ends tonight", "last chance", "act now or",
            "guaranteed revenue", "double your revenue", "just checking in",
            "bumping this up", "don't be left behind")
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--keywords", default="")
    ap.add_argument("--cold", action="store_true", help="require opt-out or easy no")
    ap.add_argument("--ad", action="store_true", help="require disclosure")
    args = ap.parse_args()
    try: text = open(args.file, encoding="utf-8").read()
    except OSError as e: print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip(): print("error: empty input", file=sys.stderr); return 2
    fields = {}
    for line in text.splitlines():
        m = re.match(r"^(Subject|Account|Person|Problem|Trigger|Proof|Price|Next|Disclosure|Optout):\s*(.+)$", line.strip())
        if m: fields.setdefault(m.group(1).lower(), []).append(m.group(2).strip())
    words = re.findall(r"[a-z0-9']+", text.lower())
    problems, warnings = [], []
    subject = (fields.get("subject") or [""])[0]
    if args.cold and not subject:
        problems.append("cold draft without Subject: line")
    if subject and re.match(r"^(re|fwd):", subject.strip(), re.I):
        problems.append("deceptive subject prefix: " + subject)
    if len(subject) > 60:
        warnings.append("subject %d chars, long for an inbox" % len(subject))
    kw = [k.strip().lower() for k in args.keywords.split(",") if k.strip()]
    for k in kw:
        if subject and k not in subject.lower():
            warnings.append("problem words '%s' missing from subject" % k)
    if re.search(r"\{\{(?!your number)[^}]+\}\}", text):
        problems.append("unfilled placeholder")
    for phrase in PRESSURE:
        if phrase in text.lower():
            problems.append("pressure or empty language: " + phrase)
    questions = text.count("?")
    if questions > 2:
        warnings.append("%d questions; one message, one ask" % questions)
    links = re.findall(r"https?://\S+", text)
    if len(links) > 2:
        warnings.append("%d links; cold mail with a link farm reads as spam" % len(links))
    if len(words) > 300:
        warnings.append("%d words; a first message should be shorter" % len(words))
    body = "\n".join(l for l in text.splitlines()
                     if not re.match(r"^(Subject|Account|Person|Problem|Trigger|Proof|Price|Next|Disclosure|Optout):", l.strip()))
    for para in body.split("\n\n"):
        if len(para.split()) > 120:
            warnings.append("paragraph wall: %d words" % len(para.split()))
    easy_no = any(p in text.lower() for p in ("unsubscribe", "opt out", "opt-out",
                  "say no", "close the loop", "not relevant", "no thanks"))
    if args.cold and not fields.get("optout") and not easy_no:
        problems.append("--cold draft without Optout: line or easy no")
    if args.ad and not fields.get("disclosure") and "disclosure" not in text.lower():
        problems.append("--ad draft without Disclosure: line")
    for p in problems: print("FAIL: " + p)
    for wn in warnings: print("WARN: " + wn)
    print("READY" if not problems else "NOT READY: %d failure(s)" % len(problems))
    return 1 if problems else 0
if __name__ == "__main__": sys.exit(main())
