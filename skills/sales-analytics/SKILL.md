---
name: sales-analytics
description: Read pipeline, sequence and win-loss numbers back as decisions, compared only to the team's own baseline. Use for reviews, forecasts and sequence tuning.
---

# sales-analytics

Sales numbers answer questions only against the team's own history. Stage conversion, reply and opt-out rates, win reasons and cycle length - counted, dated and sample-sized - turn reviews from weather reports into decisions.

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

- Pipeline export: stage, deals, value, won, lost, dates
- Sequence counts: sent, replies, meetings, opt-outs per variant
- Win and loss reasons as recorded at close
- Draft scores recorded when messages shipped, if kept

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run analytics.py on the pipeline export; read stall stage and counted win rate first.
2. Run swipe.py on sequence variants; read opt-outs beside replies, always.
3. Compare segments and stages to the team's own median, never to imported benchmarks.
4. Name small samples as small before anyone builds a strategy on them.
5. Check score-versus-outcome: do higher-scored drafts actually reply and close more, for you?
6. End with decisions: fix, kill or scale, each with an owner and date.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Pipeline read: stall stage, conversion, cycle, forecast basis
- Sequence read: replies and opt-outs per variant, samples named
- Win-loss reasons counted, not anecdoted
- Decisions with owners and dates, not observations

## Example

Variant B doubles replies and triples opt-outs. Read together, the team kills B and keeps the plainer variant whose replies become meetings. Either number alone would have decided wrong.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Benchmarks imported from blogs instead of counted own history
- Reply rates celebrated while opt-outs burn the domain
- Win rates quoted without sample size or segment
- Reviews that produce observations and no decisions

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
