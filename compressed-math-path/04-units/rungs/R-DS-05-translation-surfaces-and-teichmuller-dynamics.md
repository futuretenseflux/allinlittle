---
id: R-DS-05
title: 'Translation surfaces and Teichmuller dynamics'
kind: field
hours: 24
requires: [S31, T07.07, T08.04, T10.09]
destinations: [D-DS]
moves_used: [GLUE, SYMMETRIZE, SPLIT, LINEARIZE, TRANSLATE, TRANSFER]
cast: [torus, matrices-2x2, hyperbolic-plane, circle]
sources: ['Zorich, Flat surfaces, arXiv:math/0609392', 'Wright, Translation surfaces and their orbit closures: an introduction for a broad audience, arXiv:1411.1827', 'Forni and Matheus, Introduction to Teichmuller theory and its applications to dynamics of interval exchange transformations, flows on surfaces and billiards, arXiv:1311.2758', 'Eskin and Mirzakhani, Invariant and stationary measures for the SL(2,R) action on moduli space, arXiv:1302.3320', 'Eskin, Kontsevich and Zorich, Sum of Lyapunov exponents of the Hodge bundle with respect to the Teichmuller geodesic flow, arXiv:1112.5872', 'Mirzakhani and Wright, Full rank affine invariant submanifolds, arXiv:1608.02147']
---
# R-DS-05 Translation surfaces and Teichmuller dynamics

## Purpose
A billiard ball in a polygon with rational angles moves on a surface made of polygons glued by translation. The space of such surfaces carries an action of $SL_2(\mathbb R)$, and the rigidity theory of that action (an analog of Ratner's theorems, proved by Eskin-Mirzakhani and Eskin-Mirzakhani-Mohammadi) controls billiards and interval exchange maps. The rung builds the geometry, the dynamics and the statement of the rigidity theorems.

## Reader arrives knowing
- Homogeneous dynamics, Ratner's theorems and Howe-Moore mixing, as statements (S31).
- Classification of surfaces, gluing polygons, covering spaces (T07.07, T07.03).
- $SL_2(\mathbb R)$ and its action on the upper half-plane; lattices such as $SL_2(\mathbb Z)$ (T08.04).
- Riemann surfaces, holomorphic one-forms, genus (T10.09).

## Narrative arc
- Hook: On the square billiard, every direction is periodic or dense. On an L-shaped table, a theorem of Veech and Masur says: almost every direction is uniquely ergodic, and some directions are periodic. How does one see this?
- Turn: Unfold the billiard into a surface with a flat metric and the action of rotations and shears. Then a direction of a billiard is a point of an orbit of the group, and flow along the orbit is the geodesic flow on the moduli space.
- Payoff: orbit closures are always algebraic and have rich structure: the rigidity theorem of Eskin-Mirzakhani-Mohammadi, with consequences (counting, Lyapunov exponents, billiard asymptotics).

## Beats
1. [MOVE:GLUE] Translation surfaces: a finite union of polygons glued by translations, equivalently a Riemann surface $X$ with a nonzero holomorphic one-form $\omega$, with cone points at its zeros. Strata $\mathcal H(k_1,\dots,k_n)$ with $\sum k_i=2g-2$; local coordinates by periods; saddle connections, cylinders and holonomy. Billiards in rational polygons unfold to translation surfaces (Katok-Zemlyakov); the torus and the $L$-shaped table as examples. Kernel (unfolding): reflect the table across its sides; rational angles close the group of reflections to a finite one. (L3.)
2. [MOVE:SYMMETRIZE] The $SL_2(\mathbb R)$ action on a stratum; the diagonal subgroup is the Teichmuller geodesic flow $g_t=\operatorname{diag}(e^t,e^{-t})$, the rotations change the direction. Veech surfaces: stabilizer a lattice (Veech's dichotomy: every direction is periodic or uniquely ergodic); square-tiled surfaces and their $SL_2(\mathbb Z)$-orbits as finite-orbit examples. Kernel (square-tiled case): the orbit of a surface covering the torus with $n$ squares is finite under $SL_2(\mathbb Z)$. (L3.)
3. [NEW] Interval exchange maps as the first return of a directional flow; Rauzy-Veech induction as a coding of the geodesic flow; Masur and Veech: almost every interval exchange is uniquely ergodic (Masur's criterion via recurrence of $g_t$ in moduli space), and the Masur-Veech measure on a stratum is finite, ergodic and invariant. (L2.)
4. [MOVE:LINEARIZE] The Kontsevich-Zorich cocycle: the action of the flow on the first cohomology $H^1(X,\mathbb R)$ (the Hodge bundle). Lyapunov spectrum $1=\lambda_1>\lambda_2\ge\dots\ge\lambda_g\ge0$ and the symmetric negatives; simplicity of the spectrum for the Masur-Veech measure (Avila-Viana). The Eskin-Kontsevich-Zorich formula for $\lambda_1+\dots+\lambda_g$, as a sum over cylinders and the Siegel-Veech constant, proved by an analytic Riemann-Roch argument. (L1-L2.)
5. [MOVE:TRANSFER] The rigidity theorem and orbit closures. Eskin-Mirzakhani (stationary measures for a random walk on $SL_2(\mathbb R)$, upgraded to invariant measures by exponential drift and the Benoist-Quint entropy method): every ergodic $SL_2(\mathbb R)$-invariant probability measure on a stratum is affine, supported on an affine invariant manifold; Eskin-Mirzakhani-Mohammadi: every orbit closure is such a manifold. Filip: they are algebraic varieties, and the cocycle splits; Mirzakhani-Wright: full-rank manifolds are components of strata; Wright's cylinder deformation theorem. Dictionary with Ratner: unipotent flows on homogeneous spaces $\leftrightarrow$ $SL_2(\mathbb R)$ on strata; homogeneous orbit closures $\leftrightarrow$ affine ones. It breaks where strata fail to be homogeneous. (L1-L2: statements and architecture.)
6. [NEW] Consequences. Counting saddle connections and closed billiard trajectories (Eskin-Masur, Siegel-Veech); the wind-tree model. Open: classification of affine invariant manifolds in each stratum. (L1.)

## Problems
**P1** [forge · prove · tags: GLUE] @beat-1 — Unfold the $L$-shaped table (three unit squares) into a translation surface by reflecting in its sides; count the cone points and use Euler characteristic to find the genus and the stratum. *Why:* the dictionary from billiards to surfaces on the smallest nontrivial example.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Show $\sum k_i=2g-2$ for a translation surface by Euler characteristic and Gauss-Bonnet applied to the flat metric. *Why:* why the strata have the form they do.
**P3** [forge · prove · tags: SYMMETRIZE] @beat-2 — For the torus with $\mathbb Z^2$ as its lattice, compute the stabilizer of the unit square under $SL_2(\mathbb R)$ and the orbit, a copy of $SL_2(\mathbb R)/SL_2(\mathbb Z)$. *Why:* the base case for Veech surfaces.
**P4** [wield · compute · tags: SPLIT] @beat-2 — Find the $SL_2(\mathbb Z)$-orbit of the square-tiled surface made of three squares in an L, and the number of surfaces in it. *Why:* a finite orbit computed by hand.
**P5** [forge · prove · tags: COMPACTIFY] @beat-3 — Show that on the square torus a direction of rational slope is periodic and one of irrational slope is uniquely ergodic (Weyl), and say which half of Veech's dichotomy each recovers. *Why:* the dichotomy in the case it is proved by elementary means.
**P6** [wield · estimate · tags: LINEARIZE] @beat-4 — In $\mathcal H(2)$ one has $\lambda_2=\frac13$ (Bainbridge). Use the Eskin-Kontsevich-Zorich formula $\lambda_1+\dots+\lambda_g=\frac1{12}\sum_i\frac{k_i(k_i+2)}{k_i+1}+\frac{\pi^2}3c_{\rm area}$ to find the Siegel-Veech constant $c_{\rm area}$. *Why:* using the formula, not proving it.
**P7** [probe · explain · tags: TRANSFER] @beat-5 — List three properties of unipotent flows on $SL_n(\mathbb R)/SL_n(\mathbb Z)$ used in Ratner's proof, and say for each whether it holds, fails, or is replaced in the $SL_2(\mathbb R)$ case on strata. *Why:* the Rosetta-style comparison that organizes the whole literature.

## Leaves the reader with
- Terms: translation surface, stratum, saddle connection, cylinder, Veech surface, square-tiled surface, Teichmuller flow, interval exchange map, Kontsevich-Zorich cocycle, Siegel-Veech constant, affine invariant manifold.
- Results: unfolding of rational billiards; Veech dichotomy; Masur-Veech unique ergodicity for almost every direction; the Lyapunov spectrum is simple (statement); the Eskin-Mirzakhani rigidity theorem (statement and architecture).

## Removal test
Without it, D-DS loses its most active area (the measure classification on moduli space); D-AG, D-CV and D-GT lose the flat-geometry view of Teichmuller theory; D-NTB loses an application of homogeneous dynamics outside homogeneous spaces.

## Builder notes
Follow Zorich's survey for beats 1-4, Wright's survey for beat 5, and Forni-Matheus for the Teichmuller geodesic flow. Check the status of classification results for affine invariant manifolds at build time, including the finiteness and algebraicity results (Filip; Eskin-Filip-Wright, arXiv:1702.02074). Check the value $c_{\rm area}=10/(3\pi^2)$ for $\mathcal H(2)$ against the literature before building P6's solution.
