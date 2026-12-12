# Autograntor changes, 1 November to 11 December 2026

Everything below happened after 1 November 2026. File paths are as in this bundle (and in the Project, under `claude/`). "Adopted" and "Approved" mean the human user signed off; "Proposed" means an AI added it and it has not been reviewed.

## 1. Money, funging and the no-grant world (10 Nov) — Adopted

- **CL-4 money price raised from 20 to 50 utility per $1M.** Not set higher because Lightcone's bar may not be typical. Follow-on money is now charged at the supplying funder's tier price from CL-91, not one flat price.
- **CL-8 reworded (the narrow reading).** If the grant is declined, the platform does not replace its own money (CL-62), but outside funders behave toward the organisation as they really would in each world. The marginal dollar is scored given how other funders actually respond, not as if nobody replaces it.
- **New CL-91: funging and the funder price table.** Displaced money is valued per funder tier ($ per utility point):
  - Lightcone $20,000 (rarely used; Lightcone isn't modelled as funging against itself)
  - Best AI-safety funders (EAIF, AISTOF, AIRM, Macroscopic) $20,000
  - Irregular AI-safety funders (SFF, Manifund), AI welfare and s-risk funders, and known AI-safety-motivated individual donors $30,000
  - Peripheral AI-safety funders (Longview, Astralis, FLI, CSET, Astera), Coefficient Giving, and unknown or mixed donor bases $100,000
  - Smart and competent but not AI-focused funders (e.g. Gates Foundation) and general-public small donors $250,000
  - Funders that are neither smart nor competent: no value
  - At most 75% of a grant can be treated as replaced by others (an overall cap, not per funder).
  - Points gained through funging get a 20% penalty (×0.8), as a bias against making other charities do our work.
- **Two values per grant.** Every grant is reported as a *base* value (every dollar net new) and a *with-funging* value. The with-funging value is the headline used for ranking.
- Common Law core is now version **2026-11-10.2** (`common_law_core.md`). The frozen archive `common_law.md` is unchanged.

## 2. Workflow changes in the v2 skill (10–12 Nov)

`skills/grant-adversarial-estimate-v2/SKILL.md`
- **Subagents read the standard documents straight from the Project** with `project_read`; nobody copies them. Only the scripts are staged locally. This replaces the October approach of copying documents into the session.
- **Subagents must run in the foreground.** Background subagents don't get the Projects tool, so they can't read the standard documents (tested 11 Nov).
- **Prepare and score modes.** *Prepare* writes the pre-pass brief and the questions for the applicant (it can run on a batch) and launches FutureSearch forecasts. *Score* runs later from the saved brief, once answers and forecasts are in. *Full* runs both at once.
- **Tranche tables (marginal dollars).** The brief splits each organisation's ask into successive blocks in its own priority order. Grants are scored at the cumulative end of each block, all in one ledger. The judge writes `tranches.csv`, and value per dollar should fall from block to block or come with a stated reason. There is no divisibility column and no budget-edge handling, because the budget can't be predicted in advance. These tables feed a planned allocation module, which funds the best project until its marginal dollar falls below the next-best project's. That module isn't built yet.
- **Range on the mean.** The new `mean_range.py` reports how far the mean moves if the 3 to 5 most uncertain inputs are wrong. This is separate from the P10/P90 outcome risk that `simulate.py` gives.
- **`fetch_manifund.py`** reads a Manifund listing (application, donations, comments) as data, because WebFetch only gives a summary.
- **Run records are saved** to `claude/ledgers/` (A, B, judge, tranches and `run.json`), along with briefs to `claude/briefs/`, for later re-pricing and bias checks. These aren't in this bundle: see section 8.
- **Models.** We kept the two-estimator Opus–Fable debate (Opus estimator A, Fable estimator B and judge), with Fable updated to 5.2. We'll look at this again once there are many Fable 5.2 runs.
- **FutureSearch** is limited to at most four questions per grant (two for a grant with only a listing).
- **Milestones from runs.** The judge now lists every price or recurring parameter it used that isn't on the Milestones documents, and the coordinator appends these to the Proposed section of `milestones_added.md`. Values weights (CL-11 branches) and the post-2030 discount belong to the human user: runs list the ones they chose but never propose them as entries.
- **`simulate.py` fixes (10 Nov):** the `--help` text now correctly says the template is a worked example, not a blank form, and the docstring's follow-on-money row now uses the price of 50.

## 3. PERCYs v4 (12 Nov) — Adopted, replaces v3.7

`PERCYs_v4.md` (section 8 lists the changes and how to read older rulings written in v3.7 terms). The weights are unchanged; v4 changes the structure:
- One ladder replaces the quality bins, the counted classes and the named weights.
- Existing followers count for 1 year instead of 3. New followers still count for 3.
- A glance counts for 0.1 years instead of 0.5.
- A single `share` replaces cf, owned fraction, attributable share and retained share.
- The audience split is a required input, classed by person rather than by piece. Per-view constants are only a fallback.
- Overlap between grants moves to the allocation step.

## 4. Milestone prices (21–22 Nov) — Approved by the human user

In `milestones_weights.md` (Canonical):
- The generic researcher-year row is relabelled: one year from a good, employed alignment researcher is priced at **50**, about twice loaded cost.
- The single career-entry price is replaced by **three career-entry rows** by the entrant's record: no research record **29**, fellowship-level (MATS or equivalent) **61**, fully vetted **128**. These came from a Monte Carlo model (see `claude/background/`).

In the Approved section of `milestones_added.md`:
- **Write-ups, priced by author tier** (no record / fellowship-level / vetted): a pilot-level write-up 0.3 / 0.8 / 1.5; a complete unreviewed study 1.5 / 4 / 7. This replaced the earlier prices of about 1.5 and 6.
- **Venue acceptance halved:** a main-venue ML paper is 15 and a workshop paper 4 (previously Proposed at 30 and 8).
- **Uptake by a major safety team**, as a single ladder from a citation-credit model: cited 2, built on 12, documented input to a milestone-grade result or practice change 500. This replaced the earlier 125-point "documented as used" entries.
- **Uptake by teams that aren't major safety teams** (provisional): cited 0.8, built on or used 5, open-source tool used by an outside safety team 3.
- **Policy career entry** (provisional): 17 / 37 / 77 by tier, which is 0.6× the research prices. It replaces the research price × 0.75 governance factor.
- **Advocacy career entry** (provisional): 9 / 18 / 38 by tier, which is 0.3× the research prices. It replaces the earlier 55.
- **Rare big results** (provisional): a widely cited result is 1,500 and a recognised research line 1,000. Each has a definition and a base rate per person-year by researcher tier: 0.002 / 0.005 / 0.01.

Rules for re-pricing old ledgers under these prices:
- A factor on an old career price is dropped only if it represented the junior/senior distinction that the tiers now capture. Other factors, such as those for role or field, are kept.
- Write-ups are priced by what the work actually is (pilot or complete study).
- Rows defined as fixed shares of re-priced rows (harm mirrors, overlaps, continuations) scale with them.

Two principles we settled along the way:
- Replaceability is an objective question to settle by research. If new entrants mostly replace other candidates, a career entry is worth only the difference between the better and the worse person.
- Being cited is cheap. Being cited by a major team is worth a lot only if the citation changed something.

## 5. Re-pricing of past reports (21–23 Nov)

None of the following is included in this bundle: see section 8.
- **V2** re-priced the means of 483 write-ups from the 17–18 Nov batch under the new research prices.
- **V3** also re-priced policy and advocacy entrants and the big-result base rates.
- **V4** of the headline index corrects an error: the ranking had ignored money applicants already received in the 2026-Q3 Lightcone round. V4 scores only the dollars beyond those payouts.
- Known V3 issues are still open:
  - About 100 reports were never re-priced, and they float up the ranking.
  - Some negative scores come from deductions that weren't scaled.
  - A prompt rule put almost all policy and advocacy entrants in the lowest tier.
  - Small grants still have an advantage (rank correlation with grant size −0.37).

## 6. New Proposed rulings (CL-92 to CL-102) — not yet adopted

Each is in `claude/common_law_proposed/`, one file per run.
- CL-92: Execution mode for an event row that holds only the grant's own increment on a base rate (11 Nov)
- CL-93: Which dollars are lost when outside money is displaced (12 Nov)
- CL-94: Career-entry credit for full-time hires from outside the field (12 Nov)
- CL-95: Grants that replace forgone earned revenue for a unit of output (28 Nov)
- CL-96: Funging loss when displaced dollars arise only in made-anyway states (28 Nov)
- CL-97: Later full-time years for a founder whose no-grant world is part-time (28 Nov)
- CL-98: PERCYs rung for people who build up long exposure through feed-delivered short content (28 Nov)
- CL-99: Growth tail of an ongoing channel (5 Dec)
- CL-100: Audience increment for a channel that keeps running without the grant (5 Dec)
- CL-101: A self-funding founder as a funder (8 Dec)
- CL-102: Scope of the CL-30 no-audit default (8 Dec)

The next free number is CL-103.

## 7. New Proposed milestones and parameters

Five runs (11 Nov to 5 Dec) added 49 entries to the end of the Proposed section of `milestones_added.md`, plus 6 `also:` estimates under existing entries. The 8 Dec run didn't add its candidates, because no exact copy of the file was available during that run. None of these entries has been reviewed.

## 8. Known issues and what's not in this bundle

- **Duplicate ruling numbers.** CL-86, CL-87, CL-89 and CL-90 each appear in two different October files in `common_law_proposed/`, because those runs happened at the same time. Cite them by file name as well as number until they are renumbered.
- **Ruling index stops at CL-83.** `common_law_index.md` only covers CL-1 to CL-83. Later rulings are found by reading the files in `common_law_proposed/`.
- **Unreviewed wording and figures.** The tier wording for advocacy entrants and the 0.4 and 0.24 ratios in the provisional uptake prices were written by AI and haven't been reviewed.
- **Not included:**
  - Grant reports, briefs, ledgers, re-pricing results and the PERCYs v3.7→v4 re-score. These hold applicant information and past results. (Some file names under `common_law_proposed/` and some `from <grant>` tags in `milestones_added.md` still name organisations.)
  - The Lightcone Commons connector skill, which contains a personal access token.
  - The superseded v1 skill and PERCYs v3.7.
