---
id: R-MG-03
title: 'Metric spaces with curvature bounds and analysis on metric spaces'
kind: field
hours: 22
requires: [S34, S21, T08.07]
destinations: [D-MG]
moves_used: [COMPACTIFY, APPROXIMATE, EXTEND, TRANSLATE, BOUND]
cast: [hyperbolic-plane, sphere, cantor-set]
sources: ['Burago, Burago and Ivanov, A Course in Metric Geometry, GSM 33, AMS 2001', 'Bridson and Haefliger, Metric Spaces of Non-Positive Curvature, Springer 1999', 'Heinonen, Koskela, Shanmugalingam and Tyson, Sobolev Spaces on Metric Measure Spaces, Cambridge University Press 2015', 'Villani, Optimal Transport: Old and New, Springer 2009', 'Gigli and Pasqualetto, Lectures on Nonsmooth Differential Geometry, SISSA Springer Series 2, 2020', 'Mondino and Naber, Structure theory of metric-measure spaces with lower Ricci curvature bounds, arXiv:1405.2222', 'Bruè and Semola, Constancy of the dimension for RCD(K,N) spaces via regularity of Lagrangian flows, arXiv:1804.07128']
---
# R-MG-03 Metric spaces with curvature bounds and analysis on metric spaces

## Purpose
The reader learns to do geometry with no coordinates and no smoothness: only distances, and sometimes a measure. The unit builds Gromov-Hausdorff convergence, the two synthetic notions of curvature (by triangle comparison and by optimal transport), and the calculus of Sobolev functions on metric measure spaces. It opens the literature on Alexandrov spaces, CAT($\kappa$) spaces, $\mathrm{RCD}(K,N)$ spaces and their structure theory.

## Reader arrives knowing
- Wasserstein spaces, displacement convexity, entropy, and the idea of Ricci curvature bounds without smoothness (S34).
- Hausdorff measure, rectifiable sets, BV and the coarea formula (S21).
- Riemannian curvature, sectional and Ricci, Jacobi fields (T08.07).

## Narrative arc
- Hook: a sequence of smooth Riemannian manifolds with Ricci curvature bounded below can converge, in a sense Gromov made precise, to a space with cone points and no tangent plane there. What can be said about the limit?
- Turn: curvature has two definitions that survive the loss of smoothness: comparison of triangles with a model space, and convexity of entropy along optimal transport. Both are closed under Gromov-Hausdorff limits.
- Payoff: the reader can say what $\mathrm{RCD}(K,N)$ means, why it is stable, and what the structure theory says about tangent cones, rectifiability and dimension.

## Beats
1. [MOVE:COMPACTIFY] Length and geodesic spaces, the Hopf-Rinow theorem for them (L3), the Gromov-Hausdorff distance, Gromov's precompactness theorem for doubling spaces (L3), and measured Gromov-Hausdorff convergence. Kernel: a doubling space is covered by boundedly many small balls, so a diagonal sequence of finite nets converges.
2. [NEW] Curvature bounded above: CAT($\kappa$) spaces by comparison triangles (L3 on definition), convexity of distance, uniqueness of geodesics, Cartan-Hadamard for metric spaces (L2). The cast hyperbolic plane and trees as CAT($0$) and CAT($-1$) spaces.
3. [NEW] Curvature bounded below: Alexandrov spaces, Toponogov and Bishop-Gromov in the synthetic setting, Hausdorff dimension, tangent cones (L2); Burago-Gromov-Perelman and collapse (L1).
4. [MOVE:TRANSLATE] Lott-Sturm-Villani: the curvature-dimension condition $\mathrm{CD}(K,N)$ as convexity of entropy along Wasserstein geodesics; stability under measured Gromov-Hausdorff limits (L2 proof idea); Riemannian curvature-dimension $\mathrm{RCD}(K,N)$ by adding linearity of the heat flow (infinitesimally Hilbertian spaces); Bakry-Emery and the Bochner inequality as an equivalent formulation (L2).
5. [MOVE:EXTEND] Analysis on metric measure spaces: upper gradients, Newtonian and Cheeger Sobolev spaces, Cheeger's differentiation theorem for doubling spaces with a Poincare inequality (L2), Cheeger energy as the $L^2$ gradient flow of the heat equation (L2). Kernel: a Lipschitz function on such a space has an almost-everywhere gradient in each chart of a countable atlas.
6. [NEW] Structure theory (L1-L2): Cheeger-Colding for Ricci limits; tangent cones of $\mathrm{RCD}(K,N)$ spaces; Mondino-Naber's rectifiability; the constancy of dimension of Bruè and Semola; rectifiability by delta-splitting maps of Bruè, Pasqualetto and Semola. State the open questions: structure of singular sets and boundaries.

## Problems
**P1** [forge · prove · tags: COMPACTIFY] @beat-1 — Prove that a complete locally compact length space is geodesic (Hopf-Rinow-Cohn-Vossen) by an Arzela-Ascoli argument. *Why:* compactness gives existence of shortest paths in every later unit.
**P2** [wield · prove · tags: COMPACTIFY, BOUND] @beat-1 — Show that the flat tori $\mathbb R^2/(\mathbb Z\times\varepsilon\mathbb Z)$ converge in the Gromov-Hausdorff sense to the circle $\mathbb R/\mathbb Z$ as $\varepsilon\to0$. *Why:* the basic collapsing example, with a limit of smaller dimension.
**P3** [forge · prove · tags: BOUND] @beat-2 — Prove that in a CAT(0) space geodesics are unique and the distance function between geodesics is convex. *Why:* the main consequence of the definition.
**P4** [wield · construct · tags: TRANSLATE] @beat-2 — Show that a metric tree is CAT($\kappa$) for every $\kappa$ and that the sphere of radius 1 is not CAT(0). *Why:* shows the two sides of the comparison.
**P5** [probe · counterexample · tags: BOUND] @beat-4 — Show $\ell^\infty$ on $\mathbb R^2$ with Lebesgue measure satisfies $\mathrm{CD}(0,N)$ but not $\mathrm{RCD}(0,N)$, and say which axiom fails. *Why:* the point of the added Hilbertian condition.
**P6** [wield · prove · tags: APPROXIMATE] @beat-5 — Prove that on $\mathbb R^n$ the Newtonian space $N^{1,p}$ equals the usual $W^{1,p}$, and that the minimal upper gradient is $|\nabla f|$. *Why:* the new definitions reduce to the old ones.
**P7** [connect · explain · tags: TRANSLATE] @beat-6 — Say how a collapsed limit of surfaces with Gauss curvature at least $-1$ (a flat torus shrinking to a circle) can still be an $\mathrm{RCD}$ space of lower dimension, and what the constancy of dimension theorem does and does not say about it. *Why:* the structure theorems apply to non-collapsed and collapsed limits differently.

## Leaves the reader with
- Terms: length space, Gromov-Hausdorff distance, comparison triangle, CAT($\kappa$), Alexandrov space, $\mathrm{CD}(K,N)$, $\mathrm{RCD}(K,N)$, upper gradient, Cheeger energy.
- Results: Hopf-Rinow for length spaces; Gromov precompactness; stability of $\mathrm{CD}$ (idea); Cheeger's differentiation theorem (statement); structure theorems (statements).

## Removal test
Without this rung D-MG loses the synthetic-curvature thread and its bridge to D-DG and D-AP.

## Builder notes
Use Burago-Burago-Ivanov for beats 1-3, Villani for the CD condition, and Gigli-Pasqualetto for nonsmooth calculus. Follow the Mondino-Naber paper only for its statements. Check at build time: whether the structure theory of boundaries and of non-collapsed spaces has been revised, and the current best form of stability under convergence.
