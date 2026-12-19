---
title: Two rewards at once
---

Pay the same rare reward twice and the total is either 0 or 40. Its expectation is 2. If we draw twice, the possible totals are 0, 20 and 40. Each separate reward still has mean 1. Before calculating the new probabilities for the total, see how far that fact takes us on its own.

Call the first reward $X$ and the second $Y$. There are four possible pairs to account for, namely $(0,0)$, $(0,20)$, $(20,0)$ and $(20,20)$. Give each pair its probability, which may be zero. The expected total comes from multiplying the total in each pair by the probability of that pair and adding. The last pair contributes $(20+20)\Pr(X=20,Y=20)$. Both twenties carry the same weight, so we can move one into the account for $X$ and one into the account for $Y$.

:::line
In one line: Split each pair’s contribution between the two rewards, keeping the probability of the pair on both parts.
:::

The first-reward account now has a 20 from $(20,0)$ and a 20 from $(20,20)$. Both pairs belong to the event $X=20$. Their probabilities add to the full chance of that event. The first account therefore comes to $20\Pr(X=20)=\mathbb E[X]$. The second comes to $20\Pr(Y=20)=\mathbb E[Y]$. For other payoffs the same bookkeeping applies. To collect the first account, hold the first value $x$ fixed and add up its weights over all second values $y$. This gives $x\Pr(X=x)$. Do it for each possible $x$ and then collect the second account in the same way.

Multiplying a reward by a fixed number scales every contribution to its expectation by that number. Put scaling and adding together and we get {sc: linearity}.

:::law "Linearity of expectation"
For finite reward distributions and fixed numbers $a,b$,
$$\mathbb E[aX+bY]=a\mathbb E[X]+b\mathbb E[Y].$$
:::

:::move "Linearity"
*Average a sum one part at a time.* Find the expectation of each term under its own distribution, then add. The rewards can be linked, as when the second reward copies the first.
:::

With two fresh draws the actions yield a mean total of 2, the same as with two copies. We can use linearity again for each added trial. The equation for the mean of $n$ rewards has the same form as the one we use on a record, but now the terms $X_i$ are random. If every trial has mean 1, the expectation of their sum is $n$ and that of the sample mean is 1.

An {term: estimator} is a rule that turns observations into an estimate. It is {term: unbiased} if its expectation equals the quantity it is meant to estimate. The sample mean is unbiased here even if the sample consists of copies. A finer comparison must ask how those copies vary.

:::try P3 answer="1.5" ask="What mean do you expect before hearing the result?"
**Split the trials.** Use one rare draw per trial. A fair throw made separately decides whether to count its payoff twice or leave it alone. The fair throw has two equally likely results. If you hear that the throw doubled the payoff, what mean reward should you expect? If you hear that it left the payoff alone, what mean should you expect? What would you expect before hearing either result?
:::hint
Each throw leaves the distribution of the original rare draw unchanged.
:::
:::hint
If you know which result the throw gives, the multiplier is fixed.
:::
:::solution
Given doubling, the original rare payoff still has mean 1, so the reward has mean 2. Given no doubling it has mean 1. Before learning the throw, half of the probability comes from each case, so the overall mean is $(2+1)/2=1.5$.
:::
:::taught
A known outcome of one part of an experiment can turn a changing multiplier into a fixed one.
:::
:::
