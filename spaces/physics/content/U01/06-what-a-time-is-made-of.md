---
title: What a time is made of
---

A relation cannot add meters to seconds. The two sides of an equals sign must be one kind of thing. The standard system of units, the {term: SI}, builds every quantity from base units, and three go a long way: the meter for length, the kilogram for mass and the second for time. Write $[L]$, $[M]$ and $[T]$ for these kinds. They are the {term: dimensions} of a quantity, what it is made of whatever unit counts it. A speed is $[L]/[T]$, in m/s, and an area is $[L]^2$.

A dropped stone gains speed as it falls, about 9.8 m/s each second near the Earth's surface. The measured number is written $g=9.8\ \mathrm{m/s^2}$, with dimensions $[L]/[T]^2$. Why the unit is squared belongs to the next chapter, *Change*; for now $g$ is a measured number with dimensions.

How long does a stone take to fall a height $h$? Which quantities could matter? The height $h$ is a length, the stone's mass $m$ is a mass, and $g$ is there. A combination of them has the form $m^a h^b g^c$, with exponents not yet chosen (here $m$ is the mass, not meters), and its dimensions are

$$[M]^a\,[L]^b\,\left([L]/[T]^2\right)^c=[M]^a[L]^{\,b+c}[T]^{-2c}.$$

Exponents add when like quantities multiply, so the lengths in $[L]^b$ and $[L]^c$ combine to $[L]^{b+c}$. A negative exponent divides, $[T]^{-2c}=1/[T]^{2c}$, and an exponent of one half is a root, $x^{1/2}=\sqrt x$. For the combination to be a time, the mass and the length must disappear and the time must stay to the first power. Only $m$ carries $[M]$, so $a=0$. The lengths cancel when $b+c=0$, and $[T]$ comes out to the first power when $-2c=1$. So $c=-\tfrac12$, $b=\tfrac12$, and the only combination is $\sqrt{h/g}$.

:::line
In one line: only one combination of $h$, $g$ and $m$ has the dimensions of a time, so a fall time must be built from it.
:::

A coin and a marble dropped together land together, near enough, so the time does not depend on mass. Put $h=2$ m into the formula and $\sqrt{2/9.8}=0.45$ s. A coin dropped from 2 m, timed in slow-motion video, takes about 0.64 s, a factor of 1.4 more. Dimensions fix how the time depends on $h$ and $g$, and that mass is absent, but a {term: pure number}, one with no units, can multiply any combination without changing its dimensions, and nothing in the units says what it is. Here it is close to $\sqrt2$.

:::move "check the dimensions"
Write the dimensions of each side of a relation. If they differ, it is wrong. If they agree, it can still be wrong by a pure number.
:::

The same argument applies to a swinging key, whose swing has a period, the time of one swing. Your five timings are about to be tested.

:::try P4
**Before you turn the page.** Using only dimensions, show that the period of a pendulum can depend on $\ell$ and $g$ only as $\sqrt{\ell/g}$, and not on the mass. Then take the average of your five timings, divide by ten to get one period, and use $g=9.8$ m/s² to find the pure number that multiplies $\sqrt{\ell/g}$, and compare it with $2\pi\approx6.28$.

:::hint
The fall calculation, with $\ell$ for $h$, is the same.
:::
:::hint
A period is a time. Write $m^a\ell^bg^c$ and require $[M]^0[L]^0[T]^1$.
:::
:::hint
Exponents: $a=0$, $b+c=0$, $-2c=1$. So $T\sim\sqrt{\ell/g}$, and the missing number is the measured period over $\sqrt{\ell/g}$, with $\ell=0.50$ m.
:::
:::solution
Write $T\sim m^a\ell^bg^c$. The dimensions are $[M]^a[L]^{b+c}[T]^{-2c}$ and must be $[T]$. Mass is the only quantity with $[M]$, so $a=0$. Then $b+c=0$ and $-2c=1$, so $c=-\tfrac12$, $b=\tfrac12$, and $T\sim\sqrt{\ell/g}$ with no mass in it. For $\ell=0.50$ m, $\sqrt{\ell/g}=\sqrt{0.50/9.8}=0.226$ s. Our five timings average 14.2 s for ten swings, so the period is 1.42 s, and the ratio is $1.42/0.226=6.3$. That is consistent with $2\pi=6.28$, which a later chapter, *The oscillator*, derives. Dimensions fixed the form and could not give the number.
:::
:::taught
Only one combination of the given quantities has the dimensions of the answer, and the method fixes the form of a result but never its pure number.
:::
:::
