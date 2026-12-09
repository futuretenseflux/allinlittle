---
title: The staircase
---

Thirty-one. Here is the drawing you made, or ought to have; drag the points about, or go on to seven and eight, and the counts 57 and 99 follow.

:::widget chords n=6 max=8
The count is built in the sentence: one region, one more for each chord, one more for each crossing.
:::

The counting was right, and the conclusion was not. What failed was the step from "it has doubled four times" to "it doubles every time", and no reason stood behind that step. Nothing in the picture with five points explains why six points should hold twice as many regions; the rule of doubling was something we brought with us. The sentence under the drawing shows what the count is made of. The chords grow steadily, but the crossings begin late, none with three points and one with four, then five, then fifteen, and a sum of two such pieces can follow a doubling for a while before it stops. How it goes on is a counting problem, and it returns in "The art of counting". For now it is enough that the pattern had no reason and the count had one.

What does a reason look like when there are infinitely many cases and you cannot visit them? Take a claim with a case for every length. Add the first six whole numbers, $1+2+3+4+5+6$, or the first seven, or the first thousand: each is a separate sum, and there is no last. We want an argument that mentions no length at all.

Stack squares in rows of 1, 2, 3 and so on, and the squares of the stack are the numbers added: that is a staircase, here in red. Now bring in a second staircase, the same as the first and turned upside down.

:::widget stairs n=6
Change the number of steps, and slide the second staircase in and out.
:::

The two fit with no gap and no overlap, and the reason is a reason about a row. A row of the red staircase holds as many squares as its place from the top: one in the first row, two in the second. The blue staircase fills the rest of the row. It is turned upside down, so its first row is the longest, and the red and blue squares of any row together make one more than the number of steps. That holds for every row, and for every number of steps. So the two staircases make a rectangle with as many rows as there are steps and one more square in each, and twice the staircase is that rectangle: six rows of seven, 42, so the staircase itself is 21.

The drawing shows the fit for a dozen lengths, and showing is not the reason; the reason is the sentence about a row, which never looked at six or at any other length. That is why it reaches where the drawing stops.

:::try P9 answer="5050" ask="1 + 2 + ... + 100?"
**Before you turn the page.** Fit two copies of the staircase $1+2+\dots+100$ into a rectangle to find the sum. Then show that $1+3+5+\dots+19$ is $10\times10$ by fitting L-shapes together. Say, for each picture, why it works for every length.

:::hint
How many rows does a staircase of 100 steps have, and how long must each row of a rectangle be if an upside-down copy is to fill what the red leaves empty?
:::
:::hint
A rectangle of 100 rows, each one longer than 100, holds two staircases. For the odd numbers, start with a single dot and wrap three dots around two of its sides. What shape do you have?
:::
:::hint
The rectangle is $100\times101$ and the staircase is half of it. For the L-shapes, wrapping 5 dots around the square you have just made gives a square one bigger. How many dots does an L need to wrap a square of 4 by 4?
:::
:::solution
Put a second copy of the staircase, upside down, against the first. In each row of the rectangle, the red copy has as many squares as the row's place from the top, and the blue copy has the rest, so each row holds 101: $1+100$, $2+99$, and so on down to $100+1$. The rectangle has 100 rows of 101, which is $100\times101=10{,}100$. It is two staircases, so the staircase is half of 10,100, that is 5050. This holds for any number of steps: the rectangle has that many rows, each one longer, because a row of the red staircase and the same row of the blue always fill the width.

For the odd numbers, start with one dot, which is a square of side 1. An L of 3 dots wrapped around two of its sides makes a square of side 2. An L of 5 makes a square of side 3, and so on. An L around a square of any side takes as many dots as that side along the top, the same down the edge, and one for the corner, which is twice the side plus one, and that is the next odd number; it makes a square one longer in each direction. The L-shapes 1, 3, 5, up to 19, are ten of them, so they make a square of side 10, which holds $10\times10=100$ dots. The argument never mentions 10: stopping at any odd number gives the square whose side is the number of L-shapes used.
:::
:::taught
Two staircases make a rectangle and successive L-shapes make a square, in each case for the same reason at every length.
:::
:::
