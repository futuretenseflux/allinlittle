---
title: Four rooms
---

The first proof of the last problem was the distributive law, used on the whole bracket and then on each half:

$$(a+b)(c+d)=(a+b)c+(a+b)d=ac+bc+ad+bd.$$

The second proof is a floor. Make it $a+b$ wide and $c+d$ deep, and build one wall at distance $a$ from the west side and another at distance $c$ from the north. The floor falls into four rooms. The corner room is $a$ wide and $c$ deep, so it holds $\red{ac}$ tiles; the far corner holds $\blue{bd}$; and the two between hold $\gold{bc}$ and $\gold{ad}$. Pull the walls about and watch the letters stay where they are.

:::widget rooms a=5 b=4 c=2 d=4
Each room is an array of tiles, so its tile count is the product of its two sides.
:::

:::line
In one line: the floor and its four rooms are the same tiles, so counting them either way gives one number.
:::

That is {sc: double-count} once more: the same floor counted as one rectangle, giving $(a+b)(c+d)$, and as four rooms, giving $ac+bc+ad+bd$. In the last chapter the tray had six rows of seven, and the argument that it did not matter which numbers they were had to be made in words, beside the picture. Here the sides were never given numbers. They are called $a$, $b$, $c$ and $d$, nobody has measured them, and you may choose them after the proof is finished. The drawing changes shape and the reasoning does not: the floor is the sum of its rooms, and a room $a$ wide and $c$ deep is an array of $a\times c$ tiles, whatever $a$ and $c$ are.

Slide the vertical wall until the west rooms vanish, so that $a$ is 0. What is left is $b(c+d)=bc+bd$, the distributive law of the last chapter. The new identity contains the old one as the case where one wall has been pushed against the edge of the floor.

Now give the floor equal sides: make $c$ the same as $a$, and $d$ the same as $b$. The floor is a square of side $a+b$, still cut into four rooms, and two of them are now the same size.
