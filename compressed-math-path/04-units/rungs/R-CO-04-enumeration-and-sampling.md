---
id: R-CO-04
title: 'Enumeration, analytic combinatorics and sampling'
kind: field
hours: 20
requires: [T11.01, T06.11, S28, R-CO-03]
destinations: [D-CO]
moves_used: [ENCODE, COMPUTE, BOUND, RANDOMIZE, SPLIT]
cast: [fibonacci-catalan, random-walk, graphs]
sources: ['Flajolet and Sedgewick, Analytic Combinatorics, Cambridge University Press 2009', 'Levin and Peres, Markov Chains and Mixing Times, 2nd ed., AMS 2017', 'Jerrum, Counting, Sampling and Integrating: Algorithms and Complexity, Birkhauser 2003', 'Scott and Sokal, The repulsive lattice gas, the independent-set polynomial, and the Lovasz local lemma, J. Stat. Phys. 118 (2005)', 'Anari, Liu and Oveis Gharan, Spectral independence in high-dimensional expanders and applications to the hardcore model, arXiv:2001.00303']
---
# R-CO-04 Enumeration, analytic combinatorics and sampling

## Purpose
The reader learns to turn a counting problem into asymptotics (analytic combinatorics) and into algorithms (sampling by Markov chains), and sees that the two are linked by statistical physics. It opens the literature on random structures, enumeration, approximate counting and spectral independence.

## Reader arrives knowing
- Generating functions, the exponential formula, Lagrange inversion (T11.01).
- Markov chain convergence by coupling and the spectral gap (T06.11).
- Gibbs measures, the Ising model, random graphs and percolation (S28).
- Expanders and spectral gaps (R-CO-03).

## Narrative arc
- Hook: there are about $4^n/(\sqrt\pi\,n^{3/2})$ Catalan structures of size $n$, and a hard-core gas on a graph of degree $\Delta$ can be sampled quickly exactly when the fugacity is below a threshold that physics also predicts.
- Turn: both statements are read off from where a function stops being analytic, in one case a power series and in the other a partition function.
- Payoff: the reader sees why zeros of a polynomial control the speed of a random walk, and has the vocabulary for spectral independence.

## Beats
1. [MOVE:ENCODE] Singularity analysis (L3 for rational and algebraic cases): coefficients are read from the nearest singularity; the transfer theorem for $(1-z/\rho)^{-\alpha}$; applications to trees, lattice paths, and the cast Catalan numbers. Saddle point for entire functions (L2). Kernel: contour-integrate round the dominant singularity and the rest is exponentially smaller.
2. [NEW] Random structures through generating functions: the giant component and random permutations; limit laws by quasi-powers (L2); Boltzmann samplers (L1). A RETURN to Cayley's formula as the root of a tree function.
3. [MOVE:COMPUTE] Exact counting: transfer matrices; the Kasteleyn and Pfaffian method for dimers on planar graphs (L2); the matrix-tree theorem recalled; #P-completeness of permanents and what it means (Valiant, L1). 
4. [NEW] Cluster expansion and the independence polynomial: Dobrushin and Kotecky-Preiss criteria (L2), Shearer's region and its identity with the lopsided local lemma (Scott-Sokal). Kernel: the logarithm of the partition function is a convergent series when the activity is small.
5. [MOVE:RANDOMIZE] Sampling: Glauber dynamics for colorings and independent sets; path coupling; canonical paths and conductance (L2); the relation between sampling and counting (Jerrum-Valiant-Vazirani self-reducibility, L2).
6. [NEW] Spectral independence and local-to-global arguments (L2): the influence matrix, correlation decay, high-dimensional expanders as simplicial complexes whose links are expanders, trickle-down, optimal mixing for the hard-core model up to uniqueness; log-concave polynomials and sampling bases of a matroid (L1, connection to R-CO-02).
7. [NEW] Mark what is open: the exact threshold phenomena for colorings, and the gap between combinatorial and statistical-physics thresholds (L1).

## Problems
**P1** [wield · compute · tags: ENCODE, COMPUTE] @beat-1 — Derive the asymptotics of Catalan numbers by singularity analysis, then of the number of unlabeled rooted trees up to a constant. *Why:* the method in one and two cases.
**P2** [forge · prove · tags: ENCODE, BOUND] @beat-1 — Prove the transfer theorem for $(1-z)^{-\alpha}$ using a Hankel contour. *Why:* the core lemma behind every later asymptotic.
**P3** [wield · compute · tags: COMPUTE, DOUBLE-COUNT] @beat-3 — Count domino tilings of a $4\times4$ board by transfer matrix and by Kasteleyn, and check the answer 36. *Why:* two methods meet on one number.
**P4** [forge · prove · tags: BOUND, RANDOMIZE] @beat-4 — Prove by induction on the number of vertices, strengthening the hypothesis to a bound on the ratio $Z_G/Z_{G-v}$, that the independence polynomial of a graph of maximum degree $\Delta$ has no zeros in $|\lambda|<1/(e\Delta)$. *Why:* the simplest convergence proof behind a cluster expansion.
**P5** [wield · prove · tags: RANDOMIZE, BOUND] @beat-5 — Show Glauber dynamics for $q$-colorings of a graph of maximum degree $\Delta$ mixes in $O(n\log n)$ steps when $q>2\Delta$, by path coupling. *Why:* a full coupling proof of rapid mixing.
**P6** [probe · counterexample · tags: BOUND] @beat-5 — Show that Glauber dynamics for proper 3-colorings of a graph can fail to be irreducible, and for hard-core on a complete bipartite graph at large fugacity mix slowly. *Why:* slow mixing mirrors a phase transition.
**P7** [connect · explain · tags: TRANSLATE] @beat-6 — Explain how a bound on the largest eigenvalue of the influence matrix gives a spectral gap for Glauber dynamics, and what plays the role of the link in the local-to-global statement. *Why:* the structure of the Anari-Liu-Oveis Gharan argument.

## Leaves the reader with
- Terms: dominant singularity, transfer theorem, Boltzmann sampler, cluster expansion, Glauber dynamics, path coupling, conductance, influence matrix, spectral independence.
- Results: transfer theorem; the Catalan asymptotics; Kasteleyn's theorem (statement); rapid mixing of Glauber dynamics for $q>2\Delta$; spectral independence implies optimal mixing (statement and architecture).

## Removal test
Without it D-CO loses analytic and algorithmic counting, and cannot read the sampling literature or approximate counting results; D-CS and D-PR neighbors lose their discrete bridge.

## Builder notes
Use Flajolet-Sedgewick for beats 1-2 and Levin-Peres for beat 5. For beat 6 read the Anari-Liu-Oveis Gharan paper and present its architecture; the proof of the main theorem is at the edge of a rung. Check recent progress on mixing of colorings and on the hard-core threshold at build time.
