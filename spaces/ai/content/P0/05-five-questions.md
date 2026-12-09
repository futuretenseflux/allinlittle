---
title: Five questions
---

The knob settles at 2.4 and the machine that tries touches its goal. Now ask both the same five things, in the same words, and see what each answers.

What is it given? What form does its answer take? What counts as a good answer? How does it find a good one? Why should we believe it? We shall call the five *Given*, *Shape*, *Goal*, *Finder* and *Evidence*, and they are the Five Questions. The Finder has two parts that matter. Work done *before use* is done once, ahead of any question. Work done *at use* is done each time a question arrives.

The maze machine is given the grid, its walls, a start and a goal. Its answer takes the shape of a path of moves, and a good one reaches the goal in the fewest. Its Finder does nothing before use and all of its trying at use, nearer squares first. It earns belief because every square nearer than the goal was tried before the goal was, so no shorter path was missed. The knob machine is given five trips. Its answer is one number, and a good one has the smallest total miss on the five. Its Finder does the nudging before use, and at use it does a single multiplication: 2.4 times 7 kilometers is 16.8 minutes, with no trying at all. What earns belief is the miss on the five trips and nothing else.

Five answers filled in make a {term: card}, and here are the two.

:::figure
```fig
const L = [['Given', 'the grid, start and goal', 'and the walls'], ['Shape', 'a path of moves', ''], ['Goal', 'fewest moves to the goal', ''], ['Finder', 'before use: nothing', 'at use: nearest squares first'], ['Evidence', 'no nearer square was', 'left untried']];
const K = [['Given', 'five examples of', 'distance and time'], ['Shape', 'one number, the knob', ''], ['Goal', 'least total miss on the five', ''], ['Finder', 'before use: the nudge', 'at use: one multiplication'], ['Evidence', 'the miss on the five;', 'nothing on new cases']];
const hot = i => i === 0 || i === 3;
const card = (x, name, rows, mark) => g({}, rect(x, 0, 270, 330, 'none s-ink'), text(x + 135, 30, name, { cls: 'it' }),
  rows.map((r, i) => g({}, mark && hot(i) ? rect(x + 3, 46 + i * 56, 264, 52, 'gold') : '', text(x + 12, 68 + i * 56, r[0], { anchor: 'start', cls: mark && hot(i) ? '' : 't-blue' }), text(x + 92, 66 + i * 56, r[1], { anchor: 'start', cls: 'small' }), text(x + 92, 86 + i * 56, r[2], { anchor: 'start', cls: 'small' }))));
return svg(560, 330, card(0, 'The machine that tries', L, false), card(290, 'The machine with one knob', K, true));
```
The two cards. On the right, the answers that moved are on gold.
:::

Put the cards side by side and some answers have moved and some have not. Every answer reads differently, since one machine finds paths and the other fits a line, so what is worth marking is what changed in how the machine gets its answer. That mark is {term: Moved}, and a card's Moved line names the answers that changed from its nearest relation, the most important first. Compared with the maze machine, the knob machine moved in two places. Its Given is examples instead of rules, and its Finder does its work before use. A person with a pencil is the maze machine's nearest relation, and what moved from there is the Finder: the trying is done by a machine, and done completely.

Evidence differs too, and we shall leave it as a worry. A small miss on the five trips says nothing yet about a sixth.

Two words can now be defined by what the machines do. {term: Search} finds an answer at use time, by trying possibilities against rules it has been given. {term: Learning} changes adjustable numbers using examples, so that later answers are better. The route finder of the first page searches, and the word guesser learned. Neither word means smart or dull. Each suits a different Given, and the last Book of this one joins them.

:::try P5
**Fill a card.** A spelling checker suggests the dictionary word nearest to what you typed, counting how many letters would have to change. Write its card, five answers each in under twelve words. Then say which of our two machines it moves from, and which answers moved.

:::hint
What is the checker given, besides the word you typed?
:::
:::hint
Is there any work it does before you type? Compare with the maze machine.
:::
:::solution
Given: a dictionary, and the word typed. Shape: one word from the dictionary. Goal: the fewest letters changed. Finder: before use, nothing; at use, compare with every word and keep the closest. Evidence: no dictionary word is closer by that count.

It moves from the maze machine, and not far: the Given is a dictionary where the maze had a grid, and the Shape is a word where the maze had a path. The Finder is the same, all at use, trying and keeping the best. It is a search.
:::
:::taught
A card is five plain answers, and Moved marks the ones that differ from the nearest relation.
:::
:::
