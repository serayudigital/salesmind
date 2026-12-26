#!/usr/bin/env python3
"""The seven-dimension score for a sales draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: optional labelled lines are read as those parts -
"Subject:", "Account:", "Person:", "Problem:", "Trigger:",
"Proof:", "Price:", "Next:", "Disclosure:", "Optout:" - and the
rest is the body. The first two body lines are where relevance
must land.

Scores estimate quality against written criteria. They do not
predict replies, closes or revenue.

Usage:
    python3 tools/content_scorer.py draft.txt --type outreach --keywords "stock counts"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse, json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["outreach", "discovery", "demo", "proposal", "followup",
         "objection", "pricing", "closing", "generic"]

FIXES = {
    "icp_match": "Name the account and the ICP evidence that qualifies it.",
    "right_person": "Address the problem owner, or ask who owns it.",
    "disqualifiers_checked": "Check budget shape, timing and disqualifiers before pitching.",
    "problem_named": "State the problem in the buyer's own words, early.",
    "cost_owned": "Use the buyer's cost number, or flag {{your number}}.",
    "trigger_true": "Open with an observed, dated trigger, not a generic claim.",
    "proof_consented": "Use consented, dated proof, or remove the claim.",
    "limits_named": "Name what the offer does not do, before signature.",
    "disclosure": "Disclose referral or affiliate interest where the recommendation sits.",
    "first_lines": "Move relevance into the first two lines, before introductions.",
    "plain_words": "Plain sentences in buyer words; cut the slop phrases.",
    "subject_truth": "Write a subject line that promises exactly what the message delivers.",
    "next_step": "Ask or confirm one small next step.",
    "owner_date": "Name the owner and date on both sides.",
    "followup_value": "Add proof, an answer or a smaller ask; delete 'just checking in'.",
    "offer_clarity": "Say what is offered, for whom, at what honest price.",
    "outcome_link": "Tie each feature to the named problem, or cut it.",
    "free_line": "Keep the free line whole; offers must be additional.",
    "ask_size": "Shrink the ask until it is answerable in one reply.",
    "friction_named": "Make price, terms and effort to start visible.",
    "exit_respected": "Make no and opt-out easy, honored and final.",
}
GUARANTEE = ("guaranteed revenue", "guaranteed results", "guaranteed roi",
             "guarantee revenue", "double your revenue", "triple your sales",
             "guaranteed close", "100% success", "risk-free profit")
SCARCITY = ("offer ends tonight", "price expires today", "last chance",
            "act now or", "only a few spots left", "doors close tonight",
            "expires at midnight")
PRESSURE = ("if you cared about", "don't be left behind", "do not be left behind",
            "your competitors already signed", "everyone else has already")
INVENTED = ("thousands of happy customers", "trusted by thousands",
            "industry-leading results", "world-class results")
BAD_LIST = ("purchased list", "bought list", "scraped contacts",
            "harvested emails", "buy leads list")
SLOP = ("in today's fast-paced world", "unlock the power of", "game-changer",
        "delve into", "cutting-edge", "synergy", "touch base", "circle back")

def read_brand(brand_dir):
    never, disclose = [], []
    for fname in ("voice.md", "prohibited-claims.md"):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            low = line.lower()
            for label, bucket in (("never say:", never), ("never claim:", never),
                                  ("always disclose:", disclose)):
                if label in low:
                    rest = line.split(":", 1)[1]
                    for part in rest.split(","):
                        part = part.strip().strip("{}").strip()
                        if part and "placeholder" not in part and "{{" not in part:
                            bucket.append(part.lower())
    return never, disclose

def parse(text):
    fields, body = {}, []
    for line in text.splitlines():
        m = re.match(r"^(Subject|Account|Person|Problem|Trigger|Proof|Price|Next|Disclosure|Optout):\s*(.+)$", line.strip())
        if m:
            fields.setdefault(m.group(1).lower(), []).append(m.group(2).strip())
        elif line.strip():
            body.append(line.strip())
    return fields, body

def clamp(v): return max(0.0, min(100.0, v))

def negated(low, phrase):
    i = low.find(phrase)
    if i < 0: return False
    start = max(low.rfind(".", 0, i), low.rfind("\n", 0, i)) + 1
    window = low[start:i]
    return any(n in window for n in ("no ", "never", "without", "refuse", "not "))

def score(text, dtype, keywords, brand_dir):
    fields, body = parse(text)
    low = text.lower(); words = re.findall(r"[a-z0-9']+", low)
    subject = (fields.get("subject") or [""])[0]
    kw = [k.strip().lower() for k in keywords if k.strip()]
    if not kw and fields.get("problem"):
        kw = [fields["problem"][0].lower()]
    first = " ".join(body[:2]).lower()
    fails = []
    if re.search(r"\{\{(?!your number)[^}]+\}\}", text):
        fails.append("unfilled placeholder")
    for phrase in GUARANTEE:
        if phrase in low and not negated(low, phrase):
            fails.append("guaranteed-result claim: " + phrase)
    for phrase in SCARCITY:
        if phrase in low and not negated(low, phrase):
            fails.append("fake scarcity or deadline: " + phrase)
    for phrase in PRESSURE:
        if phrase in low and not negated(low, phrase):
            fails.append("pressure language: " + phrase)
    for phrase in INVENTED:
        if phrase in low and not fields.get("proof"):
            fails.append("invented proof claim: " + phrase)
    for phrase in BAD_LIST:
        if phrase in low and not negated(low, phrase):
            fails.append("bought or scraped list: " + phrase)
    if re.match(r"^(re|fwd):", subject.strip(), re.I):
        fails.append("deceptive subject line: " + subject)
    if "just checking in" in low or "bumping this up" in low:
        fails.append("empty follow-up: just checking in")
    if ("affiliate" in low or "referral fee" in low or "we earn a commission" in low) \
            and not fields.get("disclosure") and "disclosure" not in low:
        fails.append("referral/affiliate recommendation without disclosure")
    easy_no = any(p in low for p in ("unsubscribe", "opt out", "opt-out",
                  "say no", "close the loop", "not relevant", "no thanks"))
    if dtype == "outreach" and not fields.get("optout") and not easy_no:
        fails.append("cold outreach without opt-out or easy no")
    never, _ = read_brand(brand_dir)
    for phrase in never:
        if phrase and phrase in low:
            fails.append("prohibited phrase: " + phrase)

    kw_in = lambda s: any(k in s.lower() for k in kw) if kw else False
    has = lambda *ps: any(p in low for p in ps)
    comp = {}
    comp["icp_match"] = clamp(30 + 35 * bool(fields.get("account")) +
                              35 * has("qualified", "icp", "fit", "segment", "disqualifier"))
    comp["right_person"] = clamp(30 + 40 * bool(fields.get("person")) +
                                 30 * has("owner", "operations", "finance", "lead", "manager", "director"))
    comp["disqualifiers_checked"] = clamp(25 + 25 * has("disqualifier", "qualified") +
                                          25 * has("budget", "price shape") +
                                          25 * has("timing", "timeline", "quarter", "deadline"))
    comp["problem_named"] = clamp(25 + 40 * bool(fields.get("problem")) +
                                  35 * (kw_in(first) or has("problem", "reconcile", "manual", "breaks", "costs")))
    comp["cost_owned"] = clamp(30 + 40 * bool(re.search(r"(\$|rp|hours|cost|per week|per month)", low)) +
                               30 * has("their number", "you said", "your team", "friday"))
    if "{{your number}}" in low:
        comp["cost_owned"] = min(comp["cost_owned"], 55)
    comp["trigger_true"] = clamp(25 + 45 * bool(fields.get("trigger")) +
                                 30 * has("announced", "opened", "hiring", "launched", "observed", "noticed"))
    comp["proof_consented"] = clamp(30 + 45 * bool(fields.get("proof")) +
                                    25 * has("consented", "agreed to", "reference", "case study", "dated"))
    comp["limits_named"] = clamp(35 + 65 * has("does not", "not included", "exclusion",
                                               "manual", "limit", "stays", "cannot"))
    comp["disclosure"] = 90 if fields.get("disclosure") or not has(
        "affiliate", "referral fee", "we earn a commission") else 20
    comp["first_lines"] = clamp(30 + 40 * (kw_in(first) or bool(fields.get("trigger"))) +
                                30 * (10 <= len(first.split()) <= 60))
    avg_sent = (len(words) / max(1, len(re.findall(r"[.!?]", " ".join(body))))) if words else 99
    comp["plain_words"] = clamp(95 - max(0, avg_sent - 18) * 3 -
                                12 * sum(p in low for p in SLOP))
    comp["subject_truth"] = clamp(25 + 40 * (15 <= len(subject) <= 60) +
                                  (35 * kw_in(subject) if kw else 20)) if subject else (45 if dtype != "outreach" else 20)
    if re.match(r"^(re|fwd):", subject.strip(), re.I):
        comp["subject_truth"] = 5
    comp["next_step"] = clamp(25 + 45 * bool(fields.get("next")) +
                              30 * has("call", "minutes", "reply", "confirm", "meeting", "next step"))
    comp["owner_date"] = clamp(30 + 35 * bool(re.search(
        r"\b(20\d\d-\d\d-\d\d|monday|tuesday|wednesday|thursday|friday|next week)\b", low)) +
        35 * has("owner", "i will", "you will", "both sides"))
    comp["followup_value"] = 15 if has("just checking in", "bumping this up") else clamp(
        40 + 30 * bool(fields.get("proof")) + 30 * has("answer", "one-pager", "artifact", "smaller"))
    comp["offer_clarity"] = clamp(30 + 40 * bool(fields.get("price") or
                                  re.search(r"(\$|rp|price|cost|free)", low)) +
                                  30 * has("for ", "includes", "scope"))
    comp["outcome_link"] = clamp(30 + 35 * (kw_in(low) or bool(fields.get("problem"))) +
                                 35 * has("workflow", "outcome", "so that", "instead of", "removes"))
    comp["free_line"] = 85 if "free" in low else 60
    questions = text.count("?")
    comp["ask_size"] = clamp(45 + 30 * has("15 minutes", "fifteen minutes", "yes or no",
                                           "one-pager", "short call") +
                             25 * (questions <= 2))
    comp["friction_named"] = clamp(30 + 35 * has("price", "terms", "validity") +
                                   35 * has("start", "onboarding", "effort", "signature", "exit"))
    comp["exit_respected"] = 90 if fields.get("optout") or easy_no else 35
    return comp, fails

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file"); ap.add_argument("--type", default="outreach", choices=TYPES)
    ap.add_argument("--keywords", default=""); ap.add_argument("--json", action="store_true")
    ap.add_argument("--dimensions", default=DEFAULT_DIMS); ap.add_argument("--brand", default=DEFAULT_BRAND)
    args = ap.parse_args()
    try:
        text = open(args.file, encoding="utf-8").read()
    except OSError as e:
        print("error: %s" % e, file=sys.stderr); return 2
    if not text.strip():
        print("error: empty input", file=sys.stderr); return 2
    dims = json.load(open(args.dimensions, encoding="utf-8"))["dimensions"]
    comp, fails = score(text, args.type, args.keywords.split(","), args.brand)
    dim_scores, weakest = {}, None
    for d in dims:
        total_w = sum(c["weight"] for c in d["components"])
        s = sum(comp.get(c["id"], 50) * c["weight"] for c in d["components"]) / total_w
        dim_scores[d["name"]] = round(s, 1)
        for c in d["components"]:
            v = comp.get(c["id"], 50)
            if weakest is None or v < weakest[1]:
                weakest = (c["id"], v, d["name"])
    total = round(sum(dim_scores[d["name"]] * d["weight"] for d in dims) / 100.0, 1)
    band = "STRONG" if total >= 80 else "SOLID" if total >= 65 else "WEAK" if total >= 50 else "POOR"
    if args.json:
        print(json.dumps({"type": args.type, "total": total, "band": band,
                          "dimensions": dim_scores, "components": {k: round(v,1) for k,v in comp.items()},
                          "weakest": {"component": weakest[0], "score": round(weakest[1],1),
                                      "dimension": weakest[2], "fix": FIXES.get(weakest[0], "")},
                          "fails": fails}, indent=2))
    else:
        print("SalesMind score (%s): %.1f %s" % (args.type, total, band))
        for name, s in dim_scores.items():
            print("  %-12s %5.1f" % (name, s))
        print("Weakest: %s (%.1f, %s) - %s" % (weakest[0].upper(), weakest[1], weakest[2], FIXES.get(weakest[0], "")))
        for f in fails:
            print("FAIL: " + f)
        print("Scores estimate quality against written criteria; they do not predict closes.")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
