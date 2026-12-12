# Milestones — Approved and Proposed

Companion to `claude/milestones_weights.md` (the Canonical Milestones). Read that file's header for how to use and add to this one. In short:

- **Approved Milestones** have been approved by the human user. Treat them as weak precedents; where one conflicts with a Canonical Milestone, the Canonical one wins. Only the human user adds to or edits this section.
- **Proposed Milestones** have been added by an AI and not yet reviewed. Treat them as mild evidence. AIs may append here: check for an existing entry first (add an `also:` estimate under it rather than duplicating), price against at least one named Canonical Milestone, re-read this file immediately before writing, add only at the end of the Proposed section, and leave everything else unchanged.
- Only the human user promotes Proposed milestones to Approved, or Approved to Canonical.

Entry template:
`<milestone> | <value> | priced against: <Canonical comparators and reasoning> | [Proposed <date>, from <grant>, by <model>]`
Additional estimates go underneath an entry as:
`also: <value>, <one-line reason> [<date>, <grant>, <model>]`

---

## Approved Milestones

A pilot-level public write-up of safety research (first results from a few weeks of work), existence and readership only; use by others and the author's career are priced in separate rows | 0.3 for an author with no research record; 0.8 for a fellowship-level author (a MATS graduate or equivalent); 1.5 for a fully vetted author (an established record of good research) | priced against: generic "researcher-year" (50) at three to six weeks of work, scaled by the author's tier and by about a quarter for the existence-and-readership share; cross-checked against the cost of buying pilot reports (hackathon reports at about $300 marginal to $5,000 fully loaded; contest entries at about $1,400 to $8,600) and against Apart Research's 22 publications from 485 pilots | [Approved 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

An unreviewed preprint or forum write-up of a complete empirical safety study, existence and readership only; use by others and the author's career are priced in separate rows | 1.5 for an author with no research record; 4 for a fellowship-level author (a MATS graduate or equivalent); 7 for a fully vetted author (an established record of good research) | priced against: generic "researcher-year" (50) at about five months of work, scaled by the author's tier and by about a quarter for the existence-and-readership share | [Approved 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

These two entries replace the run-additions prices used in the 2026-11-18 batch: 1.5 for a pilot-level write-up and 6 for a complete study by an independent author (with its variants of 2 and 1). Pick the tier by the author's record, as for the Canonical career-entry rows.

A peer-reviewed AI-safety paper at a main ML venue (ICLR/NeurIPS/ICML/ACL main track), valued for its existence and readership only, excluding any later adoption (price that in separate rows) | 15 (workshop paper: 4) | priced against: the Proposed entry of 30 (workshop paper: 8), halved by the human user because that price was set when a complete unreviewed study was worth 6, and a study is now worth 1.5 to 7 by author tier. When acceptance is an Upgrade on a write-up row, credit only the difference between this price and the write-up price already credited, and never less than zero | [Approved 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

This entry replaces the Proposed "peer-reviewed AI-safety paper at a main ML venue ... 30 (workshop paper: 8)" entry below and the venue-acceptance Upgrades built from it (22 to 24 for a main track, 2 for a workshop).

A piece of work by an outside individual or small team is cited by a major safety team by 2030: it appears in the reference list of the team's paper, protocol or report, with no evidence that the citing work depends on it | 2 | priced against: half of the citing paper's value shared equally among about 65 references, averaged over major-team papers worth about 260 each, a figure derived from the 2022–2026 Canonical alignment rows (about 39,000 a year, assumed to be half of what major teams produce across about 300 papers a year); see `claude/citation_value_model_2026-11-21.md` | [Approved 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

A piece of work by an outside individual or small team is built on by a major safety team by 2030: the team's paper, protocol, harness or evaluation uses its method, data, tool or result, and would have been materially different without it (Upgrade over "cited") | 12 | priced against: the same rule with the shared credit concentrated on the roughly four references a paper leans on (about 6% of references are flagged influential), for an ordinary major-team paper worth about 135; between 9 and 17 depending on how much of the shared credit goes to those references | [Approved 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

A piece of work by an outside individual or small team is a documented input to a milestone-grade result by a major safety team, or to a change in what such a team does (a protocol, evaluation or deployed safeguard), by 2030 (Upgrade over "built on") | 500 | priced against: the same rule applied to a milestone-grade paper worth about 5,600 (the 2022–2026 Canonical alignment rows spread over about 28 core papers), which gives 370 to 700; about 2% of major-team papers are milestone-grade | [Approved 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

Notes on the three entries above:
- A major safety team is the safety, alignment, interpretability or safeguards team of a frontier AI lab; a government AI safety or security institute; or an independent safety research organisation with roughly ten or more full-time researchers (for example Redwood Research, METR, Apollo Research, FAR.AI).
- A milestone-grade result is one that has, or would merit, its own row in the Canonical alignment list.
- The three are one ladder (CL-5): credit each rung only on top of the one below it, and give each its own probability. Being cited is common for relevant, competent work; being built on is rare; the top rung is rarer still.
- They replace the Proposed "control-protocol or monitoring finding ... documented as used ... by a major control-evaluation team or lab" (125) entry below, the run-additions entries priced from it (60, 70, 95), and the bespoke 500 "practice change" row.

A piece of work by an outside individual or small team is cited by an AI safety or policy team that is not a major safety team, by 2030: it appears in the team's reference list, with no evidence that the citing work depends on it | 0.8 | priced against: Approved "cited by a major safety team" (2) × 0.4, the ratio between the earlier entries for any team (50) and for a major team (125); inside the 0.5 to 1 that the citation model gives for an average citation in the field | [Approved provisionally 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

A piece of work by an outside individual or small team is built on or used by an AI safety or policy team that is not a major safety team, by 2030: the team's paper, tool, brief or decision uses it and would have been materially different without it (Upgrade over "cited") | 5 | priced against: Approved "built on by a major safety team" (12) × 0.4, the same ratio | [Approved provisionally 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

An open-source research tool from a small grant (agent harness, formal library, benchmark) is documented as used by at least one outside AI-safety team by 2030 | 3 | priced against: Approved "built on by a major safety team" (12) × 0.24, the ratio between the earlier tool entry (30) and the earlier major-team entry (125) | [Approved provisionally 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

Notes on the three provisional entries above:
- They are provisional: the human user chose to scale the earlier prices down by the same ratio rather than leave in figures known to be about ten times too high. The ratios (0.4 and 0.24) were AI judgments and have not been checked.
- Use by a policy team is included only so that the earlier price of 50 does not stay in force. The citation model was built from research papers and says nothing about policy use, which needs its own treatment.
- They replace the run-additions entry "analysis by an independent or early-career author documented as cited or used by an AI policy or safety team" (50) and the Proposed "open-source research tool ... documented as used by at least one outside AI-safety team" (30) entry below.

A person enters a sustained AI-policy role (a government body, a legislature, a think tank, or the policy staff of a safety-focused organisation) by 2030 because of the grant | 17 for an entrant with no policy record; 37 for a fellowship-level entrant (a Horizon, TechCongress or GovAI fellow, or equivalent); 77 for an established policy professional (a record of senior policy work) | priced against: the Canonical "Generic: career entry" rows (29 / 61 / 128) × 0.6, the ratio given by `claude/career_value_model_policy_advocacy.py` (model values 16 / 37 / 84, ratios 0.56 to 0.66); see `claude/career_value_policy_advocacy_results_2026-11-21.md` | [Approved provisionally 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

A person enters sustained AI-safety advocacy or communications work (non-research: organiser, campaigner, communicator; roughly half-time or more for a year or more) by 2030 because of the grant | 9 for an entrant with no record; 18 for a proven organiser or communicator (has run a chapter, campaign or channel with visible results); 38 for an established one (a professional record in advocacy or communications, or a large existing audience) | priced against: the Canonical "Generic: career entry" rows (29 / 61 / 128) × 0.3, the ratio given by the same model (model values 7 / 20 / 50, ratios 0.25 to 0.39) | [Approved provisionally 2026-11-21 by the human user; drafted by Claude at the human user's instruction]

Notes on the two provisional entries above:
- They are provisional: the ratios come from a model whose destination shares, quality tiers and share of harmful entrants are AI judgments. Single inputs move the no-record policy price between 11 and 26 and the no-record advocacy price between 4 and 11.
- Like the Canonical career-entry rows, they are already net of ramp-up, attrition, the post-2030 discount, quality, replaceability, pay and mentoring, and they include a chance that the entrant does net harm. Apply no further quality factor, post-2030 discount or people charge.
- They replace the Proposed "viewer or listener enters sustained AI-safety advocacy or communications work" (55) entry below, and the practice of pricing a policy entrant at the research career price × a 0.75 governance factor. Do not apply the 0.75 factor on top of the policy price. Factors for anything else (a non-US country, part-time work, a shorter horizon) still apply.
- Do not add an entrant row for person-years whose output a ledger already prices in PERCYs or in policy rows (CL-5).
- The tier wording for advocacy (proven, established) is the AI's and has not been reviewed.

A single study, demo or investigation by an outside individual or small team becomes one of the field's widely cited results within two years of release and by 2030. At least two of these three are documented: (a) press: reported by name in at least three major general-interest outlets, not only trade or technology blogs; (b) government: cited in a legislative hearing or testimony, a government AI safety institute publication, or the International AI Safety Report; (c) field: cited in the public safety documents of at least two frontier labs or major safety teams, or about 150 scholarly citations within two years (Upgrade over "built on") | 1,500 | priced against: the Proposed "widely cited independent investigation or demo" (1,500) entry below, with the price carried over and not re-derived; about a quarter of a milestone-grade paper (about 5,600) and about 11 ordinary major-team papers (about 135) in `claude/citation_value_model_2026-11-21.md`; the citation threshold is about a quarter of the median for the Canonical alignment papers (about 265 citations a year) | [Approved provisionally 2026-11-22 by the human user; drafted by Claude at the human user's instruction]

A new agenda or method originated by an outside individual or small team becomes a recognised research line by 2030. Both of these are documented: (a) continuation: at least three papers or substantial write-ups, from at least two groups other than the originators, name it and extend it, and at least one of those groups is a major safety team; (b) recognition: it is listed as a distinct line in a field overview or a funder's research agenda, or has its own workshop or track (Upgrade over "built on") | 1,000 (a recognised branch inside someone else's agenda: 500) | priced against: the run-additions entry "new independent agenda becomes a recognised research line" (1,000) used in the 2026-11-18 batch, with the price carried over and not re-derived; about a fifth of a milestone-grade paper (about 5,600) and about 7 ordinary major-team papers (about 135) | [Approved provisionally 2026-11-22 by the human user; drafted by Claude at the human user's instruction]

Base rate for either of the two entries above, per full-time person-year of independent work, by the lead researcher's record | 0.002 with no research record; 0.005 for a fellowship-level researcher (a MATS graduate or equivalent); 0.01 for a fully vetted researcher (an established record of good research) | basis: 0.01 is the rate in the Proposed entry below (about 0.05 a year for a five-person team), kept for fully vetted researchers; the lower tiers use the ratios of the Canonical career-entry rows (29 : 61 : 128); a rough check from the AI's recollection, not a count (perhaps 3 to 5 such results a year from perhaps 250 to 300 full-time people outside major teams), gives 0.01 to 0.02 | [Approved provisionally 2026-11-22 by the human user; drafted by Claude at the human user's instruction]

Notes on the three provisional entries above:
- They are provisional: the prices of 1,000 and 1,500 are carried over from AI entries and were not derived. The counts in the two definitions, the 500 for a branch and the adjustment band below are AI judgments.
- Probability shift for a grant: base rate × the full-time person-years the grant adds to the work × an adjustment between 0.3 and 3, with a stated reason. The top of the band is for a team that has already produced one such result. Use the lead researcher's tier, as for the write-up entries.
- Use one of the two entries for a piece of work (an evidence result or a new agenda), never both. Neither stacks with the Approved "documented input to a milestone-grade result" (500) rung: credit only the largest (CL-5).
- Both are Upgrades over "built on": credit the price less the rungs already credited (14 for a major safety team).
- State the implied odds for the row (1 in N) in the report.
- If the result would merit its own row in the Canonical alignment list, price it against that row instead.
- "Major safety team" is as defined in the notes on the cited, built-on and milestone-grade entries above.
- They replace the Proposed "widely cited independent investigation or demo" (1,500) entry and its `also:` line below, and the run-additions "recognised research line" (1,000) entry with its variants.

---

## Proposed Milestones

*(None yet. AIs append below this line.)*

Republican lead sponsor, or a majority-Republican cosponsor list, on a federal AI loss-of-control bill by 2030 (a checkable bipartisanship event) | 12,000 | priced against: "AI risk concern becomes bipartisan, including on the populist right" (30,000) at 0.4, per CL-10's checkable-event rule; below "Defeat federal preemption" (24,000) | [Proposed 2026-10-18, from Palisade, by Claude (judge)]

A sitting member of Congress newly becomes a durable public champion of AI loss-of-control legislation (repeated public statements plus sponsoring a bill) | 4,500 | priced against: "Pope Leo XIV makes AI a signature issue" (4,000) and "Yoshua Bengio speaks out" (17,667); a discourse event, ×0.75 for the part already nested in law rows | [Proposed 2026-10-18, from Palisade, by Claude (judge)]

A widely cited independent investigation or demo of a real-world AI misbehaviour incident (cited by major press and in congressional or lab discourse) | 1,500 | priced against: "Emergent misalignment" (9,000) and "Model organisms of misalignment" (25,000) as far larger research programs; roughly one strong single result, crowded field (CL-6) | [Proposed 2026-10-18, from Palisade, by Claude (judge)]
also: 1,500 for a widely cited non-incident evidence result on AI capabilities (by CL-10 analogy); annual base rate about 0.05 for a five-person public-evidence team [2026-11-12, Paradigm3, Claude (judge)]

No federal statute preempting state frontier-AI laws (SB 53, RAISE, IL SB 315) is enacted through the end of 2027 | 20,000 | priced against: "Defeat federal preemption of state AI laws in 2026" (24,000) at ≈0.83, as a one-year extension of the same fight with some value already banked by 2026 | [Proposed 2026-10-18, from Encode AI, by Claude (judge)]

California enacts mandatory independent third-party audits of frontier developers (beyond SB 53) | 10,000 | priced against: "California SB 53" (25,000) at 0.4: one substantial new provision in the state where the labs are; Illinois SB 315 already has audits from 2028, so partly redundant (CL-6); above the CL-10 cap for SB 53 copies because it is a substantive addition | [Proposed 2026-10-18, from Encode AI, by Claude (judge)]
also: 10,000, priced as the first rung of a CA ladder (audits/registration/tighter incident duties) and kept ≤ the IL SB 315 whole-law price per CL-6; independent agreement [2026-10-18, Secure AI Project, Claude (judge)]

A frontier-lab-employee open letter or collective statement at Pacing-the-Frontier scale (1,000+ signers incl. executives) on slowing or governing frontier development | 3,000 | priced against: "OpenAI safety departures and the 'right to warn' letter" (8,667) and "FLI pause letter" (7,000) at ≈0.35–0.45, because such letters are now less novel (CL-6) and their policy effect is mostly counted in law rows | [Proposed 2026-10-18, from Encode AI, by Claude (judge)]

Two or more frontier labs publicly commit (voluntarily, in a coordinated or matching way) not to undertake fully automated recursive self-improvement without stated safeguards | 15,000 | priced against: "Frontier safety frameworks adopted across labs" (15,000) as the closest voluntary cross-lab commitment; not higher because voluntary and unenforced; sign is contested (CL-11) | [Proposed 2026-10-18, from Encode AI, by Claude (judge)]

A state (California) creates a frontier-AI regulator with binding rulemaking over frontier developers' safety practices (increment over SB 53, incl. embedded risk assessments) | 20,000 | priced against: "California SB 53" (25,000) as the base it upgrades; "Federal standby authority to pause" (150,000) and "US federal licensing" (120,000) as the national versions, with a whole CA ladder (audits + regulator + emergency authority) ≈0.37 of standby because CA hosts the labs but can be preempted or routed around | [Proposed 2026-10-18, from Secure AI Project, by Claude (judge)]

A state (California) grants a government body emergency-order authority to halt or restrict frontier training or deployment (expected use folded in, CL-5) | 25,000 | priced against: "Federal standby authority to pause frontier training" (150,000) × ≈1/6; above "California SB 53" (25,000) only because the use value is inside it | [Proposed 2026-10-18, from Secure AI Project, by Claude (judge)]

Illinois SB 315 (first mandatory annual third-party audit law for frontier developers; signed 6 Jul 2026, audits from 2028) | 10,000 | priced against: "California SB 53" (25,000) × 0.4 (substantial new audit provision under CL-10, binds labs doing business in IL, but not first-in-nation and audits start 2028); above "New York RAISE Act" (8,000) | [Proposed 2026-10-18, from Secure AI Project, by Claude (judge)]

California AB 1864 (first mandatory gene-synthesis customer-screening law for providers and benchtop-synthesizer makers; signed 30 Sep 2026) | 4,000 | priced against: "New York RAISE Act" (8,000) × 0.5 and "UN Independent International Scientific Panel" (5,000); bio misuse is a minority share of AI-catastrophe value and most providers already screen voluntarily | [Proposed 2026-10-18, from Secure AI Project, by Claude (judge)]

First frontier-AI safety law signed by a Republican governor (e.g. TN, NE, UT) | 4,200 | priced against: "New York RAISE Act" (8,000) scaled for a small state (≈3,000) plus a signal of 0.04 × "AI risk concern becomes bipartisan" (30,000), which is already "Happened"; cf. Proposed "Republican lead sponsor on a federal bill" (12,000) | [Proposed 2026-10-18, from Secure AI Project, by Claude (judge)]

Weak-law ceiling event: a federal statute preempts state frontier laws while fixing duties at transparency level (signed outcome; signed negative) | −30,000 | priced against: "Federal frontier transparency law" (+50,000) and "Defeat federal preemption of state AI laws in 2026" (+24,000): the loss of the state regime's upside plus a foreclosed stronger federal law, net of the transparency duties it codifies | [Proposed 2026-10-18, from Secure AI Project, by Claude (judge)]

France's executive (President, PM or Foreign Minister, as government policy at UN/G7/EU) officially backs an international agreement to halt or prohibit superintelligence development or frontier training, by 2030 | 6,000 | priced against: "Bletchley Declaration" (8,000) and "Statement on Superintelligence" (8,000), since the likeliest yes-path is France joining a broad declaration to avoid isolation; ≈0.6% of "Plan A-style US–China pause treaty" (1,000,000) | [Proposed 2026-10-17, from Pause IA, by Claude (judge)]

A 2027 French presidential candidate polling ≥10% (or top-4) puts an international pause/prohibition treaty or x-risk-motivated frontier regulation in their official programme | 2,000 | priced against: Proposed "member of Congress becomes durable champion" (4,500) × 0.45; "AI risk concern becomes bipartisan" (30,000) × 0.07 | [Proposed 2026-10-17, from Pause IA, by Claude (judge)]

A French parliamentary report (mission d'information/OPECST) or adopted resolution names loss-of-control/extinction risk and recommends international frontier limits | 1,000 | priced against: "UN Independent International Scientific Panel on AI" (5,000) × 0.2; "International AI Safety Report" (5,333) × 0.19 | [Proposed 2026-10-17, from Pause IA, by Claude (judge)]

A French député or sénateur becomes a durable public x-risk champion (repeated statements plus tabling a text or a series of questions) | 225 per champion (before durability/dissolution discounts) | priced against: Proposed "member of Congress becomes durable champion" (4,500) × 0.10 legislator leverage (treaty policy is reserved to the French executive) × 0.5 strip for value already priced in executive rows (CL-5) | [Proposed 2026-10-17, from Pause IA, by Claude (judge)]

EU-level strengthening of frontier GPAI obligations, or EU backing for an international red-lines agreement, with France supportive | 5,000 | priced against: "EU AI Act obligations for general-purpose models plus the Code of Practice safety chapter" (20,000) × 0.25 | [Proposed 2026-10-17, from Pause IA, by Claude (judge)]

A prominent French public figure (Nobel/Fields laureate, major CEO, ex-PM or minister) newly and durably speaks out on AI x-risk | 1,000 | priced against: "Yoshua Bengio speaks out" (17,667) × 0.06; "Pope Leo XIV makes AI a signature issue" (4,000) × 0.25 | [Proposed 2026-10-17, from Pause IA, by Claude (judge)]

A junior researcher (pre-MATS level, no prior funded safety role) enters a sustained AI-safety research role by 2030 because of the grant | 140 | priced against: generic "researcher-year" (50): 2.5 pre-2030 years at full price plus 3 post-2030 years × 0.4 TAI discount × 0.7 retention, × 0.85 quality for an entrant below the marginal-MATS-graduate price point; values-neutral per CL-17 | [Proposed 2026-10-21, from ActionLens, by Claude (judge)]

A control-protocol or monitoring finding by a small outside team is documented as used (cited in a protocol, harness or paper) by a major control-evaluation team or lab (Redwood/ControlArena, UK AISI, a frontier lab) by 2030 | 125 | priced against: "Persona selection model and inoculation prompting" (5,000) × 1/40 and "Alignment auditing" (10,000) × 1/80: one used methodological result in a crowded subfield, mostly acceleration (CL-6) | [Proposed 2026-10-21, from ActionLens, by Claude (judge)]

An open-source research tool from a small grant (agent harness, formal library, benchmark) is documented as used by at least one outside AI-safety team by 2030 | 30 | priced against: Proposed "control-protocol finding documented as used by a major team" (125) × ~1/4 (any outside team rather than a major one; tooling is crowded, CL-6) and generic "researcher-year" (50) at ≈0.6 researcher-years of saved effort | [Proposed 2026-10-21, from Verified Mechanisms, by Claude (judge)]

A notable guest or public figure, on a debate or interview show, visibly and publicly revises their stated view toward concern about AI x-risk (checkable: an on-record change in stated P(doom) or position attributed to the exchange) | 400 | priced against: "Yoshua Bengio speaks out and reorients his work" (15,000) and Proposed "prominent French public figure newly and durably speaks out" (1,000) × 0.4: weaker, more reversible and less prominent than a durable public conversion; partly overlaps the show's elite-audience rows (CL-5) | [Proposed 2026-10-21, from Doom Debates, by Claude (judge)]

A peer-reviewed AI-safety paper at a main ML venue (ICLR/NeurIPS/ICML/ACL main track) produced by a junior-researcher programme, valued for its existence and readership only, excluding any later adoption or standard-setting effect (price those as separate uptake rows) | 30 (workshop paper: 8) | priced against: generic "researcher-year" (50) at ≈0.6 researcher-years of output including readership; Proposed "control-protocol finding documented as used by a major team" (125) × ≈1/4, since use is counted separately; far below "Emergent misalignment" (9,000), a whole result line | [Proposed 2026-10-21, from Apart Research, by Claude (judge)]

A viewer or listener enters sustained AI-safety advocacy or communications work (non-research: organiser, campaigner, communicator; ≥ roughly half-time for a year or more) by 2030 because of a media grant | 55 | priced against: generic "researcher-year" (50) at ≈0.4 per advocate-year (2.5 pre-2030 years at ≈20 plus 3 post-2030 years × 0.4 TAI discount × 0.7 retention), × 0.85 quality; below the Proposed "junior researcher enters a sustained AI-safety research role" (140) | [Proposed 2026-10-22, from Doom Debates (independent re-run), by Claude (judge)]

A small advanced democracy outside the G7 founds an AI Safety Institute (or equivalent) that joins the international AISI network, by 2030 | 200 | priced against: "Governments found AI Safety Institutes" (27,000): non-UK/US members average roughly 300–450 each, × ≈0.5 for the smallest and latest entrant (CL-6, CL-68) | [Proposed 2026-11-11, from Good Ancestors NZ, by Claude (judge)]

A small non-G7 state's executive champions frontier-AI safety (as stated government policy) in a middle-power, Five Eyes or UN forum, by 2030 | 500 | priced against: Proposed "France's executive officially backs an international agreement to halt…" (6,000) × 0.3 for a softer stance × (0.07 / 0.25) leverage ratio (CL-51) | [Proposed 2026-11-11, from Good Ancestors NZ, by Claude (judge)]

A small non-G7 state's executive officially backs an international halt or red-lines agreement on frontier AI, by 2030 (Upgrade over the "champions in a forum" row: increment 1,180) | 1,680 | priced against: Proposed "France's executive officially backs an international agreement to halt…" (6,000) × (0.07 / 0.25) leverage ratio (CL-51) | [Proposed 2026-11-11, from Good Ancestors NZ, by Claude (judge)]

A small non-G7 state's government AI strategy treats transformative AI as a national-security matter, by 2030 | 150 | priced against: Proposed "French parliamentary report… recommends international frontier limits" (1,000) × the leverage ratio, raised slightly for an executive document; far below "Governments found AI Safety Institutes" (27,000) | [Proposed 2026-11-11, from Good Ancestors NZ, by Claude (judge)]

CL-51 leverage factor for national executive positions of a small non-G7 advanced democracy (e.g. a Five Eyes member) | 0.07 (range 0.035–0.14) | basis: about half the bottom of CL-51's "other G7" range (0.1–0.15); two independent estimators landed at 0.07 and 0.075 | [Proposed 2026-11-11, from Good Ancestors NZ, by Claude (judge)]

Non-US factor on the Proposed advocacy/communications-entrant milestone (55) for policy staff entering safety work in a small non-US country | 0.25 | basis: between CL-71's 0.1 for non-US general audiences and 0.4, allowing for international mobility of policy staff | [Proposed 2026-11-11, from Good Ancestors NZ, by Claude (judge)]

Founder-year value for CL-36 bad-hire and breakdown charges at a new policy organisation | founders' share of the org-year value ÷ number of founders | basis: estimators used 11 and 20 for the same founders; tying it to the ledger's own org-year keeps the charge on the ledger's scale (cf. CL-89 in 2026-10-22_cascade) | [Proposed 2026-11-11, from Good Ancestors NZ, by Claude (judge)]
also: 130 for a blended senior-year (founder 170, senior researcher 80) at a six-person research organisation worth 460 a year [2026-11-12, Paradigm3, Claude (judge)]

Research output of one added researcher-year at an evidence-tracking / capabilities-science research organisation (existence and readership only; uptake priced separately) | 27–32 | basis: generic "researcher-year" (50) × about 0.6 for non-alignment work and an unidentified hire; two estimators at 32/27 and 38/35 | [Proposed 2026-11-12, from Paradigm3, by Claude (judge)]

Output per $1M of compute for evals and finetunes at a small research organisation with no stated compute plan | 100 for the first $200K, 60 for the next | basis: about half, then a third, of the researcher-year rate above; two estimators within 25% | [Proposed 2026-11-12, from Paradigm3, by Claude (judge)]

General support for an existing team at an organisation with about six months of runway, as a share of the org's average dollar | 0.5 for the first quarter-year, 0.4 for the next | basis: both estimators' rows implied about 0.5 of their own org averages | [Proposed 2026-11-12, from Paradigm3, by Claude (judge)]

Later-career value of a full-time research hire from outside the field (years after the CL-38 year; non-alignment role) | 55 per entrant | basis: Proposed "junior researcher enters a sustained AI-safety research role" (140) less the funded and following years, × 0.7 | [Proposed 2026-11-12, from Paradigm3, by Claude (judge)]

Displacement share for a restricted expansion grant below the ask at an organisation raising general support separately | 20% at a fifth of the ask, rising to about 40% at the full ask | basis: CL-34 convexity; two estimators agreed within $10K | [Proposed 2026-11-12, from Paradigm3, by Claude (judge)]

Regrants made by a small research organisation acting as a regrantor | about 45 per $1M | basis: CL-91 top-tier price (50) less overhead; estimators used 100 and 40 | [Proposed 2026-11-12, from Paradigm3, by Claude (judge)]

P(a general-news creator's first AI-risk video is made without an ad-slot buyback, after the creator has publicly moved toward concern about AI risk), media | 0.57 (range 0.40–0.75); second to fourth videos 0.27 / 0.13 / 0.07 | basis: the creator's public change of view and talks with an AI-safety channel, against the applicant's statement that advertisers avoid the topic; estimators at 0.45 and 0.6 | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]

Unique viewers per view and long-form share for one 25 to 35 minute explainer video, media | 0.8 unique viewers per view; 30% long-form (watched most of it), 70% glance | basis: AI in Context average view duration of 29% and 35% (EA Forum retrospective); both estimators agreed | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]

Lab and government AI staff, and AI-beat journalists, among returning viewers of a general-news YouTube channel, media | 0.025% and 0.005% of returning viewers | basis: between the PERCYs v4 General and Engaged defaults, applied to returning viewers only per PERCYs v4 §2; both estimators converged on this count | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]

Value factor for the second, third and fourth video of a short series on one channel, media | 0.8 / 0.7 / 0.65 of the first | basis: about 3 views per subscriber, so later videos reach partly new people; estimators at 0.75–0.8 / 0.65–0.7 / 0.6–0.65 | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]

Net career entrants per AI-risk video on a general-news channel (about 1.6M views, older audience), media/talent | 0.1 entrants at a blended price of 15 | basis: CL-26 anchor cut for a single 25-minute video and an older audience; Approved advocacy/communications and policy entrant prices; estimators at 0.1 and 0.32 | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]

A single video becomes a referenced cultural moment (CL-25 step row), media | 250 at 0.02 per video for a channel averaging about 2M views, with 50% overlap against the video's PERCYs rows | basis: about 1/8 of the IABIED bestseller entry as a cap; none of the channel's three 5M+ view videos became such a moment | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]

Visible factual debunk of a funded explainer video by a creator with a documented record of overclaiming, media/exposure | −15 at 10% per video | basis: an AI-written epistemics survey of the creator's work; CL-27 hostile-story price (−50) as the ceiling; estimators at 6% and 10% | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]
also: −5 at +1.5 to +2 points per six months for a 50K-follower channel at 3.5 times volume with no overclaiming record [2026-12-05, eltechbro, Claude (judge)]

Trust-norm row for a disclosed sponsorship-replacement grant to a news creator (harm branch of the paid-content values question), media/values | −3 at $20K, scaling at (grant/$20K)^0.7 | basis: CL-76; well below CL-27's −50 story price; disclosed creator sponsorship is ordinary practice | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]
also: −0.7 at $20K for a platform grant to an already-committed advocate's own disclosed channel; the comparator rate applies only to a paid-targeting line [2026-12-05, eltechbro, Claude (judge)]

CL-30 saturation factor on general-audience PERCYs gaps after the September 2026 agent incident, media | 0.8 | basis: one estimator's stated factor, the other conceded about 0.9 | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]

Unspent per-unit grant money left with a for-profit creator (no refund), media/money | about 5 per $20K unspent (0.3 chance of a next-year unit × 0.7 not made anyway × 0.6 of the last unit's value) | basis: CL-35; estimators at 0.4 × 0.5 and 0.4 × 0.6 | [Proposed 2026-11-28, from BiggerPicture, by Claude (judge)]

Followers gained per 1M views by a new AI-generated Instagram reels account, media | 940 per 1M views, 80% returning monthly | basis: 5,352 followers on 5.7M views in the account's first month; estimators at 15K and 24K followers a year | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Long-form share of unique viewers for an algorithm-fed reels account, media | 3% Long-form (97% Glance), 2 views per person | basis: PERCYs v4 5% default cut because one reel was 83% of views and followers per view are about 0.1%; see Proposed CL-98 | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

CL-30 conversion for humorous AI-incident reels with no audit, media | strictly on-topic third at the full rate; the other two-thirds at 0.25 of the rate, and only if raising salience without conversion counts | basis: CL-30 no-audit default; the account's largest item is adjacent rather than on-topic | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Trust-norm row for a platform paying for labelled AI-generated persuasion (harm branch of the AI-content values question), media/values | −2 per $20K of spend on that line × (spend/$20K)^0.7 | basis: CL-76; two-thirds of the Proposed −3 at $20K sponsorship-replacement comparator; estimators at −3.1 and −1.5 at $100K | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

CL-82 reversal fraction for labelled AI-generated reels, media/values | 0.5 (drive-by Glance rows go to zero in the harm branch) | basis: the harm is carried by the trust-norm row above, so further reversal would count it twice; estimators at 0.3× and −0.05× | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Lab and government AI staff, and AI-beat journalists, among returning viewers of a small EA-rooted AI-safety channel, media | 0.3% and 0.012%, gap 0.02 | basis: between the PERCYs General and Engaged defaults; compare the 0.025% / 0.005% entry above for a general-news channel; estimators at 0.3% and 0.4% | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Elite audience of a one-off documentary on a small AI-safety channel with named field interviewees, media | 50 lab and government staff and 2 journalists per about 20K views | basis: topic and interviewees only; the channel's earlier long-form videos drew 1–13K views; estimators at 50 and 80 | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Career entrants per full-time year of a solo short-form creator with a mostly non-US audience, media/talent | 0.22 entrants at 7 each | basis: CL-26/CL-90 applied to the new core; Approved advocacy, policy and research prices blended at 12.6 × 0.55 non-US; estimators at 0.27 × 7.6 and 0.30 × 6.6 | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Activation ΔP on the Proposed congressional-champion milestone (4,500) for one creator-year with no call-to-action data and a mostly non-US audience, media/policy | 5e-5 | basis: the creator's past calls to action failed; estimators at 5e-5 and 1.9e-4 | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Execution factor for a solo creator with a weak earlier full-time record and a strong recent fellowship, media | mean 0.70, collapse 12% | basis: CL-9, CL-56; the earlier self-directed years were low-output and the recent rate came inside a structured fellowship; estimators at 0.80 / 7% and 0.70 / 12% | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Continuation for a creator whose no-grant world is part-time (Proposed CL-97), media/continuation | ΔP 0.15 of a further funded full-time year after a full funded year (0.08 after six months), decay 0.8, follow-on money about $90K at a blended 25 per $1M | basis: one prior funder decline on output; estimators at 0 and 0.20 | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]
also: ΔP 0.05 / 0.06 / 0.08 at one third, 57% and all of a six-month ask, on a full scaled year worth 9.0, follow-on money at 15 per $1M [2026-12-05, eltechbro, Claude (judge)]

Format learning: a solo creator's published conversion comparison is used by other creators or funders, media/uptake | 0.4 per creator-year | basis: Approved "built on by a non-major team" (5) × 0.5 × 0.25, plus citations, × 0.6 | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]

Banked money beyond a solo creator's plan year, media/money | half the last funded tranche's rate, with about a quarter displacing later asks | basis: CL-35; estimators at 0.6 and 0.5 | [Proposed 2026-11-28, from AHappierWorld, by Claude (judge)]
also: half the labour tranche's rate (48 per $1M) when the leftover is a refundable deposit and contingency that would go to the strongest line [2026-12-05, eltechbro, Claude (judge)]

Growth tail: a Spanish-language AI-risk short-video channel passes 500K followers within two years (one event row, per Proposed CL-99), media | 45; base rate 0.10 from 52K followers; ΔP about 0.012 per +17K grant-caused followers; 25% overlap against the continuation row | basis: the ledger's own per-follower value (about 2.4e-4) halved for scale × 500K, less two years of follow-on money and founder time; far below the CL-25 cap of 1/8 of "Pope Leo XIV makes AI a signature issue" (4,000); estimators at 0 and 220 | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

Elasticity of followers and views to posting volume for a short-form channel scaling output 2 to 3 times, media | 0.45 (range 0.3–0.7) | basis: views per video fall as volume rises; see Proposed CL-100; estimators implied about 0.3 and 0.8 | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

US-resident share for a US-based Spanish-language short-video creator with no geography data, media | 25% (range 10–45%), CL-71 factor 0.325 | basis: estimators at 20% and 25%; local distribution for a US-based account | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

Unique returning share of platform followers summed across three platforms, media | 0.8 unique × 0.7 returning monthly | basis: the Proposed 80% returning entry for a new reels account, cut for an older account | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

Long-form share of non-follower feed uniques when followers are rowed separately, media | 2%, at 2.5 views per person | basis: Proposed CL-98; followers per view about 0.4% and no item over a quarter of views; estimators at 1% and 2% | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

Paid ad test aimed at policy professionals by a small creator, media | about 4,000 rung-10 Glance uniques per $1K; no rung-3,000 row beyond a token without evidence | basis: PERCYs v4 §2 and §3; estimators at 0.05 and 0.40 for $3K | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

A scriptwriter or editor contractor enters safety communications elsewhere, talent | P 0.02 per six-month contract × Approved advocacy entrant (9) × 0.7 | basis: the Approved entrant notes (CL-5); estimators at 0.06 and at most 0.02 | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

Founder-time charge for a part-time founder employed at a safety organisation, charge | added FTE-years × 25 per communications-year × 0.3 | basis: CL-89 (2026-10-22_cascade); estimators at 0.3 and 0.4 on the last factor | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

CL-64 row for an in-plan studio lease taken by a part-time founder, charge | P 0.08 × a tenth of a senior-team year (20) | basis: CL-64's 5% at a fifth of a budget-year of excess; estimators at 0 and 0.15 | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

Hostile story naming the funder for a non-edgy foreign-language persuasion channel already backed by another disclosed funder, exposure | −40 at +0.4 to +0.75 points on a 1% base | basis: CL-27 (−50); estimators at −15 and −40 | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

Execution factor for a creator with a completed earlier scale-up, media | 0.75 mean / 8% collapse for short-form; 0.6 / 15% for an untried long-form format | basis: CL-9, CL-56; compare the Proposed 0.70 / 12% for a weak record | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

CL-93 runway rate for a small creator channel, money | the labour-inclusive org average (here 150 per $1M) | basis: estimators implied about 23 and 400 | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]

No-grant mixture for an outside accelerator award that may have ended, media | 0.35 that the summer accelerator money has ended and is partly self-funded, multiplying the grant's audience increment by 1.06–1.08 | basis: FutureSearch 0.28 for a renewal of at least $20K; cheap contractors and a salaried founder | [Proposed 2026-12-05, from eltechbro, by Claude (judge)]
