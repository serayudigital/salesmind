---
name: sales-meeting
description: Meeting preparation and recaps that respect the buyer's time: agenda, questions, decisions and one next step. Use before and after sales meetings.
---

# sales-meeting

A sales meeting is the buyer's time spent on the seller's hope. An agenda sent ahead, questions that diagnose and a recap that records decisions - not impressions - are how that time gets repaid.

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

- Attendees by role, what each must decide or learn
- Discovery record and open qualification gaps
- Materials to show, each tied to a named problem
- The decision this meeting exists to reach

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Send a short agenda ahead: purpose, topics, time, decision sought.
2. Prepare questions per attendee role, not one list for the room.
3. Open by confirming agenda and the acceptable outcomes, including no.
4. Record decisions, owners and dates live, and read them back before closing.
5. Send the recap the same day: problem in their words, decisions, next step.
6. File notes where the next seller finds them, and update qualification.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Agenda and per-role question plan
- Recap with decisions, owners and dates, sent same day
- Open gaps listed with who can close them
- CRM note updated from the recap, not from memory

## Example

The recap leads with the operations lead's sentence about Friday reconciliation, lists the two decisions made, and names finance's unanswered question with its owner. Nobody has to reconstruct the meeting from adjectives.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Meetings with no agenda and no decision they exist to reach
- Recaps that record enthusiasm instead of decisions
- Next steps with no owner or date, discovered missing weeks later
- Attendees surprised by price or scope they should have seen ahead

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
