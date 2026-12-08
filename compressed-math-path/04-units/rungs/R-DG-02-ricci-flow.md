---
id: R-DG-02
title: 'Ricci flow and its singularities'
kind: field
hours: 24
requires: [S20, S07, R-DG-01]
destinations: [D-DG]
moves_used: [DEFORM, EXTREMIZE, COMPACTIFY, LINEARIZE, FIX]
cast: [sphere, torus, gaussian-bell, exponential]
sources: ['Chow and Knopf, The Ricci Flow: An Introduction (AMS, 2004)', 'Topping, Lectures on the Ricci Flow (LMS Lecture Note Series 325, 2006)', 'Kleiner and Lott, Notes on Perelman''s papers, Geom. Topol. 12 (2008), arXiv:math/0605667', 'Perelman, The entropy formula for the Ricci flow and its geometric applications, arXiv:math/0211159', 'Bamler, Entropy and heat kernel bounds on a Ricci flow background, arXiv:2008.07093']
---
# R-DG-02 Ricci flow and its singularities

## Purpose
After this rung the reader can run the Ricci flow by hand on symmetric examples, can follow Hamilton's maximum-principle arguments and Perelman's entropy monotonicity, knows what the singularity models are, and can read the introduction of a current paper on Ricci flow, including Bamler's structure theory and the Bamler-Kleiner work on spaces of metrics.

## Reader arrives knowing
- The Ricci tensor, Bochner formula, maximum principle on manifolds, and short-time existence for parabolic equations (S20, S07).
- Gromov-Hausdorff and Cheeger-Gromov convergence (R-DG-01).
- The heat equation and its heat kernel (T09.05); the Gaussian bell as heat kernel.
- The Poincare conjecture and geometrization as statements (S18, if taken).

## Narrative arc
- Hook: the heat equation smooths a temperature function. Run the same idea on the metric itself, $\partial_t g=-2\,{\rm Ric}(g)$. The round sphere shrinks to a point; a surface relaxes to constant curvature.
- Turn: Hamilton shows positive Ricci curvature in dimension three flows to a round metric. In general the flow develops singularities, and Perelman's entropy gives the compactness needed to classify them.
- Payoff: the structure of singularity formation, and how surgery handles it in dimension three.
- Cliffhanger: what is the flow's behavior beyond a singularity, and what can be said in higher dimensions?

## Beats
1. [NEW] The equation. It is not parabolic, because of diffeomorphism invariance; the DeTurck trick restores parabolicity; short-time existence and uniqueness (L2, recalled from S20). Explicit solutions: shrinking spheres, cylinders, the neckpinch (RETURN:sphere). Kernel: ${\rm Ric}=-\tfrac12\Delta g+$ lower order in harmonic coordinates.
2. [MOVE:DEFORM] Evolution equations for curvature; $\partial_tR=\Delta R+2|{\rm Ric}|^2$; the maximum principle for tensors (L3 for scalar curvature, L2 for the tensor version); Hamilton's theorem for positive Ricci curvature in dimension three (L2, proof outline); surfaces (RETURN:torus).
3. [MOVE:EXTREMIZE] Perelman's $\mathcal F$ functional as a gradient flow up to diffeomorphism; monotonicity (L3); the $\mathcal W$ entropy and its shrinking-soliton equality case (L2); no local collapsing at bounded scale (L2). Kernel: $\frac{d}{dt}\mathcal F=2\int|{\rm Ric}+\nabla^2f|^2e^{-f}$.
4. [MOVE:COMPACTIFY] Hamilton's compactness for flows; blow-up limits; ancient solutions; shrinking solitons; in dimension three the classification of $\kappa$-solutions by Perelman and the pinching estimate of Hamilton and Ivey (L2).
5. [NEW] Ricci flow with surgery in dimension three: canonical neighborhoods, surgery on necks, finite extinction; the route to the Poincare conjecture and geometrization (L1; follow Kleiner-Lott for the architecture).
6. [MOVE:FIX] Fixed points: solitons (gradient shrinking, steady, expanding), Einstein metrics, stability of fixed points under the flow (L1; the idea of LINEARIZE at a soliton).
7. [NEW] The research frontier in outline (all L1): Bamler's heat-kernel and entropy bounds and the compactness and structure theory of non-collapsed limits of flows; uniqueness of the flow through singularities in three dimensions and the contractibility of the space of positive-scalar-curvature metrics in dimension three, both by Bamler and Kleiner; Brendle-Schoen and Brendle for higher-dimensional curvature conditions.

## Problems
**P1** [discover · compute · tags: DEFORM] @beat-1 — Solve the Ricci flow starting from a round $S^n$ of radius $r_0$ and from $S^{n-1}\times\mathbb R$ with sphere factor of radius $r_0$. Find the extinction time of the sphere factor in each case. *Why:* the first examples, and the neckpinch model.
**P2** [forge · prove · tags: DEFORM] @beat-1 — In harmonic coordinates show ${\rm Ric}_{ij}=-\tfrac12\,g^{kl}\partial_k\partial_lg_{ij}+$ terms in $g,\partial g$. Explain why the extra term $\mathcal L_Wg$ with $W^k=g^{ij}(\Gamma^k_{ij}-\tilde\Gamma^k_{ij})$ makes the system parabolic. *Why:* the DeTurck trick, the step that makes the flow solvable at all.
**P3** [forge · prove · tags: DEFORM, EXTREMIZE] @beat-2 — Show $\partial_tR=\Delta R+2|{\rm Ric}|^2$ and deduce that $\min R$ is non-decreasing. Use $|{\rm Ric}|^2\ge R^2/n$ to prove that if $\min R(0)>0$ the flow exists no longer than $n/(2\min R(0))$. *Why:* the simplest maximum-principle argument and the origin of finite-time singularities.
**P4** [wield · prove · tags: DEFORM] @beat-2 — On a closed surface write $g=e^{2u}g_0$ and show the Ricci flow becomes $u_t=e^{-2u}(\Delta_0u-R_0/2)$. For the torus, use the maximum principle to show $\max u$ falls and $\min u$ rises. *Why:* the flow in a case that can be solved completely; it meets uniformization (T07.05).
**P5** [forge · prove · tags: EXTREMIZE] @beat-3 — Show that along $\partial_tg=-2({\rm Ric}+\nabla^2f)$, $\partial_tf=-\Delta f-R$, the functional $\mathcal F(g,f)=\int(R+|\nabla f|^2)e^{-f}$ is non-decreasing, with equality exactly on steady gradient solitons. *Why:* Perelman's first idea, and the template for all later entropy monotonicity.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-2 — Hamilton's theorem needs three dimensions. Show that the product metric on $S^2\times S^2$ has positive Ricci curvature, yet the flow does not converge to a constant-curvature metric after rescaling. *Why:* the hypothesis cannot be moved to dimension four unchanged.
**P7** [connect · explain · tags: COMPACTIFY] @beat-4 — Explain why a bound on curvature and a lower bound on volume ratios at all small scales (no local collapsing) are exactly what Cheeger-Gromov compactness of R-DG-01 needs, and why Perelman's entropy supplies the second bound. *Why:* shows how R-DG-01 is used.

## Leaves the reader with
- Terms: Ricci flow, DeTurck gauge, soliton, $\kappa$-noncollapsed, ancient solution, entropy, surgery, singularity model.
- Results: short-time existence and uniqueness; evolution of $R$; Hamilton's three-dimensional theorem; monotonicity of $\mathcal F$ (kernel: the coupled system is a gradient flow up to diffeomorphism); finite extinction of positive scalar curvature; the surgery programme as architecture.

## Removal test
Without it D-DG loses its largest analytic subfield; D-GT readers lose the proof of geometrization beyond its statement; D-MG loses the entropy method for non-smooth spaces.

## Builder notes
Beats 1 to 3: Topping and Chow-Knopf. Beat 5: Kleiner-Lott only for structure. Beat 7 must be refreshed from the arXiv listing at build time; the references in `D-DG` are the seed. Pitfall: two sign conventions for $\mathcal F$ and for time in shrinking solitons.
