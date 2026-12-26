---
name: sales-demo
description: Demos staged on the buyer's workflow and named problem, with proof and limits shown honestly. Use to plan and run product demonstrations.
---

# sales-demo

A demo is evidence, not theatre. It shows the buyer's own workflow getting easier, names what the product does not do, and ends with the decision the buyer actually has to make next.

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

- Discovery notes: problem, cost, owner, current workflow
- Attendees by role and what each one needs to see
- Real product access and data shapes that resemble theirs
- Known limits and the questions the team cannot yet answer

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Script the demo as their workflow in order, starting where the pain was named.
2. Show the few screens that solve the named problem; park the rest for questions.
3. Use data shapes like theirs, labelled as sample data where it is sample.
4. Name limits before they are discovered: integrations, scale, what stays manual.
5. Invite interruption and check understanding at each workflow step.
6. Close with the decision path: who else, what proof, which date.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Demo script mapped to the buyer's workflow and problem
- Limits and unanswered questions named, with owners to answer
- Attendee map: who saw what, who still needs to see it
- Agreed next step or an honest reason there is none

## Example

The demo opens on the short-delivery reconciliation from discovery, shows it closing in minutes, then says plainly that returns still need a manual check. The limit, volunteered, is what makes the rest believable.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Feature tours in menu order, unrelated to the named problem
- Staged data presented as live customer results
- Hiding limits until implementation discovers them
- Ending with 'thoughts?' instead of a decision path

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
