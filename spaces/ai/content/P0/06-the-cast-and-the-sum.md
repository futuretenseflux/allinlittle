---
title: The cast and the Sum
---

Every card in the chapter so far came out of two places: a grid, and five dots. They are small, and they are meant to be. The book will keep going back to a few small worlds, because a new idea is cheaper to meet in a place you already know. There are four. The first you have walked through.

:::figure
```fig
const T = 125, lab = (x, s) => text(x + T / 2, 168, s);
const maze = x => { const W = ['#.###', '#...#', '###.#', '#...#', '#.###']; return g({}, grid({ x: x + 7, y: 12, rows: 5, cols: 5, size: 22, cls: (r, c) => W[r][c] === '#' ? 'ink s-ink' : 'none s-ghost' }), circle(x + 7 + 33, 12 + 11, 7, 'ink'), circle(x + 7 + 55, 12 + 99, 7, 'gold s-ink')); };
const page = x => g({}, ['Maria', 'Chen', 'Olusegun', 'Ivan', 'Aiko'].map((n, i) => text(x + 14, 28 + i * 20, n, { anchor: 'start', cls: 'small' })));
const D = ['########', '......#.', '.....#..', '....#...', '...#....', '...#....', '...#....', '...#....'];
const digits = x => grid({ x: x + 6, y: 12, rows: 8, cols: 8, size: 14, cls: (r, c) => D[r][c] === '#' ? 'ink s-ink' : 'none s-ghost' });
const P = [[16, 30], [30, 46], [22, 60], [40, 28], [36, 62], [14, 76], [46, 46], [74, 90], [90, 74], [100, 100], [84, 104], [100, 84], [110, 64], [64, 100]];
const scatter = x => g({}, P.map((p, i) => circle(x + 4 + p[0], 12 + p[1], 5, i < 7 ? 'red' : 'blue')));
return svg(560, 180, maze(0), lab(0, 'the Maze'), page(145), lab(145, 'the Page'), digits(290), lab(290, 'the Digits'), scatter(435), lab(435, 'the Scatter'));
```
The four worlds: a grid with a start and a goal, a list of names, handwritten digits as a grid of pixels, and points in the plane.
:::

The {term: Maze} you know. The {term: Page} is a list of names, a few thousand of them, and later a whole book. The {term: Digits} are small images of handwritten numbers, eight pixels by eight. The {term: Scatter} is a cloud of points on a plane, in two clumps or a spiral or a pair of crescents, and the five trips of the van were its smallest member. Each world is generated or bundled so it runs on your own computer, and each will be asked to answer the Five Questions again and again. Every card that comes out joins the others, and the whole collection is {term: the Atlas}. This chapter has put two in it, and each later chapter adds its own.

One question comes with the worlds. It is the same in every part of the book, and it is a short one: *can a machine add?*

Ask it of the two machines of this chapter. The maze machine tries moves in a grid and is stopped by walls. Could it be given two numbers and made to answer with their sum? What would the grid be, and what would count as a goal? The knob machine learned a rate from five examples of a van. Could it learn to add, if it were shown enough pairs of numbers with their sums? What would its one knob have to become?

Write down a guess for each, and a reason. The guess does not have to be right, and nothing in this chapter says whether it is. The book is divided into seven {term: Books}, and the question will be asked again in each of them, and each time the answer will come out of a different kind of machine. When the book is done you will own the shortest honest summary of artificial intelligence that this subject has, and it will be the sequence of those answers.

Everything you have done so far was to change a number in instructions someone else wrote. To write the instructions, you need a language that the machine understands, and enough algebra to say exactly what a set of instructions means. That is the next chapter, *Numbers and names*, and it gives the Sum its first answer.

:::ledger
### The machine that tries
Given: the grid, its walls, a start and a goal. Shape: a path of moves. Goal: reach the goal in the fewest moves. Finder: before use, nothing; at use, try every move from the nearest places first until the goal is touched. Evidence: every nearer place was tried first, so no shorter path was missed. **Moved** (from a person with a pencil): Finder, the trying is done by machine and done completely.

### The machine with one knob
Given: five examples of distance and time. Shape: one number, the knob; the guess is knob times distance. Goal: the smallest total miss on the five examples. Finder: before use, the nudge, repeated; at use, one multiplication. Evidence: the miss on the five examples; nothing yet about new examples. **Moved** (from the machine that tries): Given, examples instead of rules; Finder, the work is done before use.

### Search and learning
Search finds an answer at use time by trying possibilities against known rules. Learning changes adjustable numbers using examples so that later answers are better.

### The Sum
Can a machine add? Your guess for the machine that tries, and for the machine with one knob, is still open.

### The seven Books
| Book | Title | What changes |
|---|---|---|
| I | Numbers that learn | A learner is built from nothing. |
| II | Thinking by search and rule | The Finder moves to use time. |
| III | Learning from data | The Shape varies. |
| IV | Deep learning | Shapes are stacked deep. |
| V | Making | The Goal becomes making data. |
| VI | Acting | The Given becomes the learner's own actions. |
| VII | The present | The scale changes, and learned machines go back inside search. |
:::
