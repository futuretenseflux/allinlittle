---
id: R-DS-04
title: 'Hamiltonian dynamics, KAM theory and billiards'
kind: field
hours: 22
requires: [T08.09, T09.09, T09.10]
destinations: [D-DS]
moves_used: [FIX, LINEARIZE, SPLIT, EXTREMIZE, APPROXIMATE, DEFORM]
cast: [oscillator, torus, circle, maps-of-circle]
sources: ['Arnold, Mathematical Methods of Classical Mechanics, 2nd edition, Springer GTM 60, 1989', 'Moser and Zehnder, Notes on Dynamical Systems, Courant Lecture Notes 12, AMS, 2005', 'Sorrentino, Action-Minimizing Methods in Hamiltonian Dynamics, Mathematical Notes 50, Princeton University Press, 2015', 'Tabachnikov, Geometry and Billiards, Student Mathematical Library 30, AMS, 2005', 'Kaloshin and Sorrentino, On the local Birkhoff conjecture for convex billiards, arXiv:1612.09194', 'Bernard, Kaloshin and Zhang, Arnold diffusion in arbitrary degrees of freedom and crumpled 3-dimensional normally hyperbolic invariant cylinders, arXiv:1112.2773']
---
# R-DS-04 Hamiltonian dynamics, KAM theory and billiards

## Purpose
Conservative systems are neither stable nor chaotic: they are both, on sets of positive measure. This rung teaches integrable systems, the Kolmogorov-Arnold-Moser theorem with its proof by a quickly convergent iteration, variational methods (Aubry-Mather, weak KAM), instability (Arnold diffusion), and billiards as the test case. Afterwards the reader can read the recent work on the Birkhoff conjecture and on Arnold diffusion.

## Reader arrives knowing
- Hamiltonian mechanics, symplectic forms, Poisson brackets, canonical transformations (T08.09).
- Phase portraits, stability, the Poincare map and the horseshoe (T09.09, T09.10).
- Fourier series on the torus, Diophantine approximation as in T10.01 (T06.06).
- Newton's method and its quadratic convergence (T04.05), the Euler-Lagrange equation (T08.06).

## Narrative arc
- Hook: Is the solar system stable? Poincare found homoclinic tangles, which suggest chaos; Kolmogorov, Arnold and Moser found that most invariant tori survive small perturbation, which suggests stability. Both are true.
- Turn: The proof of survival needs a new idea: the small divisors that obstruct perturbation series are beaten by a Newton scheme whose error converges superexponentially.
- Payoff: what is left between the surviving tori; Arnold diffusion along the gaps; and billiards, where the question "which tables are integrable?" is still open.

## Beats
1. [NEW] Integrable systems. Arnold-Liouville: a compact connected level set of $n$ commuting integrals is a torus with linear flow in action-angle coordinates. Twist maps of the annulus, rotation numbers, resonant and Diophantine tori; the Poincare-Birkhoff theorem; Birkhoff normal forms and why perturbation series diverge. (L3 for Arnold-Liouville.)
2. [MOVE:FIX] The KAM theorem. For $H=H_0(I)+\varepsilon H_1(I,\theta)$ analytic with $\det H_0''\ne0$, the Diophantine tori ($|k\cdot\omega|\ge\gamma|k|^{-\tau}$) survive for small $\varepsilon$, with the measure of the surviving set tending to full. Proof by the Newton scheme: solve the linearized (homological) equation $\omega\cdot\partial_\theta u=f-\bar f$ coefficientwise with a loss $\gamma^{-1}|k|^\tau$, absorbed by shrinking the analyticity strip; the error is squared at each step, which beats the loss. Kernel: quadratic convergence of Newton's method defeats the polynomial loss of derivatives. (L2: full proof for a twist map.)
3. [MOVE:EXTREMIZE] Variational theory. Aubry-Mather: minimal orbits of twist maps exist for every rotation number, are ordered, and lie on Lipschitz graphs or Cantor sets ("cantori"); Mather measures; weak KAM theory and the Hamilton-Jacobi equation $H(x,d_xu)=c$; Peierls barrier. (L2.)
4. [MOVE:DEFORM] Instability. Homoclinic tangles, the Smale horseshoe near a transverse homoclinic point and the Melnikov method (L2); Arnold's example and the idea of Arnold diffusion: drift along a chain of normally hyperbolic invariant objects (the mechanism); statement of generic diffusion for more than $2$ degrees of freedom (Bernard-Kaloshin-Zhang, arXiv:1112.2773) and its conditions. (L1.)
5. [NEW] Billiards. A convex table gives an area-preserving twist map of the boundary phase space; the ellipse is integrable (caustics, by conic sections); Lazutkin's KAM theorem for smooth convex billiards; the Birkhoff conjecture: ellipses are the only integrable convex billiards. Results: Avila-De Simoi-Kaloshin (integrable deformations of ellipses of small eccentricity are ellipses) and Kaloshin-Sorrentino (the local version). Contrast: dispersing and semi-dispersing billiards (Sinai), which are hyperbolic (R-DS-01). (L1-L2.)
6. [MOVE:APPROXIMATE] Infinite dimensions. KAM for PDEs: reducibility, quasi-periodic solutions of nonlinear Schrodinger and wave equations (Kuksin, Poschel; Bourgain); why small divisors are worse in infinite dimensions. (L1.)

## Problems
**P1** [forge · prove · tags: LINEARIZE] @beat-1 — Prove the Arnold-Liouville theorem for $n=2$: a compact regular level set of two commuting integrals is a torus, and the flows are conjugate to linear flows. *Why:* the structure all of KAM perturbs.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Iterate the standard map $p'=p+K\sin\theta$, $\theta'=\theta+p'$ for $K=0.5,1,2$ in the Stepper and describe the phase portraits; find $K$ near which the last invariant circle seems to break. *Why:* the transition from stability to chaos, seen.
**P3** [forge · prove · tags: FIX] @beat-2 — Show that if $|k\cdot\omega|\ge\gamma|k|^{-\tau}$ then the homological equation has a solution of strip width $\rho-\delta$ with norm at most $C\gamma^{-1}\delta^{-\tau-n}\|f\|_\rho$. *Why:* the quantitative loss that Newton's method must beat.
**P4** [wield · explain · tags: FIX] @beat-2 — Run the argument for the circle map $x\mapsto x+\omega+\varepsilon f(x)$ (conjugacy to rotation) and say which hypothesis fails for rational $\omega$. *Why:* the simplest KAM-type statement (Arnold's theorem), with the small divisor visible.
**P5** [forge · prove · tags: EXTREMIZE] @beat-3 — Prove that a minimizing orbit of a twist map is ordered, and deduce that two minimizing orbits of the same rotation number do not cross. *Why:* order structure from a variational principle.
**P6** [wield · compute · tags: SYMMETRIZE] @beat-5 — For the ellipse show that the reflection law preserves the confocal conic caustic, and compute the second integral of the billiard map. *Why:* integrability of the ellipse, the model case of the conjecture.
**P7** [probe · counterexample · tags: BOUND] @beat-2 — Show that for $n=1$ degrees of freedom (area-preserving maps of the annulus) KAM circles divide phase space, but for $n\ge3$ the invariant tori have codimension at least $2$ in the energy surface and do not; explain why this allows diffusion. *Why:* the dimensional heart of Arnold diffusion.

## Leaves the reader with
- Terms: integrable system, action-angle variables, twist map, Diophantine frequency, small divisor, homological equation, Aubry-Mather set, Mather measure, weak KAM solution, homoclinic tangle, Arnold diffusion, Birkhoff billiard, caustic.
- Results: Arnold-Liouville; KAM for twist maps (kernel: Newton scheme beats the derivative loss); order of minimal orbits; integrability of the ellipse.

## Removal test
Without it, D-DS loses the Hamiltonian branch (KAM theory and Arnold diffusion); D-SG loses its dynamical motivation (the Arnold conjecture); D-MP loses classical stability and quantization of tori; D-CA loses small-divisor methods.

## Builder notes
Follow Moser-Zehnder for beats 1-2, Sorrentino for beat 3, Tabachnikov for beats 4-5. Check Arnold diffusion's current state (generic diffusion has several approaches: variational, geometric, Cheng-Yan, Kaloshin-Zhang) and the status of the Birkhoff conjecture at build time. P7's dimension count must be checked: tori of dimension $n$ in an energy surface of dimension $2n-1$ separate it only for $n=2$.
