---
title: Four fields
---

Cut the rectangle at the tens and it falls into four fields, and the school layout turns out to be bookkeeping for them.

:::figure
```fig
const u = 6.2, x0 = 34, y0 = 34, a = 40 * u, b = 7 * u, c = 6 * u, d = 30 * u;
const gap = 'stroke:var(--paper);stroke-width:2.5';
const fields = [
  rect(x0, y0, a, c, 'blue', { style: gap }), rect(x0 + a, y0, b, c, 'blue', { style: gap + ';opacity:.5' }),
  rect(x0, y0 + c, a, d, 'red', { style: gap }), rect(x0 + a, y0 + c, b, d, 'red', { style: gap + ';opacity:.5' }),
];
const names = [text(x0 + a / 2, y0 + c / 2 + 6, '240', { cls: 'on' }), text(x0 + a + b / 2, y0 + c / 2 + 6, '42'),
  text(x0 + a / 2, y0 + c + d / 2 + 6, '1200', { cls: 'on' }), text(x0 + a + b / 2, y0 + c + d / 2 + 6, '210')];
const sides = [brace(x0, y0 - 6, x0 + a, y0 - 6, '40', 'top'), brace(x0 + a, y0 - 6, x0 + a + b, y0 - 6, '7', 'top'),
  brace(x0 - 6, y0, x0 - 6, y0 + c, '6', 'left'), brace(x0 - 6, y0 + c, x0 - 6, y0 + c + d, '30', 'left')];
const X = 440, Y = 78;
const layout = [
  text(X, Y, '47', { anchor: 'end' }), text(X, Y + 28, '× 36', { anchor: 'end' }), rect(X - 62, Y + 39, 68, 1.4, 'ink'),
  text(X, Y + 68, '282', { anchor: 'end', cls: 't-blue' }), text(X + 16, Y + 68, '= 240 + 42', { anchor: 'start', cls: 'small t-blue' }),
  text(X, Y + 98, '1410', { anchor: 'end', cls: 't-red' }), text(X + 16, Y + 98, '= 1200 + 210', { anchor: 'start', cls: 'small t-red' }),
  rect(X - 62, Y + 111, 68, 1.4, 'ink'), text(X, Y + 140, '1692', { anchor: 'end' }),
];
return svg(560, 290, fields, names, sides, layout);
```
The same four fields as the long-multiplication layout: blue is the 6, red the 30, and the wide field in each is the 40.
:::

In the picture the 6 is the blue strip and the 30 the red one; the wide field in each is the 40 of 47 and the narrow one the 7. The first line of the layout is the two blue fields, $240+42$. The second is the two red ones, $1200+210$, a line that has moved one place left because $30=3\times10$. A carry is a field running over its column: 42 has a ten too many for the ones, and the ten moves up. The last line adds the fields, in whatever order is convenient, which the swap and the regrouping allow. You trusted this procedure before you could have said why it works.

One more piece of schoolroom folklore is still waiting for its reason. Add the digits of a number, and add again if you must: 4752 gives $4+7+5+2=18$. Both 4752 and 18 are multiples of 9. Try 5000, whose digit sum is 5. Divide it by 9, and the remainder is 5. The claim, which you have probably met, is that a number and its digit sum always leave the same remainder when divided by 9.

That is odd, because the digit sum throws the places away. It treats the 4 of 4752 as if it were a 4 and not four thousand. And it is odd in another way: the trick belongs to 9. Divide by 7 instead and 4752 leaves 6, while 18 leaves 4. Something about ten and nine is in the numeral already.

The trick is used to check arithmetic, and is called casting out nines. Replace each factor by the remainder of its digit sum on division by 9, multiply those two small numbers, and compare the remainder of that product's digit sum with the digit sum of your answer. If they differ, you have made a mistake. What does it tell you when they agree?

:::try P5
**Find the reason.** Show that 4752 and its digit sum $4+7+5+2$ leave the same remainder on division by 9, by writing 4752 as $4\times1000+7\times100+5\times10+2$ and $1000=999+1$, and so on. Explain why the argument works for every numeral. Use it to check $47\times36=1692$ by casting out nines, and show that the check would miss the error $47\times36=1629$.

:::hint
Replace 1000 by $999+1$, 100 by $99+1$ and 10 by $9+1$, then cut: $4\times(999+1)$ is $4\times999+4$.
:::
:::hint
After the cutting, 4752 is the sum of $4\times999$, $7\times99$ and $5\times9$, plus the digits $4+7+5+2$. Is each of the first three a multiple of 9?
:::
:::hint
$999=9\times111$, $99=9\times11$ and $9=9\times1$. For the check, write 47 as $9\times5+2$ and 36 as $9\times4$ and multiply them by cutting.
:::
:::solution
By the cutting law, $4\times(999+1)=4\times999+4\times1$, and likewise for the other places, so with a regrouping $4752=(4\times999+7\times99+5\times9)+(4+7+5+2)$. Since $999=9\times111$, $99=9\times11$ and $9=9\times1$, the first bracket is $9\times(4\times111+7\times11+5\times1)$, a multiple of 9 by the cutting law again. So 4752 is a multiple of 9 plus 18, and leaves the remainder that 18 leaves, namely 0; in fact $4752=9\times528$.

The argument works for every numeral. Each place is worth 10, 100, 1000 and so on, and each of these is one more than a row of nines: 9, 99, 999. A digit in that place contributes the digit times the nines, a multiple of 9, plus the digit itself. Whatever the numeral is, only the digits survive.

For the check, 47 has digit sum 11 and leaves remainder 2, since $47=9\times5+2$; 36 has digit sum 9 and leaves 0, since $36=9\times4$. Cutting gives $(9\times5+2)\times(9\times4)=9\times(5\times36+2\times4)$, so the product is a multiple of 9 and should leave remainder 0. The digit sum of 1692 is 18, which leaves 0, so the check passes. But 1629 has the same digits, hence the same digit sum 18 and the same remainder 0, so the check passes the wrong answer too.
:::
:::taught
A number and its digit sum leave the same remainder on division by 9 because every place value is one more than a multiple of 9.
:::
:::
