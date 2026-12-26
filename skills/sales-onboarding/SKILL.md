---
name: sales-onboarding
description: Onboarding that keeps the sales promise: time to first value, owners on both sides, and the discovery record handed over intact. Use after signature.
---

# sales-onboarding

Onboarding is where the proposal is audited by reality. The problem named in discovery becomes the first milestone, owners and dates are explicit, and anything sales promised that delivery cannot do is surfaced in week one, not month three.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `sales-core` instead of writing around the gap.

## Inputs

- Signed scope, terms and exclusions
- Discovery record: problem, cost, owner, workflow
- Customer team: owner, users, approver for changes
- Delivery capacity and the honest timeline

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Restate the promised outcome and first value milestone in the customer's words.
2. Name owners on both sides and the dates each step lands.
3. Sequence setup so value arrives before configuration marathons.
4. Surface promise gaps immediately, with scope or timeline trades in writing.
5. Train users on their workflow, not on the feature menu.
6. Close onboarding with the outcome measured against the discovery cost.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Onboarding plan: milestone, owners, dates, first value
- Promise-gap list surfaced early with written trades
- User enablement tied to their workflow
- Outcome check against the original problem and cost

## Example

Week one ends with short-delivery reconciliation running for one warehouse, measured against the Friday hours from discovery. The second warehouse follows once the first proves out, exactly as the proposal sequenced it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Onboarding that starts from the contract instead of the problem
- Promise gaps hidden until renewal discovers them
- Training on features while the named workflow stays manual
- No owner on the customer side, so setup waits on nobody in particular

## What this skill does not do

- It does not send, schedule or automate anything. It produces
  drafts, plans, proposals and scores; the user sends.
- It does not scrape contacts or buy lists. Research works from
  the CRM, the support queue and public pages read by hand.
- It does not predict replies, closes or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
tools/caption_linter.py                  subject, length and ask checks
```
