<p align="center">
  <img src="assets/salesmind.png" alt="SalesMind - Sales intelligence &amp; agent skills" width="100%">
</p>

# SalesMind

**Sales intelligence & agent skills.**

A sales toolkit that scores what it produces. Not a generator
that hands you a cold-email template - a set of skills that
hand you an outreach note, a discovery plan, a proposal or a
forecast, the scores that say where it is weak, and the one
thing to fix next. Built for how buying actually works: fit
decides whether to knock, the buyer's problem in their words
earns the reply, consented proof earns trust, and a small
honest next step earns the deal.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold whose offer this is,
who buys and in what words, which problems the team genuinely
owns, who consented to be named or quoted, what stays free,
and what may never be claimed.

Every skill reads them. The result is that no skill ever asks
"what do we sell?" twice, and an outreach note, a demo and a
proposal sound like the same company. Consent and the
prohibited-claims list live in one place, so neither is
improvised under quota.

### The Intelligence Layer

Work is scored on **7 independent dimensions** - Fit,
Problem, Trust, Clarity, Momentum, Value, Conversion - each
broken into weighted components. Fit and Problem are this
domain's disciplines: a polished pitch to the wrong account
is still spam, and a demo shown before the problem is named
is theatre. A guaranteed-revenue claim, an invented customer
or logo, fake scarcity, a deceptive subject line, a bought
list or an undisclosed referral fee fails validation
outright; it is not averaged away.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what the first two lines must
carry, why a buyer renews, how a seller is checked before the
first call, which account signals a team can observe itself,
and how to read pipeline counts without inventing benchmarks.

### It reads your own numbers back

3 tools take the tables you export yourself and give them back
as a decision. `analytics.py` reads your pipeline rows -
stage, deals, value, won, lost, and optionally the probability
you assign - and answers where deals stall, what your counted
win rate is, and what a forecast built on your own stage
history looks like. `swipe.py` ranks outreach variants by
replies per 100 sent, with opt-outs beside every winner and
small samples named as small. `trend_analyzer.py` ranks
accounts you observed against fit, problem evidence, timing,
access and decay.

None has a benchmark in it, because there is no published
benchmark for a healthy pipeline in your segment. They compare
your rows to each other and tell you when the sample is too
small to conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a
draft - including outreach to an unqualified account, proof
nobody consented to, or a deadline the seller invented.

---

## Install

```bash
/plugin marketplace add serayudigital/salesmind
/plugin install salesmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/salesmind
```

Then set up your brand memory - ten minutes, and it is the
difference between messages you send and messages you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `sales-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Pipeline and research

| Skill | What it does |
| --- | --- |
| `sales-icp` | Ideal customer profile from won and lost deals, disqualifiers included. |
| `sales-qualify` | Qualify in or out on fit, problem, budget shape, authority and timing. |
| `sales-research` | Account research by hand: triggers, people, the problem hypothesis. |
| `sales-pipeline` | Pipeline stages, forecast arithmetic and where deals actually stall. |
| `sales-crm` | CRM hygiene: fields that earn their keep, notes the next seller can use. |

### Conversation

| Skill | What it does |
| --- | --- |
| `sales-outreach` | Cold outreach that is personal, truthful and easy to decline. |
| `sales-discovery` | Discovery calls that name the problem, its cost and its owner. |
| `sales-demo` | Demos staged on the buyer's workflow, proof over feature tours. |
| `sales-objection` | Objections read as information and answered without pressure. |
| `sales-followup` | Follow-up sequences where every touch adds value or stops. |
| `sales-meeting` | Meeting prep and recap: agenda, questions, decisions, next step. |

### The deal

| Skill | What it does |
| --- | --- |
| `sales-proposal` | Proposals that restate the problem, the plan and the honest price. |
| `sales-pricing` | Pricing and packaging: floors, discount authority, price truth. |
| `sales-negotiation` | Win-win negotiation: trades, not concessions, walk-away named. |
| `sales-closing` | Closing as confirmation: terms clear, friction named, no pressure. |
| `sales-competitor` | Competitor deals read honestly: where they win, where you should. |
| `sales-champion` | Multi-threading: champions, approvers and blockers, each with a job. |

### Customer and optimization

| Skill | What it does |
| --- | --- |
| `sales-onboarding` | Onboarding that keeps the promise: time to first value, owners, dates. |
| `sales-retention` | Retention and renewal without rescue discounts or surprise terms. |
| `sales-expansion` | Expansion and upsell from a new named problem, never from quota. |
| `sales-human` | The AI-fingerprint pass: messages written like the people behind the offer. |
| `sales-analytics` | Read pipeline and sequence numbers back as decisions. |
| `sales-experiment` | One-variable sales experiments judged on your own baseline. |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type outreach --keywords "stock counts"

# subject lines and openings, ranked as promises
python3 tools/hookscore.py subjects.txt --keywords "stock counts"

# the message checks: subject truth, length, one ask, opt-out
python3 tools/caption_linter.py draft.txt --cold
python3 tools/caption_linter.py offer.txt --ad

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# sequence and call structure checks
python3 tools/beats.py sequence.txt

# outreach variants, ranked by replies per 100 sent
python3 tools/swipe.py variants.tsv

# your pipeline export, read back
python3 tools/analytics.py pipeline.tsv

# accounts you observed, ranked with decay
python3 tools/trend_analyzer.py accounts.tsv
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a guaranteed-revenue
claim, an invented customer or result, fake scarcity or a
fake deadline, a deceptive subject line, pressure language,
or a referral recommendation without disclosure. That makes
it usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

Tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the
standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict closes.** Every score estimates
  quality against written criteria. The tools are checklists
  with weights: they are good at killing unqualified outreach
  and invented proof, and they cannot tell you which of two
  good deals signs. Nothing that reads text can, because that
  is decided by the buyer, the budget and the timing.
- **It does not fabricate.** No invented customers, logos,
  results or statistics under your name. Not even as a
  placeholder that looks plausible. If a number is needed and
  you did not supply it, the draft ships with
  `{{your number}}` in it and a flag.
- **It does not scrape or buy lists.** No harvested contacts,
  no purchased intent data, no reading a competitor's private
  data. Research works from your CRM, your support queue and
  public pages you read by hand.
- **It does not send or automate.** It produces drafts, plans,
  proposals and scores. You send, from your own accounts, and
  opt-outs are honored the moment they arrive.
- **It does not do pressure sales.** No fake scarcity, fake
  deadlines, guilt trips or deceptive subject lines. Growth
  here means being the clearest honest answer to a real problem.
- **It does not promise a result.** It measures, and it tells
  you what it measured.

---

## Repository layout

```
serayudigital/salesmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + sales-core as the orchestrator
│   ├── sales-core/              the orchestrator
│   ├── sales-icp/  sales-qualify/  sales-research/
│   ├── sales-outreach/ sales-discovery/ sales-demo/
│   ├── sales-proposal/ sales-pricing/ sales-closing/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              sales facts and writing rules
│   ├── knowledge/               opening families, deal rubric, slop lexicon
│   ├── templates/               deal brief, opening bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Sales.
