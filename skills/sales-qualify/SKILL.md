---
name: sales-qualify
description: Qualify a lead or deal in or out on fit, problem, budget shape, authority and timing, with a respectful no for the ones that fail. Use before demos, proposals and forecast calls.
---

# sales-qualify

Qualification is mutual and early. Every hour spent demoing an account that cannot buy is stolen from an account that can, and a kind, clear no protects the reputation the next deal arrives on.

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

- ICP and disqualifiers from sales-icp
- What is known about the account: problem, people, timing, current way
- Price shape and delivery constraints, stated honestly
- The conversation so far, in the buyer's words where possible

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Check fit against the ICP first; a disqualifier ends the deal kindly, whatever the enthusiasm.
2. Confirm the problem exists, is owned by a named person, and costs enough to act on.
3. Surface budget shape early: range, approver and process, without demanding a number they cannot give.
4. Map authority: who uses, who approves, who can block, who signs.
5. Test timing against a real trigger or date, not against hope.
6. Decide in, out or nurture, and write the reason where the next seller will find it.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Qualification verdict: in, out or nurture, with evidence per criterion
- Missing facts listed as questions, with who can answer them
- A respectful no or not-yet message for accounts that fail
- CRM note the next seller can trust without re-asking everything

## Example

A lead loves the demo idea but has one site, no stock problem and a spreadsheet that works. Qualification says nurture with a useful checklist and a trigger to revisit - the second warehouse - instead of a demo that would have closed nothing and cost an afternoon.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Treating enthusiasm as qualification and budget as a rude question
- Demoing first and qualifying during the proposal, when it is expensive
- No written reason for disqualifying, so the lead returns every quarter
- Keeping dead deals in the pipeline to make the forecast look alive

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
