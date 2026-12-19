---
title: What an interval covers
---

Draw ten positions from the record of ten zeros and the new mean is always zero. If the recorded line contains a 20, the same method sometimes keeps it, sometimes loses it, and sometimes gives it two or more places. This method of drawing new lists from the existing list, with each position available again after use, is called the {term: bootstrap}. It substitutes the observed distribution for the unknown rule. A {term: percentile interval} takes a middle portion of the resulting estimates. Order the possible estimates from smallest to largest and add their probabilities as you go. For a 95% interval take the first value where the running sum reaches or passes 2.5%, then the first where it reaches or passes 97.5%.

Suppose the available rare sample has two fresh rewards, 0 and 20. Its mean is 10. There are four equally likely resamples of length two. The two mixed orders both have mean 10, and the two other lists have means 0 and 20. So 0 has one quarter of the probability, 10 has one half, and 20 has one quarter. The percentile interval is $[0,20]$. For the ten zeros it would be $[0,0]$. That interval misses the true mean of 1 whenever the ten-zero record occurs, already nearly 60% of the time.

A {term: confidence interval} with 95% coverage comes from a procedure whose intervals contain the fixed true quantity in at least 95% of repetitions under the stated model. For this meaning, think of holding the true mean still and making a new interval from each fresh sample. An interval we have already computed either covers the mean or it fails to cover it. A bootstrap percentile interval aims at this coverage approximately. Its endpoints can be precise numbers even when the approximation fails.

We can build a valid procedure for the rare action if we know its only possible rewards are 0 and 20 and the trials are independent, but we do not know the probability $p$ of 20. Ten zeros have chance $(1-p)^{10}$. If $p$ is greater than $1-0.05^{1/10}$, this chance is less than 5%. Report $[0,20(1-0.05^{1/10})]$, or about $[0,5.18]$, after ten zeros. Report $[0,20]$ if a payment appears. The only way to miss is to have a sufficiently large $p$ and see ten zeros anyway. This covers the mean $20p$ at least 95% of the time. It is wide enough to leave the comparison with steady open. The estimated {term: effect size}, the difference rare minus steady, is $-1$ on the observed record. Subtract 1 from both exact interval endpoints and the interval for the difference includes zero.

When the trials are dependent, we also need to change what the bootstrap draws. Suppose a run begins with a single rare draw that gets copied into ten entries. We observe two independent runs with run means 0 and 20. Resample *runs* and average the two resampled run means. The calculation with four resamples applies again. It estimates variation across fresh sets of two runs, including the perfect dependence inside each run.

:::try P9
**Change the resampling unit.** For these two runs, compare a bootstrap that resamples twenty individual entries with one that resamples two whole runs. Both use the same twenty rewards. Under the distribution represented in the record, what is the variance of a single resampled reward? Use that to compute the variance of each resampled mean.
:::hint
Either procedure draws values of 0 and 20 with equal probability, but it averages different numbers of independent draws.
:::
:::hint
Each draw differs from 10 by 10, giving a square of 100. Divide by the count of draws for each procedure.
:::
:::solution
The single-draw variance is $100$. Resampling twenty entries independently gives variance $100/20=5$. Resampling two whole runs gives variance $100/2=50$. The runs are equal in size, so the pooled mean equals the mean of their run means. Under the real rare law the variance across samples of two independent runs is $19/2=9.5$, so the run bootstrap targets the right source of variation and still estimates it poorly from two runs.
:::
:::taught
The unit you resample specifies which repetitions your interval is meant to represent.
:::
:::
