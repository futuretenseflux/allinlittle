---
title: The same eggs, twice
---

The last problem left you with two agreements and three failures. A tray of eggs gave 42 by rows and by columns, and a box of cubes gave 60 in three slicings. Taking away and dividing broke on the first example, and so did the building of $2\times2\times2$ against $3\times3$. The failures are final. The agreements prove nothing yet, and nothing can prove them until we have said what multiplication *is*.

An {term: array} is a set of dots in rows and columns, every row as long as every other. To {term: multiply} one number by another is to count the dots of the array that has that many rows, each that long: $6\times7$ is the number of dots in six rows of seven. Put unit squares where the dots were and it is the number of squares that tile a rectangle six high and seven wide, which is why the same word serves for area. A third reading will matter once numbers stop being whole: to multiply is to scale. A length of 7 stretched to six times itself is a length of 42, each unit of the old length having become 6 units of the new.

Go back to the two people at the table. They are looking at one tray. The first counts six rows of seven; the second, at the corner, counts seven rows of six. Neither has touched an egg, and there is nothing to argue about, because each is giving the number of the same eggs, and the number of a collection does not depend on where you sit.

:::widget array mode=swap rows=6 cols=7
Turn the tray and the eggs stay the same eggs.
:::

That settles six sevens. It does not yet settle $48{,}611{,}209\times7{,}730{,}026$, which no table could hold, and so we ask what in the picture depends on the 6 and the 7. Reading by rows uses the fact that every row has the same length, and reading by columns that every column does; in a tray both are true because each egg lies in exactly one row and exactly one column. That is all that was used. The argument never asks how many rows there are or how long they are, so it holds for any tray, however large. Six by seven was drawn because something had to be.

The method will be needed again, so it gets a name.

:::move "double-count"
*Count one collection in two ways and set the counts equal.* Reach for it when the same things can be grouped in more than one way: rows or columns, layers or slabs. The labor is in finding the second grouping, and the equation is free.
:::

:::try P2
**Before you turn the page.** Prove that $7\times(5+8)=7\times5+7\times8$ by cutting an array into two arrays. Then write the argument so that it works for any three whole numbers, and say exactly which feature of the picture does not depend on the particular numbers.

:::hint
Draw seven rows of thirteen dots. Where can one straight line fall so that it divides every row in the same way?
:::
:::hint
Count the dots of the whole array once, and then count them again as two smaller arrays, one on each side of the line.
:::
:::hint
Cut after the fifth column. The left piece has 7 rows of 5, the right piece 7 rows of 8, and the whole has 7 rows of $5+8$.
:::
:::solution
Draw seven rows of thirteen dots, and think of 13 as $5+8$. By definition the whole array holds $7\times(5+8)$ dots. Cut it with one vertical line after the fifth column. The left piece is an array of seven rows of five, and the right piece is seven rows of eight, so they hold $7\times5$ and $7\times8$ dots. Every dot is in exactly one piece, so the whole holds as many dots as the two pieces together: $7\times(5+8)=7\times5+7\times8$. Here both sides are 91.

For any three whole numbers, take an array whose number of rows is the first, whose row length is the sum of the other two, and cut after as many columns as the second. Only two features of the picture were used. Every row has the same length, so one straight cut divides all the rows alike; and every dot falls on one side of the cut or the other, never both and never neither. Neither feature mentions 7, 5 or 8.
:::
:::taught
One cut through an array shows that multiplying a sum multiplies each part of it, whatever the numbers.
:::
:::
