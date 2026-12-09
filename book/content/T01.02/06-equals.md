---
title: What the equals sign says
---

Nothing in the statement of the last problem suggested grouping the factors in that way. What did? The outer pair, $n$ and $n+3$, add to $2n+3$, and so do the inner pair, $n+1$ and $n+2$. Two products of pairs with the same sum are close to each other, and here they differ by 2: they are $m$ and $m+2$ for $m=n^2+3n$. A floor $m$ wide and $m+2$ deep, with one more tile added, is a square of side $m+1$, because $(m+1)^2=m^2+2m+1=m(m+2)+1$. So the guess could have been reasoned out; computing the four cases only told us that something was there to find.

The proof ends in a sign that has been used all through this chapter, and it deserves to be read carefully. The equals sign says that two names name one number. The numbers $n(n+1)(n+2)(n+3)+1$ and $(n^2+3n+1)^2$ are two names, and for every whole number $n$ they name the same number; a statement of that kind is an {term: identity}. Compare $n^2+3n+1=29$. Here the sign asks a question, namely for which $n$ the two names agree. The answer is $n=4$, and no other value will do, since the left side grows when $n$ does. Such a question is an {term: equation}, and the values that answer it are its {term: solutions}. An identity claims that every value is a solution.

The same line of symbols can be read either way, with different results. Take $(a+b)^2=a^2+b^2$. As a claim about every pair of numbers it is false, and $a=b=1$ is enough to refute it. As an equation it has solutions. The floor of side $a+b$ has the red room, the blue room, and two gold rooms, so the two sides agree exactly when the gold rooms are empty, which happens when $a=0$ or $b=0$. An identity falls to one value that fails it and cannot be raised by any number of values that pass; the chords of the first chapter agreed five times. What raises an identity is a reason that never looks at the values, such as a floor of unnamed sides.

Reasons can be long, and long reasons contain mistakes. There is a program, called {term: Lean}, built to read proofs. It will accept a claim about all whole numbers only when it is given a proof that it can check line by line, from the laws, and it is not moved by confidence. For equations between expressions it has a method called `ring`, which rewrites both sides with the laws listed earlier in this chapter and compares what is left. Below are two claims. The first is the identity proved with the floor, and the second is the false one. Press the button, and a window opens with the real Lean running inside it; the first time, it takes perhaps half a minute to wake. The first claim should pass without complaint. The second should be underlined in red. Click on it and Lean shows where it got stuck: it needs $ab\cdot2+a^2+b^2=a^2+b^2$, and cannot have it. The two forgotten rooms are standing on the left.

:::lean
```lean
import Mathlib

example (a b : ℕ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by ring

-- Lean will refuse this one. Repair it.
example (a b : ℕ) : (a + b)^2 = a^2 + b^2 := by ring
```
Lean writes ℕ for the whole numbers; the first line reads "for any whole numbers a and b".
:::

Change the right side of the second claim until the red line goes away. Then ask Lean to confirm your own expansion of $(a+b)^3$.
