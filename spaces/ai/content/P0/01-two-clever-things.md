---
title: Two clever things
---

A phone on a car dashboard works out a way across town. You give it a street name and a second later a line crosses the map, turning where it should and keeping clear of the bridge that is closed for repairs. Nobody told the phone the way. It found one, and if you ask again from the same corner it finds the same one.

Another phone, in a pocket, guesses the word you are about to type. You write *see you at* and it offers *noon*, then *home*, then *the*. It is wrong often and right often enough that your thumbs have learned to trust it. Ask it again from the same three words and it offers the same three.

Both look clever. We shall call anything that takes something in and hands an answer back a {term: machine}, and ask whether these two machines are doing the same kind of work.

Start with the route finder. A town is a set of streets, each with a length, and a route is a list of streets that joins two corners. Which of two routes is better is not in doubt: the one with the smaller total length. So the phone has something definite to look for, and a way to tell when it has found it. Nothing in that needs the phone to have met your town before. Give it a town it has never seen, and it can still work.

Now the word guesser. Try to write the rule that says what follows *see you at*. There is no rule. Neither *noon* nor *home* is correct; each is more or less likely, and what makes it so is how people write. A phone that guesses well has to have been shaped by a great many sentences that people did write. Give it a language it has never been shaped by and it has nothing to offer.

So one machine is handed the rules of a place and works out an answer when you ask. The other is shaped by examples, before you ask, and when you do ask it answers at once. That is a first, rough difference, and it is already more than the word *clever* said. To make it exact we need to look inside, and neither phone can be opened. What we can do is build a very small machine of each kind, on the page, and watch it work.

The rest of this chapter is those two machines, a few questions to ask of both, and what the answers to those questions come to. You will not write anything. Every change you make will be to a number that is already there.

:::try P1
**Before you turn the page.** For the route finder and for the word guesser, write down what you think each one is given and what it hands back. Then say which of them could be wrong, and how you would find out that it was.

:::hint
The route finder is given a town. What is the word guesser given, and when did it get it?
:::
:::hint
A wrong route can be checked against another route. A wrong guess at a word has no other word to be checked against, only what you meant to type.
:::
:::solution
The route finder is given a map: the streets, their lengths, a start and a goal. It hands back a list of streets. It can be wrong only if a shorter route exists, and you can test that by finding one.

The word guesser is given the words typed so far, and behind them everything it was shaped by earlier. It hands back a few words. It cannot be wrong in that sense, since *noon* and *home* may both be fine; it can only be unlikely, and you find that out by watching what people type next.
:::
:::taught
Two machines can both be called clever and differ in where their answers come from.
:::
:::
