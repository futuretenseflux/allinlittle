---
title: A line on log paper
---

A graph is a table that has been drawn. Put the time of a walk along the bottom and the distance up the side, and a walker at 1.4 m/s makes dots on a straight line. The line has a {term: slope}, the rise for each step along, and here it is $d/t=1.4$ m/s, the speed.

Most relations are not lines. Plot the area of a square against its side and the dots curve upward: 1, 4, 9, 16, 25, 36 for sides 1 to 6. Now take the logarithm of each side and of each area. The sides give 0, 0.30, 0.48, 0.60, 0.70, 0.78 and the areas give 0, 0.60, 0.95, 1.20, 1.40, 1.56. These dots lie on a straight line, and its slope is $1.56/0.78=2$.

The slope has a reason. If $A=L^2$ then $\log A=2\log L$, by $\log(a^n)=n\log a$, so $\log A$ against $\log L$ is the line $y=2x$. The same step for any power $y=C\,x^{n}$ gives $\log y=\log C+n\log x$, a straight line whose slope is $n$ and whose starting height records $C$. Drawn on {term: log–log} axes, with a log scale along both sides, every power is a straight line and its slope is its exponent.

:::figure
```fig
const lx=v=>56+Math.log10(v)*40, ly=v=>176-Math.log10(v)*40;
const ln=(n,c)=>line(lx(1),ly(1),lx(100),ly(Math.pow(100,n)),c);
return svg(190,200,
  line(56,176,150,176,'s-ink'), line(56,176,56,10,'s-ink'),
  [1,10,100].map(v=>[line(lx(v),176,lx(v),180,'s-ink'),text(lx(v),194,String(v),{cls:'small'})]),
  [1,100,10000].map(v=>text(50,ly(v)+4,String(v),{anchor:'end',cls:'small'})),
  ln(1,'s-ghost thick'), ln(2,'s-gold thick'),
  line(lx(10),ly(100),lx(100),ly(100),'s-blue thick'), line(lx(100),ly(100),lx(100),ly(10000),'s-red thick'),
  text(lx(100)+6,ly(100)+4,'L',{anchor:'start',cls:'small'}),
  text(lx(100)+6,ly(10000)+4,'L²',{anchor:'start',cls:'small'}));
```
Area, $L^2$, against length $L$ on log–log axes; the grey line is $L$ itself. A {blue: run} of one factor of ten gives a {red: rise} of two.
:::

Multiply the length by ten and the area is multiplied by a hundred, whatever length you start from. Slide along the line by one factor of ten and its steepness does not change, so a power law looks the same at every scale, with nothing in it to mark a size.

A function $y=Cx^n$ is called a power law. Real data can use this. Each planet circles the Sun in a time $T$, its period, at an average distance $r$. These are standard values, with distances in units of the Earth's and periods in years.

| Planet | Distance $r$ | Period $T$ in years |
| --- | --- | --- |
| Mercury | 0.387 | 0.241 |
| Venus | 0.723 | 0.615 |
| Earth | 1.000 | 1.000 |
| Mars | 1.524 | 1.881 |
| Jupiter | 5.203 | 11.86 |
| Saturn | 9.537 | 29.46 |

On ordinary axes Mercury, Venus, Earth and Mars crowd against the left, since the distances range over a factor of 25 and the periods over a factor of 120. A power law shows only if the axes make equal ratios equal distances.

:::try P6 answer="1.5" ask="What exponent?"
**Before you turn the page.** Plot period against distance for the six planets on ordinary axes, then plot the logarithm of the period against the logarithm of the distance. Read the exponent from the slope of the second graph.

:::hint
Compute $\log r$ and $\log T$ for each planet, and plot those as dots.
:::
:::hint
The dots lie on a line. Take two dots far apart, Mercury and Saturn, and divide the rise by the run.
:::
:::hint
Mercury: $\log r=-0.41$, $\log T=-0.62$. Saturn: $\log r=0.98$, $\log T=1.47$. Rise over run is $2.09/1.39$.
:::
:::solution
The ordinary graph curves and bunches the four inner planets. In the log–log graph the six dots lie on one straight line. From Mercury ($-0.412$, $-0.618$) to Saturn ($0.979$, $1.469$), the rise is $2.087$ and the run $1.391$, so the slope is $1.50$. Fitting all six points gives the same, $1.50$. Hence $T\propto r^{3/2}$, a period that grows faster than the distance, but slower than its square. Why the exponent is $3/2$ will be derived in *The orbit*.
:::
:::taught
On log–log axes a power law is a straight line whose slope is the exponent.
:::
:::
