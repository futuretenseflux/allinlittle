---
title: Within two of three
---

A detour is never shorter than the road, and equals it only when the stopping place lies on the road. If you went through the sign cases you saw why: when two numbers pull in opposite directions they eat into each other, and the sum comes out smaller than the two distances added. There is also a way that needs no cases. Every number lies between its absolute value and the opposite of it, $-|a|\le a\le|a|$. Add the same for $b$, and $a+b$ lies between $-(|a|+|b|)$ and $|a|+|b|$, which is what $|a+b|\le|a|+|b|$ says.

The inequality earns its keep at once. Suppose one measurement $x$ is within 1 of 5, and another, $y$, is within 2 of 8. How far from 13 can $x+y$ be? Write $(x+y)-13=(x-5)+(y-8)$. Then $|(x+y)-13|\le|x-5|+|y-8|<1+2$. Errors in a sum add up, at worst, and that is all they do.

*Within* is the word to hold on to. The statement $|x-c|<r$ says that $x$ is closer than $r$ to $c$. As a statement about positions it says two things: $x-c<r$, so $x$ is not as far as $r$ to the right of $c$; and $-(x-c)<r$, which after the reflection of the last page reads $x-c>-r$, so $x$ is not as far as $r$ to the left either. Together, $c-r<x<c+r$. One inequality about distance is two inequalities about position, and the second is where the reversal rule is quietly used.

:::widget interval c=3 r=2
Before you touch anything, say which whole numbers are less than 2 away from 3. Then drag the center and the radius, and press *less than* to see the numbers that are not. A ring marks an end that is left out.
:::

Ordinary linear inequalities are solved the way equations are, by steps that can be walked back, with one new rule: negating or multiplying by a negative number turns the sign around. Take $4-3x\ge1$. Subtract $4$ from both sides: $-3x\ge-3$. Negate both sides, which reflects the line and so turns the sign: $3x\le3$. Now multiplying by $3$ keeps order, so the only thing $3x\le3$ can mean is $x\le1$. Every step can be undone, so the solutions of the last line are exactly the solutions of the first.

Read the other way, the same device turns a stretch of the line into one inequality. The numbers within 3 of $-2$ are those with $|x+2|\le3$, which is $-5\le x\le1$. Whichever form is handier, the picture is the same: a center, a radius, and everything inside or everything outside.

:::try P7
**Try it now.** For whole-number $x$, solve $3-2x<7$, then $|x-3|<2$, then $|2x+1|\ge5$. Draw each solution set on the line. For the second, say which numbers are within what distance of what. Then say what you expect to change if $x$ may also be a fraction.

:::hint
Each is solved by steps you can undo. In the first, what must you do to the sign when you get rid of the $-2$?
:::
:::hint
$|x-3|<2$ says $x$ is within 2 of 3. For $|2x+1|\ge5$ you want $2x+1$ to be at least 5 away from 0: that is two separate stretches.
:::
:::hint
First: subtract 3 to get $-2x<4$, then negate to get $2x>-4$. Third: $2x+1\ge5$ or $2x+1\le-5$.
:::
:::solution
First: $3-2x<7$ becomes $-2x<4$; negating turns the sign, $2x>-4$; so $x>-2$. The whole numbers are $-1,0,1,2,\dots$ with no end, and with fractions allowed it is everything to the right of $-2$, the point $-2$ itself left out.

Second: $|x-3|<2$ says $x$ is within 2 of 3, that is $1<x<5$, so $x$ is $2$, $3$ or $4$. With fractions allowed it is the whole stretch strictly between 1 and 5.

Third: $|2x+1|\ge5$ says $2x+1\ge5$ or $2x+1\le-5$, so $2x\ge4$ or $2x\le-6$, so $x\ge2$ or $x\le-3$. This is everything at least $\frac52$ from the point halfway between $-1$ and $0$. With fractions allowed the same two statements remain, a ray in each direction, and the stretch between $-3$ and $2$, ends left out, is the gap.
:::
:::taught
An absolute value turns a question about size into a question about distance, and a distance from a center is two inequalities about position.
:::
:::
