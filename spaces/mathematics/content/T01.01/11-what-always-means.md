---
title: What always means
---

Both pictures of the last problem are proofs, and neither is a check. Put a second staircase of a hundred steps, turned upside down, against the first. In every row of the rectangle they make, the red staircase has as many squares as the row's place from the top and the blue has all the others, so each row holds 101: $1+100$ in the first, $2+99$ in the second, $100+1$ in the last. A hundred rows of 101 is 10,100, which is twice the staircase, and so $1+2+\dots+100=5050$.

The odd numbers build a square.

:::figure
```fig
return svg(196, 196, grid({ x: 2, y: 2, rows: 6, cols: 6, size: 32, cls: (R, C) => (Math.max(R, C) === 0 ? 'gold' : Math.max(R, C) % 2 ? 'red' : 'blue') + ' s-line' }));
```
$1+3+5+7+9+11=6\times6$: each L is one color, and the gold square begins it.
:::

One dot is a square of side one. Wrap it with an L of three dots and the square has side two; wrap that with an L of five and it has side three. An L around a square of any side takes that many dots along the top, that many down the edge, and one for the corner, which is twice the side plus one, the next odd number, and the square has grown by one. After ten L-shapes, the last of them 19, the square has side ten, and $1+3+5+\dots+19=10\times10$.

Each paragraph told one case, a hundred steps and ten L-shapes, but look at what it used. The staircase used that a row of red and the same row of blue fill the width; the L-shapes used that the L around a square of any side holds the next odd number. Neither used the length. A {term: proof} is an argument that leaves no case unchecked, and it does so without visiting them: it is one argument about an arbitrary case, resting on facts that hold in every case. In this chapter those facts were shapes. From here on they will be the laws on the list, and what is proved from them holds in every number system at once.

A machine can visit a thousand cases. This one checks the staircase for every length up to a thousand; change the 1000 to a million and run it again.

:::python
```python
for length in range(1, 1001):
    staircase = sum(range(1, length + 1))
    assert 2 * staircase == length * (length + 1)
print("every length up to 1000 checks out")
```
Twice the staircase against the rectangle, one length at a time.
:::

It will always print the sentence, and if it had printed a failure it would have refuted the claim, as the sixth point refuted the doubling. But the thousand-and-first length is unvisited, and a million checks would leave the million-and-first unvisited in the same way. What covers it is the sentence about a row.

That is the answer to the question the eggs asked. Why may anyone say that $48{,}611{,}209\times7{,}730{,}026$ equals the same two numbers multiplied the other way round, with no tray to lay? Because the argument for the swap used the two readings of an array and nothing else, so it covers that tray exactly as it covers six rows of seven. *Always* means: derived from facts the thing in question cannot avoid. The facts we have for whole numbers are the laws, and each was seen for every case at once, in a picture whose features carry no particular number.

One thing the list does not promise. Add two whole numbers and you have a whole number; multiply them and you have another. Take away is different. Pour the heap of 3 into a bag and ask for 5 to be taken out, and there is nothing there to take. No whole number fits in the blank of :circle: + 5 = 3. To speak of such a number before we know it exists, we need the blanks to be more than blanks, and that is where the next chapter begins.

:::ledger
### Words
whole number; matching; add; array; multiply; less than; digit; chord; proof; number system.

### The list
Swap, regroup, cut, the two identities, and canceling for adding. A number system is anything whose operations obey this list.

### Proved
Multiplication swaps (rows and columns); multiplication cuts over addition (one cut through an array); three numbers multiply in either grouping (layers and slabs); column addition and long multiplication are the laws applied to place value; a number and its digit sum leave the same remainder on division by 9; adding or multiplying by a nonzero number keeps order; the staircase sum and the square of odd numbers.

### Move
{sc: double-count}: count one collection two ways and set the counts equal.

### Left open
Taking away does not always have an answer. The blank must become a letter.
:::
