---
id: R-QA-02
title: 'Tensor, fusion and modular categories'
kind: field
hours: 22
requires: [R-QA-01, S36, T05.13, T05.11]
destinations: [D-QA]
moves_used: [CHARACTERIZE, TRANSLATE, DUALIZE, SPLIT, OBSTRUCT, ENCODE]
cast: [small-groups, fibonacci-catalan, roots-of-unity]
sources: ['Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories, AMS Mathematical Surveys and Monographs 205 (2015)', 'Bakalov and Kirillov, Lectures on Tensor Categories and Modular Functors, AMS University Lecture Series 21 (2001)', 'Etingof, Nikshych and Ostrik, On fusion categories, Ann. of Math. 162 (2005), arXiv:math/0203060', 'Bruillard, Ng, Rowell and Wang, Rank-finiteness for modular categories, J. Amer. Math. Soc. 29 (2016), arXiv:1310.7050', 'Johnson-Freyd and Reutter, Minimal nondegenerate extensions, J. Amer. Math. Soc. (2023), arXiv:2105.15167']
---
# R-QA-02 Tensor, fusion and modular categories

## Purpose
The reader can handle the category-theoretic core of quantum algebra: fusion categories and their Drinfeld centers, braided and modular categories, the Verlinde formula and Reshetikhin-Turaev invariants. Afterwards the reader can read the classification papers (rank-finiteness, Witt groups, minimal modular extensions) and the physics-facing papers on topological order.

## Reader arrives knowing
- Categories, adjoints, Yoneda and abelian categories (T05.13); semisimple algebras and characters of finite groups (T05.11).
- Hopf algebras, $R$-matrices, braided monoidal categories, tensor categories at level L2 (S36), and $U_q(\mathfrak g)$ with its $R$-matrix and roots of unity (R-QA-01).
- Cast `small-groups` (the category $\mathrm{Rep}(S_3)$), `fibonacci-catalan` (the golden ratio), `roots-of-unity`.

## Narrative arc
- Hook: a pentagon of five ways to bracket four objects. Its solutions are the whole subject, and for the golden ratio there is exactly one up to the obvious choices.
- Turn: a fusion category is a finite-dimensional, rigid, semisimple tensor category. Rigidity forces the numbers to be algebraic integers and the category to be rigid under deformation.
- Payoff: a modular category is a 3-dimensional theory in miniature: a matrix $S$ and a matrix $T$ giving a representation of $SL_2(\mathbb Z)$ and counting the Hilbert space of a torus.
- Cliffhanger: there are infinitely many modular categories, but, for a fixed number of simple objects, only finitely many.

## Beats
1. [MOVE:CHARACTERIZE] Monoidal categories, associator and the pentagon equation; rigidity and duals; examples $\mathrm{Vec}_G^\omega$ for $\omega\in H^3(G,\mathbb C^\times)$ and $\mathrm{Rep}(G)$ (L3: the pentagon for $\mathrm{Vec}_G^\omega$ is the cocycle condition). Delta from R-QA-01: categories without a Hopf algebra behind them.
2. [NEW] Fusion categories: fusion rings, Frobenius-Perron dimension, global dimension, pseudo-unitary categories (L2). Fibonacci and Ising categories computed from the pentagon (L3 for Fibonacci). Ocneanu rigidity: finitely many fusion categories with a given fusion ring and no deformations (L2, from Etingof-Nikshych-Ostrik, 2005).
3. [MOVE:DUALIZE] Module categories over a fusion category, Morita equivalence and the Drinfeld center $\mathcal Z(\mathcal C)$; $\mathcal Z(\mathrm{Vec}_G^\omega)$ as modules over the twisted Drinfeld double; Muger's theorem that $\mathcal Z(\mathcal C)$ is modular for spherical $\mathcal C$ (statement and idea; L2).
4. [MOVE:ENCODE] Braided and ribbon categories, twists, the $S$-matrix and $T$-matrix, modularity, the Verlinde formula and $SL_2(\mathbb Z)$-representation (L3 for Fibonacci and Ising); central charge modulo 8 from Gauss sums. Frame: $S$ diagonalizes the fusion rules, which is the character table of T05.10 in new clothes.
5. [NEW] Quantum invariants: the Jones polynomial from $U_q(\mathfrak{sl}_2)$ at a root of unity via the semisimple quotient, Reshetikhin-Turaev invariants of links and 3-manifolds (L2 for links, L1 for 3-manifolds).
6. [MOVE:SPLIT] Structure: Muger centralizers, the Witt group of non-degenerate braided fusion categories (Davydov-Muger-Nikshych-Ostrik, 2010), group-theoretical categories and gauging (L2).
7. [MOVE:OBSTRUCT] Classification and its obstructions: low-rank modular categories (Rowell-Stong-Wang), rank-finiteness (Bruillard-Ng-Rowell-Wang, 2013) via a Cauchy theorem for fusion categories, the obstruction to extending a braided category to a modular one and its vanishing for slightly degenerate categories (Johnson-Freyd and Reutter) (L1 with proof ideas).

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Show that the pentagon equation for $\mathrm{Vec}_G^\omega$ is the 3-cocycle condition and that rescaling the associator by a coboundary gives an equivalent category. *Why:* the first place where cohomology classifies a categorical structure.
**P2** [wield · compute · tags: CHARACTERIZE] @beat-2 — Solve the pentagon for the fusion rule $\tau\otimes\tau=1\oplus\tau$ and show the $F$-matrix is determined up to gauge by the golden ratio. *Why:* the smallest honest computation in the subject, with `fibonacci-catalan` on stage.
**P3** [wield · compute · tags: ENCODE] @beat-4 — For Fibonacci and for Ising, compute $S$ and $T$, check $(ST)^3\propto S^2$ and apply the Verlinde formula to recover the fusion coefficients. *Why:* turns modularity into a calculation.
**P4** [connect · explain · tags: DUALIZE] @beat-3 — Show $\mathcal Z(\mathrm{Vec}_G)$ has simple objects indexed by pairs (conjugacy class, irreducible representation of the centralizer), and compare the count with the dimension of the Drinfeld double of $G$. *Why:* the center as a double, using the class-and-character counting from T05.11.
**P5** [forge · prove · tags: SPLIT] @beat-5 — Prove the skein relation for the Jones polynomial from the $R$-matrix of $U_q(\mathfrak{sl}_2)$ and compute the polynomial of the trefoil. *Why:* the trunk's knot group appears as an invariant now.
**P6** [probe · critique · tags: OBSTRUCT] @beat-7 — A student says rank-finiteness is trivial because a fusion ring of rank 2 has only finitely many possibilities. Show that $x^2=1+nx$ is a fusion ring for every $n\ge0$, find from the literature which $n$ come from a pivotal fusion category, and say what the gap in the student's argument is. *Why:* finiteness comes from categorical constraints, not from the rings.

## Leaves the reader with
- Terms: pentagon, fusion category, Frobenius-Perron dimension, module category, Drinfeld center, modular category, $S$ and $T$ matrices, Verlinde formula, Witt group, minimal modular extension.
- Results: Ocneanu rigidity; the center of a spherical fusion category is modular; Verlinde formula; Reshetikhin-Turaev; rank-finiteness; existence of minimal nondegenerate extensions.

## Removal test
Without it the reader cannot read any paper on topological order, fusion-category classification or vertex-operator-algebra module categories, which is the active center of D-QA.

## Builder notes
Etingof-Gelaki-Nikshych-Ostrik for beats 1 to 3 and 6; Bakalov-Kirillov for beats 4 and 5. The statement of rank-finiteness and its hypotheses must be checked against the source in beat 7. Do not prove the Muger or the Johnson-Freyd-Reutter theorem. Check beat 7 for later classification results at build time.
