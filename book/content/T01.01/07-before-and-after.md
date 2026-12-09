---
title: Before and after
---

Ten is nine and one. A hundred is ninety-nine and one, and a thousand is 999 and one: each place value is one more than a row of nines, and that single fact was all the digit sum needed. It also explains the check on $47\times36$. The number 47 leaves 2 and 36 leaves 0, so their product is a multiple of 9, and the digit sum of 1692 is 18, which agrees. It agrees with 1629 as well, because a digit sum cannot tell one order of digits from another.

So the test can accuse and cannot acquit. If the remainders differ, the answer is certainly wrong. If they agree, all we have learned is that this test is blind to whatever mistake was made. A better check looks at size, and to use size we have to say what it is.

Pour three pebbles into one bag and eight into another, and match them. Three pairs form and five pebbles are left over: the 8 is the 3 with five more poured in. That is what *less than* means. A whole number :circle: is {term: less than} :square: when some whole number other than 0 can be added to :circle: to give :square:, and we write :circle: < :square:. So $3<8$, because $3+5=8$. The definition uses nothing but adding, so the laws of adding are already laws about order. Match any two bags and either both empty together or one has pebbles left over; that is, any two whole numbers are equal or one is less than the other.

Set the whole numbers in a row, each one pebble further along than the last, and less than becomes *to the left of*. The number you add is then a hop.

:::figure
```fig
const u = 38, x = i => 28 + i * u, y = 52, hop = (a, b, up, k) => {
  const e = up ? y - 8 : y + 36, c = up ? e - k : e + k;
  return [path(`M${x(a)} ${e} Q${(x(a) + x(b)) / 2} ${c} ${x(b)} ${e}`, 'none s-red thick'), text((x(a) + x(b)) / 2, up ? e - k / 2 - 7 : e + k / 2 + 19, 5, { cls: 't-red' })];
};
const ticks = Array.from({ length: 13 }, (_, i) => [rect(x(i) - .7, y - 5, 1.4, 10, 'ink'), text(x(i), y + 25, i)]);
return svg(520, 145, rect(x(0), y - .7, 12 * u, 1.4, 'ink'), ticks, hop(3, 8, true, 40), hop(7, 12, false, 40));
```
Slide both ends of the hop from 3 to 8 along by 4, and the hop of 5 lands from 7 to 12.
:::

That is adding the same number to both sides. Written out: $3<8$ because $3+5=8$. Then $8+4=(3+5)+4=(3+4)+5$, by swapping and regrouping, and this says that $3+4$ plus the same 5 gives $8+4$, so $3+4<8+4$. The proof used the 5 and never looked at what it was, except that it is not 0, and it never looked at 3, 8 or 4; so adding any whole number to both sides of a less-than leaves it standing.

Multiplying is more delicate, and is left to you.

:::try P6
**Try it now.** From the definition of *less than*, prove that if $3<8$ then $3\times5<8\times5$. Then state the general rule in words, and prove it. Explain why multiplying by 0 breaks it.

:::hint
Start from $3+5=8$. What is $8\times5$, written as a product of a sum?
:::
:::hint
$8\times5=(3+5)\times5$, and the cutting law splits it. What have you got once the split is made, and what do you need it to be?
:::
:::hint
$(3+5)\times5=3\times5+5\times5$. So $8\times5$ is $3\times5$ with $5\times5=25$ added, and 25 is not 0.
:::
:::solution
Since $3<8$, there is a whole number other than 0, here 5, with $3+5=8$. By the cutting law $8\times5=(3+5)\times5=3\times5+5\times5$. So $3\times5$ with 25 added gives $8\times5$, and 25 is not 0. By the definition, $3\times5<8\times5$.

In words: if one number is less than another, then multiplying both by the same number other than 0 keeps them in order. For the proof, let the first be less than the second by some nonzero amount, so that the second is the first plus that amount. Multiply by the number other than 0: the cutting law makes the second product equal to the first product plus the amount times that number. This is not 0, because an array with at least one row and at least one column has at least one dot. So the first product is less than the second.

Multiplying by 0 breaks it because the extra amount becomes the amount times 0, which is 0, and the definition asks for a difference that is not 0. Concretely, $3<8$ but $3\times0=0=8\times0$, and no number is less than itself.
:::
:::taught
Multiplying by a nonzero number keeps order because the gap between two numbers is multiplied too, and a nonzero gap multiplied by a nonzero number is still nonzero.
:::
:::
