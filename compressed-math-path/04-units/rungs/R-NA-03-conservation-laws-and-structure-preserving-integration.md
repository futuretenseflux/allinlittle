---
id: R-NA-03
title: 'Conservation laws and structure-preserving integration'
kind: field
hours: 22
requires: [T09.12, T09.06, T08.09]
destinations: [D-NA]
moves_used: [APPROXIMATE, BOUND, SYMMETRIZE, COMPUTE, TRANSFER]
cast: [oscillator, string-drum-rod]
sources: ['LeVeque, Finite Volume Methods for Hyperbolic Problems, Cambridge 2002', 'Tadmor, Entropy stability theory for difference approximations of nonlinear conservation laws and related time-dependent problems, Acta Numerica 12 (2003) 451-512', 'Hairer, Lubich and Wanner, Geometric Numerical Integration, 2nd ed., Springer 2006', 'Leimkuhler and Reich, Simulating Hamiltonian Dynamics, Cambridge 2004', 'Cockburn and Shu, Runge-Kutta discontinuous Galerkin methods for convection-dominated problems, J. Sci. Comput. 16 (2001) 173-261']
---
# R-NA-03 Conservation laws and structure-preserving integration

## Purpose
Two questions run through this rung. For equations with shocks, which numerical limits are the right solution? For equations with a conserved structure (energy, symplectic form, a Lie group), which schemes keep it over very long times? The rung opens the literatures on high-resolution and entropy-stable schemes, discontinuous Galerkin methods, and geometric numerical integration.

## Reader arrives knowing
- Characteristics, shocks, Rankine-Hugoniot and entropy conditions for scalar laws (T09.06).
- Consistency, stability and convergence, CFL, von Neumann analysis, upwinding, Runge-Kutta and multistep methods, symplectic integrators at L2 (T09.12).
- Hamiltonian systems, Noether's theorem, the symplectic form (T08.09).

## Narrative arc
- Hook: a perfectly consistent, stable-looking scheme for Burgers' equation converges to a function that is not a solution. A symplectic integrator, run for a million orbits, keeps the energy error bounded while a higher-order standard method drifts.
- Turn: in both cases a structure, not the order of accuracy, decides long-run correctness.
- Payoff: the Lax-Wendroff theorem and entropy stability for shocks; backward error analysis with a modified Hamiltonian for orbits.

## Beats
1. [NEW] Finite volume methods in conservation form. Godunov's method, Riemann solvers, the Lax-Wendroff theorem: if a conservative consistent scheme converges boundedly, the limit is a weak solution (L3). Kernel: summation by parts moves the difference onto the test function. The limit need not be the entropy solution.
2. [MOVE:BOUND] Monotone, TVD and entropy-stable schemes. Monotone schemes converge to the entropy solution but only at first order (L2). Godunov's barrier on linear monotone schemes; slope limiters and high-resolution schemes (L2). Entropy stability by Tadmor's entropy conservative flux plus dissipation (L2).
3. [NEW] Discontinuous Galerkin methods for conservation laws: weak form with numerical fluxes, the cell entropy inequality for the square entropy, and the role of the limiter (L2). Systems: Euler equations of gas dynamics (L1).
4. [MOVE:SYMMETRIZE] Hamiltonian flows preserve the symplectic form. A numerical map is symplectic if it preserves it. Symplectic Euler, Stormer-Verlet and Gauss collocation methods; proof that Gauss methods are symplectic (L3 for the quadratic invariant condition on Runge-Kutta coefficients; kernel: a quadratic invariant is preserved exactly if $b_ia_{ij}+b_ja_{ji}=b_ib_j$).
5. [MOVE:APPROXIMATE] Backward error analysis. A numerical method of order $p$ is the exact flow of a modified equation, as an asymptotic series; for symplectic methods the modified equation is Hamiltonian with $\tilde H=H+h^pH_p+\dots$ (L2). Consequence: near-conservation of energy over exponentially long times for analytic problems (L2, statement and idea; the proof is by truncation of the series at an optimal order). Failure for non-symplectic methods and for variable step size (L2).
6. [MOVE:TRANSFER] Beyond Hamiltonian: Lie group methods and Magnus expansions keep the solution on a group (L2); variational integrators derive schemes from a discrete action and give momentum maps by a discrete Noether theorem (L2); the link to finite element exterior calculus as the PDE analog (R-NA-01, L1). Splitting and composition methods as a source of high order (L2).
7. [NEW] Where it stops: stiffness, adaptive time steps and structure preservation do not mix easily; multi-symplectic PDE schemes and long-time behavior of wave equations are active questions (L1).

## Problems
**P1** [probe · counterexample · tags: NUM-P-023] @beat-1 — Show that the non-conservative scheme $u_j^{n+1}=u_j^n-\lambda u_j^n(u_j^n-u_{j-1}^n)$ for Burgers' equation can converge to a shock moving at the wrong speed. Compare with the conservative form. *Why:* the reader sees why conservation form is a theorem hypothesis.
**P2** [forge · prove · tags: NUM-T-027, BOUND] @beat-2 — Prove that a monotone conservative scheme is total-variation diminishing. *Why:* the classical step that links monotonicity to compactness.
**P3** [wield · compute · tags: NUM-T-028] @beat-2 — Derive the modified equation of first-order upwind for $u_t+au_x=0$, identify the numerical viscosity, and say what it does to a shock. *Why:* shows dissipation as the price of monotonicity.
**P4** [forge · prove · tags: NUM-T-022] @beat-4 — Verify that the implicit midpoint rule preserves every quadratic invariant and is symplectic. Show that explicit Euler does neither on $\dot q=p,\ \dot p=-q$. *Why:* the order-one algebraic fact behind the Gauss methods.
**P5** [wield · compute · tags: NUM-P-017] @beat-5 — For the harmonic oscillator, compute the exact modified Hamiltonian of symplectic Euler to order $h^2$ and show how the energy error oscillates rather than drifts. *Why:* backward error analysis in the only case where it can be done by hand.
**P6** [probe · explain · tags: APPROXIMATE] @beat-5 — A simulation of the solar system with a symplectic method and variable step size shows energy drift. Explain, using the modified Hamiltonian, why changing $h$ breaks the argument. *Why:* the standard pitfall.
**P7** [connect · model · tags: SYMMETRIZE] @beat-6 — State the discrete Noether theorem for a discrete Lagrangian invariant under rotation and use it to explain why Stormer-Verlet conserves angular momentum for central forces. *Why:* ties the symmetry move to the scheme.

## Leaves the reader with
- Terms: conservative scheme, numerical flux, TVD, monotone scheme, entropy stability, discontinuous Galerkin, symplectic method, modified equation, Magnus expansion, variational integrator.
- Results: Lax-Wendroff theorem; monotone implies TVD; the quadratic-invariant condition and symplecticity of Gauss methods; backward error analysis and near-conservation of energy.

## Removal test
Without this rung, D-NA loses hyperbolic and geometric integration, and D-AM, D-DS and D-MP lose the numerical analysis for shocks and long-time orbits.

## Builder notes
Follow LeVeque for beats 1 to 3, Tadmor's Acta paper for entropy stability, Hairer-Lubich-Wanner for beats 4 to 6. Do not prove the exponential-time result in full; state it with its hypotheses (analyticity, bounded step size). Check current statements on optimal-order entropy-stable DG schemes at build time; this is a moving area.
