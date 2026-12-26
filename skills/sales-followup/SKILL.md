---
name: sales-followup
description: Follow-up sequences where every touch adds proof, an answer or a smaller ask - and stops on reply, opt-out or the agreed limit. Use after outreach, meetings and proposals.
---

# sales-followup

Follow-up is a service when each touch carries something new and a nuisance when it only carries the seller's anxiety. The sequence is planned, bounded and ends cleanly.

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

- What was sent or agreed, and when, in the buyer's words
- Proof, answers and artifacts not yet shared
- The agreed next step, owner and date if one exists
- Opt-out status and the team's touch limit

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Plan touches around value: a proof, an answer to their question, a smaller ask, a useful artifact.
2. Reference the actual conversation, never a generic bump.
3. Space touches so a busy buyer can breathe; urgency must be theirs, not the quarter's.
4. Make each message answerable in one line, including the no.
5. Stop on reply, opt-out or the touch limit, and record the outcome.
6. Close the loop with a final note that leaves the door open and the inbox quiet.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Sequence plan: touches, value each adds, stop conditions
- Drafts scored, 'just checking in' deleted wherever it appears
- Reply, opt-out and limit handling stated before sending
- Outcome recorded where the next seller will find it

## Example

Touch two answers the integration question from the call. Touch three shares the peer one-pager. Touch four offers a fifteen-minute look or a clean close. Each message earns its place or the sequence ends early.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- 'Just checking in' and 'bumping this up' as a strategy
- Sequences that continue after a no, an opt-out or silence past the limit
- Invented urgency: quarter-end, expiring prices that do not expire
- Every touch asking for the same big meeting in louder words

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
