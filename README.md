# Autograntor

A mirror of Scott Alexander's Autograntor, arranged so Claude Code can install the skill directly. It holds two releases:

- **The bundle of 11 December 2026** (`bundle/`), which Scott sent for this repository. It is the current version, and the one the plugin installs.
- **The files of 1 November 2026** (`upstream/`), which Scott linked from [Towards the Autograntor](https://www.lesswrong.com/posts/Sfkv6JF2ozmAkggKu/towards-the-autograntor) (LessWrong). The bundle supersedes them.

The Autograntor is Scott's LLM pipeline for forecasting the value of AI safety grants in "utility points". A US–China pause on the lines of the AI Futures Project's Plan A is worth 1,000,000 points. A grant goes through a pre-pass that fixes the facts, two independent estimators, a critique round if they diverge, and a judge. They work from a list of milestone weights, a PERCYs (persuasion-year) module, a "Common Law" of edge-case rulings and a Monte Carlo simulator.

**This is not Scott's repository.** Everything under `bundle/` and `upstream/`, and the prompts in `prompts/`, are his work, unchanged. No license has been granted, so this repo has no LICENSE file. The marketplace manifest, the update script and this README were added here.

## Contents

| Path                                                   | What it is                                                                                                                                                                 |
|:-------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `bundle/`                                              | Scott's bundle of 11 December 2026, unpacked unchanged from the zip in `upstream/`                                                                                         |
| `bundle/README.md`, `bundle/CHANGELOG.md`              | Scott's description of the bundle, and his list of changes since 1 November                                                                                                |
| `bundle/skills/grant-adversarial-estimate-v2/SKILL.md` | The skill: the pipeline's instructions                                                                                                                                     |
| `bundle/claude/`                                       | What the skill reads and runs: the Common Law (core, index, topic files, proposed rulings), the milestone weights, PERCYs v4, the simulator and two helper scripts         |
| `upstream/`                                            | The files as Scott released them, with `SHA256SUMS`: the bundle zip, and the four files linked from the post (skill, milestones spreadsheet, PERCYs v3.7, Common Law)      |
| `prompts/`                                             | Scott's prompts from the post, written for the 1 November release                                                                                                          |
| `.claude-plugin/marketplace.json`                      | Added here, so Claude Code can install the skill from this repo                                                                                                            |
| `scripts/update-upstream.py`                           | Downloads the post's files again and unpacks the bundle                                                                                                                    |

`bundle/` is unpacked from the zip; do not edit it by hand.

## Running it

Scott wrote the skill for Claude with a claude.ai Project. His instructions, from [`bundle/README.md`](bundle/README.md):

1. Upload the files under `bundle/claude/` to a Project so that they keep their paths (for example `claude/common_law_core.md`).
2. Add [`SKILL.md`](bundle/skills/grant-adversarial-estimate-v2/SKILL.md) as a skill.
3. Ask Claude to run the Autograntor on an application.

### In Claude Code

Without a Project, Scott's advice is to put the `claude/` folder in the working directory and tell the coordinator to read the standard documents locally instead of with `project_read`. With this repo:

1. Clone the repo, then install the skill in Claude Code:
   ```
   /plugin marketplace add benthamite/autograntor
   /plugin install grant-adversarial-estimate-v2@autograntor
   ```
   The plugin has no version number, so Claude Code tracks this repo's commits. Run `/plugin marketplace update autograntor` to get the latest.
2. Start Claude Code in the clone's `bundle/` folder, so that `claude/` is in the working directory. Copying `bundle/claude/` into the directory you work in does the same.
3. Ask Claude to run the Autograntor on an application, and say that there is no Project. For example:
   ```text
   There is no claude.ai Project here. The standard documents are in claude/ in the working directory: read them with local reads instead of project_read, and save there whatever the skill says to save to the Project.
   ```

One full run has been done this way, on 11 December 2026, on a Manifund listing at four grant sizes. The session worked in `bundle/` and followed `SKILL.md` as coordinator; the skill was not started through the installed plugin, which was only checked to install. The pre-pass, both estimators and the judge finished, the agreement test passed, so the critique round did not run, and the whole run took about 40 minutes. What to expect:

- **No FutureSearch.** None was connected, so the pre-pass listed the forecast questions it would have asked and the run went on without them.
- **Subagents get the skill's text from the coordinator.** They do not load the skill themselves. In that run the coordinator copied the relevant sections of `SKILL.md` into files for them to read.
- **The pre-pass did not read every always-read document.** It skipped the milestone files and some proposed rulings, saying it did not need them.
- **The simulator ignores the execution factor on charge rows**, although the skill says overlap rows carry it. One estimator and the judge scaled those rows by hand; the other estimator did not.
- **The last step was left out on purpose.** The skill adds new Proposed rulings and milestones to `bundle/claude/`. The run listed them in its report instead, so that Scott's files stayed unchanged.

The run records the skill saves under `bundle/` (briefs, ledgers, reports) are git-ignored, because they hold applicant information.

The skill needs:

- Python 3 with numpy, for `simulate.py`.
- Subagents on three models: a Sonnet pre-pass, an Opus estimator, and a Fable estimator and judge.
- Optionally, a connected [FutureSearch](https://futuresearch.ai/) account. The skill asks it for at most four forecasts per grant.

Scott's Lightcone Commons connector is not included. Without it, give the application text to the pre-pass directly.

Scott asks people to send him their reports, especially unusual behavior or insane results. He also warns that using the milestones unmodified means adopting his worldview. He says the system is not set up for anything other than standard AI safety grants.

## What changed since the post

[`bundle/CHANGELOG.md`](bundle/CHANGELOG.md) is Scott's full list. The main changes:

- **Money and funging.** The price of money rose from 20 to 50 points per $1M. Money that a grant displaces from other funders is now valued by funder tier (ruling CL-91). Every grant gets two values, a base value and a with-funging value, and the with-funging value is the headline.
- **PERCYs v4** replaces v3.7. The weights are the same; the structure is new.
- **Milestone prices.** Career entry is priced in three tiers by the entrant's record. Write-ups, venue acceptance and uptake by safety teams have new prices.
- **Workflow.** The skill has prepare and score modes, splits each ask into tranches to value marginal dollars, reports a range on the mean and saves a record of each run.
- **Rulings.** Eleven new Proposed rulings, CL-92 to CL-102.

Section 8 of the changelog lists known issues: duplicate ruling numbers among the October proposed files, a ruling index that stops at CL-83, and some AI-written wording and figures that have not been reviewed. It also lists what the bundle leaves out: grant reports, briefs and ledgers, the Lightcone Commons connector, the superseded v1 skill and PERCYs v3.7.

## Results reported in the post

These come from the 1 November version. The bundle prices money and persuasion differently, so do not expect its results to match them.

| Grant                                                                                                                                            |  Size | Mean | Median | P10 | P90 | P(negative) | Points per $1M |
|:-------------------------------------------------------------------------------------------------------------------------------------------------|------:|-----:|-------:|----:|----:|------------:|---------------:|
| [Apart Research](https://manifund.org/projects/apart-research-research-and-talent-acceleration)                                                  | $800K |  360 |    371 |  84 | 625 |          8% |            450 |
| [Doom Debates](https://manifund.org/projects/doom-debates---podcast--debate-show-to-help-ai-x-risk-discourse-go-mainstream) (high-effort re-run) | $200K |   72 |     60 |  −7 | 154 |         12% |            359 |

An earlier medium-effort Doom Debates run gave a mean of 67, median 49, P10 −15 and P90 169. Scott places grants on this scale:

| Cost per point | Scott's reading                                |
|:---------------|:-----------------------------------------------|
| $1–2K          | the best project he tested                     |
| $2–5K          | excellent; most grantmakers were happy to fund |
| $5–10K         | decent; some grantmakers funded it             |
| $10–20K        | taken seriously but mostly not funded          |
| above $20K     | not treated as a serious contender             |

According to Scott, a typical high-effort run takes 20–60 minutes. It costs about $20 in API credit, or about 30% of a Claude Max five-hour limit.

## The 1 November release

`upstream/` keeps the four files linked from the post. The skill of that date cannot run as written, because it relies on files that were not released with it: the simulator, the split Common Law and the milestone files. The bundle has all of them, in their current versions. Tag [`0.1.0`](https://github.com/benthamite/autograntor/tree/0.1.0) of this repo has that release, with Markdown versions of its documents.

`prompts/` has Scott's replication prompt from the post, his optional FutureSearch paragraph and the prompt he uses himself. They were written for the 1 November release. The replication prompt tells the model to assume that nobody else would fund the grant and not to worry about the replacement value of money. That conflicts with the bundle's funging rules, and the skill gives the user's prompt priority over the Common Law. The bundle's skill also has its own FutureSearch rules.

## Updating the mirror

```
uv run scripts/update-upstream.py
git status
git diff
```

The script downloads the four files linked from the post, rewrites `upstream/SHA256SUMS` and unpacks the bundle zip into `bundle/`, so any change it produces is a change Scott made. The bundle is not hosted anywhere. When Scott sends a newer one, put its zip in `upstream/`, delete the old one, set `BUNDLE` in the script and run it.
