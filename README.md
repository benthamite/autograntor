# Autograntor

A mirror of the files Scott Alexander released with [Towards the Autograntor](https://www.lesswrong.com/posts/Sfkv6JF2ozmAkggKu/towards-the-autograntor) (LessWrong, 1 November 2026). It is arranged so Claude Code can install the skill directly.

The Autograntor is Scott's LLM pipeline for forecasting the value of AI safety grants in "utility points". A US–China pause on the lines of the AI Futures Project's Plan A is worth 1,000,000 points. It has four parts: a milestones list, a FutureSearch connector, a PERCYs (persuasion-year) module and a "Common Law" of edge-case rulings. A Claude Code skill runs it.

**This is not Scott's repository.** Everything under `upstream/`, the skill, the plugin manifest and the prompts are his work, copied unchanged from the links in his post. No license has been granted, so this repo has no LICENSE file. The converted documents in `docs/`, the marketplace manifest, the update script and this README were added here.

## Contents

| Path                                                                          | What it is                                                                                      |
|:------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------|
| `upstream/`                                                                   | Scott's four files exactly as downloaded, with `SHA256SUMS`                                     |
| `skills/grant-adversarial-estimate-v2/SKILL.md`, `.claude-plugin/plugin.json` | The skill and plugin manifest, unpacked unchanged from `upstream/autograntor_skill.zip`         |
| `.claude-plugin/marketplace.json`                                             | Added here, so Claude Code can install the skill from this repo                                 |
| `docs/milestones.md`, `docs/milestones.csv`                                   | The 85 milestones and their point values, from the spreadsheet                                  |
| `docs/percys.md`                                                              | The PERCYs module (v3.7, compact)                                                               |
| `docs/common-law.md`                                                          | The Common Law, version 2026-10-18.2 (rulings CL-1 to CL-62)                                    |
| `prompts/`                                                                    | Scott's replication prompt, the optional FutureSearch paragraph, and the prompt he uses himself |
| `scripts/update-upstream.py`                                                  | Downloads Scott's files again and regenerates everything derived from them                      |

The files in `docs/` are generated from `upstream/`; do not edit them by hand.

## Running it

Scott's instructions, using this repo:

1. Install the skill. In Claude Code:
   ```
   /plugin marketplace add benthamite/autograntor
   /plugin install grant-adversarial-estimate-v2@autograntor
   ```
   The plugin has no version number, so Claude Code tracks this repo's commits. Run `/plugin marketplace update autograntor` to get the latest. In the Claude apps, give Claude `upstream/autograntor_skill.zip` and ask it to install the skill.
2. Start a new session with Opus 5.5 at medium effort.
3. Paste [`prompts/replication.md`](prompts/replication.md) and fill in the grant name and amounts. Attach the milestones spreadsheet, the PERCYs document, the Common Law and the grant proposal (the originals in `upstream/` or the Markdown in `docs/`).
4. If you have a FutureSearch account connected, append [`prompts/futuresearch-addition.md`](prompts/futuresearch-addition.md).

Scott asks people to send him their reports, especially unusual behavior or insane results. He also warns that using the milestones unmodified means adopting his worldview. He says the system is not set up for anything other than standard AI safety grants.

### Reference results from the post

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

## Gaps between the skill and the released files

The skill was written for Scott's own setup, so several things it relies on are missing from the release. Expect the model to work around them. The replication prompt hints at this: "You're not currently in communication with the main project".

- **No claude.ai Project.** The skill stages its documents from a claude.ai Project (`project_info`, `project_read`, `project_write`). Its instructions say to stop and ask for the Project if there is no access.
- **Files that were not released:** `simulate.py` and `ledger_template.csv` (the ledger format and Monte Carlo simulator every agent is told to run), `common_law_core.md`, `common_law_index.md`, `common_law_topics/*.md`, `common_law_proposed/`, `milestones_weights.md` and `milestones_added.md`. `PERCYs_v3.7_compact.md` corresponds to the released PERCYs document.
- **An older Common Law.** The post labels the file "Common Law 10-30-26", but the document itself is version 2026-10-18.2, with rulings CL-1 to CL-62. The skill expects a frozen file with CL-1 to CL-83, and the sample runs cite rulings up to CL-89 and Common Law 2026-10-20.1.
- **No Lightcone Commons access.** The skill can read Lightcone Commons applications, evaluator notes and interview transcripts through an access skill, which is not public.
- **A spreadsheet error.** The "% of Plan A" column on the spreadsheet's `Ranked` sheet shows `#NAME?`, because its formula refers to `#ref!`. `docs/milestones.md` takes its values from the `All entries` sheet instead.

## Updating the mirror

```
uv run scripts/update-upstream.py
git diff
```

The script downloads Scott's four files again, rewrites `upstream/SHA256SUMS`, unpacks the skill zip and regenerates `docs/`, so any change in `git diff` is a change Scott made. It needs `pandoc` and fails if the zip's contents change shape.
