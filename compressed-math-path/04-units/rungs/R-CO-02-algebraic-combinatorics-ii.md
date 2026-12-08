---
id: R-CO-02
title: 'Algebraic combinatorics II: symmetric functions, Coxeter groups and matroids'
kind: field
hours: 22
requires: [T11.05, T05.11, T11.01]
destinations: [D-CO]
moves_used: [SYMMETRIZE, TRANSLATE, DUALIZE, ENCODE, BOUND]
cast: [small-groups, graphs, solids]
sources: ['Stanley, Enumerative Combinatorics, vols. 1 (2nd ed., 2012) and 2 (1999), Cambridge University Press', 'Macdonald, Symmetric Functions and Hall Polynomials, 2nd ed., Oxford 1995', 'Bjorner and Brenti, Combinatorics of Coxeter Groups, GTM 231, Springer 2005', 'Oxley, Matroid Theory, 2nd ed., Oxford 2011', 'Adiprasito, Huh and Katz, Hodge theory for combinatorial geometries, arXiv:1511.02888', 'Branden and Huh, Lorentzian polynomials, arXiv:1902.03719', 'Huh, Combinatorics and Hodge theory, Proc. ICM 2022']
---
# R-CO-02 Algebraic combinatorics II

## Purpose
The reader gains the three modern vocabularies of algebraic combinatorics: symmetric functions as the home of representation-theoretic counting, Coxeter groups and arrangements as the home of reflection symmetry, and matroids with their log-concavity theory. It opens the literature on positivity, Lorentzian polynomials and the Hodge theory of matroids.

## Reader arrives knowing
- Schur functions, Young tableaux, RSK, the hook length formula, matroids and lattices at L2 (T11.05).
- Characters of $S_n$ and semisimple algebras (T05.11).
- Generating functions and the exponential formula (T11.01).
- Root systems and Weyl groups, as a statement (T08.05, optional).

## Narrative arc
- Hook: the coefficients of the chromatic polynomial of a graph, with signs removed, form a sequence with no internal zeros that first rises and then falls. Read's 1968 conjecture, and Rota's more general conjecture for matroids, stood for fifty years.
- Turn: translate the sequence into the dimensions of graded pieces of a ring and ask for the Lefschetz and Hodge-Riemann properties that a Kahler manifold's cohomology has.
- Payoff: the reader can state the Hodge theory of matroids, see why it implies log-concavity, and see how Lorentzian polynomials extract the same inequalities from a purely algebraic condition.

## Beats
1. [MOVE:SYMMETRIZE] Symmetric functions in full: the five bases, Hall inner product, Jacobi-Trudi, Pieri and Littlewood-Richardson rules (L2), the characteristic map to representations of $S_n$ (TRANSLATE between functions and characters), Kostka numbers and plethysm (L1). Kernel: Schur functions are the images of irreducible characters, and the inner product is the character pairing.
2. [NEW] Coxeter groups as reflection groups and as groups of words: length, reduced words, Bruhat order, descent sets, Poincare series (L2), the symmetric group as the type A case, and the cast $S_4$ and the cube's rotation group read as Coxeter groups.
3. [NEW] Hyperplane arrangements and the characteristic polynomial: Zaslavsky's count of regions, deletion-restriction, the graphic arrangement whose characteristic polynomial is the chromatic polynomial (L3 for graphic case). Kernel: regions are counted by inclusion-exclusion over the intersection lattice.
4. [MOVE:ENCODE] Matroids as encoded independence: bases, circuits, rank, duality, minors, representability, the greedy algorithm, the matroid polytope (L2). Rota's conjecture and Welsh and Heron statements; chromatic and Tutte polynomials.
5. [MOVE:BOUND] Real-stable and Lorentzian polynomials: Newton's inequalities as the template, multiaffine real-stable polynomials, strong log-concavity, the Lorentzian condition (L2). Kernel: a polynomial all of whose derivatives have a quadratic form of signature $(+,-,\dots,-)$ has a log-concave coefficient sequence. Consequences: log-concavity of independent-set counts in matroids.
6. [NEW] The Chow ring of a matroid and its Kahler package: Poincare duality, hard Lefschetz and Hodge-Riemann relations, as proved by Adiprasito, Huh and Katz (L1-L2: statement, how the proof inducts on matroid size by deletion and contraction through the Bergman fan, why it gives Rota's conjecture). Mention of Kazhdan-Lusztig polynomials of matroids (L1).
7. [RETURN:graphs] Return to the Petersen graph: compute its chromatic polynomial, its Tutte polynomial, and check unimodality and log-concavity by hand.

## Problems
**P1** [forge · prove · tags: SYMMETRIZE, TRANSLATE] @beat-1 — Prove the Pieri rule for multiplying a Schur function by $h_k$ and use it to derive Jacobi-Trudi. *Why:* the reader forges the main tool for products.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Compute the product $s_{(2,1)}\,s_{(2,1)}$ in the Schur basis and check with dimensions of $GL_3$ representations. *Why:* the Littlewood-Richardson rule in the smallest interesting case.
**P3** [forge · prove · tags: DOUBLE-COUNT, SYMMETRIZE] @beat-3 — Prove that the number of regions of a real arrangement is $|\chi(-1)|$ and deduce that acyclic orientations of a graph number $|\chi_G(-1)|$. *Why:* Zaslavsky's theorem and Stanley's theorem are one argument.
**P4** [wield · construct · tags: DUALIZE] @beat-4 — Show that the dual of a representable matroid is representable over the same field, and show the Fano matroid on seven elements is not representable over the reals, and say why it is over $\mathbb F_2$. *Why:* duality becomes a tool and not a definition.
**P5** [forge · prove · tags: BOUND] @beat-5 — Prove Newton's inequalities for a real-rooted polynomial from Rolle's theorem. *Why:* the template for every Lorentzian argument.
**P6** [probe · explain · tags: BOUND, DUALIZE] @beat-6 — Explain why Poincare duality and hard Lefschetz alone force unimodality, and why log-concavity needs the Hodge-Riemann relations. *Why:* shows what each layer of the Kahler package buys.
**P7** [connect · compute · tags: COMPUTE, SYMMETRIZE] @beat-7 — Compute the characteristic polynomial of the braid arrangement in $\mathbb R^4$ and recognize its roots. *Why:* a Coxeter arrangement whose polynomial factors: first look at supersolvable and free arrangements.

## Leaves the reader with
- Terms: Schur function, Hall inner product, Coxeter group, length, Bruhat order, arrangement, characteristic polynomial, matroid, real-stable, Lorentzian, Chow ring of a matroid.
- Results: Jacobi-Trudi and Pieri; Zaslavsky's theorem; Newton's inequalities; Hodge theory of matroids implies Rota-Heron-Welsh (statement and architecture).

## Removal test
Without this rung D-CO loses the algebraic frontier (positivity, Lorentzian polynomials, matroid Hodge theory) and the on-ramp to D-RT and D-AG neighbors.

## Builder notes
Beat 6 should follow Huh's ICM article and the AHK paper's introduction, not its details. Make clear that the Kahler package is imitated, not inherited: no complex geometry is used in the proof for general matroids. Optional S16 helps with Chow rings and Stanley-Reisner rings. Check the status of Kazhdan-Lusztig positivity for matroids against the literature at build time.
