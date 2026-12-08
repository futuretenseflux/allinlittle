---
id: R-DG-03
title: 'Minimal hypersurfaces, min-max and scalar curvature'
kind: field
hours: 22
requires: [S20, S06, S07]
destinations: [D-DG]
moves_used: [EXTREMIZE, OBSTRUCT, APPROXIMATE, LINEARIZE, BOUND]
cast: [sphere, torus, three-sphere]
sources: ['Colding and Minicozzi, A Course in Minimal Surfaces (AMS GSM 121, 2011)', 'Lawson and Michelsohn, Spin Geometry (Princeton, 1989), chapter II', 'Schoen and Yau, Lectures on Differential Geometry (International Press, 1994)', 'Gromov, Four Lectures on Scalar Curvature, arXiv:1908.10612', 'Marques and Neves, Min-max theory and the Willmore conjecture, arXiv:1202.6036']
---
# R-DG-03 Minimal hypersurfaces, min-max and scalar curvature

## Purpose
After this rung the reader can use a stable minimal hypersurface as a tool for topology (the Schoen-Yau descent), can state and sketch both proofs of the positive mass theorem, knows what min-max and phase-transition methods do, and can read the introductions of current papers on scalar curvature and on the existence of many minimal hypersurfaces.

## Reader arrives knowing
- First and second variation of area, monotonicity, minimal surfaces as a field of study (S20).
- Dirac operators and the idea of the index, Chern and Pontryagin classes (S06, S07).
- The existence and regularity of area minimizers as a statement (S21 is optional; the statement is recalled here).
- Gauss-Bonnet and the Euler characteristic keystone (T07.07, T08.07).

## Narrative arc
- Hook: a torus cannot carry a metric of positive scalar curvature. The reason is a surface: minimize area in a homology class, and the second variation sees the curvature.
- Turn: the same argument, run with spinors instead of surfaces, gives Witten's proof of the positive mass theorem; run with min-max instead of minimization, it produces minimal surfaces in every closed manifold.
- Payoff: Marques-Neves's proof of the Willmore conjecture and the density and infinitude of minimal hypersurfaces.
- Cliffhanger: the descent breaks above dimension seven (singularities), and recent work repairs and extends it.

## Beats
1. [NEW] Stable minimal hypersurfaces: the stability inequality, Simons' identity, curvature estimates of Schoen-Simon-Yau (L2), the Bernstein theorem in low dimensions, the Simons cone as the first singular area minimizer in $\mathbb R^8$ (L2).
2. [MOVE:OBSTRUCT] Schoen-Yau descent in dimension three: minimize area in a nonzero class of $H_2(T^3)$; stability plus Gauss' equation gives $4\pi\chi(\Sigma)\ge\int R_M$; so a torus-like class forbids positive scalar curvature (L3). The conformal Laplacian trick for induction in higher dimension (L2). Kernel: second variation with test function 1, plus Gauss' equation.
3. [NEW] Lichnerowicz and Gromov-Lawson: $D^2=\nabla^*\nabla+R/4$; positive scalar curvature kills harmonic spinors, hence the $\hat A$-genus (L3); the index theorem from S06 as the source of obstructions.
4. [NEW] The positive mass theorem: asymptotically flat manifolds, ADM mass, nonnegativity under nonnegative scalar curvature; the Schoen-Yau proof by minimal surfaces and Witten's proof by spinors (L2 for each, outlines); the Schwarzschild solution as the equality case (L2).
5. [MOVE:EXTREMIZE] Min-max: the Almgren-Pitts idea of sweepouts and the width (L1, statement); the Marques-Neves proof of the Willmore conjecture through the family of Hopf-fiber spheres (L2) (RETURN:three-sphere); the Yau conjecture, density of minimal hypersurfaces for generic metrics, and Song's infinitude result (L1).
6. [MOVE:APPROXIMATE] Phase transitions: the Allen-Cahn energy as an approximation to area by $\Gamma$-convergence (Modica-Mortola, L2); index, multiplicity and curvature estimates for limit surfaces (L1).
7. [NEW] The frontier (all L1): $\mu$-bubbles (Gromov) and their use for non-existence of positive scalar curvature; stable minimal hypersurfaces in $\mathbb R^4$ and the soap-bubble results of Chodosh and Li; dihedral rigidity; multiplicity one for mean curvature flow of surfaces (Bamler-Kleiner).

## Problems
**P1** [forge · prove · tags: GEO-T-029, OBSTRUCT] @beat-2 — Let $\Sigma$ be a closed, two-sided, stable minimal surface in a three-manifold $M$ with scalar curvature $R_M>0$. Use test function $1$ in the stability inequality and Gauss' equation $R_\Sigma=R_M-2{\rm Ric}(\nu,\nu)-|A|^2$ to show $\int_\Sigma R_\Sigma\ge\int_\Sigma R_M>0$, and so $\chi(\Sigma)>0$. *Why:* the central computation of the descent.
**P2** [connect · prove · tags: OBSTRUCT] @beat-2 — Deduce that $T^3$ has no metric of positive scalar curvature, supplying the argument that a minimizer in a nonzero class of $H_2(T^3)$ has a component of positive genus. *Why:* the first application, joined to the topology of the torus.
**P3** [forge · prove · tags: LINEARIZE] @beat-3 — From the Clifford relations, prove $D^2=\nabla^*\nabla+R/4$ on spinors, and conclude that a closed spin manifold with $R>0$ has $\hat A=0$. *Why:* the spinor counterpart of P1, from the same curvature identity.
**P4** [wield · compute · tags: GEO-T-027] @beat-4 — On $\mathbb R^3\setminus\{0\}$ take $g=(1+\tfrac{m}{2r})^4\delta$. Show it is scalar flat and compute its ADM mass. *Why:* the equality case of the positive mass theorem, done by hand.
**P5** [wield · compute · tags: EXTREMIZE] @beat-5 — Compute the area of the Clifford torus in $S^3$ and check that it equals $2\pi^2$, the value in the Willmore conjecture. *Why:* identifies the minimizer that min-max must reach.
**P6** [wield · compute · tags: APPROXIMATE] @beat-6 — For the energy $\int(\tfrac12u'^2+\tfrac14(1-u^2)^2)$ show $u=\tanh(x/\sqrt2)$ is a critical point with equal gradient and potential parts, and compute its energy $2\sqrt2/3$. *Why:* the one-dimensional profile that fixes the constant relating phase transitions to area.
**P7** [probe · explain · tags: BOUND] @beat-1 — Explain why the descent of P1 stops at dimension seven, and what the Simons cone shows about regularity in $\mathbb R^8$. *Why:* the barrier that the recent work of Schoen-Yau, Lohkamp and Chodosh-Li addresses.

## Leaves the reader with
- Terms: stable minimal hypersurface, stability operator, ADM mass, sweepout, width, $\mu$-bubble, Allen-Cahn energy.
- Results: Schoen-Yau descent (kernel: stability with test function 1 and Gauss' equation); Lichnerowicz formula; positive mass theorem, stated with both proofs sketched; Marques-Neves Willmore theorem, idea.

## Removal test
Without it, D-DG loses scalar curvature and the geometry behind mathematical relativity; D-MP and D-AP lose minimal surfaces and Allen-Cahn as a used tool.

## Builder notes
Beat 2: Schoen-Yau's lectures. Beat 5: Marques-Neves for the idea only; refresh the min-max literature at build time. Pitfall: orientability and two-sidedness hypotheses, and the dimension bound on regularity.
