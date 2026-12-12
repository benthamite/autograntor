# Autograntor bundle — 11 December 2026

This bundle holds everything needed to run the Autograntor, the multi-agent pipeline that scores AI-safety grants in utility points, where a Plan A US–China pause treaty = 1,000,000. `CHANGELOG.md` lists what has changed since 1 November 2026.

All files are exact copies of the live Project files as of 11 December 2026. Common Law version: 2026-11-10.2 + proposed through `2026-12-08_species.md`.

## Layout

```
skills/grant-adversarial-estimate-v2/SKILL.md   the pipeline: pre-pass, two estimators, critique if they diverge, judge, upkeep
claude/                                         the standard documents (the skill expects them at these paths)
  common_law_core.md       Part I + all Adopted rulings (CL-1–13, 15, 33, 62, 91) — every agent reads this
  common_law_index.md      one line per ruling CL-1–83, pointing to its topic file
  common_law_topics/       Proposed rulings CL-14–83 grouped by topic
  common_law_proposed/     Proposed rulings added after the October freeze, one file per run (README explains the rules)
  common_law.md            frozen archival original (2026-10-20.1); core.md governs where they differ
  milestones_weights.md    Canonical milestone weights
  milestones_added.md      Approved and Proposed milestones and parameters
  PERCYs_v4.md             pricing for persuasion and communication grants
  simulate.py              Monte Carlo ledger simulator (run with --help for the ledger format)
  ledger_template.csv      worked-example ledger, one row per construct the simulator supports
  mean_range.py            range-on-the-mean calculator
  fetch_manifund.py        reads a Manifund listing as data
  background/              the models behind the 21 Nov career-entry and citation prices (for reference only; agents don't read these)
```

## Running it

The skill was written for Claude with a claude.ai Project. To use it as written:

1. Upload the files under `claude/` to a Project so that they keep their paths (for example `claude/common_law_core.md`).
2. Add `SKILL.md` as a skill.
3. Ask Claude to run the Autograntor on an application.

Subagents read the standard documents with `project_read`, and the coordinator copies only the scripts into a local folder.

If you are not using a Project, put the `claude/` folder in the working directory and tell the coordinator to substitute local reads for `project_read`. In that case, subagents can be launched in the background.

The skill also uses:
- FutureSearch (at most four forecasts per grant)
- the Lightcone Commons connector, which needs its own access token and is not included. Without it, give the application text to the pre-pass directly.

Requires Python 3 with numpy for `simulate.py`.
