---
title: The whole rulebook
---

The box counts itself twice. Five layers of $3\times4$ cubes make $5\times(3\times4)$, which the swap turns into $(3\times4)\times5$; three slabs of $4\times5$ make $3\times(4\times5)$; and both are the same sixty cubes.

:::figure
```fig
const layers = cubes({ x: 140, y: 262, w: 3, d: 4, h: 5, cls: (i, j, k) => k % 2 ? 'blue' : 'red', lift: (i, j, k) => [0, -7 * k] });
const slabs = cubes({ x: 396, y: 262, w: 3, d: 4, h: 5, cls: (i) => ['red', 'blue', 'gold'][i], lift: (i) => [i * 11, -i * 6] });
return svg(540, 306, layers, slabs, text(140, 300, '5 layers of 3 × 4'), text(410, 300, '3 slabs of 4 × 5'));
```
The same cubes, with the color changing from one layer, or one slab, to the next.
:::

Nothing in the count looked at 3, 4 or 5 except to draw the box. Any box is a pile of identical flat arrays, whichever way it is sliced, so for any three whole numbers, multiplying the first two and then the third gives what multiplying the last two and then the first gives. Five laws are now proved: swap and regroup for adding, swap, regroup and cut for multiplying. We have been stating each with particular numbers and the word *any*, and there is a tidier way.

Take three blanks, :circle: and :square: and :triangle:. Each is a place to put any whole number you like. If the same shape appears twice in a line, the same number goes in both places; different shapes may take different numbers, or the same one. Written with blanks, the swap law for adding is :circle: + :square: = :square: + :circle:, and it means that $3+5=5+3$, and $4+4=4+4$, and every other line you can make by filling the blanks. Here is the whole list. Every rule of adding and multiplying you were ever taught can be derived from it.

:::law "the swap laws (commutative)"
:circle: + :square: = :square: + :circle:

:circle: × :square: = :square: × :circle:
:::

:::law "the regrouping laws (associative)"
(:circle: + :square:) + :triangle: = :circle: + (:square: + :triangle:)

(:circle: × :square:) × :triangle: = :circle: × (:square: × :triangle:)
:::

:::law "the cutting law (distributive)"
:circle: × (:square: + :triangle:) = :circle: × :square: + :circle: × :triangle:
:::

:::law "the two identities"
:circle: + 0 = :circle:

:circle: × 1 = :circle:
:::

:::law "the canceling law"
if :circle: + :triangle: = :square: + :triangle:, then :circle: = :square:
:::

The first three blocks are laws you have seen proved. The identities say that 0 and 1 change nothing, and the last law is the only one that no picture of ours shows. Its reason is matching. If two heaps match pebble to pebble, lift one pebble from each. If they were partners, remove the pair; if not, each had another partner, so pair those two with each other and drop the lifted ones. The heaps still match, one pebble smaller. Lift the pebbles of the :triangle: bag this way one at a time and what is left of the two heaps, :circle: and :square:, still match.

The list is short because so much can be left off it. Nowhere does it say that anything times 0 is 0, and it has no need to. Since $0+0=0$, the cutting law gives

:::law
:circle: × 0 + :circle: × 0 = :circle: × (0 + 0) = :circle: × 0 = 0 + :circle: × 0
:::

and canceling :circle: × 0 from the two ends leaves :circle: × 0 = 0.

Laws are not the only rules you use. "Multiply before you add" says that $2+3\times4$ is 14, but this is an agreement about how to read a line of symbols, and a society that read from left to right would get 20 and need brackets to write 14. Nobody can agree that :circle: + :square: and :square: + :circle: differ. The cutting law is why the agreement was worth making: it lets $3\times4+3\times5$ stand for the cut array without a bracket in sight.

Taking away and sharing obey neither the swap nor the regrouping, as a few numbers show. $8-3$ is 5, while $3-8$ is no whole number. $(10-5)-2$ is 3 but $10-(5-2)$ is 7, and $(24\div4)\div2$ is 3 but $24\div(4\div2)$ is 12.

Now we can say what a number system is. The whole numbers obey the laws because pebbles do. But the laws never mention pebbles; they describe how two operations behave. So a {term: number system} is anything at all with two operations obeying them, and whatever can be derived from the list holds in every number system at once. Some we shall meet count nothing: numbers for debts, and numbers on a clock face, where 5 hours after 10 o'clock is 3 o'clock, and where every law on the list still holds.
