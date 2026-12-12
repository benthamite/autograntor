# Replication prompt

From "Instructions for replicating/testing this" in [Towards the Autograntor](https://www.lesswrong.com/posts/Sfkv6JF2ozmAkggKu/towards-the-autograntor), copied verbatim. Scott's instructions: install the skill, start a new Opus 5.5 session at medium effort, paste this prompt and attach `upstream/autograntor_milestones.xlsx`, `upstream/autograntor_percy.docx`, `upstream/autograntor_commonlaw.docx` and the grant proposal, then fill in the two bracketed fields.

For FutureSearch calls, append [`futuresearch-addition.md`](futuresearch-addition.md).

This prompt was written for the release of 1 November 2026. It tells the model not to worry about the replacement value of money, which conflicts with the funging rules (CL-91) in the current bundle. See the [README](../README.md) for how to run the bundle.

```text
I would like your help with AI safety grantmaking, using a specific grant forecasting system. I've attached four related documents:

-  a list of utility weights for various milestones
- a description of PERCYs, a separate module of the model used for persuasion/communication grants. You don't have to consult this if you don't think it's relevant. If you do use it, use the PERCYs-to-utility conversion on the main milestones doc.
- The "Common Law" - a set of rulings that past AIs have made to resolve edge cases
- the grant proposal and any peripheral documents related to the grant.

The grant is [NAME OF GRANT]

Please forecast how much extra utility (based on the milestones doc) the grant will provide according to the grading criterion below, at the following amounts:

[AMOUNTS]

If I forgot to provide any of the documents, or to fill in the grant amounts, please remind me to do so before doing anything else. 

You should at least loosely base this on an expected value calculation of the degree to which the grant increases the probability of achieving the milestones on the list or others like them. You don't need to stick to this formula exactly, and you should feel free to invent new milestones, which you can price by common-sense comparison to the existing ones on the list, and to adjust for subjective and intuitive factors.

You may want to consider things like:

-  The organization's current budget
- The organization's past accomplishments (on its past budget)
- The organization's ability to scale
- The possibility of long-tail outcomes to affect the mean.

The grading criterion is that in the year 2030, a top AI model will try to estimate the utility of the grant. Value the grant as it would look from 2030: count milestones reached by then, plus changes in the probability of later milestones that are already evident by 2030. Discount effects expected after 2030 for the chance that transformative AI has made them moot. State the share of your estimate that comes from post-2030 effects. Please give the true expected value as best you can and do not try to predict a particular evaluator's quirks.

This is a conditional forecast. Please forecast the extra utility from approving this grant, over and above rejecting it. You can assume that, if I rejected it, nobody else would approve it and the organization would have to go without the money. You don't need to worry about the replacement value of money.

Your workflow should be:

1. Use the skill /grant-adversarial-estimate-v2 (should be available to you) of creating two subagents that each do a forecast separately and then debate it with each other. You (and the subagents) may (and are encouraged to) seek extra information about the organization from the Internet, your training data, and any other source you have access to.

2. If you run into any theoretical or practical problems with estimating impact, you should be able to find a project document, Autograntor Common Law, with past rulings on these questions. Please follow the instructions in the document for applying past rulings. You're not currently in communication with the main project, so there's no point in adding your own.

3. Decide on a mean, median, p10, and p90 outcome for the grant. Remember that the mean may (or may not) be substantially different from the median because of long-tail outcomes, and that some of these numbers (eg p10) may (or may not) be negative if the grant could have side effects.

4. Report these numbers back to me, along with a table of your expected value calculations - what milestones you used, how much you think the grant would increase the probability of each, and what other things and subjective factors you added where, as well as a summary of your assumptions, uncertainties, and overall thoughts about the process.
```
