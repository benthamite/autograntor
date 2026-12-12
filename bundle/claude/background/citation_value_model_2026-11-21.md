# What is a citation or use by a major team worth? Model notes (2026-11-21)

A calculation aid for the human user. It does not change any milestone.

## Data (Semantic Scholar API, fetched 2026-11-21)

Citations received by papers behind Canonical alignment rows:

| Canonical row (weight) | Papers counted | Citations | Utility per citation |
|---|---|---|---|
| RLHF (10,000) | Christiano 2017; Ouyang 2022 | 32,549 | 0.3 |
| Risks from Learned Optimization (20,000) | Hubinger 2019 | 347 | 58 |
| ELK and iterated amplification (15,000) | amplification paper only | 199 | 75 |
| Debate (12,000) | Irving 2018 | 534 | 22 |
| Circuits (20,000) | induction heads only | 1,148 | 17 |
| Superposition and SAEs (15,000) | Toy Models; Cunningham 2023 | 3,029 | 5 |
| Constitutional AI (15,000) | Bai 2022 | 4,053 | 3.7 |
| AI control (45,000) | first paper only | 307 | 147 |
| Model organisms (25,000) | Sleeper Agents; Alignment Faking | 1,094 | 23 |
| CoT monitorability (18,000) | position paper; Baker 2025 | 779 | 23 |
| Emergent misalignment (9,000) | Betley 2025 | 219 | 41 |
| Steering and persona vectors (7,000) | three papers | 3,162 | 2.2 |
| Alignment auditing (10,000) | Marks 2025 | 99 | 101 |
| Weak-to-strong (6,000) | Burns 2023 | 606 | 10 |

Median 23 utility per citation received; range 0.3 to 147. Several rows are undercounted because their main works are not on arXiv.

Across 22 papers: 50,606 citations, of which 4,933 (9.7%) are flagged "highly influential" by Semantic Scholar.

References made by eight of these papers: median 68 per paper; 5.9% flagged influential (about 4 per paper); 15% go to works with under 100 citations and 4.5% to works with under 30.

## Rule

The user's rule: half of a paper's value is its own; the other half is shared equally among the works it cites. So one citation from a paper of value V with n references is worth V / 2n.

Variant for "built on": half of the shared half goes equally to all references and half to the roughly four influential ones. An influential reference gets about 0.066 × V.

## Assumptions (mine, not sourced)

- Major safety teams publish about 300 papers a year.
- About 7 a year are milestone-grade, worth about 5,600 each (the 2022-2026 Canonical alignment rows total about 156,000 over four years, across roughly 28 core papers).
- The Canonical rows hold half of the value major teams produce (tested at one third and two thirds).
- About 65 references a paper.

## Results (utility)

| Event | Ordinary major-team paper | Averaged over all major-team papers | Milestone-grade paper |
|---|---|---|---|
| Cited | 1.0 (0.5 to 2.1) | 2.0 (1.5 to 3.0) | 43 |
| Built on (influential reference) | 9 (4 to 18) | 17 (13 to 26) | 370 |
| Built on, if all shared credit goes to influential references | 17 | 32 | 700 |

Ranges are for the Canonical rows holding two thirds to one third of total value.

Field check: half of the 311,200 listed alignment value spread over about 300,000 reference slots (5,000 papers × 60) is 0.5 utility per reference; 1.0 if the true total is twice the listed value.

## Comparison with current Proposed entries

- "Finding documented as used by a major team": 125. Lies between "built on by an ordinary major-team paper" (about 10 to 25) and "influential input to a milestone-grade paper" (about 370 to 700).
- "Analysis cited or used by an AI policy or safety team": 50. About 25 to 50 times the value of a citation under this rule.
- The bespoke 500 row for "practice change in a major control setting" matches the milestone-grade rung.
