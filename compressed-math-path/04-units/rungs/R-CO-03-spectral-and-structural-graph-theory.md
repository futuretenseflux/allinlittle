---
id: R-CO-03
title: 'Spectral and structural graph theory; the interlacing method'
kind: field
hours: 20
requires: [T11.05, T11.02, T06.11]
destinations: [D-CO]
moves_used: [LINEARIZE, BOUND, EXTREMIZE, SYMMETRIZE, INDUCT]
cast: [graphs, finite-fields]
sources: ['Brouwer and Haemers, Spectra of Graphs, Universitext, Springer 2012', 'Godsil and Royle, Algebraic Graph Theory, GTM 207, Springer 2001', 'Diestel, Graph Theory, 5th ed., GTM 173, Springer 2017', 'Spielman, Spectral and Algebraic Graph Theory, online book draft', 'Huang, Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture, arXiv:1907.00847', 'Marcus, Spielman and Srivastava, Interlacing families II: mixed characteristic polynomials and the Kadison-Singer problem, arXiv:1306.3969']
---
# R-CO-03 Spectral and structural graph theory; the interlacing method

## Purpose
The reader learns two ways of seeing a graph: through the eigenvalues of matrices attached to it, and through its forbidden substructures. The unit then teaches the method of interlacing polynomials, whose recent successes (the Sensitivity theorem, Ramanujan graphs of every degree, Kadison-Singer) are the cleanest examples of linear algebra deciding a combinatorial problem.

## Reader arrives knowing
- Adjacency and Laplacian spectra, Cheeger's inequality, expanders, strongly regular graphs (T11.05).
- Trees, matchings, coloring, planarity, minors as a name (T11.02).
- Mixing of Markov chains by the spectral gap (T06.11).
- Eigenvalues of Hermitian matrices and the Courant-Fischer minimax principle (Book 3).

## Narrative arc
- Hook: the sensitivity conjecture, open for thirty years, was settled in 2019 by a one-page eigenvalue argument.
- Turn: the proof does not compute a spectrum; it forces one, by choosing signs in the adjacency matrix of the cube so that its square is a multiple of the identity.
- Payoff: the reader can reproduce Huang's proof, explain the interlacing method that produced bipartite Ramanujan graphs of every degree, and read the statement of the Robertson-Seymour theory.

## Beats
1. [MOVE:LINEARIZE] Spectral bounds: Hoffman's ratio bound, Lovasz theta (L1), Alon-Boppana and Ramanujan graphs, the expander mixing lemma. Kernel: eigenvalue interlacing gives a clean upper bound on independent sets.
2. [NEW] Cauchy interlacing and Huang's theorem (L3): a signing of the $n$-cube with $A^2=nI$, so every induced subgraph on more than half the vertices has a vertex of degree at least $\sqrt n$; consequence for Boolean function sensitivity. Kernel: signed cube has eigenvalues $\pm\sqrt n$ in equal numbers, and interlacing pushes one up in any half-size subspace.
3. [NEW] Real-rooted polynomials: the matching polynomial and Heilmann-Lieb (L2), characteristic polynomials of trees, the path tree. Kernel: the matching polynomial of a graph divides the matching polynomial of its path tree, whose roots are eigenvalues.
4. [NEW] Interlacing families (L2): a family of polynomials whose expected polynomial's largest root bounds the largest root of one member; mixed characteristic polynomials; the Kadison-Singer problem and bipartite Ramanujan graphs of every degree. The statement of the Kadison-Singer solution and its use of the expected characteristic polynomial and barrier-function control of roots (L1 for the full barrier argument).
5. [NEW] Graph minors: Wagner's theorem, treewidth and the grid-minor theorem (L2), Robertson-Seymour's theorem (statement, L1) and its algorithmic consequence, Hadwiger's conjecture and its status: proved for at most six colors. Perfect graph theorem and the strong perfect graph theorem (L1).
6. [MOVE:EXTREMIZE] Extremal spectral problems: maximize the spectral radius under constraints (Brualdi-Hoffman), and the forbidden-subgraph question for spectra; Cvetkovic and Nikiforov (L1).
7. [RETURN:graphs] Return of the Petersen graph and $Q_n$: compute the spectrum, Cheeger constant, independence number and treewidth side by side.

## Problems
**P1** [forge · prove · tags: LINEARIZE, BOUND] @beat-1 — Prove Hoffman's bound for $d$-regular graphs and find a graph where it is tight. *Why:* the template for eigenvalue-to-combinatorics arguments.
**P2** [forge · prove · tags: INDUCT, SYMMETRIZE] @beat-2 — Build the signed matrices $A_n$ with $A_n^2=nI$ by induction from $A_1$ and find the spectrum of $A_n$. *Why:* the construction at the center of Huang's proof.
**P3** [wield · prove · tags: BOUND] @beat-2 — Complete Huang's argument: show every set of $2^{n-1}+1$ vertices of $Q_n$ induces a subgraph of maximum degree at least $\sqrt n$, and say which step would fail for a set of exactly $2^{n-1}$ vertices. *Why:* the proof itself and its limit.
**P4** [wield · prove · tags: INDUCT] @beat-3 — Prove that the matching polynomial of a tree is its characteristic polynomial and deduce real-rootedness for forests. *Why:* the base case of Heilmann-Lieb.
**P5** [probe · counterexample · tags: BOUND] @beat-4 — Give two real-rooted polynomials with the same leading coefficient whose sum is not real-rooted, then find a pair with a common interlacer for which the sum is. *Why:* real-rootedness is not preserved by sums; interlacing is what saves it.
**P6** [wield · construct · tags: EXTREMIZE] @beat-5 — Show that $K_5$ and $K_{3,3}$ are minor-minimal nonplanar graphs, meaning every proper minor is planar, and state Wagner's theorem as the converse. *Why:* minors as a language.
**P7** [connect · compute · tags: COMPUTE] @beat-7 — Compute the full spectrum of the Petersen graph and of $Q_4$ and compare with Ramanujan bound $2\sqrt{d-1}$. *Why:* the numbers to carry into R-CO-04.

## Leaves the reader with
- Terms: interlacing, signing, Ramanujan graph, matching polynomial, interlacing family, treewidth, graph minor.
- Results: Cauchy interlacing; Huang's theorem; Heilmann-Lieb (statement); existence of bipartite Ramanujan graphs of every degree (statement and idea); Robertson-Seymour (statement).

## Removal test
Without it D-CO has no route to the polynomial methods of the last decade and no structural graph theory; R-CO-04 loses expander mixing.

## Builder notes
Follow Huang's paper line by line for beat 2: the whole argument is short enough to be reproduced in the text. For beat 4 follow Marcus-Spielman-Srivastava's expository presentations and state clearly what is proved and what is only described. Check the current status of Hadwiger's conjecture and of any structure theorem for $K_t$-minor-free graphs against recent surveys.
