---
id: S24
title: 'Dispersive equations and fluids'
kind: shared
hours: 24
requires: [T09.08, S22]
destinations: [D-AP, D-MP, D-AM, D-DS]
moves_used: [DUALIZE, FIX, BOUND, APPROXIMATE, COMPACTIFY]
cast: [gaussian-bell, torus, string-drum-rod]
sources: ['T. Tao, Nonlinear Dispersive Equations: Local and Global Analysis, CBMS Regional Conference Series in Mathematics 106, AMS, 2006', 'T. Cazenave, Semilinear Schrodinger Equations, Courant Lecture Notes 10, AMS, 2003', 'A. J. Majda and A. L. Bertozzi, Vorticity and Incompressible Flow, Cambridge University Press, 2002', 'J. C. Robinson, J. L. Rodrigo and W. Sadowski, The Three-Dimensional Navier-Stokes Equations, Cambridge University Press, 2016', 'M. Keel and T. Tao, Endpoint Strichartz estimates, Amer. J. Math. 120 (1998), 955-980', 'C. De Lellis and L. Szekelyhidi Jr., The h-principle and the equations of fluid dynamics, Bull. Amer. Math. Soc. 49 (2012), 347-375']
---
# S24 Dispersive equations and fluids

## Purpose
The reader can prove local well-posedness for nonlinear wave and Schrödinger equations, reason with scaling and criticality, and state precisely what is known and unknown about Euler and Navier-Stokes. Afterwards they can read papers on dispersive PDE, fluid regularity and convex integration.

## Reader arrives knowing
- Fourier transform, Littlewood-Paley pieces, stationary phase, Hardy-Littlewood-Sobolev-type fractional integration (S22).
- Energy methods, Gronwall, Galerkin approximation, semigroups, blow-up for $a'\ge a^2$ (T09.08).
- Sobolev spaces, Sobolev embedding and Rellich (T09.07); waves and characteristics (T09.06).
- Contraction mapping principle (T04.08).

## Narrative arc
- Hook: on $\mathbb{R}^n$ the free Schrödinger flow conserves the $L^2$ norm yet its waves spread out and their height decays like $|t|^{-n/2}$. Can that decay control a nonlinearity?
- Turn: averaged in time, decay becomes the Strichartz estimates, and a contraction in Strichartz spaces solves the equation whenever the data are at or above the scaling-critical regularity.
- Payoff: the same scaling count says why three-dimensional Navier-Stokes is open: the only controlled quantity, energy, is supercritical.

## Beats
1. [RETURN:gaussian-bell] Dispersion: the kernel of $e^{it\Delta}$ by complex Gaussians, $\|e^{it\Delta}f\|_\infty\le(4\pi|t|)^{-n/2}\|f\|_1$; wave decay $|t|^{-(n-1)/2}$ from stationary phase on the sphere.
2. [MOVE:DUALIZE] Strichartz estimates for admissible $2/q+n/r=n/2$ by the $TT^*$ argument; inhomogeneous version by Christ-Kiselev (L2); Keel-Tao endpoint stated. Kernel: $TT^*$ is a time convolution with the decay bound; fractional integration in time finishes.
3. [MOVE:FIX] Local well-posedness of $iu_t+\Delta u=\pm|u|^{p-1}u$ by contraction on Duhamel's formula; scaling and the critical index $s_c=n/2-2/(p-1)$; subcritical, critical, supercritical; blow-up alternative and persistence of regularity.
4. [MOVE:BOUND] Global theory: mass and energy conservation; global $H^1$ solutions for defocusing subcritical problems; the virial identity and Glassey blow-up for focusing problems; Morawetz estimates and scattering (L2); Kenig-Merle concentration-compactness and rigidity (L1). Nonlinear waves: energy, finite speed of propagation (L2).
5. [NEW] Euler and Navier-Stokes: derivation, pressure as a Lagrange multiplier, vorticity and Biot-Savart; global regularity in two dimensions (vorticity is transported); vortex stretching in three. Leray weak solutions by Galerkin and Aubin-Lions; local strong solutions; weak-strong uniqueness (L2).
6. [MOVE:APPROXIMATE] The regularity problem: critical spaces for Navier-Stokes; Beale-Kato-Majda (blow-up only if $\int_0^T\|\omega\|_\infty=\infty$; proof via a logarithmic Sobolev inequality); Prodi-Serrin conditions; Caffarelli-Kohn-Nirenberg partial regularity (L1); the Clay problem statement.
7. [NEW] Weak solutions of Euler and Onsager's conjecture (L1-L2): energy conservation for velocity in $C^\alpha$, $\alpha>1/3$, by the Constantin-E-Titi commutator argument (L2); non-uniqueness and dissipative solutions below $1/3$ by convex integration (De Lellis-Székelyhidi, Isett, L1). Kinetic equations (L1): Vlasov, Boltzmann, the H-theorem, Landau damping.

## Problems
**P1** [wield · compute · tags: APPROXIMATE] @beat-1 — Compute $e^{it\Delta}$ on $e^{-a|x|^2}$ for $a>0$, then let the width vary to obtain the kernel $(4\pi it)^{-n/2}e^{i|x|^2/4t}$ and the dispersive bound. *Why:* dispersion from the cast's Gaussian.
**P2** [forge · prove · tags: DUALIZE] @beat-2 — Assuming the dispersive bound and Hardy-Littlewood-Sobolev in time, prove the non-endpoint Strichartz estimate $\|e^{it\Delta}f\|_{L^q_tL^r_x}\le C\|f\|_2$. *Why:* the reader owns the central estimate.
**P3** [wield · compute · tags: BOUND] @beat-3 — Find $s_c$ for the cubic equation in $\mathbb{R}^2$ and $\mathbb{R}^3$ and the quintic in $\mathbb{R}^3$; which are mass-critical, which energy-critical? *Why:* scaling decides which norm a theory must use.
**P4** [forge · prove · tags: FIX] @beat-3 — Prove local well-posedness in $H^s(\mathbb{R}^n)$ for $s>n/2$ using only that $H^s$ is an algebra; say why this fails to give anything at $H^1(\mathbb{R}^3)$. *Why:* shows what Strichartz adds.
**P5** [wield · prove · tags: BOUND] @beat-4 — For $iu_t+\Delta u+|u|^{p-1}u=0$ with $p\ge1+4/n$, show $\frac{d^2}{dt^2}\int|x|^2|u|^2\le16E(u)$, and deduce blow-up for negative energy and finite variance. *Why:* Glassey's convexity argument.
**P6** [forge · prove · tags: BOUND] @beat-5 — On $T^2$ derive $\omega_t+u\cdot\nabla\omega=0$ for smooth Euler flows and conclude that every $\|\omega\|_p$ is conserved; in three dimensions derive the stretching term $\omega\cdot\nabla u$. *Why:* why dimension two is easy.
**P7** [probe · explain · tags: BOUND] @beat-6 — Under $u_\lambda(x,t)=\lambda u(\lambda x,\lambda^2t)$ show $\|u_\lambda(t)\|_{L^2(\mathbb{R}^3)}^2=\lambda^{-1}\|u(\lambda^2t)\|_2^2$, and explain why energy cannot control small scales. *Why:* the supercriticality behind the open problem.
**P8** [connect · estimate · tags: APPROXIMATE] @beat-7 — With velocity increments $\delta u\sim\ell^\alpha$ at scale $\ell$, estimate the energy flux $\sim(\delta u)^3/\ell$ and find the exponent above which it vanishes as $\ell\to0$. *Why:* the heuristic behind Onsager's $1/3$.

## Leaves the reader with
- Terms: dispersive estimate; Strichartz estimate, admissible pair; Duhamel formula; critical regularity; well-posedness, blow-up alternative, scattering; virial and Morawetz identities; vorticity, Biot-Savart law; Leray weak solution; Prodi-Serrin and Beale-Kato-Majda criteria; Onsager's conjecture; convex integration.
- Notation: $e^{it\Delta}$, $L^q_tL^r_x$, $s_c$, $\dot H^s$, $\omega=\operatorname{curl}u$.
- Results: dispersive decay (explicit kernel). Strichartz ($TT^*$ plus decay). Local well-posedness (contraction in Strichartz space). Glassey blow-up (variance is concave). Two-dimensional Euler regularity (vorticity transported). Leray existence (Galerkin plus compactness). Beale-Kato-Majda (log-Sobolev closes the estimate). Onsager positive direction (commutator, L2).

## Removal test
D-AP loses the dispersive and fluid halves of its frontier. D-MP loses nonlinear Schrödinger and the Euler equations. D-AM loses the mathematical theory under fluid modeling; D-DS loses the infinite-dimensional dynamics of fluids.

## Builder notes
Tao's CBMS book chapters 2 and 3 for beats 1 to 4; Cazenave for NLS details; Majda-Bertozzi for beats 5 and 6; Robinson-Rodrigo-Sadowski for Leray theory; the De Lellis-Székelyhidi survey for beat 7. At build time check the current state of the Onsager and Navier-Stokes non-uniqueness literature (Isett, Ann. of Math. 2018; Buckmaster-Vicol) and of computer-assisted blow-up results for Euler with boundary.
