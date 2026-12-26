---
name: sales-objection
description: Objections read as information - about value, timing, fit or trust - and answered honestly without pressure. Use when a buyer pushes back on price, timing, competitor or risk.
---

# sales-objection

An objection is the buyer telling you which part of the case is not yet true for them. Answering it means supplying the missing evidence or shrinking the step, never raising the pressure until the objection goes quiet and the deal dies later.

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

- The objection in the buyer's exact words, and who said it
- Discovery record: problem, cost, owner, timing as agreed then
- Price shape, terms and what can genuinely flex
- Consented proof relevant to this specific concern

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Repeat the objection back accurately before answering it.
2. Classify it: value not seen, timing not real, fit not proven, trust not earned, or a polite no.
3. Answer with evidence matched to the class: proof, a smaller step, a pilot with exit terms, a reference call.
4. Separate price from cost: restate the problem's cost in their numbers beside the price.
5. Offer the honest alternative, including waiting or not buying, where that is true.
6. Agree what would have to change, by when, and who decides.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Objection classified with the evidence that answers it
- Response draft scored, pressure language removed
- Smaller-step or pilot option with exit terms where honest
- Updated qualification: what changed, what did not

## Example

'Too expensive' from finance, who never heard the Friday-afternoon reconciliation cost, is a value gap, not a price fact. The answer is a short session with operations and finance together, not a discount emailed into the dark.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Discounting at the first price objection, teaching buyers to object
- Arguing with the objection instead of classifying it
- Fake deadlines to convert hesitation into signature
- Treating a polite no as an objection to overcome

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
