---
title: One cut
---

A single straight line did all the work. Seven rows of thirteen eggs, cut after the fifth column, leave $7\times5$ on one side and $7\times8$ on the other, and because the cut crosses every row at the same place, no egg is split, lost or counted twice. The line can fall anywhere.

:::widget array mode=cut rows=7 cols=13 at=5
Pull the line to either edge, and one piece is empty and the other is the whole tray.
:::

At the edge the equation reads $7\times13=7\times0+7\times13$, and it is still true; the picture covers the case where a piece has no eggs in it. Put into words, with no numbers in it, what the line shows is this: to multiply a number by a sum, multiply it by each part of the sum and add the results. It is the one place where adding and multiplying speak to each other, and it will carry nearly all the weight of what follows.

Now ask for more. A product takes two numbers, so to multiply three we must do two first and say which. $(3\times4)\times5$ means make 12, then take twelve rows of 5. $3\times(4\times5)$ means make 20, then take three rows of 20. Each comes to 60, as your box of cubes found out, but the box was one particular box, and 60 equals 60 is the kind of evidence that cannot earn an *always*.

The two trays are not the same shape. One is twelve by five, the other three by twenty. No quarter turn carries the first onto the second, and no single cut does either, so the cut-and-turn argument has nothing to hold. Yet if three numbers are to be multiplied without brackets, as in $3\times4\times5$, the two trays must contain the same number of eggs for every choice of three numbers. Something has to force it.

:::try P3
**Before you turn the page.** A box is 3 cubes wide, 4 deep and 5 tall. Count its cubes as layers of $3\times4$, and then as slabs of $4\times5$, and deduce that $(3\times4)\times5=3\times(4\times5)$. Explain why this proves the same thing for any three whole numbers.

:::hint
Lay the box flat and take off one layer from the top. What does a layer look like, and how many layers are there?
:::
:::hint
Now cut the box the other way, into slabs that are as deep and as tall as the box. What does one slab look like?
:::
:::hint
There are five layers of $3\times4$ cubes, and three slabs of $4\times5$ cubes. Both counts are of the same cubes. The first needs the swap to be written as a product of two numbers.
:::
:::solution
The box has five layers, each an array of three rows of four cubes. That is $5\times(3\times4)$ cubes, which by the swap is $(3\times4)\times5$. Cut the other way, the box has three slabs, each an array of four rows of five, so $3\times(4\times5)$ cubes. The two counts are counts of the same cubes, so $(3\times4)\times5=3\times(4\times5)$, and both are 60.

For any three whole numbers, make a box of those three dimensions. It is that many layers, each an array of the first two numbers, and it is also as many slabs as the width, each an array of the last two. The picture used only that a box is a pile of identical flat arrays, in either direction, and that every cube lies in exactly one layer and exactly one slab. It never used 3, 4 or 5.
:::
:::taught
Counting a box by layers and then by slabs shows that three numbers can be multiplied in either grouping.
:::
:::
