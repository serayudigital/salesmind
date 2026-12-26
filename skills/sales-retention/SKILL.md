---
name: sales-retention
description: Retention and renewal without rescue discounts or surprise terms: value reviewed in the customer's numbers, risks named early. Use before renewals and at churn signals.
---

# sales-retention

Renewal is a second sale of the same promise, judged on evidence. Value gets reviewed in the customer's numbers, risks surface while they are still fixable, and price changes arrive with warning and reasons.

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

- Outcome record since onboarding, in customer numbers
- Usage, support and satisfaction signals the team actually collects
- Renewal terms, price changes and notice obligations
- Churn reasons from past losses, counted

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Review value against the original problem and cost, with the customer in the room.
2. Name risks early: unused scope, new stakeholders, budget pressure, unmet promises.
3. Fix what is fixable before renewal paperwork, and write down what is not.
4. Give price changes warning, reasons and options, never surprise invoices.
5. Make renewal mechanically easy and exit honestly possible.
6. Record the outcome and reason, win or lose, where sales-icp will count it.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Value review in customer numbers, dated
- Risk list with fixes, owners and dates
- Renewal terms communicated with warning and options
- Outcome and reason recorded for the next ICP count

## Example

The renewal review opens with reconciliation hours saved against the discovery baseline, names the unused returns module as scope to cut, and renews smaller and happier. A smaller renewal that stays beats a rescued one that churns.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Rescue discounts that teach customers to threaten churn annually
- Surprise price rises discovered on the invoice
- Renewal conversations that start the week the contract ends
- Value claims in seller numbers the customer never agreed to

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
