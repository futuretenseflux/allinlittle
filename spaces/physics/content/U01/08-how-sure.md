---
title: How sure?
---

With $N=5$ timings of ten swings we have 14.4, 14.0, 14.5, 13.8 and 14.3 seconds. What is the time of ten swings, and how much should you trust it? The best single number is the {term: mean}: add the five and divide by five, $71.0/5=14.2$ s.

How far do the readings stray from it? Subtract the mean from each to get the deviations, $+0.2$, $-0.2$, $+0.3$, $-0.4$, $+0.1$ s. They average to zero, since the mean is a balance point, so square each first: 0.04, 0.04, 0.09, 0.16 and 0.01, which add to 0.34 s². Divide by $N-1=4$, not 5, because the mean was computed from these same readings and has used up one of them, then take the square root to return to seconds: $\sqrt{0.085}=0.29$ s. This is the {term: standard deviation}, the typical miss of a single timing.

The mean is better known than any reading, because early and late starts lean both ways and partly cancel in an average. The {term: spread of the mean} is the standard deviation divided by $\sqrt N$, and for these five it is $0.29/\sqrt5=0.13$ s. The rule is stated here and checked on your readings below; why it holds waits for a later chapter on chance. Four times as many timings halve the spread.

:::python
```python
import math

timings = [14.4, 14.0, 14.5, 13.8, 14.3]    # seconds for ten swings
n = len(timings)
mean = sum(timings) / n
squares = [(t - mean) ** 2 for t in timings]
sd = math.sqrt(sum(squares) / (n - 1))
spread = sd / math.sqrt(n)
print(round(mean, 2), round(sd, 2), round(spread, 2))
print(round(mean / 10, 3), round(spread / 10, 3))
```
The block is a short program in the language Python and runs on this page; the same sums by hand give the same numbers. Replace the five numbers with your own and run it again.
:::

The first line prints 14.2, 0.29 and 0.13, and the second divides by ten to give one swing, $1.42\pm0.013$ s, where $\pm$ says the true value probably lies within one spread of the mean. How many figures belong? The spread is known to about one figure, so quote it to one, 0.01 s, and write the mean to the same decimal place: $1.42\pm0.01$ s. More digits would claim a sharpness the stopwatch lacks. The digits worth writing are the {term: significant figures}.

Do two results agree? A friend times the same string and reports $14.7\pm0.15$ s. The means differ by 0.5 s, and since each is uncertain the gap is uncertain by both, combined as the square root of the sum of squares: $\sqrt{0.13^2+0.15^2}=0.20$ s. The gap is two and a half times that. A gap of more than about twice the combined spread is probably real, so the friend's string or timing differs from yours. 

The pendulum gives a use for the spread. Dimensions gave $T\sim\sqrt{\ell/g}=0.226$ s, and the measured period divided by that is $1.42/0.226=6.3$, with an uncertainty of $0.013/0.226=0.06$. So the number is $6.3\pm0.1$ at most, consistent with $2\pi=6.28$ and not with, say, 6 or 7. Why it is $2\pi$ waits for *The oscillator*.

:::try P1
**Try it now.** Return to your five timings of ten swings. Report the period of one swing as mean $\pm$ spread of the mean, with the right number of significant figures. Then divide it by $\sqrt{\ell/g}$ for your thread's length and say whether the result is consistent with $2\pi$. Then take ten more timings and say what the rule of $\sqrt N$ predicts for the spread, and what you find.

:::hint
Compute the mean and standard deviation of the five, then divide the standard deviation by $\sqrt5$.
:::
:::hint
Divide the mean and the spread by ten to turn ten swings into one.
:::
:::hint
For fifteen timings in all, the spread of the mean should fall by $\sqrt{5/15}=0.58$ if the standard deviation holds. Your result is allowed to scatter around that.
:::
:::solution
With our five timings, the mean is 14.2 s, the standard deviation 0.29 s and the spread of the mean 0.13 s. Dividing by ten gives a period of $1.42\pm0.01$ s. The ratio to $\sqrt{0.50/9.8}=0.226$ s is $6.3\pm0.1$, consistent with $2\pi=6.28$. The main source of the scatter is reaction time at the start and the stop, which is a few tenths of a second. With three times as many timings the spread should fall by $\sqrt3=1.7$, so from 0.13 s to about 0.075 s for ten swings. A real run should give a standard deviation near 0.3 s again, since the rule assumes each timing scatters as before. To test the rule itself, compare the means of several groups of five: they should scatter by about the spread of the mean.
:::
:::taught
A mean carries a spread, the standard deviation divided by the square root of the number of readings, and two results disagree when their gap exceeds about twice their combined spread.
:::
:::
