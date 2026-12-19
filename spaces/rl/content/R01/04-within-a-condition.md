---
title: Cover the top row
---

If the throw calls for doubling, the expected reward is 2. Otherwise it is 1. Each case has probability one half, so before we see the throw we expect half of 2 plus half of 1, or 1.5. This method works even when the groups are unequal and the group a trial lands in changes what we know about its rewards.

Suppose we pick steady with probability $1/4$ and rare with probability $3/4$. We can do this with two draws. Pick one of four rows with equal chances, then pick one of twenty columns with equal chances in that row. The top row gives {blue: steady}, which pays 1 in every column. Each of the other rows gives rare, which pays {red: 20 in the first column} and zero elsewhere.

:::figure
```fig
return svg(456, 128,
  text(63, 23, 'steady', {anchor:'end', cls:'t-blue'}),
  text(63, 89, 'rare', {anchor:'end'}),
  line(74, 36, 453, 36, 's-ghost'),
  ...Array.from({length:80}, (_, i) => {
    const row = Math.floor(i / 20), col = i % 20
    return circle(84 + 19*col, [17,57,85,113][row], 6.7,
      row === 0 ? 'blue' : col === 0 ? 'red' : 'ghost')
  }))
```
Each dot is one equally likely outcome of the two draws.
:::

Write $A$ for the action and $R$ for the resulting reward. To find $\Pr(R=20\mid A=\text{rare})$, read “the probability of receiving 20 given that the action is rare,” cover the top row. Three of the sixty remaining dots pay 20. Uncover the row and the same three dots now count against eighty. The vertical bar tells us which part of the picture to keep. Even if the dots carry unequal chances, the rule works with probability in place of counts. Divide the chance that both things happen by the chance of the condition. Here that gives $(3/80)/(60/80)=3/60$.

The chance of reaching a rare row is $3/4$. Once there, the chance of a payment is $3/60=1/20$. Multiplying gives $(3/4)(1/20)=3/80$, exactly the fraction we counted in the whole picture.

The mean under a chosen group is called a {term: conditional expectation}. If an event $C$ has positive probability, the recipe for $\mathbb E[R\mid C]$ takes the same weighted sum as before but uses probabilities within $C$.

$$\mathbb E[R\mid C]=\sum_r r\,\Pr(R=r\mid C).$$

:::line
In one line: Weight each group’s mean by its probability to restore the weight of each outcome in the whole picture.
:::

Multiply the conditional mean of a group by the probability of that group. Each term then contributes its reward times the chance of being in that group *and* receiving that reward. Now do this for every group. As long as the groups cover all trials with no overlap, we count each trial once. This recovers the {term: law of total expectation}. Here it gives

$$
\begin{aligned}
\mathbb E[R]
&=\Pr(A=\text{steady})\,\mathbb E[R\mid A=\text{steady}]\\
&\quad+\Pr(A=\text{rare})\,\mathbb E[R\mid A=\text{rare}]\\
&=\tfrac14\cdot1+\tfrac34\cdot1=1 .
\end{aligned}
$$

There is a choice to make about which mean to estimate. The rule that gives the probabilities of the actions is a {term: policy}. If we want the expected reward of this policy, we can pool records from its trials. If we want to know the expected reward of rare, we keep its label and average within that group. A trial of steady tells us its own reward. It leaves the rare reward for that trial unobserved.

:::try P4 answer="1" ask="What is the new mean?"
**Keep the record going.** In ten rare trials the first nine pay 0 and the tenth pays 20. The next ten rare trials all pay 0. Calculate the mean of the first ten, then of all twenty. Could you update the first mean using only that mean and the two counts, without seeing its ten entries again?
:::hint
The first mean is enough to recover the first total if you know the count.
:::
:::hint
The new zeros enlarge the count and leave the total fixed.
:::
:::solution
The first ten trials have mean $20/10=2$. Their total can be recovered as $10\cdot2=20$. The next ten contribute zero, so the updated mean is $20/(10+10)=1$.
:::
:::taught
A count and a mean hold enough information to merge a record with new rewards.
:::
:::
