---
name: sales-icp
description: Ideal customer profile built from the team's own won, lost and churned deals, with disqualifiers named as firmly as qualifiers. Use before targeting, outreach lists and pipeline reviews.
---

# sales-icp

An ICP copied from a template is a wish. An ICP counted from deals that closed, stayed and paid - and from the ones that churned or never should have started - is a targeting instrument.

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

- Won, lost and churned deals from the CRM, with segment, size and outcome
- Support and onboarding notes on where delivery was easy or painful
- Offers, price shape and delivery capacity as they really are
- Segments the team already suspects are wrong, and why

If a required input is missing, ask for it in one batched question.
Do not invent a customer, a result, a statistic or a credential
to fill the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Count won-and-stayed deals by segment, size, trigger and problem; do the same for lost and churned.
2. Separate correlation from cause: name what the good accounts shared before signature, not after.
3. Write qualifiers as checkable facts a researcher can verify by hand in minutes.
4. Write disqualifiers with the same care: budget shape, missing owner, problem the offer cannot solve.
5. Mark every claim with its count and date range; thin evidence is labelled thin.
6. Hand the ICP to sales-qualify and sales-research as gates, not as decoration.

## Output

Return the SalesMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- ICP statement with qualifiers a researcher can check
- Disqualifier list with the churn or loss evidence behind each one
- Counts and date ranges beside every pattern claimed
- Segments to stop targeting, named so the list stays stopped

## Example

Won deals cluster in multi-site distributors whose stock counts broke at the second warehouse; single-site shops churned because a spreadsheet was honestly enough. The ICP names the second site as the trigger and single-site as a disqualifier, however friendly the owner sounds.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own, dated, or it is flagged.

## Traps

- Defining the ICP as whoever might pay, then wondering why churn is high
- Copying a competitor's segment page instead of counting own deals
- Qualifiers nobody can verify, like 'growth-minded' or 'innovative'
- No disqualifiers, so every lead is somehow a fit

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
