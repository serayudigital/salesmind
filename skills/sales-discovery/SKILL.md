---
name: sales-discovery
description: Discovery calls that name the problem, its cost and its owner in the buyer's words, and end with a next step both sides chose. Use to prepare and run first real conversations.
---

# sales-discovery

Discovery is diagnosis, not a pitch with questions sprinkled on it. The seller who leaves knowing the problem, what it costs, who owns it and what happens if nothing changes has earned the demo; the seller who leaves with feature feedback has not.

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

- Account brief and problem hypothesis from research
- Qualification gaps: budget shape, authority, timing still unknown
- Questions the team knows separate real problems from polite interest
- Consented proof held back until the problem is named

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Open with an agenda and permission: purpose, time, and that a no is an acceptable outcome.
2. Ask about the current way first: workflow, where it breaks, who feels it.
3. Quantify with the buyer's numbers; flag any figure they cannot give instead of supplying one.
4. Map the people: users, owner, approver, blocker, and who else must agree.
5. Test timing and the cost of doing nothing for another quarter.
6. Close by playing back the problem in their words and agreeing the next step, owner and date.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Discovery plan: agenda, question ladder, gaps to close
- Call notes in buyer words: problem, cost, owner, timing
- Qualification updated with evidence, not impressions
- Agreed next step with owner and date, or an honest no

## Example

Instead of touring dashboards, the call walks one short delivery from dock to invoice and finds reconciliation eating Friday afternoons. That sentence, in the operations lead's words, becomes the demo script and the proposal's first paragraph.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Pitching features before the problem has a name and an owner
- Accepting 'send me information' as a next step
- Supplying ROI numbers the buyer never gave, then quoting them back
- Discovery notes full of seller adjectives and no buyer sentences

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
