# Value of a career entry into AI-safety policy or advocacy work: model results (2026-11-21)

Script: `claude/career_value_model_policy_advocacy.py` (200,000 parameter draws, seed 0). Same structure as `claude/career_value_model.py`, which priced research entrants. This is a calculation aid for the human user to review. It does not change any Canonical, Approved or Proposed milestone.

## Result

Value of one entrant who ends up in a sustained role, in utility (1 utility = $20,000 of platform money). Mean, with the 10th to 90th percentile across parameter draws.

| Track | Good person-year | No record | Fellowship-level, or a proven organiser | Established |
|---|---|---|---|---|
| Research (Canonical rows, for comparison) | 50 | 29 (15 to 45) | 61 (38 to 87) | 128 (79 to 189) |
| Policy | 31 | 16 (6 to 28) | 37 (20 to 57) | 84 (45 to 133) |
| Advocacy and communications | 13 | 7 (1 to 15) | 20 (7 to 35) | 50 (20 to 90) |

Ratio to the research price at the same tier: policy 0.56, 0.61, 0.66; advocacy 0.25, 0.33, 0.39.

The prices in use today are 55 for an advocacy or communications entrant (Proposed) and about 105 for a policy entrant (140 × the 0.75 governance factor that reports apply).

The engine reproduces the research results when given the research parameters (28.8, 60.4, 127.9 against 29, 61, 128).

## Bridge from the current prices (no-record entrant)

| Step | Policy | Advocacy |
|---|---|---|
| Current rule: old ratio × 50 × 3.34 years × 0.85 quality | 106 | 57 |
| This track's own person-year value | 89 | 37 |
| Ramp-up and attrition | 61 | 26 |
| Quality tiers, including harmful entrants, in place of 0.85 | 29 | 12 |
| Destination mix | 26 | 13 |
| Replaceability | 20 | 11 |
| Pay and mentoring costs | 16 | 7 |

## What differs from the research model

- **Person-year value.** A good policy-person-year is drawn at 0.5 to 0.75 of a good researcher-year (mean 31). A good full-time advocate-year is drawn at 0.25 to 0.45, and advocacy entrants are drawn at half-time to full-time (mean 13).
- **Who would otherwise hold the seat.** In a safety-field job the entrant displaces another safety candidate, as in the research model. In a government, congressional or mainstream seat the entrant displaces someone who is not working on AI risk, so the entrant keeps most of their value (the other person is drawn at 0 to 0.2 of a good one).
- **Who pays.** Government and congressional pay is charged at the non-AI-funder price (0 to 4 per $1M), so it costs almost nothing. Most advocacy entrants are unpaid or on small stipends.
- **Harmful entrants.** 3% to 10% of policy entrants and 5% to 20% of advocacy entrants are drawn as net harmful (−0.2 to −1 of a good person-year). The research model has no such tier.
- **Ramp-up and churn.** Policy ramp-up is longer (0.5 to 1.2 years). Advocacy attrition is higher (15% to 35% a year).

## Value by destination (no-record entrant)

- Policy: executive branch 26, Congress 21, safety-focused organisation 13, think tank 11, industry or other 10.
- Advocacy: independent creator 11, organisation staff 6, mainstream media 6, grassroots organiser 6.

## Parameters and sources

Sourced:
- Policy pay: Horizon fellows $113,000 (2026 cohort) and $130,000 (2027 cohort; junior fellows $78,000); ControlAI policy advisor $90,000 to $160,000; 2025 median pay for a House legislative assistant $80,110, a Senate legislative assistant $93,124, a House legislative director $122,657 (Congressional Research Service R44323, R44324).
- Advocacy pay: PauseAI US organising manager $65,000 to $85,000 (listing, October 2026); PauseAI US FY2025 expenses $323,000 with three staff and an executive director paid $90,385 (Form 990); PauseAI reports under $600,000 total spending since 2023 with thousands of supporters and volunteers.
- Relative value of roles: "Results of an informal survey on AI grantmaking" (61 respondents): a typical AI journalist is worth about 1.2 typical technical researchers and about 1.7 typical policy people, which puts a policy person at about 0.7 of a researcher; a five-point improvement in US AI policy is worth about 93 typical policy people or about 4.3 extraordinary ones.
- Selection and retention: Horizon reports a 100% placement rate and over 90% of alumni moving to full-time policy and government roles; fellowships of this kind accept 1% to 5% of applicants (Pivotal, about 3%); no congressional staff position has a median tenure above four years (Congressional Management Foundation, 2020).
- Risk of harm: 80,000 Hours' review of US government AI policy careers lists a higher risk of inadvertently doing harm than most other governance paths.
- Field size: about 600 technical and 500 non-technical AI-safety full-time equivalents (AI Safety Field Growth Analysis 2025).
- Funder-tier prices and the horizon rule (2.5 pre-2030 years, then 3 × 0.4 × 0.7): the user's existing rules.

Judgment (no good source):
- Chance an entrant is good or exceptional: kept equal to the research tiers (20% and 1.5%; 40% and 4%; 65% and 12%).
- How much an exceptional person is worth: 6 good ones for policy and 8 for advocacy, against 5 for research.
- Destination shares for both tracks, destination multipliers, displacement shares, the share of harmful entrants and how harmful they are, ramp-up and advocacy attrition.

## Sensitivity (no-record entrant)

| Input | Policy (base 16) | Advocacy (base 7) |
|---|---|---|
| Person-year value: bottom vs top of its range | 12 to 20 | 4 to 10 |
| Chance of being good: 10% vs 35% | 11 to 24 | 5 to 11 |
| Exceptional person: 3 vs 15 good ones | 13 to 26 | 4 to 11 |
| Harmful entrants: double the share vs none | 13 to 19 | 4 to 10 |
| Policy destinations: mostly safety organisations vs mostly government | 13 to 20 | |
| Government seat otherwise held by someone 30% to 60% as useful | 11 | |

## Cross-check against the milestone list

At 31 for a good policy-person-year, and an average person worth 0.45 of a good one, the roughly 500 non-technical people in the field produce about 7,000 a year, or 28,000 over four years. That is 1.5% of the 1,890,000 in political rows that have not happened, or the same as raising the chance of the pause treaty by 2.8 points. The 0.45 is a judgment.

## Not modelled

- Advocacy output that a ledger already prices in PERCYs or in policy rows. An entrant row should not be added on top of those for the same person-years.
- Differences between countries (the Common Law's non-US factors still apply on top).
- Partisan cycles: many government and congressional seats depend on which party holds power.
- Any difference between policy research and direct policy work.
