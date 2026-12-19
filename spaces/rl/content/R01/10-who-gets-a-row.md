---
title: Who gets a row
---

Twenty entries from two independent runs can give a bootstrap variance of 5 or 50, depending on what we resample. Only the second calculation treats the ten copies in each run as sharing a single draw. To decide which calculation to use, the values alone are insufficient. We need to know how they came to be together in the record.

Give the person keeping the record a new rule. They try the rare action as before and write down a row only when it pays. The recorded mean is 20 as soon as the table has any rows. Resampling the rows can make it seem certain that the mean is 20. More trials eventually give us more rows, all eligible for the same reason. The selection rule has changed the quantity we are estimating to the mean *given that a row is kept*. This difference between what the record represents and what we want to know is {term: sampling bias}. A narrow interval for the conditional mean tells us little about the reward of the action in all trials.

One way to compare the actions is to decide in advance how many trials each receives and save every action and reward. Record which trials belong to the same run and keep runs separate when their conditions persist from trial to trial. Other changes can make the experiment fragile even with every row saved. A reward distribution with a {term: heavy tail} can give appreciable weight to very large values far beyond those seen so far. The payoff of 20 is bounded. If larger and larger payoffs were possible, the weighted squares might fail to add up to any finite variance. The argument for the standard error would then be unavailable.

Even with the bounded rare reward we can get a startling result by searching. For the mean of ten rare draws to reach 6, we need at least three payments. Subtract the chances of zero, one and two payments from 1, using the method in *The shape of an average*. That leaves about 1.15%. If we run ten independent batches and report a mean that large whenever any one reaches it, the chance rises to about 10.9%. The chance that *none* reaches it is the tenth power of the original chance of falling short. This is a {term: multiple comparisons} problem. The same concern arises in {term: sequential testing} when we inspect a growing record and stop on a surprising result. The calculations for one fixed look generally do not apply to the result of that search. To use a fixed-sample comparison, choose its end before looking or evaluate the selected action on fresh trials.

:::try P10
**Keep the evidence with the estimate.** A report gives the mean of a hundred rare rewards from ten source draws, each copied ten times. It claims a standard error of $\sqrt{19/100}$. Supply the corrected expression. Then give an unbiased estimate of the rare mean that usually misses it, and say which records must be kept if you want to check the claim.
:::hint
For the standard error, use the count of independent draws. For the second question, start with a single draw.
:::
:::solution
The standard error is $\sqrt{19/10}$ because copying leaves the mean of ten draws unchanged. One fresh reward is an unbiased estimate because its expectation is 1, yet it equals 0 with probability $19/20$ and 20 otherwise. It never equals 1. Keep every reward together with its action and source run, including trials paying zero. Record how each run began and how draws were generated. Separate row numbers alone cannot establish independence.
:::
:::taught
An estimator can be right on average while a particular estimate is far from the truth.
:::
:::

A fixed trial plan gives each choice a record. An agent choosing as it goes must decide which record to add to. Suppose it first sees steady pay 1 and rare pay 0. If it then always takes the action with the higher mean, the rare estimate stays at zero because the action is never tried again. Another rare trial can earn a reward. It can also change what the agent chooses on every trial that follows. How much is that second chance to learn worth? *The value of uncertainty* begins there.

:::ledger
### Estimate an expectation

Given action labels and rewards, estimate the expected reward per trial under the law of the chosen action. The sample mean adds the rewards and divides by their count. Linearity gives its expectation even when rewards are linked. For independent draws with common variance $\sigma^2$, its variance is $\sigma^2/n$. The running update keeps the count and moves the mean by the new gap divided by the new count.

### Keep the experiment

For `bench.samples`, the rare payoff is 20 with probability $1/20$, otherwise zero. Use ten independent source draws per batch, 10,000 batches, and seed 2026. Keep the count of empty batches and the mean of batch means. The exact mean is 1, the variance of a batch mean is 1.9, and the exact empty probability is $(19/20)^{10}$. Copy each source reward ten times and compare with its original batch. Any copied batch with a changed mean or empty status contradicts the exact prediction. A different seed can change the results of simulation, so keep it with the observations.

### Carry the sampling rule

Intervals refer to repetitions of a specified experiment. If runs are independent and trials within a run share information, resample the runs as units. Keep the effect size in reward units and the uncertainty about it beside the estimate. Ask which trials could have appeared in the record and which action was chosen before each reward became visible.
:::
