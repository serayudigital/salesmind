#!/usr/bin/env python3
"""Tests over the 9 tools and the pack itself. Standard library only.

Run: python tests/test_tools.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, check, draft_file, run_tool, summary

TOOLS = ["content_scorer.py", "hookscore.py", "caption_linter.py",
         "humanizer.py", "detector.py", "beats.py", "swipe.py",
         "analytics.py", "trend_analyzer.py"]
EXPECTED_SKILLS = 24

GOOD_OUTREACH = """Subject: Stock counts across two warehouses
Account: Multi-site distributor, qualified against the ICP, segment fit checked, no disqualifier
Person: Operations lead, owner of stock counts
Problem: stock counts across two warehouses break in spreadsheets
Trigger: Second warehouse announced on their own news page, observed this month
Proof: Peer distributor case study, consented and dated, reference agreed
Price: Honest range shared on request, free checklist stays free
Next: Fifteen minutes next week, owner on both sides, Tuesday
Optout: Reply no thanks and I will close the loop; unsubscribe any time
Your second warehouse opens next quarter, and stock counts across two warehouses are usually where spreadsheets break. How does your team reconcile counts today when a delivery arrives short?
The operations lead at a peer distributor cut Friday reconciliation hours with a workflow I can share in a one-pager. Returns still need a manual check; that limit is real and named here.
Worth a short call for fifteen minutes, or should I send the one-pager instead? If a spreadsheet still works, say no and I will close the loop.
"""

# ---------- pack structure ----------
skills_dir = os.path.join(REPO, "skills")
skill_names = sorted(os.listdir(skills_dir))
check("24 skills", len(skill_names) == EXPECTED_SKILLS, str(skill_names))
check("orchestrator present", "sales-core" in skill_names)
readme = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
for name in skill_names:
    path = os.path.join(skills_dir, name, "SKILL.md")
    check(name + " SKILL.md exists", os.path.exists(path))
    text = open(path, encoding="utf-8").read()
    check(name + " frontmatter name", text.startswith("---\nname: " + name + "\n"))
    check(name + " frontmatter description", "\ndescription: " in text)
    check(name + " in README", "`%s`" % name in readme)
    for tool in re.findall(r"tools/([a-z_]+)\.py", text):
        check(name + " tool exists " + tool,
              os.path.exists(os.path.join(REPO, "tools", tool + ".py")))
    check(name + " no em dash", "\u2014" not in text and "\u2013" not in text)
    if name != "sales-core":
        for section in ("## Inputs", "## Workflow", "## Output", "## Example", "## Traps"):
            check(name + " has " + section, section in text)

for tool in TOOLS:
    check("tool exists " + tool, os.path.exists(os.path.join(REPO, "tools", tool)))
    check("tool in README " + tool, tool in readme)

brand_files = []
for root, _dirs, files in os.walk(os.path.join(REPO, "shared", "brand-memory")):
    brand_files += [f for f in files if f.endswith(".md")]
check("brand memory 11 files", len(brand_files) == 11, str(brand_files))

for layer in ("hooks", "retention", "seo", "trends", "performance"):
    d = os.path.join(REPO, "intelligence", layer)
    check("intelligence " + layer, os.path.isdir(d) and os.listdir(d))

dims = json.load(open(os.path.join(REPO, "intelligence/scoring/dimensions.json"), encoding="utf-8"))
check("7 dimensions", len(dims["dimensions"]) == 7)
check("dimension weights sum 100", sum(d["weight"] for d in dims["dimensions"]) == 100)
for d in dims["dimensions"]:
    check(d["id"] + " components sum 100",
          sum(c["weight"] for c in d["components"]) == 100)
for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
            "shared/knowledge/hooks.json", "shared/knowledge/profile_rubric.json",
            "shared/knowledge/slop.json"):
    try:
        json.load(open(os.path.join(REPO, rel), encoding="utf-8")); ok = True
    except Exception:
        ok = False
    check("valid JSON " + rel, ok)
plugin = json.load(open(os.path.join(REPO, ".claude-plugin/plugin.json"), encoding="utf-8"))
check("plugin name salesmind", plugin["name"] == "salesmind")
check("readme banner", "assets/salesmind.png" in readme)
check("readme install", "/plugin install salesmind@serayu-mind" in readme)
check("readme no em dash", "\u2014" not in readme and "\u2013" not in readme)
check("license MIT", "MIT License" in open(os.path.join(REPO, "LICENSE"), encoding="utf-8").read())

# ---------- scorer ----------
good = draft_file(GOOD_OUTREACH)
rc, out = run_tool("content_scorer.py", good, "--type", "outreach", "--keywords", "stock counts")
check("scorer good outreach passes", rc == 0, out)
check("scorer names weakest", "Weakest:" in out, out)
rc, out = run_tool("content_scorer.py", good, "--type", "outreach", "--json")
data = json.loads(out)
check("scorer json total", data["total"] >= 65, str(data["total"]))
check("scorer json 7 dimensions", len(data["dimensions"]) == 7)

def expect_fail(name, text, *args):
    rc, out = run_tool("content_scorer.py", draft_file(text), *args)
    check(name, rc == 1 and "FAIL:" in out, out)

expect_fail("fail guaranteed revenue", GOOD_OUTREACH + "\nWe offer guaranteed revenue for every account.\n", "--type", "outreach")
expect_fail("fail fake scarcity", GOOD_OUTREACH + "\nOffer ends tonight, so decide now.\n", "--type", "outreach")
expect_fail("fail deceptive subject",
            "Subject: Re: our conversation\nAccount: Distributor\nBody text here. Unsubscribe any time.\n", "--type", "outreach")
expect_fail("fail invented proof",
            "Subject: Stock counts\nTrusted by thousands of happy customers everywhere. Unsubscribe any time.\n", "--type", "outreach")
expect_fail("fail referral no disclosure",
            "Subject: A tool for stock counts\nOur affiliate pick below, we earn a commission. Unsubscribe any time.\n", "--type", "outreach")
expect_fail("fail placeholder", "Subject: {{subject}}\nBody.\n", "--type", "outreach")
expect_fail("fail cold without optout",
            "Subject: Stock counts across warehouses\nAccount: Distributor\nWorth a call this week?\n", "--type", "outreach")
expect_fail("fail empty followup",
            "Subject: Stock counts\nJust checking in on this. Unsubscribe any time.\n", "--type", "followup")
expect_fail("fail bought list",
            "Subject: Hello\nWe bought a purchased list of distributors. Unsubscribe any time.\n", "--type", "outreach")
rc, out = run_tool("content_scorer.py", draft_file(""))
check("scorer empty exit 2", rc == 2, out)

# ---------- hookscore ----------
subjects = draft_file("Re: guaranteed revenue, last chance\nStock counts across two warehouses\nHello\n")
rc, out = run_tool("hookscore.py", subjects, "--keywords", "stock counts")
lines = [l for l in out.splitlines() if l.strip() and l.strip()[0].isdigit()]
check("hookscore ranks specific first", "two warehouses" in lines[0], out)
check("hookscore sinks deceptive", "guaranteed" not in lines[0], out)

# ---------- caption linter ----------
rc, out = run_tool("caption_linter.py", good, "--cold", "--keywords", "stock counts")
check("linter good outreach READY", rc == 0 and "READY" in out, out)
rc, out = run_tool("caption_linter.py", draft_file("Subject: Re: hello\nJust checking in.\n"), "--cold")
check("linter catches subject and optout", rc == 1 and "FAIL:" in out, out)
rc, out = run_tool("caption_linter.py", draft_file("Subject: A tool worth seeing\nText.\n"), "--ad")
check("linter ad needs disclosure", rc == 1, out)

# ---------- humanizer / detector ----------
slop = draft_file("In today's fast-paced world, delve into stock counts to unlock the power of synergy. Furthermore, rest assured it works.\n")
rc, out = run_tool("humanizer.py", slop)
check("humanizer cuts slop", rc == 0 and "fast-paced" not in out and "delve" not in out, out)
rc, out = run_tool("humanizer.py", draft_file("Guaranteed revenue if you buy before the offer ends tonight.\n"))
check("humanizer refuses guarantee", rc == 1 and "REFUSED" in out, out)
rc, out = run_tool("detector.py", slop)
check("detector counts slop", "Slop hits:" in out and "density" in out.lower(), out)
rc, out = run_tool("detector.py", draft_file("The second warehouse opens in March. Counts reconcile on Fridays.\n"))
check("detector clean draft", "no listed slop" in out, out)

# ---------- beats ----------
seq = draft_file("Account: distributor, qualified, no disqualifier\nTrigger: second warehouse announced, dated\nProblem: stock counts break across two sites\nProof: peer case study, consented\nAsk: fifteen minutes or the one-pager\nOptout: reply no thanks, unsubscribe any time\n")
rc, out = run_tool("beats.py", seq)
check("beats complete sequence READY", rc == 0 and "READY" in out, out)
rc, out = run_tool("beats.py", draft_file("Email some distributors.\n"))
check("beats missing flagged", rc == 1 and "MISSING" in out, out)

# ---------- swipe / analytics / trend ----------
swipe = draft_file("variant\tsent\treplies\tmeetings\toptouts\ntrigger-first\t200\t18\t6\t2\nplain\t200\t8\t3\t1\ntiny\t30\t2\t1\t3\n", ".tsv")
rc, out = run_tool("swipe.py", swipe)
check("swipe ranks rate first", out.splitlines()[1].endswith("trigger-first"), out)
check("swipe flags small sample", "small sample" in out, out)
check("swipe names optout cost", "opt-out cost" in out, out)

pipe = draft_file(
    "stage\tdeals\tvalue\twon\tlost\tprobability\tdays\tscore\n"
    "qualified\t40\t400000\t10\t30\t0.1\t10\t55\n"
    "demo\t25\t300000\t12\t18\t0.3\t35\t72\n"
    "proposal\t10\t180000\t14\t6\t0.6\t14\t86\n", ".tsv")
rc, out = run_tool("analytics.py", pipe)
check("analytics win rate", "Counted win rate" in out, out)
check("analytics pile-up", "Largest pile-up" in out and "qualified" in out, out)
check("analytics forecast", "Weighted forecast" in out, out)
check("analytics stale stage", "demo averages 35 days" in out, out)
check("analytics score bands", "Score versus outcome" in out, out)

trend = draft_file(
    "account\tfit\tproblem\ttiming\taccess\tdecay\n"
    "two-site distributor\t9\t9\t7\t6\t2\n"
    "fashionable startup\t3\t4\t10\t8\t1\n", ".tsv")
rc, out = run_tool("trend_analyzer.py", trend)
check("trend fit and problem beat raw timing",
      out.splitlines()[0].split("  ")[1].startswith("two-site distributor"), out)

sys.exit(summary())
