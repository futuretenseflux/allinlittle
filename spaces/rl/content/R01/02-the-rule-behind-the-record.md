---
title: The rule behind the record
---

A single payment of 20 would put the second choice ahead after ten trials. Ten more zeros would bring the two choices level again. One payment in ten and one in twenty describe different records. Could both records have come from the same rule?

Here is the rule used to make the records in this chapter. The first action, *steady*, pays exactly 1. For the second, *rare*, one of twenty equally likely numbers is drawn afresh on every trial. One number pays 20. The other nineteen pay 0. A {term: probability} is the chance assigned to an event by such a rule. In this case we obtain it by counting which of the equally likely numbers yield the event and dividing by twenty. The probabilities of 20 and 0 are $1/20$ and $19/20$. They add to 1 because every number leads to one reward.

Call the yet-unknown rare reward $X$. A capital letter here names a {term: random variable}, a quantity with a rule for assigning values to possible outcomes. The lower-case $x$ can name one of its possible values, or, in the record, the value we actually get. Write $\Pr(X=20)$ for the probability that $X$ equals 20. A list of the values and their probabilities is its probability {term: distribution}. Steady has a distribution too, with all the probability at 1.

The twenty numbers give us a way to average before any choice is played. Lay out the twenty payoffs that could result and divide their sum by twenty. There are nineteen zeros and one twenty, so the average is 1. We could also multiply each payoff by the fraction of numbers that lead to it. This gives the same calculation.

$$\mathbb E[X]=0\cdot\frac{19}{20}+20\cdot\frac1{20}=1.$$

Read $\mathbb E[X]$ as the {term: expectation} of $X$, or its mean under the rule. For any finite list of possible values $x$, the recipe is $\mathbb E[X]=\sum_x x\Pr(X=x)$, where the sum takes one term per possible value. Here the two actions tie on expected reward even though the ten-trial records give different answers. If you care only about the expected number of points on that last trial, either action will do. If you need at least one point for certain, only steady will do. Rare can never pay the amount of its own expectation.

If each rare trial has this rule, two trials each contribute an expectation of 1. We want to add the two contributions, but the reward we receive as a total depends on what the two trials can do together. To see whether that matters, take away the fresh draw.

:::try P2 answer="2" ask="What is the expected total of two copies?"
**Change the draw.** Draw one rare reward and pay it twice. List the possible totals and their probabilities. What is their expectation? How would the possible totals change if you drew afresh for the second reward?
:::hint
One draw paying 20 makes both rewards 20 in the first case.
:::
:::hint
A total of 20 requires one 0 and one 20. Ask which rule allows that.
:::
:::solution
With a single draw the total is 0 with probability $19/20$ and 40 with probability $1/20$. The expected total is $40/20=2$. With two fresh draws it is also possible to get exactly one 20, so 20 joins 0 and 40 as a possible total.
:::
:::taught
Two rules can agree on the chance of each reward separately and give different chances for the total.
:::
:::
