---
name: sales-crm
description: CRM hygiene that serves the next conversation: fields that earn their keep, notes a colleague can act on, and opt-outs honored in the data. Use when setting up or cleaning a CRM.
---

# sales-crm

A CRM is memory for a team, not surveillance of buyers. Every field should change a decision, every note should help the next seller, and every opt-out should be impossible to accidentally override.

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

- Current CRM fields, stages and required entries
- How deals actually move, from the sellers who move them
- Opt-out, consent and contact-preference records as they stand
- Reports the team reads, and the ones nobody opens

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List every field and the decision it changes; fields with no decision are candidates to retire.
2. Set required fields only where missing data breaks qualification, forecast or consent.
3. Write the note standard: problem in buyer words, people, next step, owner, date.
4. Make opt-out and do-not-contact impossible to miss and impossible to bulk-override.
5. Define stage entry evidence so two sellers stage the same deal the same way.
6. Schedule the cleanup rhythm: stale deals, duplicates and dead fields reviewed on a date.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Field audit: keep, retire and required lists with reasons
- Note standard and stage entry criteria, written for a new hire
- Consent and opt-out handling that cannot be bulk-overridden
- Cleanup rhythm with an owner and a date

## Example

Forty required fields meant sellers typed fiction to save a deal. Cutting to the nine fields that change decisions - problem, owner, budget shape, next step among them - made the forecast readable for the first time.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Required fields that manufacture fiction instead of recording facts
- Notes written for managers, useless to the next seller
- Opt-outs stored where a bulk send can step over them
- Duplicate accounts quietly splitting one buyer's history in two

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
