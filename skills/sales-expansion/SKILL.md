---
name: sales-expansion
description: Expansion and upsell from a new named problem with its own owner and budget, never from quota looking for a home. Use with existing customers.
---

# sales-expansion

Expansion is a new sale wearing a familiar logo. It needs its own problem, owner and qualification; trust earned on the first problem is permission to ask, not a balance to spend.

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

- Current outcome record and trust state with the customer
- New problem hypothesis and who would own it
- Scope, price shape and delivery capacity for the expansion
- What stays included in the current contract, stated plainly

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Confirm the first promise is kept before proposing the second.
2. Discover the new problem properly: workflow, cost, owner, timing.
3. Qualify expansion like a new deal, including the honest no.
4. Price it on its own value, not bundled into fog with renewal.
5. Sequence delivery so expansion does not starve the core outcome.
6. Record the result and reason for the next expansion conversation.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Expansion case: new problem, owner, cost, qualification
- Price and scope stated separately from renewal
- Delivery sequence that protects the core outcome
- Honest no path if the problem is not real yet

## Example

With reconciliation solved, returns handling emerges as the next Friday problem, owned by the same lead. Expansion qualifies it fresh - cost, owner, timing - instead of attaching a module to the renewal because the quarter needs it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Upselling into accounts whose first promise is not yet kept
- Bundling expansion into renewal so neither price can be judged
- Treating logo familiarity as qualification
- Expansion scope that quietly cannibalizes core delivery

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
