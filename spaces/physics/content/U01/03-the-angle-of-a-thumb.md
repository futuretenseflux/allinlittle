---
title: The angle of a thumb
---

Your thumb covers more sky than the Moon does. How much more? Saying "how much sky" as a number needs a measure of angle. Degrees, 360 to a full turn, are a convention. A measure that comes from the geometry starts at the center of a circle of radius $r$, with two lines running out to the rim. The curved piece of rim between them has a length, the {term: arc}, and the {term: radian} measure of the angle is

$$\text{angle}=\frac{\text{arc}}{r}.$$

The arc and the radius are both lengths, so the ratio has no unit, and radian is only a label. The rim of the whole circle has length $2\pi r$, where $\pi$ is the circumference of any circle divided by its width, about 3.14. So a full turn is $2\pi\approx6.3$ rad, $2\pi\ \text{rad}=360^\circ$, and one radian is $360/2\pi\approx57^\circ$. When the angle is small, a straight width seen from the center, such as a thumb at arm's length, is almost the arc it cuts from the circle whose radius is the distance to it, so

$$\text{angle}\approx\frac{\text{size}}{\text{distance}}.$$

The sign $\approx$ means close to, not equal.

:::figure
```fig
return svg(540,150,
  line(24,75,520,16,'s-ghost'), line(24,75,520,134,'s-ghost'),
  line(24,75,520,75,'s-ghost dash'),
  line(150,60,150,90,'s-red thick'), line(500,60,500,90,'s-blue thick'),
  circle(24,75,5,'ink'),
  text(14,98,'eye',{anchor:'start',cls:'small'}),
  text(158,56,'thumb',{anchor:'start',cls:'small t-red'}),
  text(488,52,'Moon',{anchor:'end',cls:'small t-blue'}));
```
The two lines run from the eye through the ends of the {red: thumb}. The {blue: Moon} fits well inside them: it covers a narrower angle. Neither sizes nor distances are to scale.
:::

Put degrees into it and the answer is wrong by a factor of 57. A door 2 m tall, seen from 40 m away, covers $2/40=0.05$ rad, and the same door in degrees is not $0.05$ but $2.9$.

The equals sign says that the two sides are one number written two ways, so multiplying both sides by the same quantity, or dividing both by the same quantity that is not zero, leaves them one number. Multiply both sides of $\text{angle}\approx\text{size}/\text{distance}$ by the distance, and on the right it cancels:

$$\text{size}\approx\text{angle}\times\text{distance}.$$

Divide both sides by the angle instead, and the distance stands alone: $\text{distance}\approx\text{size}/\text{angle}$. A person 1.8 m tall who covers 0.012 rad of your view is $1.8/0.012=150$ m away.

:::move "do the same to both sides"
An equation says two names stand for one number. Whatever you do to one name, do to the other (never dividing by zero), and it stays true. Reach for it when the unknown is not the quantity alone on one side.
:::

The Moon is $3.8\times10^{8}$ m away, a distance measured by other means, and it covers $0.5^\circ$ of the sky. That is everything needed for its size.

:::try P2
**Before you turn the page.** Use your own thumb width and arm length to find, in radians, the angle your thumb covers. Change the Moon's $0.5^\circ$ to radians and rearrange the relation to get the Moon's diameter from its distance, $3.8\times10^{8}$ m. Then, to see how big the Sun's distance is in Moon widths, use logarithms to find how many Moons would fit side by side across the Earth–Sun distance, $1.5\times10^{11}$ m.

:::hint
A radian is $360/2\pi\approx57$ degrees, so divide degrees by 57 to get radians.
:::
:::hint
Size is angle times distance. For the last part, divide the Earth–Sun distance by the Moon's diameter, and do the division as a subtraction of logs.
:::
:::hint
Your thumb: width divided by arm length. The Moon: $0.5/57\approx0.0087$ rad, times $3.8\times10^{8}$ m. Then take $\log(1.5\times10^{11})-\log(\text{Moon's diameter})$ and raise ten to the result.
:::
:::solution
With a thumb 2.0 cm wide at 60 cm, the angle is $2.0/60=0.033$ rad, which is $1.9^\circ$ and a little under four Moon widths. The Moon's angle is $0.5^\circ/57=0.0087$ rad, so its diameter is $0.0087\times3.8\times10^{8}\ \text{m}=3.3\times10^{6}$ m. Now $\log(1.5\times10^{11})=11.18$ and $\log(3.3\times10^{6})=6.52$. Their difference is $4.66$, and $10^{4.66}=4.6\times10^{4}$. About 46,000 Moons stretch across the distance to the Sun. The Moon's true diameter is a few percent more than 3.3 million meters, close for a thumb and a ruler.
:::
:::taught
An angle in radians is size over distance, so a thumb's angle and a known distance give a size, and logs turn a division into a subtraction.
:::
:::
