---
name: sales-negotiation
description: Win-win negotiation: interests before positions, trades instead of concessions, and a walk-away named in advance. Use when terms, price or scope are contested.
---

# sales-negotiation

Negotiation is two parties solving the same equation with different constraints. Interests get named, every concession trades for something, and the walk-away is decided calmly before it is needed.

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

- Buyer's interests and constraints as discovered, not assumed
- Seller's floors: price, scope, term, delivery capacity
- Tradeables on both sides: term, scope, payment, proof, timing
- Decision makers and the process each side must satisfy

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name interests before positions: what each side must protect and why.
2. Prepare trades in advance, each concession priced against something in return.
3. Keep the problem and its cost in the room when price is discussed.
4. Put every agreement in writing as it is reached; memory negotiates later.
5. Protect the relationship: no win that makes delivery or renewal dishonest.
6. Walk away cleanly when floors are crossed, and leave the door open.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Negotiation plan: interests, floors, trades, walk-away
- Concession ledger: what was given, what it bought
- Written agreements captured as reached
- Clean no or not-yet path if floors are crossed

## Example

Price flexibility trades against payment terms that ease delivery cash flow, and both sides write it down in the meeting. Nobody wins a discount and loses the implementation.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Conceding in slices without trades, until the floor is gone
- Negotiating against a deadline the seller invented
- Winning terms delivery cannot honor, discovered at onboarding
- Treating the buyer's constraints as tactics instead of facts to test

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
