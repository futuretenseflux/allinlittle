---
title: How big, roughly
---

The last problem is a license to fence numbers in. Since 40 is less than 47, $40\times30<47\times30$ by the rule you proved, and since 30 is less than 36, $47\times30<47\times36$ by the same rule after a swap. In the same way $47\times36<50\times36<50\times40$. So without a single carry, $1200<47\times36<2000$. The nines could not see the difference between 1692 and 1629, and neither can this fence; but a lost carry that gives 692, or 16,920, falls outside it at once. Two checks with their blind spots in different places are worth more than one.

A fence is also the right tool for asking how big a number is. The first answer is its number of digits, and a digit count can be made exact: a number has three digits when it is at least 100 and less than 1000, four when it is at least 1000 and less than 10,000, and so on up the ladder. Take a product of two numbers of two digits each. Each is at least 10, so the product is at least $10\times10=100$. Each is less than 100, so the product is less than $100\times100=10{,}000$. It has three digits or four, and not one product was computed to find it out. The order rule did it for every pair at once.

Now a question without a ladder. How many seconds are in a year? There are $60\times60=3600$ in an hour, and a day has 24 hours. That makes more than $20\times3000=60{,}000$ seconds in a day, and fewer than $25\times4000=100{,}000$. A year has 365 days, which is more than 300 and fewer than 400, so a year holds more than $300\times60{,}000=18{,}000{,}000$ seconds and fewer than $400\times100{,}000=40{,}000{,}000$. That is eight digits, between eighteen and forty million, and we have not yet done anything careful.

To narrow it, round each factor to one significant figure, that is, to a single nonzero digit followed by zeros. An hour of 3600 becomes 4000, a day of 24 hours becomes 20, a year of 365 days becomes 400, and the product is $4000\times20\times400=32{,}000{,}000$. Two of the roundings went up and one went down, and errors that point in opposite ways partly cancel. The exact count is $3600\times24\times365=31{,}536{,}000$, which is thirty million to one figure.

The fences are proofs. The rounded product is only a suggestion, a cheap one, and the fences say how far it can be trusted.

:::try P7
**Before you turn the page.** Prove that the product of a number with four digits and a number with three digits has six or seven digits, and give an example of each. Then estimate to one significant figure the number of heartbeats in an 80-year life, and say which factor contributes the most uncertainty.

:::hint
How small can a number of four digits be, and how small a number of three digits? How large can each be before it gets another digit?
:::
:::hint
Use the rule on order twice: replace each factor by the least it can be, and then by the first number that has one digit more than it is allowed.
:::
:::hint
The product is at least $1000\times100=100{,}000$ and less than $10{,}000\times1000=10{,}000{,}000$. Count the digits of those two numbers. For the heartbeats, multiply a rate per minute by the minutes in a year and by 80.
:::
:::solution
A number with four digits is at least 1000 and less than 10,000; one with three digits is at least 100 and less than 1000. By the rule that multiplying by a nonzero number keeps order, applied to one factor and then to the other, the product is at least $1000\times100=100{,}000$ and is less than $10{,}000\times1000=10{,}000{,}000$. The first of these has six digits, so the product has at least six. The second has eight, and anything less than it has at most seven. So the product has six or seven digits. Both occur: $1000\times100=100{,}000$ has six, and $9999\times999=9{,}989{,}001$ has seven.

For a life of 80 years, take about 70 beats a minute at rest. A year has $60\times24\times365=525{,}600$ minutes, which is about 500,000, and $70\times500{,}000=35{,}000{,}000$ beats a year, then $35{,}000{,}000\times80=2{,}800{,}000{,}000$. With the unrounded figures the total is about 2,900,000,000, so to one significant figure the answer is 3 billion. The factor with the most uncertainty is the rate: a heart at rest beats anywhere between 60 and 100 times a minute and speeds up with exertion, which is nearly a factor of two, whereas the 80 years and the length of the year are known to within a few percent.
:::
:::taught
Fences from the order rule prove how many digits a product has, and rounding to one figure estimates its size.
:::
:::
