---
title: A page that runs
---

The answers to the last problem live inside machines we cannot open, so the machines of this chapter live on the page, where you can. A page of this kind is called a {term: notebook}. It is a column of boxes, and each box is a {term: cell}. Some cells hold words, like the ones you are reading. Some hold instructions for the computer, written in a language called Python, and those are the cells you can change.

Here is one. A delivery van, on an ordinary day, takes about two and a half minutes to cover a kilometer. The cell says so, says the trip is 8 kilometers, and asks for the time.

:::python
minutes_per_km = 2.5
km = 8
print(minutes_per_km * km)
:::

Press *run*. The first time, the page fetches Python, which takes a few seconds; after that the answer appears at once, beneath the cell. To {term: run} a cell is to hand its instructions to the computer and show what comes back. What comes back here is 20.0, and you can read the cell as a sentence to see why. The first line gives the name `minutes_per_km` to the number 2.5. The second gives the name `km` to 8. The third says to print the result of multiplying the two, and `*` is how a keyboard writes the multiplication sign.

The cell is text, and you may type in it. Put 12 where the 8 is and run it again: the same three lines now answer for a trip of 12 kilometers, and the output changes to 30.0. Put 3 where the 2.5 is and the van is slower. Nothing in the cell has to be understood further than that to use it, and nothing breaks if a number is wrong; press *reset* under the cell and it returns to what it was.

That is the whole of what you do in this chapter. Instructions are written for you, you change numbers in them, you run them, and you look at what comes out. Whether to trust what comes out is a separate matter, and a good deal of this book is about that. A cell that multiplies two numbers is certainly not clever. It does one thing, the same way each time, and everything it knows was typed into it by someone.

But look at the number 2.5. Somebody chose it. Where did they get it from? A person who had watched the van for a week would say *about two and a half*, and a person who had not would have to be told. In the next pages we shall want a machine that can arrive at a number like that by itself, from trips it is shown. First, though, a machine that needs no number at all: one that is handed a place, and finds its way across it.

:::try P2 answer="20" ask="Kilometers"
**Try it now.** Change one number in the cell so that it prints 50.0. Which number did you change it to?

:::hint
Which of the two numbers is the length of the trip?
:::
:::hint
The cell multiplies 2.5 by `km`. What must `km` be for the product to be 50?
:::
:::hint
50 divided by 2.5.
:::
:::solution
Change `km = 8` to `km = 20`. Then `2.5 * 20` is 50, and the cell prints 50.0. A 20-kilometer trip at two and a half minutes a kilometer takes 50 minutes.
:::
:::taught
A cell is a sentence you can edit and a machine you can run.
:::
:::
