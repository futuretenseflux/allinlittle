---
id: R-OC-02
title: 'Combinatorial and integer optimization, semidefinite hierarchies'
kind: field
hours: 22
requires: [T09.13, T11.06, T11.07, S30]
destinations: [D-OC, D-CS, D-CO]
moves_used: [DUALIZE, RANDOMIZE, COMPUTE, BOUND, EXTREMIZE, LINEARIZE]
cast: [graphs]
sources: ['Schrijver, Combinatorial Optimization: Polyhedra and Efficiency, Springer 2003', 'Conforti, Cornuejols and Zambelli, Integer Programming, Springer GTM 271, 2014', 'Gartner and Matousek, Approximation Algorithms and Semidefinite Programming, Springer 2012', 'Blekherman, Parrilo and Thomas (eds.), Semidefinite Optimization and Convex Algebraic Geometry, SIAM 2013', 'Reis and Rothvoss, The subspace flatness conjecture and faster integer programming, arXiv:2303.14605', 'Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva, Maximum flow and minimum-cost flow in almost-linear time, arXiv:2203.00671', 'Santos, A counterexample to the Hirsch conjecture, Annals of Math. 176 (2012) 383-412, arXiv:1006.2814']
---
# R-OC-02 Combinatorial and integer optimization, semidefinite hierarchies

## Purpose
Linear programs are easy; integer programs are not. This rung teaches which discrete problems are secretly linear (total unimodularity, matching and flow polytopes), how to attack the rest (cutting planes, lattice methods in fixed dimension, semidefinite and sum-of-squares relaxations), and what is known about the limits of relaxation (extension complexity, hierarchy lower bounds). It opens the current literature on fast flow algorithms, integer programming in fixed dimension and sum-of-squares.

## Reader arrives knowing
- Polyhedra, LP duality, complementary slackness, Farkas' lemma, the simplex idea, SDP at L1 (T09.13).
- Interior-point methods and convergence rates (S30).
- Polynomial time, reductions and NP-completeness (T11.06, T11.07).
- The cast: graphs (matchings, cuts, colorings).

## Narrative arc
- Hook: the assignment problem is an integer program, yet its LP relaxation always returns a 0-1 solution. Why does the same trick fail for the traveling salesman problem?
- Turn: integrality is a property of a polytope, not of an algorithm: the vertices must be integral, and a duality theorem often certifies it.
- Payoff: a tour from exact methods (TU, matching), through approximation by randomized rounding of a semidefinite program (max-cut), to a map of lower bounds telling how large any LP or SDP formulation must be.

## Beats
1. [NEW] Total unimodularity. A matrix is TU if all minors are $0,\pm1$; then $\{x:Ax\le b\}$ has integral vertices for integral $b$ (L3; kernel: a vertex solves a square nonsingular system, and Cramer's rule gives integers). Bipartite incidence matrices, interval matrices, network matrices (L2). Matching and matroid polytopes (L2).
2. [MOVE:DUALIZE] Min-max theorems as integral LP duality: max-flow min-cut, Konig, Menger (L3 from TU). Cutting planes: Chvatal-Gomory closure and Chvatal rank (L2). The integrality gap as the measure of a relaxation (L3).
3. [MOVE:COMPUTE] Polynomial-time LP: the ellipsoid method and the equivalence of separation and optimization (L2). Interior-point methods and the time to solve LPs in matrix-multiplication time (L1). Almost-linear time maximum flow by interior-point methods plus dynamic data structures (L1). The simplex method: Klee-Minty, and the Hirsch conjecture disproved by Santos (L1).
4. [NEW] Integer programming in fixed dimension. Lattices, LLL reduction (L2), Lenstra's algorithm and the flatness theorem (L2). Kannan-Lovasz and the subspace flatness conjecture; the nearly optimal bound of Reis and Rothvoss and the resulting faster algorithm (L1).
5. [MOVE:RANDOMIZE] Semidefinite relaxations. The Lovasz theta function as an SDP sandwiched between stability number and chromatic number (L3 for the sandwich; L2 for SDP duality). Goemans-Williamson max-cut by random hyperplane rounding with ratio $\min_\theta \tfrac{2\theta}{\pi(1-\cos\theta)}\approx0.878$ (L3).
6. [MOVE:BOUND] Sum-of-squares and the Lasserre hierarchy. Nonnegative polynomials versus sums of squares, Motzkin's polynomial (L3); Putinar's theorem and the moment-SOS hierarchy for polynomial optimization (L2). Degrees of relaxation as proofs of bounded degree; lower bounds by pseudo-calibration for planted clique (L1).
7. [NEW] The size of formulations. Extended formulations and Yannakakis' theorem: extension complexity equals the nonnegative rank of the slack matrix (L2). Exponential lower bounds for the matching polytope (Rothvoss) and for SDP relaxations (Lee-Raghavendra-Steurer) (L1). What these lower bounds do and do not say about heuristics.

## Problems
**P1** [forge · prove · tags: APM-P-002, DUALIZE] @beat-1 — Prove that the vertex-edge incidence matrix of a bipartite graph is TU, and deduce Konig's theorem (maximum matching equals minimum vertex cover). *Why:* the cleanest instance of integrality plus duality.
**P2** [wield · compute · tags: APM-T-003] @beat-2 — For the triangle, show the LP relaxation of the matching polytope has fractional vertex $(\tfrac12,\tfrac12,\tfrac12)$, and find the Chvatal-Gomory cut that removes it. *Why:* the smallest case of a cutting plane and of the odd-set inequalities.
**P3** [probe · explain · tags: COMPUTE] @beat-3 — Reduce the maximum independent set problem to integer programming and explain why this shows the fixed-dimension algorithm must be exponential in $n$ unless P equals NP. *Why:* places the dimension-dependence in context.
**P4** [forge · prove · tags: RANDOMIZE] @beat-5 — Show that random hyperplane rounding cuts an edge with unit vectors at angle $\theta$ with probability $\theta/\pi$, and prove $\theta/\pi\ge0.878\cdot\tfrac{1-\cos\theta}{2}$. *Why:* the whole approximation guarantee is one angle computation.
**P5** [wield · compute · tags: APM-T-009] @beat-5 — Use symmetry to reduce the SDP defining $\vartheta(C_5)$ to a small LP and obtain $\vartheta(C_5)=\sqrt5$. *Why:* symmetry as a tool for solving SDPs by hand.
**P6** [probe · prove · tags: BOUND] @beat-6 — Prove that the Motzkin polynomial $x^4y^2+x^2y^4-3x^2y^2+1$ is nonnegative by AM-GM, and that it is not a sum of squares by a Newton polytope argument. *Why:* nonnegativity and sum-of-squares differ, so hierarchies have levels.
**P7** [connect · construct · tags: COMPUTE] @beat-7 — Show the cross-polytope in $\mathbb R^n$ has $2^n$ facets but extension complexity at most $2n$. *Why:* an extended formulation beating the facet count in the smallest case.

## Leaves the reader with
- Terms: total unimodularity, integrality gap, Chvatal-Gomory cut, separation oracle, lattice width, flatness, theta function, hyperplane rounding, sum of squares, moment matrix, extension complexity, slack matrix.
- Results: integrality of TU polyhedra (kernel above); max-flow min-cut as LP duality; the Goemans-Williamson guarantee; Yannakakis' theorem as a statement.

## Removal test
Without it, D-OC loses its discrete half, D-CS loses relaxations and hierarchies, and D-CO loses polyhedral combinatorics.

## Builder notes
Beats 1 and 2 follow Schrijver and Conforti-Cornuejols-Zambelli; 5 follows Gartner-Matousek; 6 follows Blekherman-Parrilo-Thomas; beats 3, 4 and 7 are survey-level and must be rechecked against the cited arXiv papers at build time. Do not state the exact running time of Reis-Rothvoss without reading the abstract.
