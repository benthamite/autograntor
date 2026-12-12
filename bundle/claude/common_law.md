# Autograntor Common Law

Version: 2026-10-20.1 · Owner: the human user · Status legend: **Adopted** (approved by the human user; binding) · **Proposed** (added by an AI; provisional until the human user adopts or strikes it)

Every grant report must state the Common Law version it used.

This document is kept free of grant names, applicant details and past forecast results, so that it can be given to independent forecasters without revealing earlier answers (see "Keeping this document clean" in Part I).

---

## Part I: How to use this document

**Order of authority.** When sources conflict, follow the higher one and say so in your report:
1. The human user's instructions in the current prompt
2. Adopted rulings in this document
3. Proposed rulings in this document
4. Your own judgment

**Procedure for any judgment call about how to use the system:**
1. **Look for a precedent.** Search this document for a ruling that covers the situation. If one exists and you agree with it, apply it and cite it by number (e.g. "per CL-4").
2. **If there's no precedent:** make your own call, then add it to Part III as a **Proposed** ruling using the template below. Say in your report that you did this.
3. **If a precedent exists but you disagree:** apply it anyway for your headline numbers. Then recompute *only the rows it affects* under your alternative, and report both results and the difference, with your reasoning. Don't edit the ruling; the human user decides.
4. **If you applied a Proposed ruling,** say so in your report.

**Editing rules for AIs.** You may only append new rulings to Part III. Never change or delete Adopted rulings, Part I, or other AIs' Proposed rulings. To append: re-read the document immediately before writing (another run may have added rulings since), add yours at the end of Part III with the next free number, and write back the full document unchanged except for your addition.

**Keeping this document clean.** State every ruling generally. Never name a real grant, applicant, organisation being evaluated, person, funder or evaluator, and never record a forecast result, a parameter value taken from a specific forecast, or how a ruling changed a specific forecast's numbers. Those belong in the grant report, not here. An example is optional; if you give one, make it hypothetical, with invented round numbers.

**Ruling template (for Part III):**
```
### CL-<next number>: <short title> [Proposed <YYYY-MM-DD>, by <model>]
**Rule:** <one or two sentences, stated generally>
**Why:** <one or two sentences, without naming any grant or result>
**Example (optional):** <a hypothetical illustration with invented numbers>
```

---

## Part II: Adopted rulings

### CL-1: What a value means
**Rule:** Every entry and every grant is valued the same way, whether it is a law, a research result, a community or a shift in opinion: the counterfactual value of the thing existing, judged from 2030, including everything downstream it caused. Formally, value(X) = Σ over consequences of [weight × (P(consequence | X) − P(consequence | not X))], plus any value X has in itself. Consequences can be negative, and are signed.
**Why:** One definition across categories is what makes the scale comparable.

### CL-2: Computing credit for an outcome
**Rule:** When **forecasting** (a grant, a new project), credit for an outcome = P(outcome | cause) − P(outcome | no cause). When **judging something that has already happened** (a historical entry), credit = 1 − P(outcome | cause absent), because P(outcome | cause) = 1.
**Why:** Using the retrospective formula for a forecast hugely overstates small effects.
**Example:** A grant that raises the odds of a law from 10% to 12% gets 2% of the law's weight, not 90%.

### CL-3: No credit pie
**Rule:** Compute counterfactual credit independently for each cause. Credit does not have to sum to 100% across causes; if an outcome needed both A and B, each gets full counterfactual credit. Don't divide credit among actors (no Shapley values, no shares that must add to one). What shrinks a cause's claim is the chance the outcome would have happened anyway (CL-2), so long causal chains lose credit at each link with no separate discount.
**Why:** For a funding decision, the question is what changes if this grant is or isn't made. If full credit fails the scale-up check, the fix is CL-4, not a fractional share.

### CL-4: Charge for the resources a grant pulls in
**Rule:** If a grant's value depends on later resources it causes to be spent (follow-on donations or loans, purchase capital, the time of scarce leaders or staff), subtract what those resources would have produced elsewhere. Money: use the "$1B to grantmaker" price on the weights list, currently 20 utility per $1M (the human user may override). People: use the policy-year or researcher-year prices, or a stated multiple for unusually scarce people. Count only the resources that would not have been spent anyway, weighted by the probability they are spent.
**Why:** Without this, "no credit pie" overvalues seed and leverage grants, which get credit for outcomes paid for mostly by other people's money.
**Example (hypothetical):** A grant that raises the chance of a $10M follow-on raise by 30 points pulls in about $3M of expected follow-on money, so subtract about 60 utility.

### CL-5: Count each consequence once [Adopted; row-type clause added by the human user 2026-10-20, drafted by Claude]
**Rule:** Within one grant's accounting, never credit the same consequence twice. If a grant builds a node (a movement, program or institution), credit either the node or the downstream outcomes it produces, not both, since the node's value already includes them. Credit through the most proximate node whose probability you can actually forecast. Separate consequences can each be credited: a grant that funds an organization and also directly produces an unrelated outcome gets both. Entries in the weights table overlap and must never be summed.

**Row types.** Label every positive row in a grant ledger with one of three types:
- **Output:** something the grant produces (a report, a campaign, a channel's audience, a scenario, a body of research), valued *including* everything it causes downstream. Once a row is an Output, no other row may credit the outcomes it causes.
- **Outcome:** a final event on or priced from the weights list (a law, a treaty, a lab commitment), credited at weight × ΔP. Its ΔP covers only the routes to that event that do *not* run through an Output row in the same ledger.
- **Upgrade:** the move from one outcome state to a better one (e.g. from a transparency-level law to a licensing regime), valued at the difference between the two states' weights and credited only on top of the lower state, never alongside the higher state's full weight.

For every pair of rows that could describe the same causal path (an Output and an Outcome it may cause; two Outputs whose audiences or effects overlap, such as a flagship publication and the ongoing communication it feeds), either state in one line why they are separate or add one signed overlap row. Never leave an overlap implicit. Mutually exclusive success levels of one portfolio count as a single row for this purpose.
**Why:** The only place double-counting can enter is inside one grant's ledger. Most double counts come from an output and the outcomes it causes both being credited in full, or from two outputs that reach the same people; declaring each row's type makes those overlaps visible before they reach the total.
**Example (hypothetical):** A grant funds a policy report (Output, 300, including its effect on a bill) and is also credited with a federal law (Outcome). The law row may count only influence that doesn't pass through the report, e.g. separate briefings, or the two rows get a signed overlap line. Upgrading that law from transparency (50,000) to licensing (120,000) at +0.1 point is an Upgrade row worth 70 (70,000 × 0.001), not 120.

### CL-6: Old rows price old things
**Rule:** Historical entries value the thing at the date it existed. A new institution started now is worth what it will plausibly produce by 2030, plus later effects discounted per CL-7, using the historical entry as a comparable for scale and quality and as an upper bound. It is an upper bound partly because the field is more crowded now: a new venue or program today is partly redundant with existing ones in a way its predecessor wasn't.
**Example:** A new venue modelled on a historical one listed on the weights table is worth less than that entry, because part of its function is already served by existing venues.

### CL-7: Time horizon
**Rule:** Value a grant as it would look from 2030. Count milestones reached by 2030, plus changes in the probability of later milestones that are already evident by 2030. Discount effects expected after 2030 for the chance that transformative AI has made them moot (use the human user's stated discount if the prompt gives one). Always report the share of value that comes from post-2030 effects.

### CL-8: The no-grant world
**Rule:** If the grant is declined, assume this money is not replaced by anyone this round, and don't assume a later round rescues the project. The organization keeps its existing funds, pledges and earned revenue, and its team can keep working with those. Don't model an organization forbidden from ever raising money again.

### CL-9: Scale-up check
**Rule:** An extra dollar is not worth more than the organization's average dollar. Multiply every grant estimate up to the organization's full annual budget and list the implied probability shifts for the largest rows. If any is implausible (e.g. one year of the organization adding tens of points to the odds of a federal law), revise the estimate. Also compare with the organization's track record: past utility credited ÷ past spending.
*(How strictly to apply the first sentence, and what "average dollar" means: see CL-15.)*

### CL-10: Outcomes not on the weights list
**Rule:**
- A new state AI law that mostly copies SB 53: at most the NY RAISE Act weight, scaled down for smaller or less influential states. A law with substantial new provisions (e.g. mandatory third-party audits) may go higher, justified relative to SB 53.
- "Implementation" or "preservation" of existing laws counts only when tied to a specific, checkable event, valued as a stated fraction of that law's weight.
- Influence on AI labs: use the lab-point price (per point at OpenAI or Anthropic on a 0–100 scale, 0 = NVIDIA, 100 = Anthropic); other labs at a stated fraction.
- Anything else: name it, price it by comparison with the closest listed items, and say which ones.

### CL-11: Contested values questions go back to the human user
**Rule:** If a large share of a grant's value or downside depends on a values judgment rather than a factual one (e.g. whether hosting accelerationists at a neutral convening helps or hurts), don't silently pick an answer. Price the grant under each reasonable answer and report both as a question for the human user.

### CL-12: Other evaluators' opinions
**Rule:** Treat other evaluators' written opinions as evidence, not answers. Weigh them by the evaluator's track record and access, discount them for conflicts of interest (e.g. a board seat), and say when a large part of your estimate rests on one person's view.

### CL-13: Generic prices
**Rule:** The generic entries (PERCYs, $1B to grantmaker, researcher-year, policy-year, lab point) are marginal prices for one more unit today. Use them to price a grant's outputs and as cross-checks, never as a starting point or a ceiling for a specific organization, and never multiply them up linearly to large quantities.

### CL-15: CL-9 is a soft sanity check, measured against the organization not existing [Adopted by the human user 2026-10-16; drafted by Claude]
**Rule:** The "organization's average dollar" in CL-9 is the value of the organization's full annual program compared with the organization not existing, divided by its annual budget, on the same CL-11 mixture as the grant. It is not the grant's increment over the no-grant world divided by the budget. CL-9 is a sanity check, not a cap, and not a strong one: a grant may be valued above the organization's average dollar when the estimator says why. Legitimate reasons include: the grant buys the program's strongest lines and the average is pulled down by weaker lines it doesn't fund (tiered budgets); or the grantor judges the funded program unusually valuable compared with the rest of the organization's spending (the organization may be mistaken in not redirecting its other money to it, or may have fixed costs it can't redirect). Always report the organization's average dollar next to the grant's figure; the bigger the excess, the more specific and checkable the reason should be.
**Why:** Dividing the grant's increment by the budget mixes bases and, as a cap, forbids diminishing returns within a grant. A hard cap at the organization's average penalizes tiered budgets and wrongly assumes an organization's own spending is efficient.

### CL-33: Grants that may never be disbursed [Adopted by the human user 2026-10-17; drafted by Claude]
**Rule:** If some branches of a grant end with the money cleanly returned to the funder before it is spent (e.g. the lead decides not to proceed, a condition isn't met), drop those branches and value the grant conditional on the money leaving the pot: the headline mean, median, percentiles and per-$1M figures are all conditional on disbursement, with per-$1M computed on the dollars actually disbursed. This applies only to clean refunds. Keep, at whatever value they produce, branches where the money leaves and the program then fails, and score partial refunds per dollar actually kept. If a refund would come back too late to be re-granted at the usual bar, or would have held up other grants, charge that delay as a signed row. If the grant offer itself changes whether the gate opens (e.g. a larger offer makes the lead likelier to commit), or the worlds where the money is kept differ systematically from the others, reflect that in the conditional estimate.
**Why:** Returned money goes back to the pot and funds the next-best grant, so valuing it at zero makes an uncertain grant look like a bad one; whether to fund depends on value per dollar disbursed against the bar, which doesn't depend on the probability of disbursement.

### CL-62: Other evaluators' allocations in the same round are ignored [Adopted by the human user 2026-10-18; drafted by Claude]
**Rule:** When scoring a grant for a funding platform on which several evaluators allocate money in the same round, ignore the other evaluators' allocations to the same organisation in that round: they are absent from both the grant and the no-grant worlds. Score the grant as if this ruling directs all of the platform's money to the organisation in that round, so the question answered is whether the platform as a whole should fund it at this size. Money from outside the platform (other funders, pledges, the organisation's own fundraising) still stays in both worlds, per CL-8 and CL-43. Later rounds of the same platform are likewise left out of both worlds when the organisation survives without the grant; CL-31's grant-world continuation for a program that dies without the grant is unchanged. This supersedes CL-43's original same-round clause, CL-58 (struck) and CL-59, and limits CL-60's second clause.
**Why:** The forecast is meant as a naive estimate of whether the platform should fund the organisation at all, not of what one evaluator's slot adds on top of the others.

---

## Part III: Proposed rulings

*(AIs append here using the template in Part I.)*

### CL-14: Pending applications at other funders [Proposed 2026-10-16, by Claude]
**Rule:** An application already pending with another funder is neither a pledge (CL-8 "existing funds and pledges") nor "a later round" (CL-8 "don't assume a later round rescues the project"). Model it as an event with a stated probability in both the grant and the no-grant worlds. The probability may differ between the two worlds only for a stated reason (the grant lowers the other funder's urgency, or raises the applicant's credibility), and the difference should be small. Never treat it as secured or as zero in one world only.
**Why:** Ignoring it overstates bridge grants; counting it as secured understates them; and treating it asymmetrically (secured with the grant, absent without) is the error that actually moves estimates, because a symmetric pending application lifts both worlds and leaves the grant's increment nearly unchanged.

### CL-16: Report the spread of realised 2030 value, not of expectations [Proposed 2026-10-16, by Claude; amended by the human user 2026-10-19]
**Rule:** P10/median/P90 are quantiles of the grant's value as it will look from 2030 (CL-1, CL-7): simulate whether each outcome happens, and when it does, credit it at weight × (1 − P(it would have happened anyway)). Do not simulate noise around row expectations; that compresses the right tail. The mean must still equal the row-by-row EV. Effects that are not discrete events (opinion shifts, capacity, relationships, probability shifts of post-2030 milestones) stay in the ledger at full expected value and enter the simulation as continuous quantities with their own uncertainty; never omit an effect because it doesn't fit the event-simulation format. Rank grants by mean; treat medians, P10 and P(negative) as descriptive only.
**Why:** The human user asked for P10 and P90 over value judged in 2030; a lumpy outcome (a lab practice visibly changed, a corpus recognised) is realised at several times its expected value or at zero. The amendment keeps the event format from silently dropping effects that aren't events, and stops the skew of tail-driven grants from being read as a reason to rank them lower.

### CL-17: Scope of a CL-11 values branch [Proposed 2026-10-16, by Claude]
**Rule:** When pricing a grant under each answer to a contested values question, change only the rows whose sign or size depends on that answer, plus rows whose empirical premise is strongly correlated with it (state the correlation). Values-neutral rows (observation, evals, infrastructure, talent pipeline, charges) are identical across branches. Give the mixture weight in the headline and both branch totals.
**Why:** Attaching a general pessimism multiplier to every row turns a values question into a confidence haircut and double-counts the downside rows.

### CL-18: What counts as "post-2030" under CL-7 [Proposed 2026-10-16, by Claude]
**Rule:** The post-2030 share means value from activity that occurs after 2030 (an organization still operating in 2031+, the post-2030 portion of a tail outcome), discounted for TAI. Unit prices on the weights list (researcher-year, fellowship, lab point) are already values judged from 2030 under the stated worldview, so the downstream of a pre-2030 output is not split again into pre- and post-2030 parts and discounted a second time. Report the downstream-inclusive share as a secondary figure.
**Why:** Splitting and then discounting counts the worldview twice, and without a fixed definition the reported share moves a lot on reporting choices alone.

### CL-19: Hosted vs self-run programs at a venue or incubator [Proposed 2026-10-16, by Claude]
**Rule:** A program run by another organization and hosted at the grantee's venue gets only a venue/ops share of its counterfactual value, because it would mostly run elsewhere, worse or at higher cost (≈20% unless there is evidence otherwise). A program the grantee runs itself with the grant's money gets full counterfactual credit (CL-3) × P(it actually runs) × a first-run quality factor (≈0.7).
**Why:** Without this, venue grants either claim hosted programs in full (overcounting) or apply arbitrary "shares" to their own programs (a credit pie).

### CL-20: Grants to a project of a troubled parent or fiscal sponsor [Proposed 2026-10-16, by Claude]
**Rule:** A project with no separate legal existence shares its parent's liabilities and reputation. Price these as signed rows, never as a general haircut (CL-17): (i) liability/fungibility exposure, as the expected fraction of program value lost to the parent's obligations; (ii) an empirical incident or scandal row; and (iii) the values-laden part, such as harm to community trust norms, under CL-11. All three are usually sublinear in grant size. Note that a restricted or pay-for-service structure removes most of (i) and (ii).
**Why:** These risks are real but specific. A blanket discount hides which part is a factual risk and which is a values call for the human user.

### CL-21: Freed backstop [Proposed 2026-10-16, by Claude]
**Rule:** When a grant relieves a named party of a committed backstop, credit the expected dollars freed at the CL-4 money price × P(the backstop would have been drawn).
**Why:** This is the mirror image of CL-4. Money the grant releases elsewhere has value just as money it pulls in has cost.

### CL-22: Grants above the amount asked [Proposed 2026-10-16, by Claude]
**Rule:** When the grant exceeds the applicant's ask, price the excess as runway extension plus the applicant's lowest-ranked or most speculative initiatives, add a signed discipline/idling charge, and don't scale the ask's ledger linearly. Positive rows may hold or rise per dollar between tiers only for a named threshold (e.g. runway that covers a specific year, a fixed-cost hire). Otherwise assume diminishing returns.
**Why:** Without a rule, estimators either multiplied the ask's ledger up or guessed. Both failed CL-9.

### CL-23: Reported-but-unlisted grants and per-year survival rows [Proposed 2026-10-16, by Claude]
**Rule:** A grant another funder reportedly made, but which is missing from that funder's public list, is a pledge at a stated probability, kept the same in both worlds (as in CL-14). For an organization whose death without the grant is not imminent, use per-year "operating at scale" probabilities with partial-loss states (downsizing, not just closure). Let the no-grant path include ordinary future fundraising (CL-8), and move the probabilities only in the years the grant's banked runway actually covers.
**Why:** A single binary "survives" row overstates bridge grants to organizations that would likely limp on. Treating an unconfirmed grant as certain, or as zero, swings the no-grant world.

### CL-24: Games as an exposure class, and their borrowed streaming reach [Proposed 2026-10-17, by Claude]
**Rule:** For a video game, split owners by playtime: heavy players (>20h) as Sustained (Y=3) with Δ cut by a message-fidelity factor (≈0.4–0.6 when the argument is carried by mechanics rather than text); 1–20h as Long-form; <1h and free-demo players as Glance; never-launched owners at zero. Stream audiences are borrowed reach counted in unique viewers: full let's-play viewers ≈0.3 per copy sold (Engaged, Long-form), clip/feed viewers ≈2.5 per copy (General, Glance). Apply the fidelity cut once, to Δ; don't also lower Y or add a separate blanket backfire haircut.
**Why:** The PERCYs exposure classes don't describe deep interactive play; without a rule, estimators either treated all players as a year-long returning audience or double-discounted them.

### CL-25: Cultural-hit lump for mass media [Proposed 2026-10-17, by Claude]
**Rule:** For a game, film or similar product, add at most one step row for a cultural breakout, only at clear thresholds (e.g. ≥300k and ≥1M owners for a game; nothing at 100k), priced at no more than about 1/8 of the smallest comparable listed social-shift entry, counted once; the audience below those thresholds stays in the per-person PERCYs rows.
**Why:** CL-6 makes listed entries (IABIED bestseller, AI 2027) upper bounds and CL-5 forbids re-counting the same audience; the nearest precedent (Universal Paperclips) produced no listed milestone.

### CL-26: Talent redirected by entertainment media [Proposed 2026-10-17, by Claude]
**Rule:** Price people a piece of media moves into safety work as discrete (Poisson) events. Anchor the rate on HPMOR (~1 per 5k readers) scaled down by how explicitly the work points at the field (≈1/20–1/30 for a work that never names it), with "would have entered anyway" inside the rate. Value each at pre-2030 researcher-years (with a ramp) plus post-2030 years at the TAI discount, at the researcher-year price.
**Why:** The PERCYs pipeline rule prices communicator output, not research careers, and this row is often the largest one in a media grant, so it needs a common anchor.

### CL-27: Reputational charge for deliberately edgy products [Proposed 2026-10-17, by Claude]
**Rule:** When a funded product is deliberately provocative (e.g. shock-value or deliberately offensive content), price a signed event "a hostile piece names the funder": probability ≈3% base, plus about 1 point per $1M above the ask, ×3 if the product gets press-worthy traction; cost for a one-news-cycle story ≈ 1/140 of the OpenAI-board-crisis entry (≈ −50). Put the funder's tolerance for this exposure in a CL-11 branch rather than a general haircut.
**Why:** The story is about the funder's judgment, so its odds rise with the cheque and with the product's visibility; without a rule, estimators' prices for the same event differed by orders of magnitude.

### CL-28: Earned revenue versus follow-on grants [Proposed 2026-10-17, by Claude]
**Rule:** Product revenue the grantee earns (sales, tickets) is earned revenue under CL-8, not a CL-4 charge. Follow-on grants the grantee says it will seek are charged at the CL-4 money price, with the probability raised (≈×1.8) if the product shows traction and lowered (≈×0.7) otherwise. Grant-funded continuation after 2030 is charged inside its own row, not again in the follow-on row.
**Why:** CL-4 charges resources pulled from elsewhere; sales are not; and charging continuation twice double-counts (CL-5).

### CL-29: Leader-commitment-gated, refundable grants [Proposed 2026-10-17, by Claude]
**Rule:** When the applicant's lead has promised to decide before disbursement and return the money if not fully in, model commitment as a gate whose probability may depend on grant size (from the applicant's own statements), value the refund branch at exactly 0 (both worlds identical, no CL-4 charge, no no-grant revival difference), and report P(=0) separately from P(<0). Report per-$1M both nominal and per dollar expected to be spent, and the conditional-on-commit figures, since the grantmaker may learn the answer before money moves.
**Why:** Treating the refund branch as wasted money overstates the downside; treating commitment as certain overstates value; and the median can legitimately sit at zero.
*(Superseded in part by Adopted CL-33: the headline is now the value conditional on disbursement, and P(=0) and the unconditional figures need not be reported.)*

### CL-30: Applicant-defined reach metrics need an audit before conversion [Proposed 2026-10-17, by Claude]
**Rule:** Before converting an applicant's topical reach figure (e.g. "topic-relevant views") to PERCYs, check any single item over ~25% of the total and look for an independent audit. Convert only strictly on-topic units at the full PERCYs rate and the applicant's broader category at about one-third of it; adjacent content that does not move the AI-risk scale counts at ≤0.25. If no audit exists, assume the applicant's figure is about 3× the strict one. Apply any salience-saturation factor after major warning-shot events to general-audience Δ only, and state it.
**Why:** A single viral adjacent item can dominate an applicant's reported total, and independent audits can find the strictly on-topic figure is a small fraction of the headline; Δ per glance-view also falls once most of the audience has a handle on the issue.

### CL-31: Grant-caused continuation of a program that dies without the grant [Proposed 2026-10-17, by Claude]
**Rule:** When the no-grant world is "the program dies", credit continuation years the grant makes possible at stated per-year probabilities (CL-23 chain), valued on the same per-cohort ledger as the funded year (quality, P(run), downsides and mixture included), with a crowding decay (CL-6) and the CL-4 money charge for each year's fundraising (CL-28). A later round of the same funder is ordinary fundraising in the grant world (CL-8 forbids it only in the no-grant world), including a within-year top-up for a partial grant, credited net of the money charge. Always report the share of value from the funded year's spending; a continuation share above ~40% should trigger a re-check of the per-year probabilities.
**Why:** Without this, estimators either valued continuation years at an undiscounted gross figure or ignored partial-grant top-ups entirely; both distort the ratio between grant sizes.

### CL-32: Already-realised reputational events and founder-profile risk [Proposed 2026-10-17, by Claude]
**Rule:** A hostile story that has already run before the decision is not charged to the grant, but it raises the probability of a further story (the subject is now on reporters' lists) and the realised story's content is evidence about who a sequel would name. CL-27 prices risk from a provocative product; reputational risk from founders' or leaders' personal public profiles (e.g. past personal posts, a co-founder's public brand, an organisational conduct culture) is a separate signed row: probability set from the existing press trail (≈8–12% per grant year for a story that reaches the funder), cost ≈1/70 of the OpenAI-board-crisis entry (≈ −100), doubled in the CL-11 "brand is a harm" branch, with a separate low-probability serious-incident row (≈3% per residential cohort, ≈ −250) for programs that house young participants.
**Why:** Charging a story that has already run double-counts; applying CL-27's 3% product base to personal edginess under-prices; and a general haircut hides which part is empirical and which is a values call.

### CL-34: Funging with an intended but unsubmitted application to a repeat funder [Proposed 2026-10-18, by Claude]
**Rule:** An application the applicant says it will make to a funder that has funded it before is modelled like a pending one (CL-14): same probability in both worlds, set from the funder's history and any forecast. Unlike CL-14, the *expected award* may fall with the grant for the stated reason that the applicant writes its own ask around the remaining gap and the other funder caps on runway; the reduction should be convex in grant size (small when the grant leaves the plan visibly unfilled, approaching the other funder's usual award once the grant covers the plan year) and capped at that award. Net the reduction from the grantee's resources and credit it at the CL-4 money price (CL-21 logic). Never let the probability differ between worlds without a stated mechanism.
**Why:** Treating the unsubmitted application as zero overstates the grant; treating it as secured understates it; and a flat funging fraction misses that the applicant's ask, not the funder's taste, is what the grant changes.

### CL-35: Grant within the ask but above absorptive capacity [Proposed 2026-10-18, by Claude]
**Rule:** CL-22 applies whenever the grant plus funding received or expected after the application was written exceeds what the applicant can spend in the plan year, even if the grant is within the ask. Cap the plan-year spend increment from the applicant's own hiring-rate statements (as a distribution, not a point), treat the rest as banked runway valued at the mixture of (a) the money price for the share that displaces the applicant's ordinary next-year fundraising (CL-8) and (b) the marginal program value for the share that becomes extra next-year program, add a signed idling/discipline charge above a stated threshold, and report the uncapped figure as a sensitivity.
**Why:** An ask written before other funders decided is not the applicant's need; without a cap the top tranche inherits the first tranche's value and fails CL-9.

### CL-36: Scaling risk as signed rows [Proposed 2026-10-18, by Claude]
**Rule:** For a grant that funds a headcount jump at an organisation with a thin management record, price (i) bad hires as a Poisson count at about one per three hires beyond the first one or two already-identified candidates, each costing one to two months of a senior person-year on the organisation's own ledger, and (ii) a management-breakdown episode whose probability rises steeply (≈cubic) with the expansion relative to the current team, costing about a senior person-year. Do not add a separate per-hire management drag: the manager time an ordinary hire consumes is already inside the marginal-vs-average factor (CL-17, price once). Report the charges separately from the marginal factor so the two cannot double-count.
**Why:** Without a rule, estimators' charges varied widely and included a drag term and a "managers stretched" tier that priced the same cost twice.

### CL-37: The marginal factor for expansion grants is bounded by the non-founder average dollar [Proposed 2026-10-18, by Claude]
**Rule:** When a grant buys additional staff at an existing organisation, state the share of the organisation's value produced by its senior people and derive the average value of a non-founder dollar; the first tranche of new hires is worth at most that non-founder average (an un-bottlenecking argument can put it at the top of the range, not above it), with later tranches declining. A correlated execution factor on program rows (did the hires work) is consistent with CL-16 as a realised 2030 fact, but it must not multiply the charge rows and must not be compounded with a second dispersion on the same factor.
**Why:** This is CL-9/CL-15 applied inside the organisation; without it estimators can price the first marginal dollar above the dollars already spent on non-founders, or widen the spread with stacked multipliers.

### CL-38: Persistence of grant-funded hires at an organisation that survives without the grant [Proposed 2026-10-18, by Claude]
**Rule:** When the no-grant organisation survives and fundraises normally (CL-8), credit the next-year persistence of grant-funded hires only as a timing gain: roughly 0.1–0.2 of the plan-year increment (months ahead × retention × the share the no-grant organisation would not have hired anyway), net of a CL-4 money charge for the next-year money that pays them. CL-31 (continuation of a program that dies) does not apply.
**Why:** Crediting 30%+ of a second program-year quietly credits other funders' next-year money; crediting nothing ignores that hiring is slow.

### CL-39: Expansion grants at organisations whose marginal spend is external contractors [Proposed 2026-10-18, by Claude]
**Rule:** When the marginal dollar mostly buys lobbyists, comms firms or other contractors rather than staff, apply CL-36's bad-hire and breakdown rows to FTE hires only (state the hires per $1M), charge no CL-4 people cost on contractor spend (those contractors would otherwise work for someone else), set CL-38 persistence at the bottom of its 0.1–0.2 range, and scale exposure-type downside rows (press, integrity incidents) with the number of campaigns rather than with the marginal factor.
**Why:** CL-36/37/38 are written for headcount growth; applied literally to contractor spend they charge contractors as scarce safety people and price a bad campaign twice (as a bad hire and through the execution factor).

### CL-40: Which downside rows inherit the marginal factor [Proposed 2026-10-18, by Claude]
**Rule:** Downside rows that are consequences of the substantive work the marginal dollar does (a watered-down law anchoring a weak standard, a position softened for access, a weak federal bargain) scale with share × marginal factor, like the positive rows they follow from. Exposure rows (a hostile story, a scandal, partisan coding) scale with the grant's share of activity (or of campaigns), not with the marginal factor, because a weak campaign generates incidents at the average rate. Neither kind is multiplied by the execution factor (CL-17).
**Why:** Scaling every downside by share alone overcharges marginal dollars that produce below-average laws; scaling every downside by m undercharges incident risk from marginal campaigns.

### CL-41: Applicant-stated plan ambition raises the absorptive cap [Proposed 2026-10-18, by Claude]
**Rule:** When the applicant says in its own words that funding commitments set how aggressively it plans (rather than naming a fixed plan), raise the CL-35 absorptive cap by a stated fraction of the grant (≈0.3) instead of holding it fixed, and say so. Keep CL-35's hiring-rate cap on the FTE part of the increment.
**Why:** CL-35 assumes the plan year is fixed before the grant; an applicant that scales its contractor program to commitments can spend more of a large grant in-year, so a fixed cap banks money that would be spent.

### CL-42: Pricing a sequel story by the realised bite of the stories that already ran [Proposed 2026-10-18, by Claude]
**Rule:** When hostile coverage of the applicant has already run, use its observed effect on the outcomes the applicant works on (did a bill die, did an opposing push gain a talking point) to bound the cost of a further story: the sequel's cost is at most a few times the realised one, scaled up only for a named new audience (a hearing, a governor, a coalition partner). For an advocacy organisation in a live legislative fight the ceiling is about 1/12 of the OpenAI-board-crisis entry (≈ −600) per story; CL-32's ≈ −100 remains the price for a story that reaches only the funder.
**Why:** Without a bound, estimators priced the same event across a several-fold range; the realised stories are the only calibration available.

### CL-43: Funders outside the platform keep their independent money in the no-grant world [Proposed 2026-10-18, by Claude; amended by the human user 2026-10-18]
**Rule:** The prompt's "if I rejected it, nobody else would approve it" and CL-8's "this money is not replaced" mean that the platform's money is not replaced. Independent allocations to the same organisation from funders outside the platform (donor-adviser recommendations, pledges, other funders' rounds and applications) stay in both worlds at whatever probability they would happen anyway (CL-14/CL-34 logic). Other evaluators' allocations on the same platform are not outside money: per Adopted CL-62 they are left out of both worlds.
**Why:** Estimators read the prompt both ways; removing outside funders' independent money from the no-grant world inflates the gap the grant fills and the marginal factor.

### CL-44: Adviser-recommended, unfilled funding and funding-state blending [Proposed 2026-10-18, by Claude]
**Rule:** A donor adviser's recommendation to its clients that has not been filled is pending money (CL-14/CL-34), not a pledge and not zero. State the probability of each funding state by a stated date (e.g. the next hiring tier still unfilled; filled; the adviser's larger recommendation substantially filled), identical in both worlds unless the grant is ≥ ~20% of the recommendation. Value the grant as the blend across states, with a marginal factor per state: the unfilled-tier slice at the CL-37 non-founder bound, session-critical lines of the next tier below that, and money on top of a filled plan at the plan's weaker lines (CL-22 logic). Money that arrives before the adviser's money can still buy session-critical lines, so the filled-state factor is not the plan's weakest line.
**Why:** Policy organisations often carry large unfilled recommendations; treating them as secured zeroes the grant, treating them as absent overstates it, and a two-state blend hides the intermediate case.

### CL-45: Ladder rows for successive upgrades of one jurisdiction's law [Proposed 2026-10-18, by Claude]
**Rule:** When a jurisdiction's law can be strengthened in stages (e.g. audits → regulator → emergency authority), price each rung as its increment over the previous rung, give it a probability of being reached by 2030, and credit every rung reached. Fold the expected use of an authority into the rung that creates it (CL-5), not into a separate "use" row. Check the ladder's sum against the nearest federal entry as a stated fraction, and keep each rung at or below the price of a comparable whole law elsewhere (CL-6).
**Why:** Lump rows credit nothing for partial progress and hide where the value is; a separate use row double-counts the authority.

### CL-46: Attributing a multi-year outcome to one year's spending [Proposed 2026-10-18, by Claude]
**Rule:** When a grant funds one year of a multi-year campaign, attribute to that year the share f of the critical-path effort that falls in it (drafting, sponsor recruitment, session timing), stated per row, with the shares across the campaign's years summing to at most one. Do not attribute pro-rata by budget, do not credit the whole outcome to the funded year, and do not use a higher f for a longer-horizon outcome than for a nearer one.
**Why:** Without a stated share, one year of an advocacy organisation is credited with whole laws, which fails CL-9 when multiplied over the years it actually takes.

### CL-47: Grantee-organised candidate fundraising and electoral work [Proposed 2026-10-18, by Claude]
**Rule:** Credit relationship value from candidate fundraising only through the laws and executive actions it makes likelier (CL-5), never as a separate access row. Price partisan-coding risk as a signed exposure row (CL-40) on the "AI risk concern becomes bipartisan" entry, scaling it up only for the tranche that buys electoral or independent-expenditure capacity. Put integrity and trust-norm harm in a CL-11 branch. Where the applicant offers a restricted "no elections" account, price that option and report it to the grantmaker.
**Why:** Access double-counts with the laws; the integrity question divides evaluators and should not be silently resolved; the restricted account turns a values question into a choice.

### CL-48: c4 vs. c3 dollars [Proposed 2026-10-18, by Claude]
**Rule:** Value a restricted-type dollar (c4) by what it buys inside the grantee at that tranche's marginal factor. Do not multiply by the applicant's c3:c4 indifference ratio, and do not raise the CL-4 money price for c4 money: both measure fundraising scarcity, i.e. the replacement value of money, which the grading criterion excludes.
**Why:** Applying a 4:1 or 6:1 ratio would multiply the grant 4–6× on an argument the human user has ruled out and would fail CL-9 against the organisation's average dollar.

### CL-49: Survival of state laws against federal preemption [Proposed 2026-10-18, by Claude]
**Rule:** A state-law row's probability is for enactment; multiply by the probability the law is still substantially in force when graded in 2030. Set the loss factor by what the live federal vehicle would displace: ceiling preemption that codifies transparency-level duties costs transparency-type laws little (≈0.3) and stronger rungs (a state regulator, emergency authority) most of their value (≈0.67). Credit the grantee's anti-preemption work in its own row; do not also raise the survival factor for it.
**Why:** Pricing enactment only, or using a flat survival factor, hides that preemption bites hardest on exactly the rows that carry the most value.

### CL-50: One ledger, one budget for a paired c3/c4 organisation [Proposed 2026-10-18, by Claude]
**Rule:** When a c3 and a c4 share staff and a program, price one program ledger and divide by the joint program cost for the CL-15 average, with the budget built from a realistic hiring ramp (not the end-state run rate from day one, nor the ask). Treat the grant as buying a tranche of that joint program at the marginal factor for what the restricted dollar can fund.
**Why:** Dividing joint program value by one entity's spend inflates both the average dollar and the grant's share; using the end-state rate deflates them.

### CL-51: Leverage factors for non-US national actors [Proposed 2026-10-17, by Claude]
**Rule:** When a US-calibrated weight (a PERCYs M-row, the proposed "member of Congress champion", or a US milestone) is applied to a non-US national actor, multiply by one stated frontier-AI-governance leverage factor. The factor depends on the actor's constitutional role, not only the country:
- **National executive positions:** France or Germany ≈0.2–0.3, UK ≈0.25, EU as a bloc ≈0.4–0.5, other G7 ≈0.1–0.15.
- **Individual legislators:** in presidential or semi-presidential systems where treaty and foreign policy is reserved to the executive, ≈0.10. In parliamentary systems whose legislators shape foreign and EU policy, up to the executive factor.

Apply the factor once. Never apply it again on top of a milestone already priced as a fraction of an international entry, and strip value that flows through separately priced executive rows (CL-5).
**Why:** A single country factor either overprices individual legislators or underprices national executives.

### CL-52: Recruit-on-funding lags, dated windows and part-time roles [Proposed 2026-10-17, by Claude]
**Rule:**
- **Lag.** If funded activity starts only after recruitment, shift it by the stated lag (default 2–3 months from disbursement).
- **Dated windows.** Price rows tied to a dated window (an election, a summit) on the post-lag share of the critical-path work in that window, not the calendar share (CL-46). Don't give extra window credit to money above the ask that arrives after the window.
- **Part-time roles.** Value a 0.5-FTE relationship role at ≈0.5 of the full-time increment if it spans a dated window, ≈0.4 otherwise.

**Why:** Without a rule, estimators invent their own treatment, and rows tied to dated windows can differ by a large factor.

### CL-53: Applicant minimum-size statements with pending money [Proposed 2026-10-17, by Claude]
**Rule:** When an applicant says it will not run a project below a minimum, the no-grant world runs it if, and only if, independent pending money (at its CL-14 probability) reaches that minimum. In that state, the grant's increment is the top-up, valued with any named full-time threshold premium. Leftover money extends the activity at the post-window value, with CL-38 logic.

### CL-54: Volunteer labour in CL-15 and CL-37 comparators [Proposed 2026-10-17, by Claude]
**Rule:** For an organisation whose labour is mostly unpaid, report the average dollar on cash and on cash plus imputed volunteer labour (≈1/3 of a loaded junior salary per volunteer FTE). When a grant converts volunteer work into paid work, the CL-37 comparator is a blend of the two, with this weight on the labour-inclusive basis:
- ≈0.2 if the paid role partly does work volunteers cannot (credentialed, sustained access);
- ≈0.5 if it mostly substitutes for volunteers;
- 0 if it is a wholly different function.

**Why:** A cash-only average is flattered by free labour; a labour-only average ignores what pay buys.

### CL-55: Amendment to CL-16, pivotal vs diffuse credit for traceable rows [Proposed 2026-10-17, by Claude]
**Rule:** When a 2030 evaluator can plausibly see whether the grant was on the causal path (a named legislator the hire briefed; a campaign team it met; a report it fed), simulate pivotal worlds (large credit, rare) and diffuse worlds (small credit when the outcome occurs anyway) separately, with the pivotal share stated per row. For untraceable rows (a government position, an EU vote), keep CL-16's w × (1 − P0/P1) in every world where the outcome occurs. The means are unchanged either way.
**Why:** Literal CL-16 on frequently firing traceable rows inflates the median and upper quartiles.

### CL-56: CL-37 comparator anchored on the track record; CL-15 vs CL-37 [Proposed 2026-10-17, by Claude]
**Rule:**
1. The org value V used for the CL-37 non-founder average must be checked against the organisation's track record (CL-9). A forward per-dollar value more than ~1.5× the track-record figure needs a stated, specific reason (a new paid function, a dated window). Even then, put the cap at the top of the range, not above it.
2. CL-15's "strongest line" exception (Adopted) can lift a new hire above the CL-37 bound only for a checkable reason specific to the hire: an identified candidate with a record in that line, or an existing line the grant scales. Absent that, there is no conflict to resolve and the CL-37 bound applies.

**Why:** Otherwise estimators can agree on a mean only by pairing a cap built on an org ledger far above its track record with offsetting row choices.

### CL-57: Charges excluded from the CL-15 comparison [Proposed 2026-10-17, by Claude; marked optional]
**Rule:** When comparing the grant with the org's average dollar, report the grant figure both with and without funder-specific rows (a CL-32 story that reaches the funder) and hire-specific CL-36 rows, which have no org-level analogue. The gap to the org average should be explained after removing them.

### CL-58: [Struck by the human user 2026-10-18] Evaluator recommendations in a bill-splitting round
*Do not apply. This ruling made the headline one evaluator's recommendation stacked on the other evaluators' money in the same round, which Adopted CL-62 rejects. The number is kept so it is not reused.*

### CL-59: A later round of the same funder when the organisation survives without the grant [Proposed 2026-10-17, by Claude]
*(Superseded 2026-10-18 by Adopted CL-62: later rounds of the same platform are left out of both worlds when the organisation survives without the grant. Since the scored grant is always the platform's money, do not apply this ruling; later rounds of funders outside the platform are pending money under CL-14/CL-34.)*
**Rule:** If the no-grant organisation operates at or above about half its plan, model a later round of the same funder in both worlds (CL-14/CL-34 logic): the award shrinks as the grant fills the gap, and displaced dollars are credited at the money price. CL-8's rescue clause and CL-31's parenthetical apply only below that threshold. A reading defined as "this funder's money vs none" excludes the later round from both worlds.
**Why:** Adopted CL-8 forbids modelling an organisation that can never raise money again, and CL-31 is scoped to programs that die; asymmetric treatment inflates the marginal factor in low-funding draws.

### CL-60: CL-36 charges against an execution factor that contains a collapse state [Proposed 2026-10-17, by Claude; second clause amended by the human user 2026-10-18]
**Rule:** When the correlated execution factor includes a collapse or bus-factor state, set the CL-36 breakdown charge to zero in those worlds and set its level consistently with that state's probability. When money from outside the platform already pays the identified candidates' salaries in the no-grant world (CL-8, CL-43), CL-36's "beyond the first one or two already-identified candidates" offset is zero for grant-funded hires. Other evaluators' same-round allocations on the platform are not such money (CL-62), so candidates only they would have paid count as grant-funded and keep the offset.
**Why:** A breakdown inside a world already scored as a collapse is the same event priced twice; identified candidates are not grant-funded when other money already pays them.

### CL-61: Exposure rows for founder-gated sensitive work [Proposed 2026-10-17, by Claude]
**Rule:** Under CL-40's "or of campaigns" clause, when the applicant states that sensitive projects are a minority of its work and are bottlenecked on the founder, scale incident and exposure rows with activity^0.7 rather than linearly. Report the linear version as a sensitivity.
**Why:** Marginal hires at a founder-gated organisation add comms and recruiting capacity, not proportionally more sensitive projects; linear scaling charges every marginal dollar at the founder's incident rate.

### CL-63: Option-value grants to a well-funded organisation with no stated plan [Proposed 2026-10-19, by Claude]
**Rule:** When an applicant with more than a year of runway applies "for option value" without naming what the money buys, value the grant as the CL-35 mixture (in-year cap; banked money split between displaced fundraising at the money price and next-year program at a CL-22-diminished rate) plus at most one *ambition* row: a stated shift in the probability that the organisation's next flagship output happens, sublinear across tiers and no more than about 0.02 per 40% of annual budget, on a node priced net of the flagship's effects already carried by the organisation's continuous rows (CL-5). Never credit the flagship's existence to the grant; add at most one small reach/launch row, larger only if the applicant shows launch spend was budget-limited.
**Why:** "Money in the bank changes what we dare to do" is a real effect, but without a bound it can be claimed for any well-funded organisation, and the flagship node is easily counted again on top of the continuous rows that already contain it.
**Example (optional):** An organisation with $5M of cash and a $4M budget, whose flagship outputs are worth 6,000 net of its continuous rows, receives $2M (half a budget-year): ambition row ≤ 0.025 × 6,000 = 150, on top of the CL-35 program and money rows.

### CL-64: Distraction row for money above absorptive capacity [Proposed 2026-10-19, by Claude]
**Rule:** For money above an organisation's absorptive capacity, where the applicant has named speculative lines that evaluators judge weaker than its core work, add a signed event row "leaders are pulled into weaker projects": probability rising steeply with the excess (roughly 5% at a fifth of a budget-year of excess, rising to roughly 25% at a full budget-year or more), costing roughly a tenth of a senior-team year on the organisation's own ledger. Keep it separate from CL-22's idling charge (money that sits) and CL-36 (bad hires), and do not multiply it by the execution factor.
**Why:** CL-22 and CL-36 cover idle money and headcount jumps, but not the case evaluators most often raise for well-funded small teams: the money gets used, on the wrong thing, by the people whose time is the organisation's value.

### CL-65: Debts owed to the platform operator or to an evaluator's organisation [Proposed 2026-10-19, by Claude]
**Rule:** Money an applicant owes to the platform operator or to an evaluator's organisation reduces effective runway identically in both worlds; repayment is never credited as value; and the creditor's evaluator opinions are discounted for the conflict under CL-12. Price the conflict only as a small funder-specific exposure row (CL-32 scale, a few percent of about −100), reported with and without per CL-57.
**Why:** A receivable can be misread as a reason to fund (the creditor is repaid) or not to fund (the applicant is poorer than it looks); it is neither, and the conflict belongs in the weighting of evidence, not the ledger.

### CL-66: Displacement share when the applicant's ordinary funder is a routine patron [Proposed 2026-10-19, by Claude]
**Rule:** When an applicant's ordinary annual fundraising comes mainly from a patron or fund that has demonstrably given without regard to the applicant's cash balance, set CL-35(a)'s displaced share from the applicant's likely change in its own ask (CL-34: small while its plan is undefined or visibly unfilled, convex in grant size, approaching the usual award once runway exceeds about two years), not from runway arithmetic. State the evidence for the patron's behaviour (e.g. a recent award made while the applicant held a large balance).
**Why:** Runway arithmetic assumes funders fill gaps; a patron that funds on enthusiasm does not, so more of a grant becomes extra program than the gap-filling model implies, and this share can swing a banked-money grant's value substantially.

### CL-67: People charge for a role the losing organisation will refill [Proposed 2026-10-20, by Claude]
**Rule:** When a grant pulls a person out of a role at another safety organisation that can and probably will refill it, the CL-4 people charge is the unit price for the role's kind (researcher-year for research or communications roles; policy-year only for government roles) × (1 − P(the role is refilled within about a quarter)), default ≈0.5 for a well-funded organisation with an open hiring pipeline. Apply the refill discount once, and use the same price inside any continuation rows. Report the undiscounted charge as a sensitivity.
**Why:** Without a rule, estimators charged the same departure at prices differing by 2–4× by picking different unit prices or discounts, and the charge can decide whether a small grant clears the bar.

### CL-68: Proposed "actor newly becomes X" milestones that may already have happened [Proposed 2026-10-20, by Claude]
**Rule:** Before crediting a "newly becomes" milestone (a legislator becomes a champion, an organisation takes a position) for a class of actors, check whether some member of that class already meets it. If so, re-scope the row as "an additional actor becomes X", price it at roughly 0.4–0.6 of the original weight (the first instance carried most of the signal), and raise the base rate accordingly.
**Why:** A milestone written for the first instance overstates the headroom once the first instance has happened, and estimators otherwise credit the grant with a signal the world already sent.

### CL-69: External base rates that resolve on a looser event than the row [Proposed 2026-10-20, by Claude]
**Rule:** When an outside forecast's resolution criteria are looser than the event a row prices (e.g. "any mention in a co-signed letter" vs "an explicit organisational position"), do not transplant or discard it. Build a two-rung ladder (CL-45): the loose event at the forecast base rate with a small weight, and the strict event as an increment on top, with its own lower base rate.
**Why:** Transplanting a loose-event base rate inflates the no-grant world for the strict event; discarding it throws away the only external calibration available.

### CL-70: The no-grant baseline for a founder with a day job [Proposed 2026-10-20, by Claude]
**Rule:** When the no-grant world is a founder continuing a project part-time alongside another job, model it as about 0.1–0.2 FTE on lines that need no money, with no talent-pipeline, institutional or continuation rows beyond those that part-time work demonstrably produced already. Any existing outside grant for a related product stays in both worlds (CL-43). Report the baseline total next to the grant increment.
**Why:** Estimators' baselines for the same side project differed severalfold, which moved the grant's increment and the marginal-vs-average comparison more than any single program row.

### CL-71: Geographic leverage for non-US general audiences in PERCYs [Proposed 2026-10-20, by Claude]
**Rule:** PERCYs field rows are calibrated on US adults. For media whose audience is partly outside the US, count the US-resident share at full value and price the rest at a stated leverage factor: for general publics, about 0.1 for countries without frontier labs or a seat at frontier-AI negotiations, and up to the CL-51 executive factor for countries that have one. Apply it once, to N, and state the US-resident share and its source.
**Why:** Without a factor, foreign-language channels with mostly non-US audiences are priced as if every viewer were a US voter, which can triple the media rows.

### CL-72: Merged funding targets and applicant cash above the scored ask [Proposed 2026-10-20, by Claude]
**Rule:** When the scored application shares one funding target with a sibling application from the same organisation (so the platform cannot keep the money to the scored line), or the organisation's cash already covers the scored line's plan, value the grant as unrestricted money. Allocate it across lines by the organisation's own statements about which lines scale with extra money and which it would cut first without it, plus banked runway (CL-35). Report the value if the money were restricted to the scored line as a sensitivity, and tell the grantmaker when a restriction would change the answer.
**Why:** Valuing fungible money as if it bought the line named in the application overstates it whenever the organisation's marginal dollar goes to a different, weaker or more contested line.
**Example (optional):** An organisation holds $8M against a $3M plan for its research line and is asking separately for $7M for a communications line it calls its main effort; an extra $1M mostly expands communications or banks, so the research ledger prices only the research share.

### CL-73: A leader's conflict of interest at an evaluation organisation [Proposed 2026-10-20, by Claude]
**Rule:** When a leader of an organisation that publishes evaluations of companies' models works for, or is paid by, one of those companies, price the conflict as separate signed rows, each channel once: (i) a credibility haircut on the evaluation rows only; (ii) a public-story row scaled by the grant's share of activity (CL-40), with a one-time uptake dent on evaluation rows in story worlds only; (iii) an actual-bias row with a non-zero no-grant probability; and (iv) a small positive row for adoption of the evaluations through the conflicted role, net of overlap and not counted as independent validation. Put harm to community trust norms from funding the leader in a CL-11 branch, not in these rows. Whether the role was publicly disclosed before the decision moves (i) and (ii), not the values branch.
**Why:** Folding a conflict into one haircut double-counts some channels and drops others; adoption by the conflicted company is weak evidence of quality, so it should not raise the evaluation rows.

### CL-74: Reporting grants whose sign turns on values questions [Proposed 2026-10-20, by Claude]
**Rule:** When CL-11 branches flip the sign of a grant, report, alongside the CL-16 spread with the branches sampled, the spread with branch weights fixed and every corner total, so the human user can re-weight. Say that P(negative) with sampled branches mostly measures the chance the user's values resolve against the grant. When two values questions rest on overlapping evidence, correlate them at a stated coefficient rather than treating them as independent or identical.
**Why:** Sampling values branches as if they were outcome risk mixes a decision input with a forecast, and either independence or full correlation misstates the corners.

### CL-75: Matching pledges at organisations whose ordinary fundraising dwarfs the pledge [Proposed 2026-10-20, by Claude]
**Rule:** When an outside funder's matching pledge is small relative to the organisation's ordinary annual fundraising, set P(the grant is pivotal to unlocking the match) at about 0.1 or less, since the matching donations will arrive anyway. Value any money the grant does unlock at the grant's own marginal rate net of the CL-4 money price, never at the organisation's average dollar.
**Why:** Crediting the full match, or valuing it at the average dollar, credits the grant with money other donors were going to supply.

### CL-76: Endorsement and trust-norm rows under CL-62 grow with the cheque [Proposed 2026-10-20, by Claude]
**Rule:** Because CL-62 scores the grant as the whole platform's decision, values-branch rows for the signal a grant sends (endorsing a contested leader, harm to trust norms) grow with grant size at about G^0.7, still sublinear as CL-20 requires. State the exponent and report the flat (size-independent) version as a sensitivity.
**Why:** A flat charge treats a token grant and a programme-scale grant as the same endorsement; a linear charge treats the signal as if it were spending.

### CL-77: Comparator audits count on-topic partner content as on-topic [Proposed 2026-10-20, by Claude]
**Rule:** When an audit of a comparable program is used to set the CL-30 inflation factor, the ratio is the program's headline figure ÷ all strictly on-topic views the program reported, including on-topic pieces by mentors or partners that the program counted; only off-topic or adjacent items count as inflation. Report the stricter "program participants only" ratio as a sensitivity.
**Why:** Counting a partner's genuinely on-topic content as inflation roughly triples the implied discount and, transferred to another applicant, removes most of its attention rows on a definitional choice rather than evidence.

### CL-78: Unpaid creator pledge coalitions [Proposed 2026-10-20, by Claude]
**Rule:** A coalition of creators who sign an unpaid public pledge is an Output row for its moment value, priced below the nearest listed statement or letter (CL-6), plus a Relay row (PERCYs §4) only for the extra on-topic pieces it demonstrably causes. Never convert the signatories' combined subscriber counts to PERCYs, and treat headline audience totals of overlapping channels as an upper bound on unique reach.
**Why:** Combined follower counts overlap heavily and measure the creators' existing audiences, not what the pledge changed; converting them directly overstates such campaigns by an order of magnitude.

### CL-79: Applications that withhold their plans [Proposed 2026-10-20, by Claude]
**Rule:** When an applicant keeps its project details confidential (available only on request or under NDA), apply the CL-30 no-audit default to its reach claims, widen the execution dispersion in the CL-16 simulation, and add a signed fungibility event row if the funder cannot verify how the money is used. Do not add a separate secrecy haircut. List the withheld details as open questions, and re-score if the funder obtains them.
**Why:** Withholding detail is evidence about uncertainty, not about sign; a haircut double-counts what the no-audit default and the wider spread already price, while ignoring it lets unverifiable claims pass at face value.

### CL-80: Salience versus opinion change in mass-attention campaigns [Proposed 2026-10-20, by Claude]
**Rule:** Price a campaign whose stated goal is attention or salience through PERCYs rows with CL-30 saturation on general-audience Δ, plus small-ΔP Outcome rows on listed or Proposed entries for "activation" (champions, bills, sponsors), plus at most one Output row for the chance the campaign becomes a listed-scale moment, with one signed overlap line between the activation rows and the Output rows. Do not invent a bespoke salience milestone or unit.
**Why:** Salience matters mainly through the political actions it enables, which the weights list already prices; a large invented salience milestone lets one row dominate the ledger with no comparable on the list.

### CL-81: Unverified integrity allegations in evaluator notes, and late self-disclosure [Proposed 2026-10-20, by Claude]
**Rule:** When an evaluator alleges misconduct or an undisclosed conflict by an applicant's leader that cannot be verified from public sources, carry it at a stated probability inside the empirical exposure and consequence rows only (CL-73 structure where it is a conflict). Weight the probability per CL-12 (discount for a declared adversarial stance, credit for plausible private access), put any values-based harm in a CL-11 branch, and list verification as an open question. A conflict the leader self-discloses after evaluators raised it but before the decision counts as disclosed for CL-73 (i) and (ii), but the earlier non-disclosure remains evidence for the CL-11 trust weight and raises sequel-story probability under CL-32.
**Why:** Ignoring such an allegation discards real evidence, while treating it as fact lets one evaluator's view decide the sign; a stated probability keeps the effect visible and easy to update when the grantmaker asks one direct question.

### CL-82: Values objections to attention-maximising persuasion [Proposed 2026-10-20, by Claude]
**Rule:** A contested claim that a persuasion programme's attention-economy tactics (scripted clips, populist framing, paid amplification) are net-harmful on discourse or epistemic-commons grounds, independent of the empirical backfire and exposure rows already priced, is a CL-11 values question. In the harm branch only, reverse a stated fraction of the glance and long-form Output rows; leave Outcome, elite and owned-channel rows unchanged; state the branch weight and its correlation with any leader-integrity question (CL-74). Never apply it as a haircut on all rows.
**Why:** Evaluators can agree a campaign moves opinion and still disagree about whether moving it that way is good; folding that into empirical downside rows hides a values call that can flip the sign.

### CL-83: Restriction sensitivity that falls below the unrestricted value [Proposed 2026-10-20, by Claude]
**Rule:** Under CL-72, when the restricted-to-scored-line value is lower than the unrestricted value (because the organisation's other lines or reserves beat the scored line's last dollar), say so and tell the grantmaker a restriction would reduce value; the platform's inability to restrict is then not a cost and needs no charge.
**Why:** CL-72 is written for the case where fungibility hurts; without the converse, estimators may charge for unrestrictability even when it helps.
