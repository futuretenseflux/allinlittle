---
id: R-MP-03
title: 'Mathematical general relativity'
kind: field
hours: 24
requires: [S07, S26, T08.07, T09.06, T09.08]
destinations: [D-MP]
moves_used: [BOUND, DEFORM, EXTREMIZE, OBSTRUCT, LINEARIZE]
cast: [string-drum-rod, sphere, hyperbolic-plane]
sources: ['Wald, General Relativity, University of Chicago Press, 1984', 'Choquet-Bruhat, General Relativity and the Einstein Equations, Oxford University Press, 2009', 'Ringstrom, The Cauchy Problem in General Relativity, European Mathematical Society, 2009', 'Dafermos and Rodnianski, Lectures on black holes and linear waves, Clay Mathematics Proceedings 17 (2013), arXiv:0811.0354', 'Klainerman and Szeftel, Kerr stability for small angular momentum, arXiv:2104.11857']
---
# R-MP-03 Mathematical general relativity

## Purpose
The reader can write the Einstein equations as a geometric wave equation, state and use the constraint equations and the local well-posedness theorem, know the main exact solutions, and read current papers on the stability of black holes, singularities and cosmic censorship. This is the on-ramp to the Cauchy problem for Einstein's equations.

## Reader arrives knowing
- Riemannian geometry: connection, curvature, geodesics, the Bianchi identities (T08.07).
- Elliptic operators on manifolds and Sobolev spaces (S07); spectral theory basics (S26).
- The wave equation, finite speed of propagation, energy estimates (T09.06, T09.08).

## Narrative arc
- Hook: A black hole is a solution of Einstein's equations that looks static from outside. Is it stable, or does a small ripple destroy it?
- Stakes: Einstein's equations are a system of nonlinear wave equations for the metric, but with a gauge freedom that hides this. Every statement of stability is a statement about wave equations on a curved background.
- Turn: Choose wave coordinates, and the Ricci tensor becomes a quasilinear wave operator, so the Cauchy problem is well posed (Choquet-Bruhat). The constraints are the compatibility conditions on initial data.
- Payoff: The reader understands the statements of the nonlinear stability of Minkowski, Schwarzschild and Kerr spacetimes and of the two cosmic censorship conjectures.
- Cliffhanger: Linear waves on Kerr decay, but the proof needs a hidden symmetry (Carter's) and control of trapped light. How much of that survives the nonlinearity?

## Beats
1. [NEW] Lorentzian manifolds, causal structure, globally hyperbolic spacetimes, the Einstein vacuum equations $\mathrm{Ric}=0$, the Cauchy problem and initial data sets (L3 for definitions).
2. [MOVE:DEFORM] Constraint equations as elliptic equations on a hypersurface; conformal method; propagation of constraints through the contracted Bianchi identity (L2).
3. [MOVE:LINEARIZE] Wave coordinates turn $\mathrm{Ric}=0$ into a quasilinear wave system; local well-posedness and the maximal globally hyperbolic development (Choquet-Bruhat and Geroch; L2: statement, idea of the proof by energy estimates).
4. [NEW] Exact solutions: Minkowski, Schwarzschild, Kerr; horizons, Killing fields, the ergoregion, trapped surfaces (L2). Carter's constant and separability of the wave equation on Kerr.
5. [MOVE:OBSTRUCT] Penrose's incompleteness theorem: a trapped surface and a noncompact Cauchy surface force geodesic incompleteness; what it does not say (L3 for the argument via Raychaudhuri's equation).
6. [MOVE:BOUND] Linear waves on black holes: redshift, the photon sphere, Morawetz estimates, decay on Schwarzschild; multiplier method as the Rayleigh-quotient argument for waves (L2).
7. [NEW] Nonlinear stability: the stability of Minkowski (Christodoulou-Klainerman), of Schwarzschild and of Kerr for small angular momentum; weak and strong cosmic censorship, and what the $C^0$ and $C^2$ formulations of the latter mean (L1).

## Problems
**P1** [forge · compute · tags: COMPUTE] @beat-4 — Check that the Schwarzschild metric $-(1-\frac{2M}r)dt^2+(1-\frac{2M}r)^{-1}dr^2+r^2g_{S^2}$ is a vacuum solution by computing the Ricci tensor, or the Ricci scalar and one component. *Why:* the reader gains fluency with curvature in a model case.
**P2** [forge · prove · tags: INDUCT, PDE-T-003] @beat-3 — For a linear wave equation $\Box_g u=0$ on a fixed globally hyperbolic spacetime, derive the energy identity from the divergence theorem with a timelike vector field, and conclude uniqueness for the Cauchy problem. *Why:* the template of every energy estimate in the unit.
**P3** [forge · prove · tags: DEFORM] @beat-2 — Show the contracted Bianchi identity implies that if the constraint equations hold on the initial slice, the Einstein tensor's normal components remain zero under a solution of the reduced wave system. *Why:* the logical heart of well-posedness.
**P4** [wield · compute · tags: EXTREMIZE] @beat-5 — Derive the Raychaudhuri equation for a null geodesic congruence and show that a closed trapped surface focuses within an affine parameter $\le 2/|\theta|$ under the null energy condition. *Why:* the quantitative step of Penrose's theorem.
**P5** [wield · estimate · tags: BOUND] @beat-6 — For the radial wave equation on Schwarzschild in tortoise coordinates, $-\partial_t^2\psi+\partial_{r_*}^2\psi-V\psi=0$, show the conserved energy and find a Morawetz-type multiplier $f(r_*)\partial_{r_*}$. *Why:* the simplest case of the multiplier method.
**P6** [probe · explain · tags: OBSTRUCT] @beat-7 — Explain why geodesic incompleteness does not by itself imply a curvature singularity, using the Taub-NUT or Misner example. Why does the censorship conjecture ask for inextendibility in a regularity class? *Why:* clarifies what a "singularity" means.

## Leaves the reader with
- Terms: globally hyperbolic, initial data set, constraint equations, maximal development, wave coordinates, trapped surface, Killing field, redshift, photon sphere, Morawetz estimate, cosmic censorship.
- Results: Local well-posedness (statement). Penrose's theorem (proved). Energy identity for waves. Statements of nonlinear stability of Minkowski, Schwarzschild, Kerr (small angular momentum).

## Removal test
Without this rung the geometry-and-gravity thread of D-MP is unreachable, and the analysis of PDE destination loses its only Einstein-equation on-ramp.

## Builder notes
Follow Wald for beats 1, 4, 5; Choquet-Bruhat and Ringstrom for 2 and 3; Dafermos-Rodnianski for 6; the abstracts and introductions of the recent stability papers for 7. Do not prove any stability theorem; the proof of Kerr stability runs to hundreds of pages. Check that each theorem named in beat 7 is cited with its current status. S24 (dispersive equations) is useful background for beat 3 but is not required: the local theory here uses energy estimates only.
