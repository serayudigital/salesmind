---
name: sales-experiment
description: One-variable sales experiments judged on the team's own baseline, with stop rules written before launch. Use to test outreach, pricing or process changes.
---

# sales-experiment

A sales experiment changes one variable, counts honestly and stops on rules written in advance. Anything else is a new habit with a chart attached, and buyers pay for the confusion.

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

- Baseline counts for the thing being changed, dated
- The one variable: subject, opening, ask, price shape, sequence length
- Sample size the team can actually reach, stated plainly
- Guardrails: opt-out ceiling, complaint handling, brand limits

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the hypothesis and the decision it will inform before launching.
2. Change one variable; hold audience, offer and timing as steady as reality allows.
3. Write stop rules first: sample reached, guardrail tripped, date hit.
4. Count replies, meetings, opt-outs and closes - not opens alone.
5. Judge against the team's own baseline and name small samples.
6. Record the verdict where the next experiment will find it, win or lose.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Experiment plan: hypothesis, variable, baseline, stop rules
- Counts with sample sizes and guardrails reported
- Verdict: adopt, kill or retest, with evidence
- Record filed for the next experiment to build on

## Example

Subject lines naming the trigger are tested against problem questions, same audience and ask, with an opt-out ceiling written down first. The winner is adopted because meetings rose, not because opens flattered it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Changing subject, offer and audience at once, then crediting the subject
- No stop rule, so the test runs until it agrees with someone
- Judging on opens while opt-outs and complaints go uncounted
- Experiments on samples too small to decide anything, decided anyway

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
