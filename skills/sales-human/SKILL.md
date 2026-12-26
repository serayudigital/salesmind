---
name: sales-human
description: The AI-fingerprint pass for sales writing: cut slop, keep facts, sound like the people behind the offer. Use on outreach, follow-ups and proposals before scoring.
---

# sales-human

Buyers delete messages that smell generated before they finish the first line. This pass removes the fingerprint - throat-clearing, hype, borrowed urgency - and replaces it with the specific detail only this seller could write.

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

- Draft message, follow-up or proposal section
- Brand voice file and the buyer words from discovery
- Facts that must survive editing: trigger, proof, price shape

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run detector.py and name the slop phrases actually present.
2. Cut throat-clearing and hype; keep every fact, number and disclosure.
3. Replace generic claims with the observed trigger and buyer words.
4. Vary sentence length the way a person writing to one buyer does.
5. Refuse to polish drafts carrying guarantees, fake scarcity or invented proof.
6. Re-score with content_scorer.py after the pass.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Revised draft with slop removed and facts intact
- Edits listed so the seller learns the pattern
- Refusal, with reason, for drafts that need deletion not polish

## Example

'In today's fast-paced world, leverage our cutting-edge platform to unlock synergy' becomes 'Your second warehouse opens next quarter. How will stock counts reconcile across both sites?' Same seller, now a person.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Polishing pressure language until it sounds polite
- Removing disclosure along with the slop
- Generic warmth replacing specific relevance
- Humanizing a draft whose facts were invented to begin with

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
