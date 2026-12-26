---
name: sales-champion
description: Multi-threading a deal: champions, approvers, users and blockers each given the proof and job they need. Use when one contact carries a deal they cannot sign alone.
---

# sales-champion

Deals die in rooms the seller never enters. A champion needs material to sell internally, approvers need risk answered, users need workflow proof, and blockers need their concern named early - each is a job, not a title.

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

- People map: champion, users, approver, finance, blocker, signer
- What each person cares about, from discovery not assumption
- Proof and artifacts each role can forward internally
- The internal process: steps, owners, dates as the buyer describes them

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Map people by job in the decision, and test whether the champion can actually sell internally.
2. Arm the champion with a one-pager in buyer words: problem, cost, plan, price shape.
3. Answer approver risk directly: terms, security, exit, references with consent.
4. Give users workflow proof, not executive slides.
5. Surface blocker concerns early and answer them with evidence or scope changes.
6. Agree the internal path with dates, and check in on the path, not on hope.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- People map with each role's job and concern
- Champion one-pager that survives forwarding
- Approver risk answers and consented references
- Internal decision path with owners and dates

## Example

The operations champion forwards a one-pager that leads with Friday reconciliation and its cost. Finance gets terms and exit in the same document, so the internal meeting argues about the problem instead of decoding a pitch deck.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Single-threaded deals resting on one friendly contact
- Champions armed with feature decks they cannot defend
- Blockers discovered at signature instead of discovery
- Assuming titles equal influence in the buyer's real process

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
