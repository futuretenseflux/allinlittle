# T01.07 Clock arithmetic

**Gate.** If you can answer these five questions without error, you may skip this chapter. First, find the inverse of 7 modulo 31, and say why 6 has no inverse modulo 15. Second, compute $2^{100}$ modulo 13 without a calculator. Third, find all $x$ with $x\equiv 2 \pmod 5$ and $x\equiv 3 \pmod 7$. Fourth, say what must be checked for multiplication of remainders to make sense, and check it. Fifth, explain in three sentences why RSA decryption undoes encryption. If any of these is unfamiliar, read on; the words will be explained as they are needed.

## 1. Throwing numbers away

It is nine o'clock. A parcel will arrive in a hundred hours. At what time of day should you be at the door?

You could count forward a hundred hours on your fingers, but nobody does. You notice instead that every twelve hours the clock comes back to where it was, so twelve hours might as well be none. A hundred hours is eight full turns of the clock and four hours more; the eight turns change nothing; nine and four make thirteen, which the clock calls one. Be at the door at one o'clock.

Look at what you did. You were asked about the number 109 and you answered a question about the number 1. You threw away almost everything about the number, kept only what was left after removing twelves, and the answer was still right. This chapter is about that act of throwing away. It turns out to be one of the most productive things one can do with a whole number, and by the end of the chapter it will be guarding secrets.

Here is a second question of the same kind, with nothing to do with clocks. What is the last digit of $7^{2026}$? The number itself has more than seventeen hundred digits. No one will ever write it down for you. And yet its last digit can be found on the back of an envelope.

**Problem T01.07-P1.** Before reading on, write down the last digits of $7^1, 7^2, 7^3$ and so on up to $7^8$. You need only the last digits, not the powers. (How do you get the last digit of $7^3$ from the last digit of $7^2$? Decide, and then ask yourself why you are allowed to.) Predict the last digit of $7^{2026}$. Then answer a second question: which digits can end a perfect square?

You will have found 7, 9, 3, 1, and then 7, 9, 3, 1 again. The pattern has length four; 2026 leaves remainder 2 when divided by 4; so the last digit is the second in the pattern, which is 9.

The question in the brackets matters more than the answer. To find the last digit of $7^3$ you multiplied 9 by 7, not 49 by 7. You replaced 49 by its last digit before multiplying, and trusted that the last digit of the product would not notice. That trust needs a reason. The clock needed the same reason: we replaced 100 by 4 before adding. In both cases we did arithmetic with remainders in place of numbers, and assumed the remainders would not betray us.

The second question has a similar answer. The last digit of $n^2$ depends only on the last digit of $n$, so ten squarings settle everything: the last digits of $0^2, 1^2, \dots, 9^2$ are 0, 1, 4, 9, 6, 5, 6, 9, 4, 1. A perfect square ends in 0, 1, 4, 5, 6 or 9, and never in 2, 3, 7 or 8. So the number 2,026,017 is not the square of any integer, and we know this without computing a square root. Keep this fact in your pocket. Remainders have given us a proof that something is impossible, and that will be their most important use.

We have met this situation before. In the chapter on fractions, $\tfrac12$ and $\tfrac36$ were declared to be the same number, and then we had to check that adding them gave the same answer whichever name we used. That was the move we called GLUE: declare some things equal, then check that every operation respects the declaration. We are about to GLUE again. This time the things declared equal are whole numbers that differ by a multiple of twelve, or of ten, or of any number we choose, and the check will take three lines.

First the declaration needs a name. Fix a positive integer $n$, called the modulus. We say that $a$ is congruent to $b$ modulo $n$, and write $a\equiv b \pmod n$, when $n$ divides $a-b$; in the notation of divisibility, $n\mid a-b$. So $109\equiv 1 \pmod{12}$ because $12\mid 108$, and $2026\equiv 2 \pmod 4$ because $4\mid 2024$. The sign $\equiv$ is chosen to look like an equals sign because congruence behaves like equality in every way we will need: it is an equivalence relation. Check the three properties. Every $a$ is congruent to itself, since $n\mid 0$. If $n\mid a-b$ then $n\mid b-a$, so congruence is symmetric. If $n\mid a-b$ and $n\mid b-c$, then $n$ divides their sum $a-c$, so congruence is transitive.

What does congruence say in terms of remainders? Write $a=qn+r$ and $b=q'n+r'$ with remainders $r,r'$ between 0 and $n-1$, as division with remainder allows. Then $a-b=(q-q')n+(r-r')$, and $r-r'$ lies strictly between $-n$ and $n$. Hence $n\mid a-b$ exactly when $n\mid r-r'$, and the only multiple of $n$ in that range is 0, so exactly when $r=r'$. Two integers are congruent modulo $n$ precisely when they leave the same remainder on division by $n$. Every integer is therefore congruent to exactly one of $0,1,\dots,n-1$, and the equivalence relation sorts the integers into $n$ classes, one for each possible remainder. On the clock, $n=12$; for the days of the week, $n=7$. If today is Monday, in 1000 days it is the day with remainder $1000 \bmod 7=6$ days after Monday, which is Sunday, because $1000=142\cdot 7+6$.

## 2. The clock as a number system

Name the classes first. For an integer $a$, the residue class of $a$ modulo $n$ is the set of all integers congruent to $a$. We write it $[a]$, with the modulus understood from context. So modulo 12 the class $[1]$ is the set $\{\dots,-23,-11,1,13,25,\dots\}$, and $[1]=[13]=[-11]$ are three names for the same object. The set of all $n$ classes is written $\mathbb{Z}/n$, read "$\mathbb{Z}$ mod $n$". Its elements are $[0],[1],\dots,[n-1]$.

[FIGURE: Figure 1, "The number line wound around a circle". Left panel: the integer number line from -13 to 13 drawn horizontally, tick marks at integers, with the multiples-of-12 offsets marked by arcs of length 12 above the line. Right panel: a circle with 12 equally spaced points labeled 0 to 11 like a clock face, 0 at the top, increasing clockwise. Thin arrows go from the integers 1, 13, 25 and -11 on the line to the single point labeled 1 on the circle, drawn in a different dash style for each so that they stay distinct in grayscale. A caption sentence: "Winding the line around the circle collects each class into one point." Used in the text where the winding is described.]

Figure 1 shows the picture to keep. Take the number line and wind it around a circle of $n$ points, so that after $n$ steps you are back where you started. Each point of the circle collects one class: all the integers that land on it. The act of GLUE is the winding itself. Later, in the chapters on the real numbers, the same picture with a circle of length 1 will wind the whole line $\mathbb{R}$ onto the circle $\mathbb{R}/\mathbb{Z}$, and nothing in the idea will change.

Now we want arithmetic on the classes. The natural definitions are
$$[a]+[b]=[a+b],\qquad [a]\,[b]=[ab].$$
In words: to add two classes, pick a name for each, add the names, and take the class of the result. This is exactly what you did with the last digit of 49 and the clock hour of 100. But the definition has a danger built in. The class $[a]$ has many names, and the rule tells you to pick one. If a different choice of names could give a different answer, then the rule would not define an operation at all; it would be a coin toss. We therefore have to check that the answer does not depend on the names. In the language of the chapter on fractions: the operations must be well defined.

**Problem T01.07-P2.** Prove that multiplication of classes modulo $n$ is well defined: if $a\equiv a'$ and $b\equiv b' \pmod n$, then $ab\equiv a'b' \pmod n$. Then find two nonzero classes modulo 6 whose product is $[0]$, and prove that this cannot happen modulo a prime: if $p$ is prime and $[a][b]=[0]$ modulo $p$, then $[a]=[0]$ or $[b]=[0]$. 

Here is the check, with its kernel stated first.

*Kernel: replace $a$ by $a+kn$ and expand; the result changes by a multiple of $n$.*

Suppose $a'=a+kn$ and $b'=b+ln$ for integers $k,l$. Then
$$a'+b'=(a+b)+(k+l)n,\qquad a'b'=ab+(al+bk+kln)\,n.$$
The first sum differs from $a+b$ by a multiple of $n$, and the product differs from $ab$ by a multiple of $n$. So $[a'+b']=[a+b]$ and $[a'b']=[ab]$: any choice of names gives the same class. The kernel again: changing a name by a multiple of $n$ changes the sum and the product by multiples of $n$, and so the classes do not change.

That is all that GLUE demanded. Compare it with fractions. There the objects were pairs of integers, two pairs were declared equal when they cross-multiplied equal, and the check for addition took a line of algebra with four letters. Here the objects are integers, two are declared equal when they differ by a multiple of $n$, and the check takes the three lines above. The shape is identical: state the relation, form the classes, prove each operation respects the relation. In both cases there is also a reward that we will use constantly. Because the operations are well defined, every law of arithmetic that holds for integers holds for classes. The commutative law, for example, says $[a][b]=[ab]=[ba]=[b][a]$, because $ab=ba$ among integers; the associative and distributive laws, and the facts that $[0]$ and $[1]$ act as identities, transfer in the same way. Every class $[a]$ has a negative $[-a]$ with $[a]+[-a]=[0]$. So $\mathbb{Z}/n$ is a number system in the sense we have been using the phrase: a collection of things that can be added, subtracted and multiplied under the laws of arithmetic. But it is a number system with only $n$ elements.

What did we lose in exchange? One law does not survive, and it is the one you have used so often that you may not have known it was a law. Cancellation says: if $ab=ac$ and $a\neq 0$, then $b=c$. Modulo 6 we have $[2][3]=[6]=[0]$ and $[2][0]=[0]$. So $[2][3]=[2][0]$, but $[3]\neq[0]$. You cannot cancel the 2. The cause is worth naming. A nonzero class $[a]$ is called a zero divisor if some nonzero class $[b]$ satisfies $[a][b]=[0]$. Modulo 6 the classes $[2]$, $[3]$ and $[4]$ are zero divisors, with $[2][3]=[0]$ and $[3][4]=[0]$. If you have solved the second half of P2 you already know why a prime modulus behaves differently: when $p$ is prime and $p$ divides $ab$, Euclid's lemma from the chapter on divisibility says $p\mid a$ or $p\mid b$, and so $[a]=[0]$ or $[b]=[0]$. A prime modulus has no zero divisors, and then cancellation works: from $[a][b]=[a][c]$ and $[a]\neq[0]$ we get $[a]([b]-[c])=[0]$ and so $[b]=[c]$.

This is the first difference between a composite and a prime modulus. It will not be the last. In the next section we shall see that it is the whole difference.

## 3. Inverses

Now that the classes are comfortable objects, we drop the brackets when no confusion is possible. We write $a$ for the class $[a]$ and use $\equiv$, with the modulus named, when we want to stress that two integers name the same class. Both $17\cdot 6\equiv 1 \pmod{101}$ and "$17\cdot 6=1$ in $\mathbb{Z}/101$" will mean this.

The chapter on fractions was built on one need: to solve $bx=a$ one needs the number $1/b$. In $\mathbb{Z}/n$ the same need appears. A class $a$ is called a unit, or is said to have an inverse modulo $n$, if some class $b$ satisfies $ab=1$. The inverse is unique when it exists: if $ab=1=ab'$, multiply by $b$ to get $b'=bab'=b$. This is CHARACTERIZE in miniature, the move that defines a thing by what it does and proves it unique before asking how it is built; here the uniqueness argument is all one ever needs. We write $a^{-1}$ for it. The set of units of $\mathbb{Z}/n$ is written $(\mathbb{Z}/n)^\times$.

Which classes are units? Test small cases. Modulo 7, try $3\cdot 5=15\equiv 1$, so $3$ and $5$ are inverse to each other; $2\cdot 4=8\equiv 1$; $6\cdot 6=36\equiv 1$; so every nonzero class has an inverse. Modulo 12 the classes $2,3,4,6,8,9,10$ cannot have one: if $a$ had an inverse and $ab=0$, then $b=a^{-1}ab=0$, yet $2\cdot 6$, $3\cdot 4$, $8\cdot 3$, $9\cdot 4$, $10\cdot 6$ all give $0$; only $1,5,7,11$ survive, and $5\cdot5=25\equiv1$, $7\cdot 7=49\equiv 1$, $11\cdot11=121\equiv 1$. The survivors are the numbers coprime to 12. That suggests the theorem.

[INSTRUMENT: number-lab | multiplication table mod n | n = 7 and then n = 12; show the full multiplication table of Z/n; color a cell by whether the row class is a unit (one color), a zero divisor (second color) or zero (third color); a toggle to highlight every cell equal to 1 | Before you open it: for n = 7, how many cells in each row show the class 1? Then open n = 12 and find the units; what do they have in common with 12?]

**Theorem (units, L3).** A class $a$ is a unit modulo $n$ exactly when $\gcd(a,n)=1$.

*Kernel: read Bezout's $ax+ny=1$ modulo $n$.*

Suppose $\gcd(a,n)=1$. Bezout's identity from the chapter on divisibility gives integers $x,y$ with $ax+ny=1$. Reduce this equation modulo $n$: since $ny\equiv 0$, we get $ax\equiv 1$. So $x$ is an inverse of $a$. Conversely suppose $ab\equiv 1$. Then $n\mid ab-1$, say $ab-1=nk$, so $ab-nk=1$. Any common divisor of $a$ and $n$ divides the left side and hence divides 1; so $\gcd(a,n)=1$. The kernel again: Bezout's equation, read modulo $n$, is the statement that $x$ is an inverse of $a$. $\square$

This is COMPUTE at work, the move from the chapter where Euclid's algorithm was first met: do not only prove that the inverse exists, say how to find it and at what cost. The proof is already a procedure. Run Euclid's algorithm on $a$ and $n$, work backward to express 1 as a combination, and read off $x$. A small example: the inverse of 12 modulo 35. Euclid's algorithm gives $35=2\cdot 12+11$ and $12=1\cdot 11+1$. Working back, $1=12-11=12-(35-2\cdot 12)=3\cdot 12-35$. Read modulo 35: $3\cdot 12\equiv 1$. The inverse of 12 modulo 35 is 3, and indeed $36=35+1$. The number of steps is that of Euclid's algorithm, which we know is at most about twice the binary length of the numbers, so the inverse can be found quickly even when the numbers have hundreds of digits.

**Problem T01.07-P3.** Find the inverse of 17 modulo 101 by Euclid's algorithm, and use it to solve $17x\equiv 5 \pmod{101}$. Then solve $6x\equiv 4 \pmod{10}$, and explain why it has two solutions modulo 10 and not one.

With the inverse of 17 in hand, the first equation is solved by multiplying both sides by it: $x\equiv 6\cdot 5=30$, and you can check $17\cdot 30=510=5\cdot 101+5$. The second equation behaves differently, and it is worth seeing why from scratch. Trial gives $x=4$ ($6\cdot4=24\equiv 4$) and $x=9$ ($54\equiv4$), and no other class works. The coefficient 6 is not a unit modulo 10, since $\gcd(6,10)=2$, so there is no inverse to multiply by. But the equation $6x\equiv 4 \pmod{10}$ says $10\mid 6x-4$, and since 2 divides 10, 6 and 4, we can divide through by 2: it says $5\mid 3x-2$, which is $3x\equiv 2 \pmod 5$. That equation has a unit coefficient, and the unique solution is $x\equiv 4 \pmod 5$. The integers modulo 10 that are 4 modulo 5 are 4 and 9. Two solutions, because the modulus 10 is twice the new modulus 5.

The same reasoning proves the general rule.

**Theorem (linear congruences, L3).** Let $g=\gcd(a,n)$. The congruence $ax\equiv b \pmod n$ has a solution exactly when $g\mid b$; and then it has exactly $g$ solutions modulo $n$.

*Kernel: divide the congruence by $g$ to get a unit coefficient, solve, and lift the single solution to $g$ classes.*

If $x$ is a solution then $ax-b=nk$ for some $k$; $g$ divides $ax$ and $nk$, so $g\mid b$. Conversely let $g\mid b$ and write $a=ga'$, $b=gb'$, $n=gn'$. The congruence says $n\mid ax-b$, that is $gn'\mid g(a'x-b')$, which is the same as $n'\mid a'x-b'$, or $a'x\equiv b' \pmod{n'}$. Now $\gcd(a',n')=1$, so $a'$ is a unit modulo $n'$ by the unit theorem, and there is exactly one solution $x_0$ modulo $n'$. The integers $x_0,x_0+n',\dots,x_0+(g-1)n'$ are $g$ different classes modulo $n$, and every integer congruent to $x_0$ modulo $n'$ is one of them modulo $n$. So there are exactly $g$ solutions. The kernel again: after dividing by $g$ the coefficient is a unit, and one solution modulo $n'$ becomes $g$ solutions modulo $n$. $\square$

Now the promised result. Take $n=p$ prime. Every class $a\neq 0$ has $\gcd(a,p)=1$, since the only divisors of $p$ are 1 and $p$ and $p\nmid a$. So every nonzero class is a unit. In $\mathbb{Z}/p$ we can add, subtract, multiply and divide by anything but zero, and all the laws hold. This is the word field from the chapter on fractions, where $\mathbb{Q}$ was the one example. Here is a second example, and the first with finitely many elements. It is written $\mathbb{F}_p$ when we want to stress that it is a field, and $\mathbb{F}_p=\mathbb{Z}/p$ is the first member of a family of finite fields that will return in later chapters.

We now have two behaviors. When the modulus is composite, the classes divide into units, zero divisors and zero. When it is prime, there are only units and zero. The rest of the chapter is a study of how far these finite number systems can be pushed. We start with powers.

## 4. Powers and the shuffle

The last digits of $7^k$ cycled with period four. Does every power cycle, and how long is the cycle? Before proving anything, look.

[INSTRUMENT: number-lab | powers mod n | n = 7 with a = 2, 3, 6 in turn; then n = 15 with a = 2, 4, 7; display the sequence a, a^2, a^3, ... reduced mod n, mark the first return to 1 and print the cycle length | Before you open it: for n = 7, predict the cycle length of 2, then of 3. Which cycle lengths occur at all? For n = 15, which values of a never return to 1, and why?]

Modulo 7 you will see $2,4,1$ (length 3), $3,2,6,4,5,1$ (length 6), and $6,1$ (length 2): every nonzero class returns to 1, and the lengths 1, 2, 3, 6 all divide 6. Modulo 15 the class 2 goes $2,4,8,1$, and the class 3 never reaches 1 at all, as it must not, since 3 is not a unit. The count of units modulo 15 is 8, and the cycle lengths of its units are 1, 2 and 4, all dividing 8. The guess is that a unit $a$ modulo $n$ satisfies $a^k\equiv1$ for $k$ equal to the number of units. For a prime modulus the number of units is $p-1$, and the guess becomes: if $p\nmid a$, then $a^{p-1}\equiv 1 \pmod p$.

The proof comes from a single observation, made for a prime first. Take $p=7$ and $a=3$, and multiply each of the classes $1,2,\dots,6$ by 3. You get $3,6,2,5,1,4$: the same six classes in another order. Multiplication by 3 shuffles the nonzero classes. Now multiply all of them together in both orders. The product of the original six is $6!$; the product of the shuffled six is $3^6\cdot 6!$; but they are the same six numbers multiplied in a different order, so the two products are equal, and canceling $6!$ leaves $3^6\equiv1$. Check: $729=104\cdot7+1$.

**Problem T01.07-P4.** Let $p$ be a prime and $p\nmid a$. Show that $x\mapsto ax$ is a permutation of the nonzero classes modulo $p$, that is, a bijection of that set to itself. Then multiply all the nonzero classes together, in two ways, to obtain $a^{p-1}\equiv 1 \pmod p$. (For the first part, you may use the cancellation property proved after P2, and the fact from the chapter on counting that for finite sets of equal size an injective map is surjective.)

*Kernel: multiplying by a unit shuffles the units, so the product of all units equals $a^{\varphi(n)}$ times itself.*

Here $\varphi(n)$, Euler's function, is defined to be the number of units modulo $n$, that is, the number of integers $a$ from 1 to $n$ coprime to $n$. The kernel is stated with the general modulus because the proof never uses that the modulus is prime. Only two things are used: a product of units is a unit, since $(ab)(b^{-1}a^{-1})=1$; and multiplying by a unit $a$ is a permutation of the set $U=(\mathbb{Z}/n)^\times$ of units. For the second, $x\mapsto ax$ sends units to units by the first fact, and $x\mapsto a^{-1}x$ undoes it, so the map has an inverse. Now let $P$ be the product of all the $\varphi(n)$ units. Multiplying every unit by $a$ and multiplying the results gives $a^{\varphi(n)}P$ on the one hand, and, because the results are the same units in another order, $P$ on the other. Since $P$ is a unit, multiply by $P^{-1}$ to get $a^{\varphi(n)}\equiv 1$.

**Theorem (Euler, L3; Fermat for a prime modulus).** If $\gcd(a,n)=1$ then $a^{\varphi(n)}\equiv 1 \pmod n$. In particular, if $p$ is prime and $p\nmid a$ then $a^{p-1}\equiv 1 \pmod p$, and so $a^p\equiv a \pmod p$ for every integer $a$.

The kernel again: a unit shuffles the units, so $P=a^{\varphi(n)}P$, and $P$ cancels. $\square$ (For the last claim, if $p\mid a$ both sides are $0$.)

Notice what kind of argument this is. Nothing about the numbers 7 or 3 mattered. What mattered is that the units can be multiplied, that each has an inverse, and that the whole collection is finite. The same shuffle, run on a smaller collection of units that is closed under multiplication and inverses, will return in the chapter on symmetry as Lagrange's theorem, which says that the size of such a collection divides the size of the whole. It is the Fermat argument with the cycle $a,a^2,a^3,\dots$ playing the part of the small collection.

The cycle deserves a name. For a unit $a$ modulo $n$, the order of $a$ is the least $k\ge 1$ with $a^k\equiv1$; Euler's theorem shows that such a $k$ exists, since $k=\varphi(n)$ works. (L2) The useful fact about the order is that $a^m\equiv 1$ exactly when the order divides $m$. The idea of the proof is division with remainder: if the order is $k$ and $m=qk+r$ with $0\le r<k$, then $a^m=(a^k)^q a^r\equiv a^r$, and minimality of $k$ forces $r=0$. Two consequences. The order of any unit divides $\varphi(n)$, which is why the cycle lengths above divided 6 and 8. And powers of $a$ depend only on the exponent modulo the order, which is the law behind the last digit of $7^{2026}$: the order of 7 modulo 10 is 4, and $2026\equiv 2 \pmod 4$, so $7^{2026}\equiv 7^2=49\equiv 9$. Exponents live in a clock of their own, and the clock's size is the order.

Now a second use of the shuffle, which is not a power at all. Multiplication by a unit shuffles the units; what does the inverse map $x\mapsto x^{-1}$ do? It also shuffles, since $(x^{-1})^{-1}=x$. It pairs each unit with its inverse. Modulo 7: $2$ with $4$, $3$ with $5$, and $1$ and $6$ are their own inverses.

**Problem T01.07-P5.** Let $p$ be an odd prime. Pair each nonzero class modulo $p$ with its inverse to prove Wilson's theorem, $(p-1)!\equiv -1 \pmod p$. (First find which classes are their own inverse. Test the statement for $p=7$: $6!=720=102\cdot 7+6$.)

Wilson's theorem is (L2) in this chapter: you should be able to state it and rebuild the pairing argument from the idea "pair off inverses, and look at what is left". We will use it in the last section, and in a later chapter it becomes the ingredient that proves which primes are sums of two squares.

The converse of Fermat's theorem is the next obvious question. If $a^{n-1}\equiv 1 \pmod n$, is $n$ prime? It would be a cheap primality test, since $a^{n-1}$ modulo $n$ can be computed fast, as we will see. Probe it before trusting it.

**Problem T01.07-P6.** Is $a^{n-1}\equiv 1 \pmod n$ a test for primality? Compute $2^{14}$ modulo 15 and $2^{340}$ modulo 341 ($341=11\cdot31$; look at $2^{10}$). Then take $n=561=3\cdot 11\cdot 17$ with $a=2,3,5,7,11,13$ and record what happens for each.

You will have found that $n=15$ is correctly exposed: $2^{14}\equiv 4$. But $341$ is composite and passes, since $2^{10}=1024=3\cdot 341+1$ gives $2^{340}=(2^{10})^{34}\equiv1$. And $561$ passes for $a=2,5,7,13$ and fails for $a=3$ and $a=11$. Those two are exactly the values with a common factor with 561, so Fermat's theorem does not apply to them; every $a$ coprime to 561 seems to pass. So the converse of Fermat is false, in a strong way: a composite number can fool every base that is allowed. The deeper analysis of primality testing is postponed to a later book. For now, there is a loose end to remember: why does 561 pass for every coprime $a$? The Chinese remainder theorem will tie it off in the next section.

## 5. Two clocks at once

Take the integers $0$ to $14$ and give each a pair of remainders: its remainder modulo 3 and its remainder modulo 5. The number 7 gets the pair $(1,2)$. Figure 2 places each number in a grid with 3 rows and 5 columns, at the cell named by its pair.

[FIGURE: Figure 2, "Fifteen numbers in a 3 by 5 grid". A grid with 3 rows (remainder modulo 3: 0, 1, 2, top to bottom) and 5 columns (remainder modulo 5: 0 to 4, left to right). The integers 0 to 14 are written into the cells at (a mod 3, a mod 5): row 0 reads 0, 6, 12, 3, 9; row 1 reads 10, 1, 7, 13, 4; row 2 reads 5, 11, 2, 8, 14. The grid is drawn with wrap-around hint marks (small arrows leaving the right edge and bottom edge and reentering at the left and top). A path of thin arrows joins 0 to 1 to 2 and so on to 14, each arrow one step down and one step right with wraparound; arrows alternate solid and dashed every five steps so that the path is readable in grayscale. Caption: "Stepping by one moves diagonally; fifteen steps fill every cell once."]

Predict before you look: if you step from $a$ to $a+1$, the remainder modulo 3 goes up by one and so does the remainder modulo 5, each wrapping around at its own clock. So the point in the grid moves one cell down and one cell right, wrapping at the edges. How many steps before the point returns to its start? The row clock returns after 3 steps, the column clock after 5, and both together after 15. In 15 steps the path visits 15 cells, never twice before the end, and there are only 15 cells. Figure 2 shows the path visiting every cell exactly once. Every possible pair of remainders occurs, and occurs for exactly one number between 0 and 14. A number modulo 15 is the same information as a pair, a number modulo 3 and a number modulo 5, with no redundancy and nothing missing.

That is the Chinese remainder theorem for 3 and 5. To state it for any $m$ and $n$ we need the pairs to form a number system too. Let $\mathbb{Z}/m\times\mathbb{Z}/n$ denote the set of pairs $(a,b)$ with $a$ a class modulo $m$ and $b$ a class modulo $n$, with addition and multiplication done in each coordinate separately: $(a,b)+(a',b')=(a+a',b+b')$ and $(a,b)(a',b')=(aa',bb')$. The laws of arithmetic hold in each coordinate, so they hold for pairs. Then define
$$\Phi\colon \mathbb{Z}/mn\to \mathbb{Z}/m\times\mathbb{Z}/n,\qquad [a]_{mn}\mapsto([a]_m,[a]_n).$$
This map has to be checked for being well defined, exactly as in GLUE: if $a\equiv a'\pmod{mn}$ then $mn\mid a-a'$, so $m\mid a-a'$ and $n\mid a-a'$, and both coordinates agree. That $\Phi$ respects both operations is the statement that reducing a sum or a product modulo $m$ is the same as reducing the parts first, which is the check of the previous sections.

**Problem T01.07-P7.** Let $m,n$ be coprime. Prove that $\Phi$ is a bijection, by showing it is injective and then counting. Then find the number below 105 whose remainders on division by 3, 5 and 7 are 2, 3 and 2. (Apply the two-modulus statement twice, with $105=15\cdot 7$ and $15=3\cdot 5$.)

*Kernel: same remainders mean the difference is divisible by both $m$ and $n$, hence by $mn$; then count.*

**Theorem (Chinese remainder theorem, L3).** If $\gcd(m,n)=1$, then $\Phi$ is a bijection that respects addition and multiplication.

Suppose $\Phi(a)=\Phi(b)$. Then $m\mid a-b$ and $n\mid a-b$. Write $a-b=mk$. Since $\gcd(m,n)=1$, Bezout gives $1=mx+ny$, and multiplying by $k$ gives $k=mkx+nky$. Now $n$ divides $mk$ because it divides $a-b$, and $n$ divides $nky$; so $n$ divides $k$, and $mn$ divides $mk=a-b$. Thus $a\equiv b\pmod{mn}$: $\Phi$ is injective. Both sets have $mn$ elements, and for finite sets of equal size an injective map is surjective. So $\Phi$ is a bijection. The kernel again: equal remainders force a difference divisible by $mn$, and counting turns injective into bijective. $\square$

Was 23 your answer to the second half of P7? It has remainders $2,3,2$ modulo $3,5,7$, and it is the only such number below 105. The theorem says that such a number exists and is unique, but its proof by counting does not say how to find it. That is where COMPUTE returns: do not only prove that the answer exists, say how to find it. The procedure uses Bezout again. To solve $x\equiv 2 \pmod 3$ and $x\equiv 4\pmod 5$, write the second condition as $x=4+5t$. The first becomes $4+5t\equiv 2 \pmod 3$, that is $2t\equiv 1 \pmod 3$ after reducing, so $t\equiv 2$, and $x=4+5\cdot2=14$. Check: $14=4\cdot 3+2=2\cdot 5+4$. For three moduli, solve two and then combine the answer with the third.

This is the first meeting with SPLIT. The recipe of this move: find coordinates in which the problem falls apart into independent pieces; solve piece by piece; reassemble. Later the coordinates will be eigen-directions of a linear map, or the characters of a symmetry. Here the coordinates are the remainders modulo $m$ and modulo $n$, and the independence is the fact that $\Phi$ respects both operations: adding or multiplying in $\mathbb{Z}/mn$ is adding or multiplying separately in the two coordinates, so a problem about $\mathbb{Z}/mn$ built from sums and products is two independent problems. By unique factorization one can keep splitting until the pieces are the prime powers $p^k$ dividing $n$, which cannot be split further by this route.

Two consequences come at once. The first is a formula that we derive rather than announce. Which classes modulo $mn$ are units? Since $\Phi$ is a bijection respecting multiplication, $a$ is a unit if and only if $\Phi(a)$ is a unit of the pair system. (If $ab\equiv1$ then $\Phi(a)\Phi(b)=(1,1)$; if a pair $(c,d)$ inverts $\Phi(a)$, choose $b$ with $\Phi(b)=(c,d)$ and note that $\Phi(ab)=(1,1)=\Phi(1)$, so $ab\equiv 1$ by injectivity.) And a pair is a unit exactly when each coordinate is a unit. So the units of $\mathbb{Z}/mn$ correspond one to one with pairs of units, and counting them gives
$$\varphi(mn)=\varphi(m)\,\varphi(n)\qquad\text{when }\gcd(m,n)=1.$$
*Kernel: units modulo $mn$ correspond to pairs of units, one modulo $m$ and one modulo $n$; count the pairs.* The kernel again: $\Phi$ matches units with pairs of units, so $\varphi(mn)$ is the product. $\square$

For a prime power $p^k$ the count is direct. Among $1,\dots,p^k$ the non-units are the multiples of $p$, and there are $p^{k-1}$ of them. So $\varphi(p^k)=p^k-p^{k-1}=p^{k-1}(p-1)$. If $n=p_1^{k_1}\cdots p_r^{k_r}$ is the factorization into primes, the prime powers are pairwise coprime, and repeated use of multiplicativity gives
$$\varphi(n)=\prod_{i=1}^{r}p_i^{k_i-1}(p_i-1).$$
For example $\varphi(12)=\varphi(4)\varphi(3)=2\cdot 2=4$, as the survivors $1,5,7,11$ of the previous section showed, and $\varphi(105)=2\cdot4\cdot6=48$.

The second consequence settles the loose end from P6. The number $561$ is $3\cdot 11\cdot 17$. Take $a$ coprime to 561. By Fermat, $a^2\equiv1 \pmod 3$, $a^{10}\equiv 1\pmod{11}$, and $a^{16}\equiv 1\pmod{17}$. Each of $2$, $10$ and $16$ divides $560$, so $a^{560}\equiv1$ modulo each of 3, 11 and 17. Three distinct primes dividing $a^{560}-1$ means their product divides it, by unique factorization; so $a^{560}\equiv 1 \pmod{561}$ for every coprime $a$. The number 561 is composite and passes the Fermat test for all the bases that the test allows. Working one prime at a time explained a fact that no one would have guessed from the number itself.

## 6. One prime at a time

The same idea solves problems that are not about units at all. What are the square roots of 1 modulo 15, that is, the classes $x$ with $x^2\equiv 1$? Over the rational numbers there are two, $1$ and $-1$. Modulo 15 try $4$: $16\equiv1$. And $11$: $121=120+1$. And $14$: $196=195+1$. There are at least four. Do not search for the others; split.

An integer $x$ satisfies $x^2\equiv1 \pmod{15}$ exactly when $15\mid x^2-1$, and since $3$ and $5$ are coprime, exactly when $3\mid x^2-1$ and $5\mid x^2-1$. Modulo a prime $p$ the equation $x^2\equiv 1$ says $(x-1)(x+1)\equiv0$, and $\mathbb{Z}/p$ has no zero divisors, so $x\equiv1$ or $x\equiv-1$. Hence modulo 3 there are two solutions ($1$ and $2$) and modulo 5 there are two ($1$ and $4$). A solution modulo 15 is a pair of solutions, and by the Chinese remainder theorem every pair occurs exactly once. The four pairs are $(1,1)$, $(1,4)$, $(2,1)$, $(2,4)$, and they correspond to $1,4,11,14$. There are exactly four, and we have found them all without looking at any other number.

This is a use of LOCALIZE: solve the problem locally, where it is easy, and then ask what stops the local answers from fitting together. The recipe is to choose the places (here, the primes), solve at each, and glue, with the Chinese remainder theorem as the glue. Over a prime the problem is easy because a field has no zero divisors; the difficulty of $\mathbb{Z}/15$ is the difficulty of the glue, and the glue has no obstruction here. In later books the gluing will sometimes fail, and the failure will itself become an object of study.

**Problem T01.07-P8.** Find every $x$ with $x^2\equiv 1 \pmod{105}$. How many are there, and why?

Since $105=3\cdot5\cdot7$ there are $2\cdot2\cdot2=8$ solutions: for each of the three primes you choose the sign $+1$ or $-1$, and the Chinese remainder theorem produces one class modulo 105 for each of the eight choices. They are $1, 29, 34, 41, 64, 71, 76, 104$. Notice that they pair up as $x$ and $105-x$, because $-x$ is a solution when $x$ is.

*Kernel: a solution modulo $mn$ is a pair of solutions, and the bijection of the Chinese remainder theorem matches them.*

The counting principle behind it is general. Let $f(x)$ be any expression built from $x$ and integers by sums and products. The value of $f(x)$ modulo $m$ depends only on $x$ modulo $m$, by the well-definedness proved in section 2. So $f(x)\equiv0\pmod{mn}$ holds exactly when it holds modulo $m$ and modulo $n$, and $\Phi$ matches solutions modulo $mn$ with pairs of solutions. Thus, for coprime $m,n$, the number of solutions modulo $mn$ is the product of the numbers of solutions modulo $m$ and modulo $n$. The kernel again: pairs of local solutions are the global solutions, so the counts multiply. $\square$

There is one warning. The pieces that cannot be split further are prime powers, not primes. For an odd prime $p$ the equation $x^2\equiv 1$ modulo $p^k$ still has only the two solutions $\pm1$ (L1; the idea is that $p$ cannot divide both $x-1$ and $x+1$ unless it divides their difference 2). For $p=2$ the picture changes: modulo 8 the four classes $1,3,5,7$ all satisfy $x^2\equiv 1$, since $9,25,49$ are each one more than a multiple of 8. The prime 2 behaves differently from the odd primes here, and we will see it do so again in the last section.

## 7. Big powers, and a lock

Fermat and Euler tell us that powers are tame, but the question of cost remains, and it is COMPUTE's question: how would I actually get the number? To find $a^e$ modulo $n$ for a large exponent $e$, the direct route multiplies $a$ by itself $e-1$ times, which is hopeless for $e$ near a billion. Use the well-definedness of section 2 to do better. Squaring a class gives a class, and we may reduce modulo $n$ after every step, so the numbers never grow beyond $n$. Squaring over and over gives $a,a^2,a^4,a^8,\dots$ in few steps, and any exponent is a sum of powers of 2.

The procedure, called repeated squaring, runs through the binary digits of $e$ from the left. Start with $a$, which accounts for the leading digit 1. For each later digit, square the current value; and if the digit is 1, also multiply by $a$. All work is modulo $n$. Take $5^{13}$ modulo 23, with $13=1101$ in binary. Start with $5$. Digit 1: square to get $25\equiv2$, multiply by 5 to get $10$. Digit 0: square, $100\equiv 8$. Digit 1: square, $64\equiv 18$, multiply by 5, $90\equiv 21$. So $5^{13}\equiv 21 \pmod{23}$, after 3 squarings and 2 multiplications, not 12 multiplications. In general, if $e$ has $L$ binary digits, there are $L-1$ squarings and at most $L-1$ further multiplications, so at most $2(L-1)$ multiplications modulo $n$. That is about $2\log_2 e$, against $e-1$. For $e$ near a billion the difference is about sixty steps against a billion.

That cheapness is the half of a story. The other half is a task that has no known cheap procedure. Multiplying two primes together is quick; given only the product, finding the primes is, as far as anyone knows, slow. A lock can be made from that difference. A public-key encryption system is a way to send a secret message so that the information needed to encrypt can be published for anyone to use, while the information needed to decrypt stays private. The first such system, and the one still taught first, is RSA.

The mathematics goes as follows. The maker of the lock chooses two distinct primes $p$ and $q$ and publishes their product $n=pq$. By the formula of section 5, $\varphi(n)=(p-1)(q-1)$, which the maker can compute and nobody else can, without factoring $n$. The maker chooses an exponent $e$ with $\gcd(e,\varphi(n))=1$, publishes it, and uses Euclid's algorithm to find $d$ with $ed\equiv 1 \pmod{\varphi(n)}$; this $d$ exists by the unit theorem and is kept secret. A message is a class $m$ modulo $n$. To encrypt, anyone computes $c=m^e$ modulo $n$, by repeated squaring. To decrypt, the maker computes $c^d$ modulo $n$.

**Problem T01.07-P9.** First compute $3^{1000}$ modulo 101 by hand using repeated squaring, and count the multiplications you use. Then run the scheme with $n=61\cdot 53$ and $e=17$: find $\varphi(n)$ and $d$, encrypt a number $m$ of your choice with $0<m<n$, and decrypt the result.

For the first half, the binary form of 1000 is $1111101000$: ten digits, with six 1s. Starting from $3$ and following the procedure gives $3^{31}\equiv 18$ after the first five digits, then $3^{62}\equiv21$, $3^{125}\equiv10$, $3^{250}\equiv100$, $3^{500}\equiv 1$, and finally $3^{1000}\equiv 1 \pmod{101}$. That is 9 squarings and 5 multiplications by 3: 14 in all, against 999. The answer also has a second route. Since $101$ is prime, Fermat gives $3^{100}\equiv 1$, and $3^{1000}=(3^{100})^{10}\equiv 1$ at a cost of nothing. Both methods are right; the lesson of COMPUTE is that knowing the structure sometimes removes the computation altogether, and when it does not, the algorithm has a price that can be counted.

For the second half you will have found $n=3233$, $\varphi(n)=60\cdot52=3120$, and $d=2753$, since $17\cdot 2753=46801=15\cdot 3120+1$. If you chose $m=65$ then $c=65^{17}\equiv 2790 \pmod{3233}$, and $2790^{2753}\equiv 65$. The last exponentiation is the surprise worth stopping on: a number came back to itself after a computation that looks nothing like a reversal. Why?

*Kernel: Euler's theorem modulo each prime, then glue the two congruences with the Chinese remainder theorem.*

**Theorem (RSA decryption, L3).** With $n=pq$ for distinct primes $p,q$, and $ed\equiv1 \pmod{(p-1)(q-1)}$, we have $m^{ed}\equiv m\pmod n$ for every integer $m$.

Write $ed=1+k(p-1)(q-1)$. Look first modulo $p$. If $p\mid m$, both sides are $0$. If not, Fermat gives $m^{p-1}\equiv1$, and $m^{ed}=m\cdot\big(m^{p-1}\big)^{k(q-1)}\equiv m\cdot 1=m\pmod p$. The same argument modulo $q$ gives $m^{ed}\equiv m\pmod q$. So both $p$ and $q$ divide $m^{ed}-m$; since they are distinct primes, so does $pq=n$. The kernel again: modulo each prime, Fermat returns $m$; the Chinese remainder theorem says that agreement at both primes is agreement modulo $n$. $\square$

Notice that the proof splits $\mathbb{Z}/n$ into $\mathbb{Z}/p$ and $\mathbb{Z}/q$ and proves the claim in each, which is SPLIT again, and that it did not assume $m$ is a unit, which is why we needed the prime-by-prime route and not Euler's theorem alone. Decryption undoes encryption in three sentences: encrypting then decrypting raises $m$ to the power $ed$; because $ed-1$ is a multiple of both $p-1$ and $q-1$, Fermat's theorem makes this power equal to $m$ modulo each of $p$ and $q$; and the Chinese remainder theorem lets us conclude that it is equal to $m$ modulo $pq$.

What does the security of the lock rest on? An outsider knows $n$, $e$ and $c$. To decrypt they would need $d$, and for that they need $\varphi(n)$. But knowing $\varphi(n)$ is as good as knowing the factors. Indeed $\varphi(n)=n-(p+q)+1$ gives $p+q$, and then $(p-q)^2=(p+q)^2-4n$ gives $p-q$, and from the sum and difference we recover $p$ and $q$. With $n=3233$ and $\varphi(n)=3120$: $p+q=114$, $(p-q)^2=114^2-4\cdot 3233=64$, so $p-q=8$ and $\{p,q\}=\{61,53\}$. So any attack that goes through $\varphi(n)$ is as hard as factoring $n$. That no fast way to factor is known is a fact about the state of knowledge, not a theorem (L1): it is not proved that no fast method exists, and it is not proved that every attack on RSA must factor. Our toy lock is of course broken by trial division. What matters is the shape: a lock that anyone can close, and only its maker can open, built from Euler's theorem, repeated squaring, and the contrast in cost between multiplying and factoring.

## 8. Which primes are sums of two squares

Return now to the table of facts about the integers that we left in the pocket. Some primes are sums of two squares: $2=1+1$, $5=1+4$, $13=4+9$, $17=1+16$, $29=4+25$, $37=1+36$, $41=16+25$. Others, in the same range, are not: $3$, $7$, $11$, $19$, $23$, $31$, $43$. Do you see what divides the two lists? The first list, apart from 2, consists of primes that leave remainder 1 on division by 4; the second, of primes that leave remainder 3. That is a pattern in the data and not yet a fact. In the language of this chapter, the question is: what happens modulo 4?

**Problem T01.07-P10.** Show that no integer of the form $4k+3$ is a sum of two squares. Then show that $x^2+y^2=3z^2$ has no solution in integers except $x=y=z=0$, by reducing modulo 3 and then descending.

Modulo 4 the squares are $0^2=0$, $1^2=1$, $2^2\equiv0$ and $3^2\equiv 1$. So $x^2$ and $y^2$ are each 0 or 1 modulo 4, and their sum is 0, 1 or 2, never 3. A number of the form $4k+3$ is 3 modulo 4, so it is not a sum of two squares, whether it is prime or not. The idea is the same as in the first section, where the last digit told us that 2,026,017 is not a square: reduce modulo a well-chosen modulus, make a short list of what is possible, and observe that the target is not on it. This is an argument by impossibility, with the remainder carrying the whole weight.

The second equation has the same shape, with a twist. Modulo 3 the squares are 0 or 1. For $x^2+y^2\equiv 3z^2\equiv0$ we need both $x^2$ and $y^2$ to be 0 modulo 3, since $1+1=2$ and $0+1=1$ are not 0. So $3\mid x$ and $3\mid y$, say $x=3a$, $y=3b$. Then $9(a^2+b^2)=3z^2$, that is $z^2=3(a^2+b^2)$, so $3\mid z^2$, so $3\mid z$ (by Euclid's lemma), say $z=3c$. Then $9c^2=3(a^2+b^2)$ and $a^2+b^2=3c^2$: a solution of the same equation, with $|c|<|z|$ if $z\neq0$. Take a solution with $|z|$ least among nonzero $z$; the construction gives a smaller one, a contradiction; so $z=0$, and then $x^2+y^2=0$ forces $x=y=0$. That is the least-counterexample argument, in its form called descent, joined to a remainder.

We have half the pattern. Now look at the rest by experiment, and on a bigger scale.

[INSTRUMENT: number-lab | squares and two squares | list every prime p below 100; columns: p mod 4, p mod 8, "is -1 a square mod p" (some x with x^2 = p-1 mod p), "is 2 a square mod p", "is p a sum of two squares" with the pair (a, b) shown when it is; allow sorting and filtering on any column | Before you open it: which two columns do you expect to agree? Then sort by p mod 8 and look at the column for 2.]

**Problem T01.07-P11.** Using the Number Lab, tabulate for each prime below 100: is $-1$ a square modulo $p$; is 2 a square modulo $p$; is $p$ a sum of two squares? State what you believe.

You will have found that the column for $-1$ and the column for two squares are identical: both are "yes" for 2 and for the primes $5,13,17,29,37,41,53,61,73,89,97$, all of which are 1 modulo 4, and "no" for every prime that is 3 modulo 4. The column for the number 2 follows a different rhythm: it is "yes" for $7,17,23,31,41,47,71,73,79,89,97$ and "no" for $3,5,11,13,19,29,37,43,53,59,61,67,83$. Sort by $p$ modulo 8 and the pattern is plain: 2 is a square modulo an odd prime exactly when $p$ is 1 or 7 modulo 8. The first column is governed by $p$ modulo 4, the second by $p$ modulo 8. Whether a fixed number is a square modulo $p$ depends on the class of $p$ modulo a fixed number, and not on the size of $p$. That observation is the first trace of a theorem of Gauss, quadratic reciprocity, which returns in T10.01.

Part of the equality between the columns we can prove with what we have. If an odd prime $p$ is $a^2+b^2$, then $p$ divides neither $a$ nor $b$ (if $p\mid a$ then $p\mid b$ and $p^2\mid p$), so $a$ is a unit and $(ba^{-1})^2\equiv -1 \pmod p$: $-1$ is a square. Conversely, suppose $p\equiv 1\pmod 4$. By Wilson's theorem and a pairing, 
$$-1\equiv (p-1)!=\prod_{k=1}^{(p-1)/2}k\,(p-k)\equiv\prod_{k=1}^{(p-1)/2}(-k^2)=(-1)^{(p-1)/2}\Big(\big(\tfrac{p-1}{2}\big)!\Big)^2,$$
and since $(p-1)/2$ is even, $\big(\tfrac{p-1}{2}\big)!$ is a square root of $-1$ modulo $p$. (L2: the product pairs $k$ with $p-k\equiv -k$, so every nonzero class appears exactly once.) In the other direction, if $x^2\equiv -1$ then $x$ has order 4, so $4\mid p-1$ by the fact that the order divides $\varphi(p)=p-1$. So for an odd prime, "$-1$ is a square modulo $p$" and "$p\equiv1\pmod 4$" are the same statement, and either one follows from "$p$ is a sum of two squares". One arrow is missing.

**Conjecture (not proved here).** Every prime $p\equiv 1\pmod 4$ is a sum of two squares.

We have checked it for every prime below 100 and, with the Number Lab, for many more. We have proved the converse, and one third of the road to the conjecture: such a prime has a square root of $-1$ modulo $p$. We have not proved that this gives two squares. The proof is given in T05.05, where the question of which primes are sums of two squares receives its first full answer.

The table has told us what to prove. It has not told us why. Modulo 4, squares can only be 0 or 1; modulo $p$, a square root of $-1$ exists only when 4 divides $p-1$. Both times the number 4 enters, and nothing about squares seemed to ask for it. Why should squares care about the number 4?

## Ledger

**Terms introduced.** Congruence modulo $n$; residue class; $\mathbb{Z}/n$ as a finite number system; zero divisor; unit; inverse modulo $n$; Euler's function; order of an element (L2); repeated squaring; public-key encryption; the field $\mathbb{F}_p=\mathbb{Z}/p$.

**Notation.** $a\equiv b\pmod n$; $[a]$, later $a$; $\mathbb{Z}/n$; $(\mathbb{Z}/n)^\times$; $\varphi(n)$; $\mathbb{Z}/m\times\mathbb{Z}/n$; $\mathbb{F}_p$.

**Theorems with kernels.**
- Arithmetic on classes is well defined: replace $a$ by $a+kn$ and expand; the result changes by a multiple of $n$.
- Units: the class $a$ is a unit exactly when $\gcd(a,n)=1$; read Bezout's $ax+ny=1$ modulo $n$. So $\mathbb{Z}/p$ is a field.
- Linear congruences: $ax\equiv b$ has $g=\gcd(a,n)$ solutions if $g\mid b$, and none otherwise; divide by $g$.
- Euler and Fermat: multiplying by a unit shuffles the units, so the product of all units equals $a^{\varphi(n)}$ times itself.
- Chinese remainder theorem: same remainders mean the difference is divisible by $m$ and $n$, hence by $mn$; then count.
- $\varphi$ is multiplicative, $\varphi(p^k)=p^{k-1}(p-1)$: units modulo $mn$ are pairs of units.
- Solutions of a congruence multiply across coprime moduli: a solution modulo $mn$ is a pair of solutions.
- RSA decryption: Fermat modulo each prime, then glue with the Chinese remainder theorem.
- Wilson (L2): pair each unit with its inverse. Order divides $\varphi(n)$ (L2): division with remainder.

**Moves.** GLUE met for integers and compared with fractions: declare, then check well-definedness. COMPUTE: inverses by Euclid, repeated squaring and its cost. SPLIT first met: the Chinese remainder theorem. LOCALIZE first met: solve modulo each prime power, reassemble. CHARACTERIZE recalled: the inverse is defined by what it does, and is unique.

**Open.** Every prime $p\equiv1\pmod 4$ is a sum of two squares: conjectured here, proved in T05.05.

**Next.** The number systems $\mathbb{Z}/n$ return as the first example of quotients in T05.01 and T05.04, and $\mathbb{F}_p$ as the ground of linear algebra in T03.01; the two-squares conjecture waits for T05.05.
