---
id: R-CA-03
title: 'Fractal geometry: projections, distance sets and Furstenberg sets'
kind: field
hours: 20
requires: [S21, R-CA-02]
destinations: [D-CA]
moves_used: [BOUND, LOCALIZE, DUALIZE, RANDOMIZE, INDUCT, DOUBLE-COUNT]
cast: [cantor-set, maps-of-circle, gaussian-bell]
sources: ['Mattila, Fourier Analysis and Hausdorff Dimension, Cambridge Studies in Advanced Mathematics 150, Cambridge University Press, 2015', 'Falconer, Fractal Geometry: Mathematical Foundations and Applications, 3rd ed., Wiley, 2014', 'Orponen and Shmerkin, On the Hausdorff dimension of Furstenberg sets and orthogonal projections in the plane, arXiv:2106.03338', 'Ren and Wang, Furstenberg sets estimate in the plane, arXiv:2308.08819', 'Guth, Iosevich, Ou and Wang, On Falconer''s distance set problem in the plane, arXiv:1808.09346', 'Shmerkin, On Furstenberg''s intersection conjecture, self-similar measures, and the L^q norms of convolutions, arXiv:1609.07802']
---
# R-CA-03 Fractal geometry: projections, distance sets and Furstenberg sets

## Purpose
What does a set of fractional dimension look like when you project it, take its distance set, or require it to contain pieces of lines in many directions? These questions, rooted in Marstrand (1954), Falconer (1985) and Furstenberg, have been transformed since 2020 by the discretized, multiscale method. The rung brings the reader from Frostman measures to the full planar Furstenberg set theorem.

## Reader arrives knowing
- Hausdorff measure and dimension; the Cantor set (T06.08, S21).
- Fourier transform of measures and decay of $\widehat\sigma$ (S22).
- The Kakeya problem and the language of $\delta$-tubes (R-CA-02).

## Narrative arc
- Hook: Project the Cantor set $C\times C$ onto a line. In most directions the shadow has positive length; in the axis direction it does not. What can be said of every direction at once?
- Turn: Pass from sets to measures (Frostman), from dimension to energy, and then to a discretized model: scale-$\delta$ tubes and balls, counted by incidences.
- Payoff: Marstrand's theorem; the Falconer distance threshold $5/4$ of Guth-Iosevich-Ou-Wang; and the resolution of the planar Furstenberg set conjecture by Ren-Wang.

## Beats
1. [NEW] Frostman's lemma and the energy method: a Borel set has dimension $\ge s$ iff it supports a measure with $\mu(B(x,r))\lesssim r^s$ for some uniform constant; energy $I_s(\mu)=\iint|x-y|^{-s}d\mu\,d\mu$ and its Fourier form $\int|\widehat\mu(\xi)|^2|\xi|^{s-d}d\xi$. Kernel: Fourier inversion of the Riesz kernel. (L3 for the mass distribution principle, L2 for Frostman.)
2. [MOVE:DUALIZE] Marstrand's projection theorem: for a Borel set $A\subseteq\mathbb R^2$, $\dim\pi_\theta A=\min\{\dim A,1\}$ for almost every direction $\theta$. Kernel: the energy of $\pi_\theta\mu$ averaged over $\theta$ is comparable to the energy of $\mu$, since $\int|\cos|^{-s}<\infty$ for $s<1$. Kaufman's exceptional set estimate. (L3.)
3. [MOVE:LOCALIZE] Distance sets: Falconer's problem (for $\dim A>d/2$, is the distance set of positive length?), Mattila's Fourier formulation via spherical averages, and the planar threshold $5/4$ of Guth-Iosevich-Ou-Wang. The conjectured threshold in the plane is 1. (L2.)
4. [MOVE:DOUBLE-COUNT] Furstenberg sets: an $(s,t)$ Furstenberg set contains an $s$-dimensional piece of a line from each member of a $t$-dimensional family of lines. Incidence counting for discretized sets; Wolff's bounds; the conjectured bound $\min\{s+t,\,(3s+t)/2,\,s+1\}$ stated in Ren-Wang [from memory; the abstract page does not give the formula]; Orponen-Shmerkin's first improvement by the high-low method; the Ren-Wang theorem that settles the planar case. Consequences for projections and for the discretized sum-product problem. (L2.)
5. [MOVE:INDUCT] Multiscale decomposition: split $[0,1]$ into scales, write the dimension of a measure as an average of branching numbers at each scale, and use induction on scales to combine single-scale incidence bounds. (L1-L2.)
6. [MOVE:RANDOMIZE] Dynamical fractals: self-similar measures, Bernoulli convolutions, the $\times2,\times3$ problem of Furstenberg and Shmerkin's solution of the intersection conjecture by $L^q$-norm methods and additive combinatorics. Link back to R-CA-02: the two-ends Furstenberg estimate is an ingredient in the new restriction bound of Wang-Wu. (L1.)

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Prove the mass distribution principle: if $\mu$ is a nonzero finite Borel measure on $A$ with $\mu(B(x,r))\le Cr^s$ for all $x$ and small $r$, then $\dim_HA\ge s$. *Why:* the easy half of Frostman, and the way to compute dimension from below in every example.
**P2** [wield · compute · tags: LOCALIZE] @beat-2 — Let $C$ be the middle-third Cantor set. Compute $\dim(C\times C)$, the dimension of its projection to the first axis, and its projection in the direction $(1,1)$ (use $C+C=[0,2]$). Which of these directions is exceptional for Marstrand's theorem? *Why:* a hands-on look at the theorem and its exceptions.
**P3** [forge · prove · tags: DUALIZE] @beat-2 — For $0<s<1$ show $\int_0^{\pi}|\cos(\theta-\varphi)|^{-s}d\theta<\infty$, and use it to prove that for a measure $\mu$ with $I_s(\mu)<\infty$, $\int_0^\pi I_s(\pi_{\theta\#}\mu)\,d\theta\lesssim I_s(\mu)$. *Why:* the whole content of Marstrand's theorem for $\dim A<1$.
**P4** [probe · explain · tags: DOUBLE-COUNT] @beat-4 — Test the conjectured Furstenberg bound at $t=0$, at $s=t=1$ and at $s=1,t=1/2$. In which case do you recover the trivial bound, and in which the planar Kakeya result? *Why:* checks that the formula behaves sensibly at the corners and shows how Furstenberg sets contain Kakeya sets.
**P5** [wield · explain · tags: LOCALIZE] @beat-3 — State the Falconer distance conjecture in the plane, and say what the exponent $5/4$ in arXiv:1808.09346 means compared with the trivial exponent 1 and the conjectured exponent $d/2$. *Why:* places a result between the trivial bound and the conjecture.
**P6** [connect · explain · tags: INDUCT] @beat-4 — Compare the abstracts of arXiv:2106.03338 and arXiv:2308.08819. What does the first prove for $s>1/2$, $t=1$, and what does the second add? *Why:* practice reading two abstracts in sequence and seeing the improvement.

## Leaves the reader with
- Terms: Frostman measure, energy, projection, exceptional set, distance set, Furstenberg set, discretized estimate, high-low method.
- Results: mass distribution principle (L3); Marstrand's projection theorem (L3); distance set threshold $5/4$ (L2); planar Furstenberg set theorem (L2 statement); Shmerkin's intersection theorem (L1).

## Removal test
Without it D-CA loses the fractal wing, D-DS loses the geometric measure side of $\times p$, $\times q$, and D-MG and D-CO lose the incidence-geometric viewpoint.

## Builder notes
Follow Mattila (2015) for beats 1 to 3 and the original papers for beats 4 and 5. Open arXiv:2308.08819 and read the introduction for the exact formula and the dependence on the sets' regularity. For beat 6 the Furstenberg intersection conjecture was also settled independently by Meng Wu; open that paper and add its citation at build time (not verified here).
