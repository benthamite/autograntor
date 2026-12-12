# Value of a career entry into AI-safety research: model results (2026-11-21)

Script: `claude/career_value_model.py` (200,000 parameter draws, seed 0). This is a calculation aid for the human user to review. It does not change any Canonical, Approved or Proposed milestone.

## Result

Value of one entrant who ends up in a sustained safety research role, in utility (1 utility = $20,000 of platform money). Mean, with the 10th to 90th percentile across parameter draws.

| Price of a good researcher-year (G) | Unproven applicant | Fellowship-level | Proven researcher |
|---|---|---|---|
| Salary, about $250K (13) | 4 (−1 to 10) | 12 (4 to 22) | 30 (13 to 51) |
| Loaded cost, about $500K (26) | 13 (3 to 24) | 29 (13 to 50) | 65 (30 to 109) |
| Milestone list, 50 | 29 (15 to 45) | 61 (38 to 87) | 128 (79 to 189) |

The current Proposed price for a pre-MATS junior entrant is 140.

## Bridge from 140 (unproven applicant, G = 50)

| Step | Mean |
|---|---|
| Current rule: 50 × (2.5 + 3 × 0.4 × 0.7) years × 0.85 quality | 142 |
| Ramp-up and attrition | 108 |
| Quality tiers in place of the single 0.85 | 56 |
| Destination mix | 48 |
| Replaceability (only the quality gap counts when a slot is taken) | 36 |
| Pay and mentoring costs | 29 |

## Structure

Per entrant: sum over destinations of share × expected net value per year × effective years.

- Not displaced: quality × G × destination multiplier, less pay (charged at the paying funder's tier price) and mentoring.
- Displaced: only the gap between the entrant and the person at the end of the displacement chain.
- Horizon: the existing rule (2.5 pre-2030 years, 3 post-2030 years × 0.4 × 0.7), less 0.3 to 0.8 years of ramp-up and 5% to 15% yearly attrition.

## Parameters and sources

Sourced:
- Salary: METR research scientist $158K to $365K (hiring.metr.org); Apollo Research $150K to $270K (job listing).
- Overhead 1.6 to 2.4 × salary: METR 2024 Form 990, expenses $8.23M against salaries $4.08M; ARC 2023, $6.27M against $3.14M (ProPublica Nonprofit Explorer).
- Destination shares: MATS alumni in AI safety (Ryan Kidd, Aug 2025, 292 alumni): non-profit 34%, for-profit 27%, independent 18%, academic 15%, government 6%.
- Marginal tier at 0.1 to 0.3 of a good researcher; exceptional tier around 5×: Long-Term Future Fund AMA (2023), marginal researcher about $100K a year, "10x" for a decent number of people, "100x" rare.
- Retention: about 80% of pre-2025 MATS alumni work in AI safety.
- Funder-tier prices: the user's CL-91 tiers.

Judgment (no good source):
- Chance an entrant is good or exceptional: unproven 20% and 1.5%; fellowship-level 40% and 4%; proven 65% and 12%.
- Displacement share by destination (0.5 to 0.9 non-profit, 0.6 to 0.95 for-profit, 0.2 to 0.6 independent and academic, 0.4 to 0.8 government).
- Destination multipliers, ramp-up loss, mentoring load (5% to 15% of a senior year for one year).

## Sensitivity (unproven, G = 50; base 29)

| Input | Low case | High case |
|---|---|---|
| Chance of being good: 10% vs 35% | 20 | 42 |
| Chance of being exceptional: 0.5% vs 4% | 23 | 43 |
| Displacement share: everyone vs no one | 29 | 27 |

Replaceability is nearly neutral once pay is charged: an undisplaced marginal entrant is worth about what they cost, and a displaced good entrant keeps most of their value.

## Not modelled

- Entrants who later move to capabilities work (about 10% of MATS alumni work on capabilities).
- Any value of G above the three anchors for researchers at organisations far above the bar.
- Differences between research agendas.
