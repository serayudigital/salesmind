---
name: sales-outreach
description: Cold outreach that is personal, truthful and easy to decline: observed trigger, problem hypothesis, consented proof, one small ask. Use for first messages to qualified accounts.
---

# sales-outreach

Cold outreach earns a reply by being relevant to one account, not by sounding clever to ten thousand. The trigger is observed, the problem is a hypothesis to test, the proof is consented, and saying no is made easy on purpose.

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

- Account brief from sales-research: trigger, owner, hypothesis
- ICP check passed, disqualifiers cleared
- Consented proof that matches the segment, dated
- Sender identity, honest price shape if price is mentioned, opt-out line

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Open with the observed trigger in the first two lines, before introducing the company.
2. State the problem as a hypothesis and ask the one question that tests it.
3. Offer proof or a useful artifact, never a feature list.
4. Make one small ask: a short call, a yes or no, the right person.
5. Write a subject line that tells the truth about the message.
6. Close with an easy no and a working opt-out, then score the draft before sending.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Outreach draft scored on the seven dimensions, weakest fixed
- Subject line options ranked by hookscore, truthful ones first
- The trigger, hypothesis and proof each named with their source
- Opt-out and easy-no lines present, not appended as an afterthought

## Example

Subject: stock counts across two warehouses. Opening names the second warehouse from their own announcement, asks how counts reconcile today, offers a one-pager a peer distributor used, and ends: if a spreadsheet still works, say so and I will close the loop. Relevance, hypothesis, proof, easy no.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Fake Re: subject lines and other borrowed familiarity
- Feature lists addressed to a job title instead of a problem owner
- Invented peer results, logos or numbers to sound established
- No opt-out, or an opt-out that requires effort to use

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
