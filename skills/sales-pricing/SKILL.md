---
name: sales-pricing
description: Pricing and packaging with floors, discount authority and price truth across page, proposal and invoice. Use when setting or defending prices.
---

# sales-pricing

Price is a promise about value and a test of honesty. Packaging follows the problem's shape, discounts trade against scope or term, and the number on the pricing page, in the proposal and on the invoice is the same number.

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

- Offers, delivery cost shape and capacity
- Won and lost deals by price point, counted
- Discount history: who gave what, for what in return
- Competitor price shapes as publicly stated, read by hand

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Package by problem and outcome, not by feature count alone.
2. Set floors and discount authority before the negotiation, not during it.
3. Trade discounts against scope, term or payment shape; never give them for asking.
4. Publish price truth: page, proposal and invoice agree, or differences are explained.
5. Name what is free, what is paid and what is never included.
6. Review pricing against counted win and loss reasons on a rhythm.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Packaging with floors and discount authority written down
- Trade menu: what a discount must buy in return
- Price-truth check across page, proposal and invoice
- Review rhythm with counted evidence, not anecdotes

## Example

A discount request trades against a longer term and a reference call the customer agrees to, recorded in the deal notes. The next buyer at the same scope pays the same price, which is what makes the price believable.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Discounting to rescue a forecast, then wondering why list price is fiction
- Pricing pages that say 'contact us' while proposals invent numbers
- Packages built from features nobody asked about
- Free tiers that quietly become unpaid delivery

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
