---
title: What a mean can miss
---

The signed gaps of a rare reward average to zero. Their squares average to 19. This expected square of the distance from the mean is the {term: variance} of the reward. In symbols, if $\mu=\mathbb E[X]$ is the mean, its variance is $\operatorname{Var}(X)=\mathbb E[(X-\mu)^2]$. The square root of the variance is the {term: standard deviation}. Taking the root returns us to the units of the reward. The standard deviation of a rare reward is $\sqrt{19}$, about 4.36. For steady, every gap is zero.

The opening line of ten rare trials is one draw of a different quantity, the *mean of ten rewards*. We can calculate its variance by asking what happens when a whole line is drawn afresh. Assume each draw uses the same rare rule and that the draws are {term: independent}. Learning the rewards on any set of trials leaves the probabilities for the other trials unchanged. In particular, the chance of any given pair of rewards is the product of the two separate chances.

:::line
In one line: Square the sum of the gaps and use independence to show that the products between different trials average to zero.
:::

Call the gap on trial $i$ $D_i=X_i-\mu$. Its expectation is zero. The gap of the mean is $(D_1+\cdots+D_n)/n$. In the square of this expression, each $D_i^2$ enters once and each product of two different gaps enters twice. To see what happens to a product, hold the first gap at a possible value $d$. Under independence, the second gap still has mean zero, so the conditional mean of the product is $d\cdot0=0$. Averaging over the first gap gives zero in total. This step is where copies would fail. Seeing one gap would tell us the other.

By linearity the expectation of the square has contributions only from the $n$ single-trial squares. They all have expectation $\sigma^2$, where $\sigma^2$ names the common variance. Thus the variance of the sample mean is

$$\operatorname{Var}(\bar X_n)=\frac{n\sigma^2}{n^2}=\frac{\sigma^2}{n}.$$

For ten independent rare trials this is $19/10=1.9$. The standard deviation of the sample mean, its {term: standard error}, is then $\sqrt{1.9}$, about 1.38. A hundred independent rare draws give variance 0.19. Ten times as many draws cut the variance by a factor of ten. Does the falling variance mean the estimate is likely to be close to its target?

Consider a miss of a given size. An estimate at least $d$ away from its target has squared error at least $d^2$. The expected squared error therefore is at least $d^2$ times the chance of being that far away. For these independent draws that chance is at most $\sigma^2/(nd^2)$, which tends to zero for any fixed positive $d$ as $n$ grows. An estimator with this property is {term: consistent}.

:::try P6 answer="1.9" ask="What is the variance of the mean of the copied record?"
**Change one assumption.** Take ten independent rare draws. Put each result into the record ten times, so the new record has a hundred entries. Work out the mean as a function of the original ten rewards. Which variance applies to it? Give a second record of a hundred entries for which the other variance does apply.
:::hint
Each old reward contributes ten times to the new total.
:::
:::hint
For every record, divide ten times the old total by the new count of one hundred.
:::
:::solution
The new mean is $10(X_1+\cdots+X_{10})/100=(X_1+\cdots+X_{10})/10$, the same as the old mean for every draw. Its variance remains 1.9. A hundred fresh rare draws give a mean with variance $19/100=0.19$. The rule for each reward stays the same and the rule for generating the record changes.
:::
:::taught
The variance formula counts independent draws. Copies can add rows without adding evidence.
:::
:::
