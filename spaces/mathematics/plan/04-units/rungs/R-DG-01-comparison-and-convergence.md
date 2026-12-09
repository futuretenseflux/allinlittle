---
id: R-DG-01
title: 'Riemannian geometry II: comparison, convergence and collapse'
kind: field
hours: 22
requires: [T08.07, S20, S07]
destinations: [D-DG]
moves_used: [BOUND, COMPACTIFY, COMPLETE, APPROXIMATE, OBSTRUCT]
cast: [sphere, three-sphere, torus, hyperbolic-plane]
sources: ['Petersen, Riemannian Geometry (3rd ed., Springer GTM 171, 2016)', 'Burago, Burago and Ivanov, A Course in Metric Geometry (AMS GSM 33, 2001), chapters 7 and 10', 'Cheeger and Colding, On the structure of spaces with Ricci curvature bounded below I, J. Differential Geom. 46 (1997)', 'Cheeger, Finiteness theorems for Riemannian manifolds, Amer. J. Math. 92 (1970)']
---
# R-DG-01 Riemannian geometry II: comparison, convergence and collapse

## Purpose
After this rung the reader can say what it means for a sequence of Riemannian manifolds to converge, can decide which curvature hypotheses give a limit and what kind, and can read the opening sections of papers that blow up, rescale or collapse metrics. It is the language of the Ricci flow rung (R-DG-02) and of every paper that studies the space of all metrics with a curvature bound.

## Reader arrives knowing
- Jacobi fields, conjugate points, first and second variation, and the Bishop-Gromov and splitting theorems (T08.07, S20).
- Elliptic regularity and the Bochner technique on a compact manifold (S07).
- Metric spaces, Arzela-Ascoli and compactness by total boundedness (T04.03, T04.08).
- The cast: the round sphere, the Hopf fibration of the three-sphere, flat tori, the hyperbolic plane.

## Narrative arc
- Hook: shrink the Hopf circles of the three-sphere. Curvature stays bounded, volume goes to zero, and the manifolds converge to a two-sphere. Which hypotheses forbid this, and what exactly is the limit?
- Turn: stop comparing manifolds point by point; give the class of all metric spaces a metric (the Gromov-Hausdorff distance) and ask for precompactness. Curvature supplies the counting needed for COMPLETE and COMPACTIFY.
- Payoff: Cheeger-Gromov compactness and Cheeger's finiteness theorem; then the Cheeger-Colding picture of limits under a lower Ricci bound alone.
- Cliffhanger: limits are singular. How does one run a flow, or a variational argument, through a singularity? (R-DG-02 and R-DG-03.)

## Beats
1. [NEW] Comparison with constant curvature: Hessian and Laplacian comparison, Rauch comparison, Toponogov's triangle theorem (L2, idea through geodesic hinges), Bonnet-Myers revisited and Cheng's maximal-diameter theorem (L2). Kernel: a Riccati inequality for the Hessian of the distance function, integrated along geodesics.
2. [MOVE:BOUND] Injectivity radius: Klingenberg's lemma, Cheeger's lemma lower-bounding it by volume and curvature (L2). The thick-thin picture on hyperbolic surfaces as the model for what a short geodesic does (RETURN:hyperbolic-plane).
3. [MOVE:COMPLETE] The Gromov-Hausdorff distance as a distance between metric spaces; the space of compact metric spaces is complete. Gromov's precompactness: a uniform bound on the number of $\epsilon$-separated points. Bishop-Gromov supplies that bound under a Ricci lower bound and a diameter bound. Kernel: count points in disjoint half-radius balls against volume.
4. [MOVE:COMPACTIFY] Cheeger-Gromov compactness: bounded $|{\rm sec}|$, volume bounded below and diameter bounded above give a subsequence converging in $C^{1,\alpha}$ after diffeomorphisms (L2, harmonic coordinates and elliptic estimates give the charts). Cheeger's finiteness theorem: finitely many diffeomorphism types. Kernel: harmonic coordinates have metric coefficients controlled in $C^{1,\alpha}$.
5. [NEW] Collapse: what fails when the volume bound is dropped. Berger spheres shrinking the Hopf fiber (RETURN:three-sphere), flat tori with one short direction (RETURN:torus). Collapse with bounded curvature fibers over a lower-dimensional limit; the Cheeger-Fukaya-Gromov nilpotent structure theorem as a statement (L1).
6. [NEW] Limits under a lower Ricci bound: Cheeger-Colding almost splitting and volume convergence; tangent cones and the regular and singular sets (L2); non-collapsed limit spaces and the RCD notion (L1, pointing to S34).
7. [MOVE:OBSTRUCT] Sphere theorems as an application: the quarter-pinched sphere theorem of Berger and Klingenberg (L2), the differentiable sphere theorem of Brendle and Schoen proved by Ricci flow (L1, forward reference to R-DG-02).

## Problems
**P1** [discover · compute · tags: GEO-T-027] @beat-5 — Give $S^3\subseteq\mathbb C^2$ the metric that scales the Hopf fibers by $\epsilon$. Show the sectional curvatures stay bounded as $\epsilon\to0$, the volume tends to zero, and the Gromov-Hausdorff limit is a round $S^2$ of radius $1/2$. *Why:* the motivating example, in which bounded curvature does not prevent loss of dimension.
**P2** [forge · prove · tags: BOUND] @beat-1 — If ${\rm Ric}\ge(n-1)k$ then wherever the distance function $r$ from a point is smooth, $\Delta r\le(n-1)\,{\rm sn}_k'(r)/{\rm sn}_k(r)$. Prove it from the Bochner formula and $|{\rm Hess}\,r|^2\ge(\Delta r)^2/(n-1)$. *Why:* the engine of Bishop-Gromov, rebuilt as a Riccati inequality.
**P3** [wield · prove · tags: GEO-T-029] @beat-1 — Prove that a complete manifold with ${\rm Ric}\ge n-1$ has diameter at most $\pi$, by the second variation of length. Say which two inputs fail if one only assumes ${\rm Ric}>0$. *Why:* the standard use of comparison, and a check on what a bound with constants buys.
**P4** [wield · estimate · tags: BOUND] @beat-3 — Show that complete $n$-manifolds with ${\rm Ric}\ge-(n-1)$ and diameter at most $D$ have, for each $\epsilon$, at most $N(n,D,\epsilon)$ points in any $\epsilon$-separated set. *Why:* the counting that makes Gromov's precompactness theorem applicable.
**P5** [probe · counterexample · tags: COMPACTIFY] @beat-4 — Find flat tori with $|{\rm sec}|\le1$ and bounded diameter with no subsequence converging in $C^{1,\alpha}$ to an $n$-manifold, and say which hypothesis of the compactness theorem fails. *Why:* each hypothesis must have a counterexample before it is trusted.
**P6** [probe · explain · tags: BOUND] @beat-2 — Hyperbolic surfaces of genus 2 with a closed geodesic of length $\to0$ have curvature $-1$ and fixed area. Explain why they have no limit surface, and what the Gromov-Hausdorff limit looks like. *Why:* connects the injectivity-radius hypothesis to the thin parts of Riemann surfaces, met again in R-CV-03.
**P7** [connect · explain · tags: COMPLETE] @beat-6 — Using only Gromov precompactness, explain why a Gromov-Hausdorff limit of manifolds with ${\rm Ric}\ge0$ is a length space which can have singular points, and give a limit that is not a manifold. *Why:* sets up the singularities that R-DG-02 and R-DG-03 must handle.

## Leaves the reader with
- Terms: Gromov-Hausdorff distance, pointed convergence, injectivity radius, harmonic coordinates, collapse, tangent cone, non-collapsed limit.
- Results: Rauch and Toponogov comparison; Gromov precompactness (count separated points); Cheeger-Gromov compactness (harmonic coordinates control the metric); Cheeger finiteness; Cheeger-Colding structure of Ricci limits, stated.

## Removal test
Without it, D-DG readers cannot read the singularity analysis of Ricci flow (R-DG-02), the compactness arguments for minimal hypersurfaces, or any paper on spaces with Ricci bounds; D-MG loses its main differential-geometric input.

## Builder notes
Follow Petersen for beats 1 to 4 and Burago-Burago-Ivanov for beat 3. Beat 6 follows Cheeger-Colding's first paper, as stated, with no proofs. Check the precise hypotheses of Cheeger-Gromov compactness against Petersen's chapter on convergence. Pitfall: pointed versus unpointed convergence, and the loss of a limit manifold when the injectivity radius is not bounded.
