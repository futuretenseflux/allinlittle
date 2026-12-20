---
title: Too big, too small
---

A grain of table salt is about a third of a millimeter across, your thumb is twenty millimeters wide, and the Earth has a radius of 6,400,000,000 millimeters. Nobody holds that last number in the head, and the zeros are where mistakes breed. Count them instead of writing them.

Write 6,400,000 meters, the Earth's radius, as $6.4\times10^{6}$ m. The $10^{6}$ says that six factors of ten separate 6.4 from the full number. The 6.4 is the {term: mantissa}, and a mantissa times a power of ten is {term: scientific notation}. Small numbers use negative powers, which take factors of ten away: $10^{-3}$ is a thousandth, so a millimeter is $10^{-3}$ m. Multiplying becomes counting, because $10^{4}\times10^{5}$ is four factors of ten and five more, nine in all, and $10^{4}\times10^{-3}=10^{1}$. So $(3\times10^{4})(2\times10^{5})$ multiplies 3 by 2 and counts $4+5$ factors: $6\times10^{9}$.

:::aside
Prefixes count the same factors: nano (n) is $10^{-9}$, micro (µ) $10^{-6}$, milli (m) $10^{-3}$, kilo (k) $10^{3}$, mega (M) $10^{6}$, giga (G) $10^{9}$. So 3 Gm is $3\times10^{9}$ m.
:::

The count of factors of ten has a name. The {term: logarithm} of a number, written $\log$, is how many factors of ten it contains: $\log 1000=3$, $\log 0.001=-3$, and $\log 1=0$, since 1 contains none. A number between powers gets a count between whole numbers: $1.5\times10^{11}$ is eleven factors of ten and then 0.18 of another, the part that turns $10^{11}$ into $1.5\times10^{11}$, so $\log(1.5\times10^{11})=11.18$. A phone calculator has a key for it.

Because counting factors is adding, the logarithm of a product is the sum of the logarithms:

$$\log(ab)=\log a+\log b.$$

Multiplying by adding is the use of it. Two more facts follow. Dividing is subtracting, $\log(a/b)=\log a-\log b$, and a number used as a factor $n$ times, $a^{n}$, has $n$ times as many factors of ten, so $\log(a^{n})=n\log a$. To get back from a count to a number, put the count in the exponent: if $\log x=4.66$ then $x=10^{4.66}$, which the same key does in reverse.

A line marked with equal steps per factor of ten is a {term: log scale}. On it a millimeter to a centimeter is as long a step as a kilometer to ten kilometers, because each multiplies by ten. The scale does not distort. A ruler marked in meters shows what is added; this one shows what is multiplied, and equal ratios sit at equal distances.

:::figure
```fig
const X=m=>20+(m+15)*12.68, ticks=[-15,-10,-5,0,5,10,15,20,25];
const sup=t=>('10'+String(t)).replace('-','⁻').replace(/[0-9]/g,(d,i)=>i<2?d:'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
const items=[[-15,'proton',1],[-10,'atom',1],[-4,'hair',2],[-3.5,'salt grain',0],[-1.7,'thumb',1,1],[0.24,'person',2],[3.95,'Everest',1],[6.8,'Earth radius',0],[11.18,'Earth to Sun',1],[16.6,'nearest star',0],[21,'galaxy',1]];
const ly=[26,50,74];
return svg(560,124,
  line(20,92,540,92,'s-ink'),
  ticks.map(t=>[line(X(t),88,X(t),96,'s-ink'),text(X(t),112,sup(t),{cls:'small'})]),
  items.map(([m,l,k,th])=>[line(X(m),ly[k]+5,X(m),92,th?'s-gold thick':'s-ghost'),circle(X(m),92,th?5:3,th?'gold':'ink'),text(X(m),ly[k],l,{cls:'small'})]));
```
Sizes in meters on a log scale, from a proton to a galaxy. The {gold: gold mark} is your thumb. Between neighboring labeled ticks the size grows by a factor of $10^{5}$.
:::

Try one: $\log(10^{-3}\times10^{7})$ is $-3+7=4$, so the product is $10^{4}$. The next page uses this on a thumb and a Moon.
