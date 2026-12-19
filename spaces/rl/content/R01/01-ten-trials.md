---
title: Ten trials
---

:::gate
Try these before reading if you have already worked with averages and uncertainty.

1. Two actions have the same expected reward. Can one be more likely than the other to produce a sample mean of zero? Explain how.
2. You copy each entry in a record of ten independent trials ten times. What changes about the mean and its standard error?
3. If rewards are only recorded when they are positive, what would a narrow interval calculated from those records tell you?

:::answers
1. Yes. One action can always pay 1 while the other pays 0 or 2 with equal chances. Both have expectation 1, and the second can give an all-zero record.
2. Both stay the same because the mean of the longer record equals the mean of the original record for every possible set of ten draws.
3. It can describe the mean reward among positive outcomes. The records also need to represent the zero rewards to measure the mean over all trials.
:::
:::

One choice has paid a point ten times in a row. The other has paid nothing in ten tries. You have one trial left. Which would you take?

| Choice | Payoffs in order |
| --- | --- |
| First | 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 |
| Second | 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 |

There are two questions here, and the record settles one of them. The first choice paid more. Whether it will pay more on the next trial depends on how those two lines came to be.

Take the first choice again and you’ll learn its eleventh payoff. What would the second have paid on that very trial? Even after you act, that part of the record will be blank.

Your decision governs which evidence you get to see. In {term: reinforcement learning}, a decision maker called the {term: agent} learns which choices to make by trying them. It takes an {term: action}, and the {term: environment} returns a number called the {term: reward}. The aim is to earn as much reward as possible, on average, over the decisions still to come. Here a {term: trial} consists of one action and its reward. The two lines record twenty trials in all.

The first line adds to ten. The second adds to zero. Those totals compare the lines fairly because the lines are equally long. If we keep the first line and add another ten trials to the second, the totals have different numbers of chances to grow. Divide each total by its own count to get the reward per choice. This number, the {term: sample mean}, is $10/10=1$ for the first line and $0/10=0$ for the second. A *sample* is the collection of observations that goes into the calculation.

Write $n$ for how many observations a line contains and $x_i$ for the recorded reward in position $i$. Thus $x_1$ is the first reward in the line. We can write the sum as $x_1+x_2+\cdots+x_n$, where the dots stand for all the positions in between. A capital Greek sigma gives that same instruction in less space. The number beneath it tells us where to start and the number above it tells us where to stop. A bar over $x$ marks the mean.

$$\bar x_n=\frac{1}{n}\sum_{i=1}^{n}x_i.$$

A mean of zero describes the second line exactly. How much confidence should we place in it as a forecast? Try changing a single entry and see how much turns on the number of entries we keep beside it.

:::try P1 answer="2" ask="What is the changed mean?"
**Before you turn the page.** Replace the fifth zero in the second line with 20. Which line now has the higher mean? Keep that one 20 in the second line and extend the line to twenty trials with ten more zeros. What happens to the comparison?
:::hint
Only one entry contributes to the sum of the second line.
:::
:::hint
Compare $20/10$ and $20/20$ with $10/10$.
:::
:::solution
With ten entries the changed line has mean $20/10=2$, twice the mean of the first line. With twenty entries and the same total it has mean $20/20=1$, so the two means tie. The first line keeps its mean of 1.
:::
:::taught
The per-trial comparison depends on the number of trials as well as the rewards.
:::
:::
