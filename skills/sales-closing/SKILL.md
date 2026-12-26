---
name: sales-closing
description: Closing as confirmation: terms clear, friction named, signature easy, and a no accepted with the same grace as a yes. Use at the end of a qualified deal.
---

# sales-closing

Closing is not a trick performed on a buyer; it is the moment a qualified deal's terms are confirmed clearly enough to sign. Friction is named and removed, pressure is not added, and a no at this stage is information, not failure.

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

- Agreed scope, price, terms and decision makers
- Remaining friction: legal, security, procurement, payment shape
- Start date, onboarding owner and first value milestone
- What happens on yes, on no and on not-yet, written plainly

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Summarize the problem, plan, price and terms in the buyer's words for confirmation.
2. List remaining friction with an owner and date for each item.
3. Make signature mechanically easy: one document, clear fields, no surprises.
4. Confirm start, onboarding owner and the first value milestone before signature.
5. Accept no or not-yet cleanly, record the reason, agree any revisit trigger.
6. Hand over to onboarding with the discovery record attached, not a victory lap.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Closing summary the buyer can confirm in one reply
- Friction list with owners and dates
- Signature path and first onboarding step stated
- Outcome recorded with reason, whatever it is

## Example

The closing note restates the reconciliation problem, the plan, the price and the manual-returns exclusion, then asks for confirmation. Signature takes minutes because nothing in the document is new.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Surprise terms appearing at signature that discovery never mentioned
- Pressure closes that convert hesitation into churn
- No onboarding owner named, so the win decays into a ticket queue
- Treating every no as a personal defeat instead of recorded evidence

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
