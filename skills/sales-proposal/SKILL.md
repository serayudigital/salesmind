---
name: sales-proposal
description: Proposals that restate the buyer's problem, the plan, the honest price and the terms - in that order. Use when a qualified buyer asks for the written offer.
---

# sales-proposal

A proposal is the deal written down for people who were not in the room. It leads with the problem in the buyer's words, shows the plan and proof, states price and terms without fog, and makes the signature step obvious.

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

- Discovery record: problem, cost, owner, timing, people
- Scope agreed, limits named, delivery capacity confirmed
- Price, terms, validity and what happens after signature
- Consented proof matched to this buyer's segment

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Open with the problem and its cost in the buyer's words, sourced from discovery.
2. Present the plan as workflow changes, not feature lists.
3. Attach proof that matches their segment, consented and dated.
4. State price, terms, validity and exclusions in one clear table.
5. Name risks, limits and what the buyer must provide for success.
6. Close with the exact next step, owner and date, and score the draft.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Proposal draft scored on the seven dimensions, weakest fixed
- Price and terms table with exclusions visible
- Proof consented, limits named, risks owned
- Signature path and post-signature first step stated

## Example

Page one is their Friday reconciliation problem and what it costs, in their numbers. Price appears after the plan that removes it, with the manual returns check listed as an exclusion. Finance can approve it without calling the seller to translate.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Proposals that open with company history and bury the problem
- Price fog: ranges without scope, terms hidden in footnotes
- Proof from segments nothing like the buyer's, logos without consent
- No validity, no exclusions, no named next step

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
