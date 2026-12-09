---
id: S32
title: 'Additive combinatorics and higher-order Fourier analysis'
kind: shared
hours: 20
requires: [T11.04]
destinations: [D-CO, D-NTB, D-CS, D-DS]
moves_used: [DOUBLE-COUNT, RANDOMIZE, SPLIT, INDUCT, BOUND, OBSTRUCT]
cast: [integers, finite-fields, graphs, roots-of-unity]
sources: ['T. Tao and V. Vu, Additive Combinatorics, Cambridge Studies in Advanced Mathematics 105, Cambridge University Press, 2006', 'Y. Zhao, Graph Theory and Additive Combinatorics: Exploring Structure and Randomness, Cambridge University Press, 2023', 'W. T. Gowers, A new proof of Szemeredi''s theorem, Geom. Funct. Anal. 11 (2001), 465-588', 'B. Green and T. Tao, The primes contain arbitrarily long arithmetic progressions, Ann. of Math. 167 (2008), 481-547', 'J. S. Ellenberg and D. Gijswijt, On large subsets of F_q^n with no three-term arithmetic progression, Ann. of Math. 185 (2017), 339-343', 'Z. Kelley and R. Meka, Strong bounds for 3-progressions, arXiv:2302.05537 (2023)']
---
# S32 Additive combinatorics and higher-order Fourier analysis

## Purpose
The reader can manipulate sumsets, prove structure theorems for sets with little additive growth, count arithmetic progressions with Fourier analysis and Gowers norms, and use polynomial methods. Afterwards they can read papers in additive combinatorics, its number-theoretic applications, and its uses in theoretical computer science.

## Reader arrives knowing
- Sumsets, doubling constant, Plünnecke-Ruzsa (L2), Roth's theorem (L2), cap sets (L2), Szemerédi, Green-Tao and Freiman stated (L1) (T11.04).
- Characters of finite abelian groups and the discrete Fourier transform (T05.10).
- Szemerédi-Trotter (L2) and the regularity lemma (T11.03, T11.05).
- Finite fields and polynomial arithmetic (T05.06).

## Narrative arc
- Hook: a set $A$ of integers with $|A+A|\le K|A|$ must be structured. An arithmetic progression is. What else is, and how much structure is forced?
- Turn: Fourier analysis sees 3-term progressions (a large coefficient is a correlation with a linear phase), but not 4-term progressions: a quadratic phase can hide them. The Gowers norms are the measure that sees them, and their inverse theorems say what the obstructions are.
- Payoff: the dichotomy of structure and randomness, and the polynomial method that broke the cap-set problem in a page.

## Beats
1. [MOVE:DOUBLE-COUNT] Sumset calculus: Ruzsa's triangle inequality, Ruzsa covering, Plünnecke-Ruzsa proved by Petridis' argument; Freiman homomorphisms.
2. [MOVE:RANDOMIZE] Additive energy and Balog-Szemerédi-Gowers: large energy gives a large subset with small doubling. Kernel: in the graph of popular sums, many paths of length three, found by dependent random choice.
3. [NEW] Freiman's theorem: small doubling in $\mathbb{Z}$ means density in a generalized progression; Ruzsa's proof outline: model in $\mathbb{Z}/N$, Bogolyubov's lemma (proved by Fourier), geometry of numbers. In $\mathbb F_2^n$: the polynomial Freiman-Ruzsa conjecture, proved by Gowers, Green, Manners and Tao (2023, L1).
4. [MOVE:INDUCT] Quantitative Roth by density increment: the counting identity for $x+y+z=0$ in terms of $\hat{\mathbf 1}_A$; a large coefficient gives a denser subspace (Meshulam, $\mathbb F_3^n$) or a denser progression (Roth, $\mathbb{Z}/N$); Behrend's construction for the lower bound; Kelley-Meka quasi-polynomial bounds (L1).
5. [MOVE:OBSTRUCT] Gowers norms $U^k$: the generalized von Neumann theorem (4-term progressions are controlled by $U^3$); a quadratic example that Fourier cannot see; inverse theorem for $U^3$ (L2) and $U^{k}$ (Green-Tao-Ziegler, L1); nilsequences named.
6. [RETURN:graphs] Regularity: graph regularity and the triangle removal lemma give Roth (proved); Green's arithmetic regularity lemma in $\mathbb F_2^n$ (L2).
7. [NEW] Polynomial and slice-rank methods: Croot-Lev-Pach and Ellenberg-Gijswijt cap set bound $|A|\le3\cdot(2.756)^n$ in $\mathbb F_3^n$ by slice rank; Dvir's Kakeya proof recalled as the same idea.
8. [NEW] Sum-product: Elekes' bound $\max(|A+A|,|AA|)\gtrsim|A|^{5/4}$ from Szemerédi-Trotter; the Erdős-Szemerédi conjecture. Transference and Green-Tao (L1): primes as a dense subset of a pseudorandom set.

## Problems
**P1** [forge · prove · tags: DOUBLE-COUNT] @beat-1 — Prove Ruzsa's triangle inequality $|A||B-C|\le|A-B||A-C|$ by an injection. *Why:* the first tool of sumset calculus.
**P2** [discover · compute · tags: BOUND] @beat-1 — Show $|A+A|\ge2|A|-1$ for finite $A\subseteq\mathbb{Z}$, with equality exactly for progressions; compute $|A+A|$ for $A=\{1,2,4,\dots,2^{n-1}\}$. *Why:* the two extremes of additive growth.
**P3** [probe · counterexample · tags: RANDOMIZE] @beat-2 — Let $A$ be the union of a progression of length $n$ and a geometric progression of length $n$. Show its additive energy is at least $cn^3$ but $|A+A|\ge cn^2$. *Why:* large energy does not give small doubling; it gives a structured subset, which is BSG's statement.
**P4** [forge · prove · tags: SPLIT, INDUCT] @beat-4 — Prove Meshulam's bound: a set in $\mathbb F_3^n$ with no nontrivial 3-term progression has size $O(3^n/n)$, by counting with Fourier coefficients and incrementing density on a hyperplane. *Why:* the density-increment strategy in its cleanest setting.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — In $\mathbb F_5^n$ let $A=\{x:x\cdot x=0\}$. Show all nontrivial Fourier coefficients of $\mathbf 1_A$ are small, yet the count of 4-term progressions in $A$ differs from that of a random set of the same density. *Why:* why higher-order uniformity is needed.
**P6** [wield · prove · tags: DOUBLE-COUNT] @beat-6 — Build a tripartite graph from $A\subseteq\mathbb{Z}/N$ whose triangles correspond to solutions of $x+y=2z$ in $A$, and deduce Roth from triangle removal. *Why:* combinatorics proves an arithmetic theorem.
**P7** [forge · prove · tags: BOUND] @beat-7 — Show the slice rank of $\delta(x+y+z=0)$ restricted to $A^3$ is $|A|$ and is at most $3$ times the number of monomials of degree at most $2n/3$ in $n$ variables with exponents in $\{0,1,2\}$; conclude the cap-set bound. *Why:* the reader proves a theorem that ended a long-standing question.
**P8** [wield · prove · tags: DOUBLE-COUNT] @beat-8 — Apply Szemerédi-Trotter to the points $(A+A)\times(AA)$ and the lines $y=a(x-b)$, $a,b\in A$, to obtain $|A+A||AA|\gtrsim|A|^{5/2}$. *Why:* incidence geometry solves an arithmetic problem.

## Leaves the reader with
- Terms: Ruzsa distance, Freiman homomorphism, additive energy, generalized arithmetic progression, Bohr set, density increment, Behrend set, Gowers norm, nilsequence, arithmetic regularity, slice rank, sum-product phenomenon, transference.
- Notation: $E(A,B)$, $\|f\|_{U^k}$, $r_3(N)$, $r_3(\mathbb F_3^n)$, $\operatorname{slice-rank}$.
- Results: Ruzsa triangle (injection). Plünnecke-Ruzsa (Petridis' minimal ratio). Balog-Szemerédi-Gowers (paths of length three). Bogolyubov (Fourier). Meshulam and Roth (density increment). Generalized von Neumann (Cauchy-Schwarz repeatedly). Roth via triangle removal. Cap-set bound (slice rank). Elekes (incidences). Freiman, $U^3$ inverse (L2); PFR, Green-Tao-Ziegler, Kelley-Meka, Green-Tao (L1).

## Removal test
D-CO loses additive combinatorics, a major part of its frontier. D-NTB loses Gowers norms and transference, which run through current work on primes. D-CS loses the additive tools behind property testing and pseudorandomness; D-DS loses the combinatorial side of multiple recurrence.

## Builder notes
Zhao's book chapters 6 to 9 cover nearly every beat at the right level; Tao-Vu for Freiman and BSG; Gowers 2001 for beat 5; Ellenberg-Gijswijt and Tao's 2016 blog note on slice rank for beat 7. At build time check later work: the polynomial Freiman-Ruzsa proof (Gowers-Green-Manners-Tao, arXiv:2311.05762) and improvements to Kelley-Meka (Bloom-Sisask).
