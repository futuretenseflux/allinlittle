# Build brief for T01.07 Clock arithmetic

Read `05-builders-guide/conventions.md` and `05-builders-guide/style-guide.md` first. Follow `05-builders-guide/build-procedure.md`. You may assume exactly what Part 2 lists.

## Part 1. The spec

---
id: T01.07
title: Clock arithmetic
book: 1
hours: 12
requires: [T01.04, T01.06]
moves_introduced: [SPLIT, LOCALIZE]
moves_used: [GLUE, COMPUTE, CHARACTERIZE]
cast: [integers, finite-fields]
instruments: [number-lab]
keystones: [two-squares]
rosetta: []
covers: [SCH-C-005, NTH-C-003, NTH-C-004, NTH-C-005, NTH-C-006, NTH-C-009, NTH-T-001, NTH-T-004]
---
# T01.07 Clock arithmetic

## Purpose
The reader learns to calculate with remainders as if they were numbers, sees why that is legitimate, and meets the first finite number systems, including the fields $\mathbb{Z}/p$. The unit introduces SPLIT through the Chinese remainder theorem and ends with RSA. It supplies the standard example for groups, rings, fields and quotients in Books 3, 5 and 10.

## Reader arrives knowing
- Division with remainder, gcd, Euclid's algorithm and Bezout's identity $ax+by=\gcd(a,b)$ (T01.04).
- Unique factorization into primes (T01.04).
- GLUE as used for fractions: declare things equal, then check each operation is well defined (T01.03).
- Induction, proof by contradiction, least counterexample (T01.04, T01.05).
- For finite sets of equal size, an injective map is surjective (T01.06).
- The word *field* for a number system where all four operations work, with $\mathbb{Q}$ as the only example so far (T01.03).

## Narrative arc
- Hook: It is nine o'clock. What time will it be in a hundred hours? What is the last digit of $7^{2026}$? Both questions throw away everything about a number except a remainder.
- Stakes: If remainders can be added and multiplied consistently, they form a new number system: finite, yet obeying the old laws. How far do the laws stretch?
- Turn: The Chinese remainder theorem. A number modulo $mn$ is secretly a pair of independent numbers modulo $m$ and modulo $n$, so problems fall apart into prime-power pieces.
- Payoff: RSA: a lock that anyone can close and only its maker can open, built from nothing but Euler's theorem and the difficulty of factoring.
- Cliffhanger: A table of primes shows that those of the form $4k+1$ are sums of two squares and those of the form $4k+3$ are not. Half of this we can prove. Why should squares care about the number 4?

## Beats
1. [NEW] Remainders of sums and products depend only on the remainders of the parts; last digits; days of the week. Congruence $a\equiv b \pmod n$ means $n\mid a-b$; it is an equivalence relation.
2. [MOVE:GLUE] $\mathbb{Z}/n$: the $n$ classes, with addition and multiplication on classes. The delta from fractions: finitely many classes; all laws survive except cancellation, which can fail ($2\cdot3\equiv0 \pmod 6$). Kernel: replace $a$ by $a+kn$ and expand; the result changes by a multiple of $n$.
3. [MOVE:COMPUTE] Inverses. $a$ has an inverse modulo $n$ exactly when $\gcd(a,n)=1$, and Euclid's algorithm finds it; linear congruences; $\mathbb{Z}/p$ is a field. Kernel: read Bezout's $ax+ny=1$ modulo $n$.
4. [NEW] Fermat's little theorem and Euler's theorem; Euler's function $\varphi$; the order of an element (L2). Kernel: multiplying by a unit shuffles the units, so the product of all units equals $a^{\varphi(n)}$ times itself.
5. [NEW] The Chinese remainder theorem, introducing SPLIT: for coprime $m,n$ the map $\mathbb{Z}/mn\to\mathbb{Z}/m\times\mathbb{Z}/n$ is a bijection respecting both operations. Consequence: $\varphi$ is multiplicative, with a formula. Kernel: two numbers with the same pair of remainders differ by a multiple of both $m$ and $n$, hence of $mn$; then count.
6. [NEW] Working one prime at a time, first sight of LOCALIZE: to solve a congruence modulo $n$, solve it modulo each prime power and reassemble; the number of solutions multiplies. Example: the four square roots of 1 modulo 15.
7. [MOVE:COMPUTE] Powers by repeated squaring and their cost. RSA: keys, encryption, decryption, why decryption works (Euler plus CRT), and what its security rests on.
8. [RETURN:two-squares] Experiments: which classes are squares modulo $p$; which primes are sums of two squares. No number of the form $4k+3$ is a sum of two squares (proved by reducing modulo 4). The converse is recorded as a conjecture, to be proved in T05.05.

## Problems
**P1** [discover · conjecture · tags: NTH-T-001] @beat-1 — List the last digits of $7^1,\dots,7^8$ and predict the last digit of $7^{2026}$. Which digits can end a perfect square? *Why:* creates the need for congruence notation before it is given.
**P2** [forge · prove · tags: GLUE] @beat-2 — Prove that multiplication of classes modulo $n$ is well defined. Then find nonzero classes modulo 6 whose product is zero, and prove this cannot happen modulo a prime. *Why:* the reader performs the well-definedness check of GLUE and discovers why primes are special.
**P3** [wield · compute · tags: COMPUTE, NTH-T-004] @beat-3 — Find the inverse of 17 modulo 101 by Euclid's algorithm and solve $17x\equiv5 \pmod{101}$. Solve $6x\equiv4 \pmod{10}$ and explain why it has two solutions. *Why:* turns Bezout into a procedure and gives the solvability rule for linear congruences.
**P4** [forge · prove · tags: DOUBLE-COUNT] @beat-4 — Show that $x\mapsto ax$ permutes the nonzero classes modulo $p$ when $p\nmid a$; multiply all of them together to obtain $a^{p-1}\equiv1$. *Why:* the reader proves Fermat's theorem by the argument that returns as Lagrange's theorem in T05.01.
**P5** [wield · prove · tags: DOUBLE-COUNT] @beat-4 — Pair each nonzero class modulo $p$ with its inverse to show $(p-1)!\equiv-1 \pmod p$. *Why:* a pairing argument; the result is used for the two-squares theorem in T05.05.
**P6** [probe · counterexample · tags: NTH-T-002] @beat-4 — Is $a^{n-1}\equiv1 \pmod n$ a test for primality? Try $n=15$ and $n=341$ with $a=2$, then $n=561$ with several $a$. *Why:* the converse of Fermat fails; prepares primality testing in T11.06.
**P7** [forge · prove · tags: ALG-T-015, SPLIT] @beat-5 — Prove the Chinese remainder theorem for coprime $m,n$ by injectivity and counting. Then find the number below 105 with remainders 2, 3, 2 on division by 3, 5, 7. *Why:* the reader builds the theorem that introduces SPLIT.
**P8** [wield · compute · tags: NTH-T-004, LOCALIZE] @beat-6 — Find every $x$ with $x^2\equiv1 \pmod{105}$. How many are there, and why? *Why:* solve at each prime, reassemble, and see solution counts multiply.
**P9** [wield · algorithm · tags: COMPUTE] @beat-7 — Compute $3^{1000}$ modulo 101 by hand and count the multiplications used. Then run RSA with $n=61\cdot53$, $e=17$: find $d$, encrypt a number, decrypt it. *Why:* the cost of an algorithm; RSA's correctness seen from inside.
**P10** [connect · prove · tags: NTH-T-001, EXTREMIZE] @beat-8 — Show no integer of the form $4k+3$ is a sum of two squares. Show $x^2+y^2=3z^2$ has no solution in integers except zero, by reducing modulo 3 and descending. *Why:* reduction modulo $m$ as a tool for impossibility, joined to descent from T01.04.
**P11** [discover · conjecture · tags: NTH-T-002] @beat-8 — With the Number Lab, tabulate for each prime below 100: is $-1$ a square modulo $p$; is 2; is $p$ a sum of two squares? State what you believe. *Why:* the reader finds the two-squares pattern and the first trace of quadratic reciprocity (T10.01).

## Scales
Inverses, powers and linear congruences modulo $n\le30$. Gate: ten mixed questions in fifteen minutes without error.

## Diagrams and instruments
- diagram: the number line wound around a circle of $n$ points, so each point of the circle collects one class. It shows GLUE as winding, the picture reused for $\mathbb{R}\to\mathbb{R}/\mathbb{Z}$.
- diagram: the numbers 0 to 14 placed in a $3\times5$ grid at (remainder mod 3, remainder mod 5); stepping by one moves diagonally and fills the grid. It makes the CRT bijection visible.
- instrument `number-lab`, preset "multiplication table mod n": units and zero divisors colored differently; compare $n=7$ and $n=12$.
- instrument `number-lab`, preset "powers mod n": the cycle of $a,a^2,a^3,\dots$ and its length.
- instrument `number-lab`, preset "squares and two squares": the tables for P11.

## Gate
1. Find the inverse of 7 modulo 31. Why has 6 no inverse modulo 15?
2. Compute $2^{100}$ modulo 13 without a calculator.
3. Find all $x$ with $x\equiv2 \pmod 5$ and $x\equiv3 \pmod 7$.
4. What must be checked for multiplication of remainders to make sense? Check it.
5. Explain in three sentences why RSA decryption undoes encryption.

## Leaves the reader with
- Terms: congruence modulo $n$; residue class; unit; zero divisor; inverse modulo $n$; Euler's function; order of an element; public-key encryption.
- Notation: $a\equiv b \pmod n$; $\mathbb{Z}/n$; $(\mathbb{Z}/n)^\times$; $\varphi(n)$.
- Results: arithmetic on classes is well defined (changing $a$ by $kn$ changes the answer by a multiple of $n$). Units are the classes coprime to $n$ (Bezout read modulo $n$); $\mathbb{Z}/p$ is a field. Fermat and Euler (a unit shuffles the units). Chinese remainder theorem (same remainders means a difference divisible by $mn$; then count). Wilson's theorem (L2).
- Moves: SPLIT and LOCALIZE met; GLUE consolidated by comparison with fractions.

## Removal test
Without this unit $\mathbb{Z}/n$ and $\mathbb{F}_p$ leave the cast, so linear algebra over any field (T03.01), quotient groups and rings (T05.01, T05.04) and quadratic reciprocity (T10.01) lose their first example, and GLUE has only fractions behind it. Eight map items lose their only home.

## Builder notes
Write $\mathbb{Z}/n$, never $\mathbb{Z}_n$. Do not use the words group or ring: they arrive in T02.06 and T05.04; say "number system". Phrase the proof of Fermat so the reader will later recognize Lagrange. Derive the formula for $\varphi$; do not announce it. Keep RSA to its mathematics: no key sizes, padding or engineering. End the two-squares experiment with a plain statement that the converse is not yet proved. Write classes as $[a]$ at first and drop the brackets once the reader is at ease.


## Part 2. The reader's state on arrival

The reader has completed 6 earlier units (60 planned hours). Direct prerequisites are given in full; nearest first.

### T01.06 The art of counting (direct prerequisite)
- Terms: product rule; sum rule; permutation; combination; multiset; multinomial coefficient; bijective proof; composition; graph, vertex, edge, degree, complete graph $K_n$, $K_{3,3}$, Petersen graph; pigeonhole principle; inclusion-exclusion; derangement; surjection; Dyck path; Catalan number; reflection principle.
- Notation: $\binom n{k_1,\dots,k_r}$; $D_n$; $C_n$; $\deg v$; $|E|$.
- Results: $\binom nk$ counts $k$-subsets (both obey Pascal's rule). Stars and bars (a multiset is a row of stars and bars). Handshake lemma (count edge-ends). Erdős-Szekeres (distinct label pairs, too few labels). Inclusion-exclusion (an element in $m$ sets counts $1-(1-1)^m$ times). Catalan closed form (reflect a bad path at its first violation).

### T01.05 Induction and recursion
- Terms: induction, base case, inductive step; strong induction; sequence; recursion; arithmetic and geometric sequence; telescoping sum; factorial; binomial coefficient; Fibonacci numbers.

### T01.04 Divisibility and the primes (direct prerequisite)
- Terms: divisor; multiple; prime; composite; well-ordering; remainder; floor, ceiling, fractional part; greatest common divisor; least common multiple; coprime; Euclid's algorithm; Bezout coefficients; proof by contradiction; least counterexample.
- Notation: $a\mid b$; $\gcd(a,b)$; $\operatorname{lcm}(a,b)$; $\lfloor x\rfloor$, $\lceil x\rceil$.
- Results: division with remainder (the least nonnegative $a-qb$ is below $b$). Infinitely many primes (multiply the known primes and add one). Euclid's algorithm computes the gcd (common divisors are unchanged by subtracting multiples). Bezout (the least positive $ax+by$ divides both). Euclid's lemma (write $1=ax+py$ and multiply by $b$). Unique factorization (a least number with two factorizations contradicts Euclid's lemma). Euclid's algorithm takes at most about twice the binary length steps (remainders halve every two steps).
- Moves: EXTREMIZE, COMPUTE introduced with cards; CHARACTERIZE met informally (named in T03.03).

### T01.03 New numbers: negatives and fractions
- Terms: integer; negative; additive inverse; fraction; equivalence relation; well defined; field; absolute value; distance on the line; density; terminating and repeating decimal; proportion.

### T01.02 Unknowns: algebra as arithmetic with a blank
- Terms: unknown; variable; parameter; expression; identity; equation; solution; factoring; reversible step; inequality.

### T01.01 Counting and the laws of arithmetic
- Terms: whole number; one-to-one matching; array; commutative, associative and distributive laws; identity elements 0 and 1; place value; order; estimate; proof; counterexample.

## Part 3. Strategy cards named by the spec

### SPLIT
- **Slogan:** Find coordinates in which the problem falls apart into independent pieces.
- **Recipe:** Find the commuting symmetry or operator. Find its eigen-objects (modes, characters, irreducibles, prime-power pieces). Expand everything in them. Solve piece by piece. Reassemble.
- **Tell:** "These parts do not talk to each other" or "this operator keeps appearing."
- **First met:** T01.07 (Chinese remainder theorem); T02.07 (Fibonacci by eigen-directions); named in T03.05.
- **Returns:** spectral theorem, SVD (T03.07); linear ODE systems (T04.12); structure theorem and Jordan form (T05.07); characters and the discrete Fourier transform, irreducible representations (T05.10); Fourier series and transform (T06.06, T06.07); spectral gap of Markov chains (T06.11); Sturm-Liouville, spectral theorem for operators (T09.03, T09.04); separation of variables (T09.05); Hodge decomposition (T08.08); von Neumann stability (T09.12); primary decomposition (T10.04).

### LOCALIZE
- **Slogan:** Solve it locally, where it is easy; then ask what stops the local answers from fitting together.
- **Recipe:** Choose the "places" (points, primes, patches, scales). Solve at each. Glue with a partition of unity, the Chinese remainder theorem, compactness, or a sheaf. If gluing fails, the failure is an object: hand it to OBSTRUCT.
- **Tell:** "It is obviously true near every point."
- **First met:** T01.07 (work modulo each prime power); named in T04.11 (Stokes: local cancellations leave only the boundary).
- **Returns:** localization of rings, local properties (T05.04, T10.03); Mayer-Vietoris, van Kampen (T07.08, T07.10); partitions of unity (T08.01); Gauss-Bonnet (T08.07); local-global principle, Hasse-Minkowski (T10.02); decomposition of primes (T10.05); sheaves (T10.12); analytic continuation and monodromy (T07.06).

### GLUE
- **Slogan:** Declare some things equal, then check that everything you care about respects the declaration.
- **Recipe:** State the equivalence relation. Form the classes. For every operation or map you want on the quotient, prove it is *well defined*. Record the universal property: maps out of the quotient are exactly maps that are constant on classes.
- **Tell:** "These differ only by something I want to ignore."
- **First met:** T01.03 (equal fractions), where it is named; consolidated in T01.07 (clock arithmetic) by comparing the two cases.
- **Returns:** quotient vector spaces (T03.03); the reals as Cauchy sequences modulo null sequences (T04.01); quotient groups, rings, modules and the isomorphism theorem (T05.01, T05.04, T05.07); $L^p$ modulo almost-everywhere equality (T06.04); gluing surfaces from polygons, projective space (T07.07); homology as cycles modulo boundaries (T07.09); homogeneous spaces $G/H$ (T08.04); schemes glued from affines (T10.12).

### COMPUTE
- **Slogan:** Do not only prove it exists; say how to find it, and at what cost.
- **Recipe:** Turn the proof into a procedure. Count its steps. Ask how errors in the data grow (conditioning) and how errors in the arithmetic grow (stability). Ask whether any procedure could do better, or whether none exists at all.
- **Tell:** "How would I actually get the number?"
- **First met:** T01.04 (Euclid's algorithm).
- **Returns:** elimination (T03.01); Gram-Schmidt, QR (T03.06); conditioning via singular values (T03.07); Newton (T04.05); quadrature (T04.06); Euler and Runge-Kutta (T04.12); Smith normal form (T05.07); fast Fourier transform (T05.10); Monte Carlo (T06.03); finite elements (T09.07); numerical analysis proper (T09.11, T09.12); simplex and interior point (T09.13); algorithms and complexity (T11.06, T11.07); computability (T12.02).

### CHARACTERIZE
- **Slogan:** Define a thing by what it does, not by what it is made of.
- **Recipe:** State the property: "the universal object with a map of such a kind." Prove uniqueness up to unique isomorphism by playing two candidates against each other. Only then construct one, any way you like.
- **Tell:** "There are several constructions and I do not care which."
- **First met:** T01.04 (gcd as the common divisor every other common divisor divides); named in T03.03.
- **Returns:** products, sums, quotients, dual (T03.03); determinant as the unique alternating multilinear normalized function (T03.04); free groups, presentations (T05.03); polynomial rings, localization (T05.04); tensor product (T05.12); limits, colimits, adjoints, Yoneda (T05.13); completion (T04.01 retrospectively); fiber products, functor of points (T10.12).

### Cast
| Slug | Character | Debut | Arc |
|---|---|---|---|
| `integers` | $\mathbb{Z}$, its primes, and $\mathbb{Z}/n$ | T01.04 | unique factorization; clock arithmetic and CRT; cyclic groups; the model principal ideal domain; $\operatorname{Spec}\mathbb{Z}$ as a curve; a decidable/undecidable theory |
| `finite-fields` | $\mathbb{F}_p$, $\mathbb{F}_4$, $\mathbb{F}_8$, $\mathbb{F}_9$ | T01.07 | fields where arithmetic is finite; Frobenius; cyclic unit group; classification by size; codes; point counts on curves |

### Keystones
| Slug | Keystone | Returns |
|---|---|---|
| `two-squares` | Which primes are sums of two squares | T01.07 pattern found by experiment; T05.05 Gaussian integers; T10.01 Minkowski's lattice-point theorem; T10.11 counted exactly by theta functions |

## Part 4. Acceptance checklist

- [ ] Every beat of the spec is present, in order.
- [ ] Every problem of the spec is present at its marked place, and the text after it uses its result where the spec says so.
- [ ] Every term and symbol is defined in this unit or appears in the reader's state.
- [ ] Notation matches the conventions.
- [ ] Every L3 theorem has its kernel stated before and after its proof; kernel is at most 25 words.
- [ ] Each move used is named, with its recipe recalled in one sentence.
- [ ] No forbidden word; no bullet list in the narrative.
- [ ] Every statement given without proof is marked with its level.
- [ ] Every problem has been solved by the builder; the solution uses only this unit and the reader's state.
- [ ] Length within 6,000 to 9,000 words of narrative (rungs: 8,000 to 14,000).
