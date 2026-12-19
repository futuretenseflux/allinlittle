---
title: A mean that moves
---

The first ten rare trials leave a total of 20, which we can recover from their count of ten and their mean of 2. Ten more zeros take the mean down to 1. If rewards come one at a time, the same calculation gives us the new mean after each action.

Write $\bar x_n$ for the mean of the $n$ rewards we have seen and $x_{n+1}$ for the one that arrives next. The new total is $n\bar x_n+x_{n+1}$. Dividing by $n+1$ gives the next mean. If we write $n\bar x_n$ as $(n+1)\bar x_n-\bar x_n$, the calculation shows where the new mean goes.

$$
\begin{aligned}
\bar x_{n+1}
&=\frac{n\bar x_n+x_{n+1}}{n+1}\\
&=\bar x_n+\frac{x_{n+1}-\bar x_n}{n+1}.
\end{aligned}
$$

The new reward pulls the old mean toward itself by one share out of $n+1$. If the eleventh reward is zero, it pulls the old mean of 2 downward by $2/11$. If it pays 20, it pulls upward by $18/11$. The first observation sets the mean on its own. Before it arrives there is no mean yet.

The box below holds an editable {term: Python} program. Press *run* to give the computer its instructions and see what `print` writes. Square brackets hold a {term: list} of rewards. The equals sign in a line of Python gives the value on the right to the name on the left. In a `for` {term: loop}, the name `reward` takes one entry after another from the list, and the indented lines run for each entry. Each pass counts the entry before it divides by the count. Starting the code with `mean = 0` is harmless because that starting value disappears on the first pass.

:::python
```python
rewards = [0, 0, 20, 0]
count = 0
mean = 0.0
for reward in rewards:
    count = count + 1
    mean = mean + (reward - mean) / count
    print(count, round(mean, 3))
```
The two printed numbers are the count and the running mean, rounded to three places.
:::

The mean is 0 at the second entry, 6.667 at the third and 5 at the fourth. The program receives a list so we can read the rewards before running it. Each update needs only the count, the mean and the arriving reward, so an agent can throw away old entries if all it needs is this estimate. It can keep a separate count and mean for each action.

Across repetitions the estimate is already centered at the right value by linearity. Yet a rare trial gives 0 almost every time and pulls the estimate down. When 20 arrives it pulls a long way up. A measure of these misses has to register a large positive gap and many small negative gaps without canceling them out.

:::try P5
**Find a measure of the misses.** Take one rare draw. Subtract the true mean from each possible reward. Find the expectation of the signed gap. Now square each possible gap first and find the expectation of the squared gap. What do the two answers measure?
:::hint
The gaps are $0-1$ and $20-1$.
:::
:::hint
The gap of 19 occurs with probability $1/20$. Use that same weight for its square.
:::
:::solution
The signed gaps average to $(-1)(19/20)+19(1/20)=0$, so the signs cancel. The squares average to $1(19/20)+361(1/20)=19$. This is positive and the occasional large miss contributes $361/20$ of the 19.
:::
:::taught
Squaring gives a measure of spread in which large misses count and opposite signs cannot cancel.
:::
:::
