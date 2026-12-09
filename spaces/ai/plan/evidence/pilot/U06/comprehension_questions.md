# U06 comprehension questions (cold-read test)

The guide says the cold-read model must answer at least four of five comprehension questions from the chapter alone. The readability-test file that defines their form was not available to this build (see build log, gap G2); these are written to be answerable from `chapter.md` only, without the exercises or last page.

1. For *u* = 3*w* + 1 and *L* = *u*², the chapter's table at *w* = 1 has a column that closes on 8. What is that column measuring, and why is its value 8?
2. In the four-step graph of *L* = (*w*·*x* + *b* − *y*)², what local slope does the multiply node *m* = *w*·*x* hand to *w*, and what does it hand to *x*?
3. In the expression *w*·*w* at *w* = 3, two shares of 3 arrive at *w*. What does the engine do with them, and why is that the right thing to do?
4. Why does the engine visit nodes in order of their creation stamps, largest first, during the backward pass?
5. In the chapter's timing table, numerical slopes are faster than the engine at 1, 10 and 100 knobs but slower at 1,000. Give the chapter's explanation for both halves of that result.

---

## Answers

1. It is the change in *L* divided by the change in *u*: how fast *L* moves for each unit that *u* moves, the slope of the second stage on its own. It closes on 8 because the slope of *u*² with respect to *u* is 2*u* (the power rule), and at *w* = 1, *u* = 4.
2. It hands *w* the value of *x*, and hands *x* the value of *w*: each input of a multiply node is handed the other input's value.
3. It adds them, giving 6. A nudge in *w* travels along both routes at once and both effects arrive at the product, so the total effect is the sum; the U03 slope of *w*² is 2*w* = 6, and `numeric_slope` agrees.
4. A node is made only after its inputs, so every node that uses a given node has a larger stamp. Visiting largest stamps first means every node that used a node has passed its share back before that node is visited, so its slope is complete when it is passed on.
5. Each engine node is a Python instance with attributes and lists, so the engine pays a large fixed overhead per operation (about a hundred times a plain run at 100 knobs, against about five by operation count); that makes it slower at small sizes. But the overhead does not grow with the knob count, while numerical slopes need one more run per knob, each run also larger, so their time grew about 64-fold and 132-fold per tenfold step against about 11-fold and 15-fold for the engine, and by 1,000 knobs the engine is more than six times faster.
