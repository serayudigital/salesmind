---
name: sales-research
description: Account research by hand: observed triggers, the people who own the problem, and a problem hypothesis the first message can test. Use before outreach and discovery.
---

# sales-research

Research is what separates a relevant message from a mail merge. It works from public pages read by hand, the team's own CRM and support queue - never scraped contacts or purchased intent scores.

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

- Account name and public pages the team can read directly
- CRM history: past touches, support tickets, previous no and its reason
- ICP, disqualifiers and the problems the offer genuinely owns
- Consented proof that matches this account's segment

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the account's own pages for observed change: new site, new leader, new product, hiring for the painful job.
2. Name the people by role first - problem owner, users, approver - and only then by name.
3. Form one problem hypothesis the first message can test in a single question.
4. Check disqualifiers before writing a word; research that cannot kill a lead is flattery.
5. Date every observation and keep the source beside it.
6. Hand sales-outreach a trigger, a hypothesis and the proof that may be used.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Account brief: trigger, people by role, problem hypothesis
- Disqualifier check result, stated plainly
- Sources and dates for every observation used
- The one question the first message should test

## Example

A distributor's own news page announces a second warehouse opening next quarter. Research dates that observation, names operations as the problem owner, and hypothesizes stock counts across two sites - a claim the outreach can test instead of assert.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Scraping contacts or buying intent data and calling it research
- Personalization theatre: their logo, their town, nothing about their problem
- Research with no kill criteria, so every account somehow qualifies
- Undated observations reused months later as if they were news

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
