---
id: R-MG-04
title: 'Sub-Riemannian geometry and metric embeddings'
kind: field
hours: 20
requires: [S21, S34, T08.07, T09.01]
destinations: [D-MG]
moves_used: [LINEARIZE, BOUND, APPROXIMATE, OBSTRUCT, EXTEND]
cast: [torus, graphs, function-spaces]
sources: ['Montgomery, A Tour of Subriemannian Geometries, Their Geodesics and Applications, AMS 2002', 'Agrachev, Barilari and Boscain, A Comprehensive Introduction to Sub-Riemannian Geometry, Cambridge University Press 2020', 'Capogna, Danielli, Pauls and Tyson, An Introduction to the Heisenberg Group and the Sub-Riemannian Isoperimetric Problem, Birkhauser 2007', 'Pansu, Metriques de Carnot-Caratheodory et quasiisometries des espaces symetriques de rang un, Annals of Math. 129 (1989)', 'Matousek, Lectures on Discrete Geometry, GTM 212, Springer 2002, ch. 15', 'Naor, An introduction to the Ribe program, Japanese Journal of Mathematics 7 (2012)', 'Cheeger, Kleiner and Naor, Compression bounds for Lipschitz maps from the Heisenberg group to L_1, arXiv:0910.2026', 'Naor and Young, Vertical versus horizontal perimeter, arXiv:1701.00620']
---
# R-MG-04 Sub-Riemannian geometry and metric embeddings

## Purpose
The reader meets two ways in which a metric space can be unlike a Riemannian manifold: it can be built from a bracket-generating distribution of allowed directions (sub-Riemannian geometry), or it can be a finite space whose geometry is studied through its maps into Hilbert space and $\ell^1$ (metric embeddings). The link between them is the Heisenberg group, the space where the two questions meet and where a basic question about computer-science algorithms found a geometric answer. The unit opens the literature on Carnot groups, Pansu differentiation, distortion of embeddings and the sparsest cut problem.

## Reader arrives knowing
- Hausdorff dimension, rectifiable sets, and the coarea formula (S21).
- Wasserstein distance and transport-entropy inequalities (S34).
- Riemannian metrics, geodesics, vector fields and Lie brackets (T08.07, T08.04).
- Banach spaces, $\ell^p$ and $L^p$ (T09.01).

## Narrative arc
- Hook: in the Heisenberg group you may move only east-west and north-south in the horizontal plane, yet a closed horizontal loop lifts to a vertical displacement equal to its area. Every pair of points is joined, and the resulting metric has Hausdorff dimension 4 inside a 3-dimensional space.
- Turn: the metric is not bi-Lipschitz to any Euclidean space, and, with more work, not to any subset of $L^1$. A finite combinatorial question (the sparsest cut of a graph) is tied to that geometric fact.
- Payoff: the reader can follow how bi-Lipschitz non-embedding of the Heisenberg group is used to bound the performance of an approximation algorithm.

## Beats
1. [NEW] Sub-Riemannian structures: distributions, horizontal curves, the Carnot-Caratheodory distance, the Chow-Rashevskii theorem (L2 with proof idea by flows of vector fields), the Heisenberg group $\mathbb H^1$ as the model (L3), dilations, the Hausdorff dimension $4$.
2. [MOVE:LINEARIZE] Carnot groups and their Lie algebras (stratified), Pansu's theorem: Lipschitz maps between Carnot groups are differentiable almost everywhere, with the derivative a graded homomorphism (L2, idea via Rademacher and blow-up); tangent cones (L1); Pansu's quasi-isometric rigidity (L1). Kernel: dilate to blow up, and the limit map commutes with dilations.
3. [MOVE:APPROXIMATE] Finite metric spaces and distortion: bi-Lipschitz embedding, Frechet embedding, Bourgain's theorem (embedding into $\ell^2$ with distortion $O(\log n)$, L3 proof), Johnson-Lindenstrauss lemma (L3), and Assouad's theorem for snowflakes of doubling spaces (L2).
4. [MOVE:EXTEND] Lipschitz extension: Kirszbraun's theorem for Hilbert space (L2), the Lee-Naor and Johnson-Lindenstrauss-Schechtman theorems (L1), the concept of Lipschitz extendability, and the Ribe program: translate local Banach space properties into purely metric ones (L1).
5. [MOVE:OBSTRUCT] Non-embedding: expanders do not embed into $\ell^2$ with bounded distortion (L3, via Poincare inequality); Enflo's type obstruction; the Heisenberg group does not embed bi-Lipschitzly into $L^1$ (Cheeger-Kleiner, statement and idea via differentiation and the perimeter calculus); compression bounds of Cheeger-Kleiner-Naor, and the sharp vertical versus horizontal perimeter inequality of Naor and Young (L1).
6. [NEW] Sparsest cut and the Goemans-Linial conjecture: what it said, how $\ell^1$-embeddings give approximation, and how the Heisenberg group, through a snowflaked metric of negative type that does not embed in $L^1$, gives a counterexample (attributed from memory to Lee and Naor, using Cheeger and Kleiner; Khot and Vishnoi gave another; the builder must verify before writing; L1).
7. [NEW] Coarse geometry: quasi-isometry and coarse embeddings, property A and asymptotic dimension (L1), with S19 as an optional companion.

## Problems
**P1** [forge · prove · tags: APPROXIMATE] @beat-1 — With the normalization $dz=\tfrac12(x\,dy-y\,dx)$ on horizontal curves, show that the shortest horizontal path from $(0,0,0)$ to $(0,0,t)$ projects to a circle enclosing area $t$, so has length $\sqrt{4\pi t}$. *Why:* the isoperimetric problem of Dido hidden inside the metric.
**P2** [forge · prove · tags: LINEARIZE] @beat-1 — Prove the ball-box estimate $d((0,0,0),(x,y,z))\simeq |x|+|y|+|z|^{1/2}$ and deduce the Hausdorff dimension is 4. *Why:* the dimension count that makes the space non-Euclidean.
**P3** [forge · prove · tags: APPROXIMATE, BOUND] @beat-3 — Prove Bourgain's embedding theorem for $n$-point metric spaces into $\ell^2$ with distortion $O(\log n)$, by Frechet embeddings with random subsets. *Why:* the reader owns the template for all upper bounds.
**P4** [wield · prove · tags: APPROXIMATE, BOUND] @beat-3 — Prove the Johnson-Lindenstrauss lemma, with target dimension $O(\varepsilon^{-2}\log n)$, by a Gaussian random projection and concentration. *Why:* the dimension-reduction template.
**P5** [forge · prove · tags: OBSTRUCT] @beat-5 — Show an $n$-vertex $d$-regular expander embeds into $\ell^2$ only with distortion $\Omega(\log n)$. *Why:* the first non-embedding by a Poincare inequality.
**P6** [probe · counterexample · tags: OBSTRUCT, BOUND] @beat-1 — Show that the identity from $\mathbb R^3$ with the Euclidean metric to $\mathbb H^1$ with its sub-Riemannian metric is not Lipschitz, and that no bi-Lipschitz map between them exists. *Why:* the first obstruction, by dimension 3 versus 4.
**P7** [connect · explain · tags: EXTEND] @beat-4 — Say why Kirszbraun's theorem fails for maps between general Banach spaces, with an example, and what replaces it. *Why:* extension requires Hilbert structure, which is what the Ribe program tracks.

## Leaves the reader with
- Terms: horizontal curve, Carnot-Caratheodory distance, Carnot group, Pansu derivative, distortion, Lipschitz extension, doubling, snowflake, sparsest cut.
- Results: Chow-Rashevskii (idea); Bourgain; Johnson-Lindenstrauss; non-embedding of expanders into $\ell^2$; non-embedding of $\mathbb H^1$ into $L^1$ (statement and idea).

## Removal test
Without this rung D-MG loses the analysis-on-groups and embedding thread, and D-CS and D-GR lose a bridge to geometry.

## Builder notes
Use Agrachev-Barilari-Boscain for beat 1 and Matousek ch. 15 for beat 3. For beat 5 and 6 read the Cheeger-Kleiner-Naor and Naor-Young introductions and state attributions exactly as they do. Check at build time: any improvements in the Goemans-Linial story and in distortion bounds for the Heisenberg group.
