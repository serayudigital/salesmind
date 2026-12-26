---
name: sales-competitor
description: Competitor deals read honestly: where rivals genuinely win, where this offer should, and how to compete without disparagement. Use in contested deals and positioning reviews.
---

# sales-competitor

Buyers compare, and pretending otherwise insults them. The honest competitor read names where rivals are better, where the fit is truly ours, and where the status quo beats both - then sells only the deals that should be won.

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

- Competitor public pages and pricing as stated, read by hand
- Won and lost deals against each competitor, counted with reasons
- Buyer criteria as discovered, in their order of importance
- Proof and limits of this offer, consented and current

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read competitor claims from their own pages; date every observation.
2. Count head-to-head outcomes and the reasons buyers actually gave.
3. Map buyer criteria against both offers honestly, including where rivals win.
4. Build the wedge: the problem shape where this offer is the clear answer.
5. Prepare answers that respect the competitor and reframe on fit.
6. Walk away from deals the competitor genuinely serves better, and say why.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Competitor map: strengths, gaps, counted head-to-head reasons
- Wedge statement tied to a problem shape, not adjectives
- Honest answers for the comparisons buyers will make
- Deals to concede early, named so time goes elsewhere

## Example

Against the incumbent, the wedge is two-site stock reconciliation, where the rival needs a module the buyer does not own. Where single-site simplicity matters most, the honest answer concedes - and buyers remember who told the truth.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Disparaging competitors with claims nobody checked
- Battlecards built from scraped pages and stale screenshots
- Feature-by-feature tables that ignore the buyer's criteria order
- Chasing deals the rival serves better because quota is loud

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
