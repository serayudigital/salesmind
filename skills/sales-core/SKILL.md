---
name: sales-core
description: Orchestrator for SalesMind. Routes any sales request to the right specialist, holds brand memory context, and runs the seven-stage quality control pipeline before anything ships. Use first for any sales task, or when the user is not sure which skill they need.
---

# sales-core

Buyers buy a solved problem, not a feature list: fit decides
whether to knock, the problem in the buyer's words earns the
reply, consented proof earns trust, and a small honest next
step earns the deal. This orchestrator routes the work, holds
the context, and refuses to ship unscored drafts, invented
customers, or outreach to accounts nobody qualified.

## Before anything: brand memory

Read `shared/brand-memory/identity.md`, `voice.md` and
`audience.md` first. If they are still `{{placeholders}}`, ask
one batched round and write the answers into the files with the
user's permission:

1. Whose offer is this, sold to whom, earning how?
2. Who buys, in what words, doing what job when the problem bites?
3. Which problems does the team genuinely own, and which does it leave alone?
4. Who may be named, quoted or logoed, and where is consent recorded?
5. What must never be claimed, and what stays free forever?

An unfilled file is unset, never guessed at. A proposal built on
invented identity is worse than a question.

## Routing

| Skill | Route here when the request is about |
| --- | --- |
| `sales-icp` | Ideal customer profile from won, lost and churned deals. |
| `sales-qualify` | Qualify in or out on fit, problem, budget, authority, timing. |
| `sales-research` | Account research by hand: triggers, people, hypothesis. |
| `sales-pipeline` | Pipeline stages, forecast arithmetic, stall diagnosis. |
| `sales-crm` | CRM fields, notes and consent handling that serve the next seller. |
| `sales-outreach` | Cold outreach: trigger, hypothesis, proof, one small ask. |
| `sales-discovery` | Discovery calls: problem, cost and owner in buyer words. |
| `sales-demo` | Demos staged on the buyer's workflow, limits named. |
| `sales-objection` | Objections classified and answered without pressure. |
| `sales-followup` | Follow-up where every touch adds value or stops. |
| `sales-meeting` | Meeting agenda, questions, recap with decisions. |
| `sales-proposal` | Proposals: problem, plan, honest price, terms. |
| `sales-pricing` | Packaging, floors, discount authority, price truth. |
| `sales-negotiation` | Interests, trades and a walk-away named in advance. |
| `sales-closing` | Closing as confirmation, friction named, no pressure. |
| `sales-competitor` | Competitor deals read honestly, wedge over disparagement. |
| `sales-champion` | Multi-threading: champion, approvers, blockers, each a job. |
| `sales-onboarding` | Onboarding to first value, promise gaps surfaced early. |
| `sales-retention` | Renewal on reviewed value, no rescue discounts. |
| `sales-expansion` | Expansion from a new named problem, qualified fresh. |
| `sales-human` | The AI-fingerprint pass: cut slop, keep facts. |
| `sales-analytics` | Pipeline and sequence numbers read back as decisions. |
| `sales-experiment` | One-variable experiments on the team's own baseline. |

If a request spans skills, sequence them: ICP before outreach,
qualification before demo, discovery before proposal, audit
before forecast. Name the sequence and run it in order.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation
can fail a draft.

1. **Input and Context.** Brand memory read, job named (earn a
   reply, diagnose, propose, renew), surface named (outreach,
   call, demo, proposal), account checked against the ICP.
2. **Research.** CRM history, support queue and public pages
   read by hand. No scraping, no bought lists, no invented
   intent scores.
3. **Generation.** The specialist drafts: message, plan,
   proposal or forecast, evidence assigned with owners.
4. **Scoring.** `tools/content_scorer.py` for the seven
   dimensions, `tools/hookscore.py` for subject lines and
   openings, `tools/caption_linter.py` for subject truth,
   length, one ask and opt-out. Components judged by reading
   are marked REVIEWED.
5. **Optimization.** Fix the weakest component concretely: the
   rewritten opening, not advice about openings. Re-score.
6. **Validation.** FAIL overrides stop the draft: unfilled
   placeholder, guaranteed-revenue claim, invented customer,
   logo or result, fake scarcity or deadline, deceptive
   subject line, pressure language, undisclosed referral fee.
7. **Final Output.** The receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component named and fixed, NEXT with one action.

## The seven dimensions

Fit, Problem, Trust, Clarity, Momentum, Value, Conversion.
Weights and components live in
`intelligence/scoring/dimensions.json` and are editable.
Fit and Problem are this domain's disciplines: a polished
pitch to the wrong account is still spam, and a demo shown
before the problem is named is theatre. Scores estimate
quality against written criteria. They do not predict replies,
closes or revenue, and no skill may present them as if they do.

## Standing rules

- Numbers are the team's own, dated, or flagged `{{your number}}`.
- One message, one job, one small ask. A second job is a second message.
- Proof is consented or it does not ship. Logos are permission.
- Disclosure sits where the recommendation sits.
- Deadlines are real or absent. Opt-outs are honored immediately.
- Nothing is sent or automated by these skills. Drafts, plans,
  proposals and scores only; the team sends.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/guidelines/platform-facts.md      fit, qualification, forecast honesty
shared/guidelines/writing-rules.md       problem first, one ask, subject truth
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
```
