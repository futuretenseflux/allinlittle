---
title: The square and the cube
---

Stretch every length of a cube by 2 and the picture shows both rules at once.

:::figure
```fig
const size=34;
return svg(360,190,
  cubes({x:70,y:150,w:1,d:1,h:1,size,cls:'paper'}),
  cubes({x:250,y:150,w:2,d:2,h:2,size,cls:(i,j,k)=>k==1?'red':'paper'}),
  text(70,178,'side 1: 1 cube, 6 faces',{cls:'small'}), text(250,178,'side 2: 8 cubes, 24 faces',{cls:'small'}));
```
Doubling the side of a cube. The {red: top layer} of the larger one holds four of the eight cubes.
:::

The cube of side 2 has 24 unit faces on its surface against 6, and eight unit cubes inside against one. A sphere of radius $r$ has area $4\pi r^2$ and volume $\tfrac43\pi r^3$, and stretching $r$ by $k$ gives $4\pi k^2r^2$ and $\tfrac43\pi k^3r^3$ as the rules say. The Earth, with $r=6.4\times10^{6}$ m, has a surface of $4\pi(6.4\times10^{6})^2=5.1\times10^{14}$ m². The Sun will need that formula before the chapter ends.

:::aside
A cube of side $L$ has area $6L^2$ and volume $L^3$, so its area per unit of volume is $6/L$. A small body has a large surface for its volume.
:::

Weight and strength follow different rules, and the difference shapes animals. Weight is proportional to mass, and for one material at one density mass is proportional to volume, which grows as $L^3$ for any length $L$ of the animal. A leg holds its load until the material gives way, and how much it holds depends on how much material carries the load: the area you would see if you sawed the leg across, its {term: cross-section}. An area grows as $L^2$, so strength grows as $L^2$.

Divide one by the other, and the strength available per unit of weight goes as $L^2/L^3=1/L$. Take a fly and a copy with every length ten times greater. The copy weighs a thousand times as much and has legs a hundred times as strong, so each part of a leg carries ten times the load, in proportion to its strength, that the fly's carried. Scale up again and the margin falls again, until at some size the legs give out.

That is why an elephant's legs are not a deer's legs enlarged. A deer's leg is a slender rod and an elephant's is a pillar: to carry its weight, the elephant needed legs that are thicker, in proportion to their length, than a deer's. A leg that is a mere enlargement would be too thin.

:::try P3 answer="1000000000; 1000000" ask="Weight factor and leg-strength factor (any order)?"
**Before you turn the page.** An ant is scaled up a thousand times in every direction, with exactly the same shape and the same material. By what factors do its weight and the strength of its legs change? Explain what happens to it.

:::hint
Weight goes as volume. Strength of a leg goes as its cross-section.
:::
:::hint
Length goes up by $k=1000$. Weight goes up by $k^3$ and strength by $k^2$.
:::
:::hint
Weight $\times10^{9}$, strength $\times10^{6}$. Now divide: how much more weight does each unit of strength carry than before?
:::
:::solution
Weight is proportional to volume, so it grows by $1000^3=10^{9}$. The strength of a leg is proportional to its cross-section, so it grows by $1000^2=10^{6}$. Each unit of leg strength now carries a thousand times the load that it did, because $10^{9}/10^{6}=10^{3}$. A real ant carries many times its own weight, and a thousandfold increase in load per unit of strength is well past anything the material tolerates. The legs fold, and the giant ant cannot stand. Real large animals do not scale up: their legs thicken faster than their length.
:::
:::taught
Weight grows as the cube of size and strength as the square, so a larger animal of the same shape has less strength for its weight.
:::
:::
