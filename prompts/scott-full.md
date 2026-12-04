# Scott's own prompt

The prompt Scott uses for his full setup ("The Prompt" in [Towards the Autograntor](https://www.lesswrong.com/posts/Sfkv6JF2ozmAkggKu/towards-the-autograntor)), copied verbatim. It assumes a claude.ai Project holding the standard documents and lets the model add Common Law rulings. To replicate without that Project, use [`replication.md`](replication.md) instead.

```text
I would like your help with AI safety grantmaking. In particular, I would like you to superforecast the outcome of the following grant:

[NAME OF GRANT] at [URL OF GRANT]

...measured in the utility point units defined. In the project documents folder, please find:

-  a canonical list of milestones and their utility weights. There is another file of AI-generated provisional milestones if you need more.
- a description of PERCYs, a separate module of the model used for persuasion/communication grants. You don't have to consult this if you don't think it's relevant. If you do use it, use the PERCYs-to-utility conversion on the main milestones doc.
-  The "Autograntor Common Law", previous AI and human users' decisions on how to resolve various edge cases. You don't have to consult this if you don't run into any edge cases.

Please forecast how much extra utility (based on the milestones doc) the grant will provide according to the grading criterion below, at the following amounts:

[POTENTIAL DOLLAR AMOUNTS FOR GRANT]

If I forgot to provide any of the documents, or to fill in the grant amounts, please remind me to do so before doing anything else. 

You should at least loosely base this on an expected value calculation of the degree to which the grant increases the probability of achieving the milestones on the list or others like them. You don't need to stick to this formula exactly, and you should feel free to invent new milestones, which you can price by common-sense comparison to the existing ones on the list, and to adjust for subjective and intuitive factors.

You (and the subagent forecasters) may want to consider things like:

- The organization's current budget
- The organization's past accomplishments (on its past budget)
- The organization's ability to scale
- The possibility of long-tail outcomes to affect the mean.
- The fact that the marginal dollar is rarely more valuable than the average dollar, and so your estimate should remain sensible when multiplied out to the organization's entire budget

The grading criterion is that in the year 2030, a top AI model will try to estimate the utility of the grant. Value the grant as it would look from 2030: count milestones reached by then, plus changes in the probability of later milestones that are already evident by 2030. Discount effects expected after 2030 for the chance that transformative AI has made them moot. State the share of your estimate that comes from post-2030 effects. Please give the true expected value as best you can and do not try to predict a particular evaluator's quirks.

This is a conditional forecast. Please forecast the extra utility from approving this grant, over and above rejecting it. You can assume that, if I rejected it, nobody else would approve it and the organization would have to go without the money. You don't need to worry about the replacement value of money.

Your workflow should be:

1.   Use the skill /grant-adversarial-estimate-v2 (should be available to you) of creating two subagents that each do a forecast separately and then debate it with each other. You (and the subagents) may (and are encouraged to) seek extra information about the organization from the Internet, your training data, and any other source you have access to.
2.  If you run into any theoretical or practical problems with estimating impact, you should be able to find a project document, Autograntor Common Law, with past rulings on these questions. Please follow the instructions in the document for applying past rulings or making your own.
3.  Decide on a mean, median, p10, and p90 outcome for the grant. Remember that the mean may (or may not) be substantially different from the median because of long-tail outcomes, and that some of these numbers (eg p10) may (or may not) be negative if the grant could have side effects.
4.  Report these numbers back to me, along with a table of your expected value calculations - what milestones you used, how much you think the grant would increase the probability of each, and what other things and subjective factors you added where, as well as a summary of your assumptions, uncertainties, and overall thoughts about the process. Please limit your description of the process - what each estimator believed differently, and why you chose one rather than another - to a few sentences, rather than making it an important part of the report.
5.  Report back to me on any problems with the process, which is still new and evolving - I value your input

Depending on which model you are, you may or may not have access to the AI superforecaster FutureSearch. I have generally found it to be less skilled than general frontier models at all tasks EXCEPT explicit and traditional probabilistic forecasts of simple future events. It's also slow and expensive. If you have access, you may consider using it if you run across a traditional forecasting question that seems central to your calculation. Keep in mind that it expects much slower AI progress than the grantmakers you will be assisting, and this may affect its estimates on questions that implicitly rely on AI progress speed; in questions like these, you can side with the grantmakers. Please limit yourself to at most four FutureSearch queries per grant, and report them to me in Step 4.

Thank you. Please let me know if you have any questions.
```
