---
name: sales-pipeline
description: Pipeline stages, forecast arithmetic from counted stage history, and an honest read on where deals stall. Use for pipeline reviews and forecast calls.
---

# sales-pipeline

A forecast is arithmetic on the team's own history, not optimism with percentages. Stages mean something only when entry criteria are checkable, and a deal without a next step is not in a stage - it is in storage.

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

- Pipeline export: stage, deals, value, won, lost, dates, next steps
- Stage definitions as the team actually uses them
- Win and loss reasons from closed deals, counted
- Quota or target, if the forecast must be read against one

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit stage definitions: each stage needs entry evidence a second person could verify.
2. Count stage conversion and cycle length from closed deals, with sample sizes named.
3. Flag deals with no next step, no owner or a date that already passed.
4. Build the forecast from counted conversion, and label any assigned probability as a guess.
5. Name the stall stage and its most counted loss reason.
6. End with the few deals whose next step changes the number, and who owns them.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Stage audit: definitions tightened, storage deals named
- Conversion and cycle counts per stage, samples named
- Forecast built from counted history, guesses labelled
- Stall diagnosis with the loss reasons behind it

## Example

Deals pile up after demos with no second meeting booked. Counted history shows demo-to-proposal conversion is where the pipeline leaks, so the review fixes demo exit criteria instead of asking sellers to 'push harder' at closing.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Stages defined by seller feelings instead of buyer evidence
- Probabilities assigned by hope and then averaged into a forecast
- Dead deals kept for coverage, discovered missing at quarter end
- Forecast reviews that inspect totals and never inspect next steps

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
