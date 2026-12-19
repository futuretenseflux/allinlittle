---
title: The shape of an average
---

Copying ten rewards ten times leaves the mean of that line exactly where it was. Every possible line has this property, including the opening line of zeros. That line still counts as ten draws. We can now ask a more precise question about it than whether it looks unlucky. If we repeat the whole batch of ten rare trials many times, do you predict that more than half the batches pay nothing, or fewer than half? Commit to a prediction before revealing the distribution.

:::widget batches
One batch of rare rewards sits beside the distribution of means from fresh batches of that size.
:::

There is a way to answer without generating any batches. One draw misses with probability $19/20$. Requiring a second independent miss keeps $19/20$ of that probability. Requiring another keeps $19/20$ of what's left. For ten draws we get

$$\Pr(\bar X_{10}=0)=(19/20)^{10}\approx 0.5987.$$

About six batches out of ten pay nothing. So the opening rare record is close to what we should expect in one sense and far away in another. Its estimate of 0 is the most likely outcome for ten trials. The number it estimates, the expected reward of 1, is impossible for a ten-trial mean to hit. The mean can only be 0, 2, 4 and so on, because each payment adds exactly 2 to the average of ten.

We can fill out the other possibilities by counting positions. Exactly one payment can sit in any one of ten positions. Each such arrangement has probability $(1/20)(19/20)^9$, so a mean of 2 has probability ten times that, about 0.315. For two payments, count the ways of choosing two distinct positions without caring about their order, then give each arrangement the probability of two payments and eight zeros. The same procedure gives a probability for each possible mean. Together they make the {term: sampling distribution} of the mean.

Change the number of draws in the figure to twenty. A single payment can now land the mean exactly at 1. The gold line stays where it was. The possible averages have moved closer together.

Return to ten draws. More than half the rare batch means fall below 1 and the rest above it. The larger payments make up for their scarcity. If we let a computer carry out the experiment, how close will it come to the proportions we calculated?

:::try P7 answer="6000" ask="About how many empty batches out of ten thousand?"
**Predict the experiment.** Round the exact chance of an empty batch of ten to the nearest tenth. About how many out of ten thousand batches should be empty? Across the ten thousand batch means, what value should their average approach? Predict what happens to both numbers if you copy every reward ten times within its own batch.
:::hint
Each batch has its own chance of being empty. Each batch mean has expectation 1.
:::
:::hint
Duplicating the entries changes neither the total per entry nor whether some entry pays.
:::
:::solution
About 6,000 batches should be empty, using $0.6\cdot10{,}000$. The average of the batch means should be close to 1. Copying the entries preserves the mean and the empty-batch status of every batch, so both reported statistics stay exactly the same for the same source draws.
:::
:::taught
A prediction about many batches compares their frequencies and averages to quantities fixed by the rule.
:::
:::
