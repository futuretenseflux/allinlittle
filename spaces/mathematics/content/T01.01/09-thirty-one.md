---
title: Thirty-one
---

The digit count in the last problem is a claim about every pair of numbers of four and three digits, and it was settled without computing more than its two end cases. The heartbeat figure is a claim of another kind: about three billion, and no better than that. Mathematics holds both, and its only hope of staying honest is to know which is which. A claim can be proved, or it can merely have survived every test so far, and the difference is hard to feel from the inside, because the second kind often arrives with a pattern, and a pattern feels like a reason.

Put some points on a circle and draw every straight line between two of them. Each such line is a {term: chord}. The chords cut the disc into regions, and the question is how many. One point has no chords, and the disc is a single region. Two points give one chord and two regions. Three give a triangle and, with the three slivers outside it, four regions. Try the next two yourself.

:::widget chords max=5 n=2
Drag a point anywhere along the circle; with so few, the count does not change.
:::

By five points the numbers read 1, 2, 4, 8, 16. Each new point has doubled the last count, and anyone would predict what comes next.

:::try P8
**Draw the sixth.** Place six points on a circle, with no three chords meeting at one point inside, and draw every chord. Before you count, say what the pattern predicts. Then draw it carefully, count the regions, and explain what you found.

:::hint
Six points make 15 chords. Spread the points unevenly: spaced equally, three of the long chords meet at the center, and that changes the count.
:::
:::hint
Draw the chords one at a time, and after each one count how many new regions it made, instead of counting the finished picture.
:::
:::hint
The first chord makes two regions. A chord that crosses nothing already drawn adds one region, and each crossing it makes adds one more. Count the crossings in your drawing.
:::
:::solution
The pattern 1, 2, 4, 8, 16 predicts 32. Drawn carefully, with the points spread unevenly, the six points give 31 regions. There are 15 chords and, as the drawing shows, 15 places where two chords cross. The first chord makes two regions, and every later chord adds one region plus one for each crossing it makes, so the count is $1+15+15=31$.

If the six points are spaced evenly, three long chords meet at the center. That makes one crossing point where there would have been three, and a drawing of 30 regions, so the unevenness matters. The doubling was a guess made from five cases, and the sixth refuses it.
:::
:::taught
A pattern that holds for the first few cases is a suggestion, and one sixth case can end it.
:::
:::
