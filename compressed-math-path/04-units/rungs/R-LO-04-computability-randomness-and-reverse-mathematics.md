---
id: R-LO-04
title: 'Computability, randomness and reverse mathematics'
kind: field
hours: 22
requires: [T12.02, T12.03]
destinations: [D-LO]
moves_used: [ENCODE, RANDOMIZE, TRANSLATE, COMPUTE, BOUND, EXTREMIZE]
cast: [machines, random-walk, integers]
sources: ['Soare, Turing Computability: Theory and Applications, Springer, 2016', 'Downey and Hirschfeldt, Algorithmic Randomness and Complexity, Springer, 2010', 'Simpson, Subsystems of Second Order Arithmetic, 2nd ed., Cambridge University Press and ASL, 2009', 'Hirschfeldt, Slicing the Truth, World Scientific, 2014', 'Patey and Yokoyama, The proof-theoretic strength of Ramsey''s theorem for pairs and two colors, arXiv:1601.00050', 'Monin and Patey, SRT22 does not imply RT22 in omega-models, arXiv:1905.08427', 'Koymans and Pagano, Hilbert''s tenth problem via additive combinatorics, arXiv:2412.01768']
---
# R-LO-04 Computability, randomness and reverse mathematics

## Purpose
T12.02 proved undecidability and incompleteness. This rung asks the refined questions: how much non-computability is there (degrees), what is a random sequence (Martin-Lof), and exactly which axioms does a theorem of ordinary mathematics need (reverse mathematics). It opens the literature on randomness and Ramsey-type theorems, and on undecidability results in number theory.

## Reader arrives knowing
- Turing machines, the halting problem, computably enumerable sets, many-one reductions, Rice's theorem (T12.02).
- The arithmetical hierarchy at the level of statements, and arithmetization (T12.02).
- Ordinals and recursion on them; Zorn's lemma (T12.03).
- Measure and the strong law of large numbers (T06.01, T06.03), used to define tests.
- Ramsey's theorem and the pigeonhole principle (T11.03).

## Narrative arc
- Hook: the digits of a coin-flip sequence look random, yet each digit of $\pi$ is computable. What would it mean for a single infinite sequence to be random, and can that be measured?
- Turn: the same hierarchy that sorts unsolvable problems also sorts random sequences, and the language of subsystems of arithmetic sorts theorems by the non-computability they carry.
- Payoff: two research programs: calibrating Ramsey's theorem for pairs, and undecidability in Diophantine problems.

## Beats
1. [NEW] Turing reducibility and the jump; Post's theorem on the arithmetical hierarchy (L3); Kleene-Post; the Friedberg-Muchnik theorem by the finite-injury priority method (L3). Kernel: satisfy requirements one at a time, and let a higher-priority requirement injure a lower one only finitely often.
2. [NEW] Trees and basis theorems: $\Pi^0_1$ classes, the low basis theorem, Peano-arithmetic degrees and the computable content of Konig's lemma (L2).
3. [NEW] Kolmogorov complexity: plain and prefix-free, invariance, incompressibility counting, non-computability of $C$ (L3). Martin-Lof tests, the universal test, and the Levin-Schnorr theorem characterizing randomness by incompressibility (L2). Chaitin's $\Omega$ (L2).
4. [MOVE:RANDOMIZE] Randomness and computability: the Kucera-Gacs theorem that every set is Turing reducible to some Martin-Lof random sequence (L2); the connection to differentiation and to analysis (statements, L1). Low-for-random and $K$-trivial sets (L1).
5. [NEW] Reverse mathematics: $\mathsf{RCA}_0$, $\mathsf{WKL}_0$, $\mathsf{ACA}_0$, $\mathsf{ATR}_0$, $\Pi^1_1\text{-}\mathsf{CA}_0$; the equivalences with Heine-Borel, Bolzano-Weierstrass and others (L2, with proof of two reversals); $\omega$-models and conservation (L1).
6. [MOVE:TRANSLATE] Ramsey's theorem for pairs: $\mathsf{RT}^2_2$ lies strictly between $\mathsf{RCA}_0$ and $\mathsf{ACA}_0$, and is not equivalent to $\mathsf{WKL}_0$. The Patey-Yokoyama theorem (arXiv:1601.00050): $\mathsf{RT}^2_2$ is $\Pi^0_3$-conservative over $I\Sigma^0_1$, hence finitistically reducible. Monin-Patey (arXiv:1905.08427): the stable version does not imply the full theorem in $\omega$-models (L1, statements and technique names).
7. [MOVE:ENCODE] Undecidability in Diophantine geometry: Hilbert's tenth problem over $\mathbb{Z}$ (recalled from T12.02), Poonen's criterion linking a ring's Hilbert's tenth problem to elliptic curves, and the Koymans-Pagano theorem that it has a negative answer for every infinite ring finitely generated over $\mathbb{Z}$ (arXiv:2412.01768, with the expository account arXiv:2602.04468) (L1).

## Problems
**P1** [forge · construct · tags: LOG-T-021, EXTREMIZE] @beat-1 — Construct computably enumerable sets $A$, $B$ with neither Turing reducible to the other, by finite injury. *Why:* the first priority argument, and the answer to Post's problem for degrees below the halting set.
**P2** [wield · classify · tags: LOG-T-020] @beat-1 — Show that $\mathrm{Fin}=\{e:W_e\text{ finite}\}$ is in $\Sigma^0_2$ and $\mathrm{Tot}=\{e:\varphi_e\text{ total}\}$ is in $\Pi^0_2$; prove the first is not in $\Pi^0_2$. *Why:* places index sets in the hierarchy by quantifier counting.
**P3** [forge · prove · tags: LOG-T-017, BOUND] @beat-3 — Prove that plain complexity $C$ is not computable, and that no unbounded computable $g$ satisfies $g\le C$. *Why:* the Berry paradox as a proof; the fixed-point style of T12.02 applied to randomness.
**P4** [forge · prove · tags: RANDOMIZE] @beat-3 — Show that the set of non-Martin-Lof random sequences has measure zero, and no computable sequence is Martin-Lof random. *Why:* the minimal sanity check of a definition of randomness.
**P5** [wield · prove · tags: TRANSLATE] @beat-5 — Over $\mathsf{RCA}_0$ prove that the monotone convergence theorem implies arithmetical comprehension: given an injection $f$, form a bounded monotone sequence of reals whose limit encodes the range of $f$. *Why:* a typical reversal; the encoding is the point.
**P6** [probe · explain · tags: COMPUTE] @beat-6 — A theorem that is $\Pi^0_2$-conservative over $I\Sigma^0_1$ proves totality of no function beyond the primitive recursive. Say why this makes $\mathsf{RT}^2_2$ harmless for practical computation though not computable-theoretically trivial. *Why:* what "finitistic reduction" claims, and what it does not.
**P7** [connect · prove · tags: ENCODE] @beat-7 — Let $R$ be a ring containing $\mathbb{Z}$ in which $\mathbb{Z}$ has a Diophantine definition. Show Hilbert's tenth problem for $R$ is undecidable. *Why:* the reduction behind Poonen's criterion, reduced to a clean lemma.

## Leaves the reader with
- Terms: Turing degree, jump, priority argument, $\Pi^0_1$ class, Kolmogorov complexity, Martin-Lof random, $K$-trivial, subsystem of second-order arithmetic, $\omega$-model, conservation, Ramsey's theorem for pairs.
- Results: Friedberg-Muchnik (finite injury); non-computability of $C$ (Berry); Levin-Schnorr (statement); the Big Five (statements and two reversals); Patey-Yokoyama and Monin-Patey (statements).

## Removal test
D-LO loses computability beyond T12.02 and the whole reverse-mathematics and randomness literature. D-CS loses the formal side of undecidability. D-NTA and D-NTB lose the logical context for Diophantine undecidability.

## Builder notes
Follow Soare for beat 1, Downey-Hirschfeldt for 3 and 4, Simpson and Hirschfeldt for 5 and 6. Open the three recent papers and restate their theorems from the abstracts. Check whether the Koymans-Pagano paper has appeared in a journal. Pitfall: the Kucera-Gacs theorem is about being computable from a random, not being random; state it exactly.
