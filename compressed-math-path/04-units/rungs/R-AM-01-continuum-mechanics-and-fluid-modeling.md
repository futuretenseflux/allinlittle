---
id: R-AM-01
title: 'Continuum mechanics and fluid modeling'
kind: field
hours: 22
requires: [S24, T09.14, T09.06]
destinations: [D-AM]
moves_used: [CHARACTERIZE, APPROXIMATE, SYMMETRIZE, BOUND, LOCALIZE]
cast: [string-drum-rod, delta-and-bump, harmonic-log]
sources: ['Gurtin, An Introduction to Continuum Mechanics, Academic Press, 1981', 'Majda and Bertozzi, Vorticity and Incompressible Flow, Cambridge University Press, 2002', 'Batchelor, An Introduction to Fluid Dynamics, Cambridge University Press, 1967', 'Ciarlet, Mathematical Elasticity, Volume I: Three-Dimensional Elasticity, North-Holland, 1988', 'Frisch, Turbulence: The Legacy of A. N. Kolmogorov, Cambridge University Press, 1995', 'De Lellis and Szekelyhidi, The h-principle and the equations of fluid dynamics, arXiv:1111.2700']
---
# R-AM-01 Continuum mechanics and fluid modeling

## Purpose
The reader can derive the equations of continuum mechanics from balance laws, decide which terms matter in a given regime, and read the current mathematical literature on turbulence, singularities and weak solutions. S24 proved theorems about Euler and Navier-Stokes; this rung supplies the modeling that explains why those equations, and which simplified ones, describe real flows. It opens the fluid-dynamics side of applied mathematics.

## Reader arrives knowing
- Leray weak solutions, strong solutions, the Euler and Navier-Stokes regularity problems, Beale-Kato-Majda (S24).
- The wave equation, characteristics and shocks (T09.06); asymptotics, scaling and perturbation methods (T09.14).
- Divergence theorem, differential forms and vector calculus on domains (trunk, Books 8 and 9).

## Narrative arc
- Hook: A glass of water, a steel beam and the atmosphere obey equations that look different but come from one pattern: conserve mass, momentum and energy, then say how the material pushes back.
- Stakes: The pushback (the constitutive law) is not derived from the balance laws. Symmetry and observer-independence restrict it, and the restricted forms decide whether a flow is well posed.
- Turn: Scaling. The same Navier-Stokes system has boundary layers at high Reynolds number, thin films at low, shallow water in oceans, each a different limit with a different PDE.
- Payoff: The reader understands Kolmogorov's picture of turbulence, the mathematical meaning of Onsager's conjecture, and why computer-assisted proofs of singularities are now possible.
- Cliffhanger: Weak solutions of Euler can dissipate energy with no viscosity. Is that physics or pathology?

## Beats
1. [NEW] Kinematics and balance laws: material and spatial descriptions, flow map, Reynolds transport theorem, conservation of mass; Cauchy's theorem for the stress tensor and its symmetry from angular momentum (L3).
2. [MOVE:CHARACTERIZE] Constitutive laws: frame-indifference and isotropy restrict stress laws. Newtonian fluids have stress $-pI+\lambda(\operatorname{div}u)I+2\mu D$; linear elasticity has two Lame constants. Derive Euler, Navier-Stokes, Navier-Cauchy (L3 for incompressible Navier-Stokes).
3. [MOVE:APPROXIMATE] Nondimensionalization and regimes: Reynolds and Mach numbers; incompressible limit; boundary layers and Prandtl's equations; lubrication and thin films; shallow water (L2).
4. [NEW] Vorticity: Helmholtz and Kelvin theorems, vortex stretching, why two-dimensional Euler is globally well posed (Yudovich) and the three-dimensional problem is open; enstrophy (L2).
5. [MOVE:SYMMETRIZE] Linear elasticity: Navier-Cauchy equations, Korn's inequality, existence by Lax-Milgram, $P$ and $S$ waves; thin plates and rods as asymptotic limits (L2).
6. [MOVE:BOUND] Turbulence: Kolmogorov's $-5/3$ law from dimensional analysis and the energy cascade; the Constantin-E-Titi theorem that solutions of Euler with Holder exponent above $1/3$ conserve energy (L3 for the mollification proof); Onsager's conjecture below $1/3$ and convex integration (L1).
7. [MOVE:LOCALIZE] Singularities by computer: self-similar blow-up ansatz, the Luo-Hou scenario with a boundary, computer-assisted proofs, and neural-network search for profiles (L1). Why one needs stable and unstable profiles.

## Problems
**P1** [forge · prove · tags: APM-T-034] @beat-1 — Show the flow map has $\det D\phi=1$ for an incompressible flow ($\operatorname{div}u=0$) and conversely. *Why:* incompressibility as volume preservation, used throughout the rung.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-1 — From balance of angular momentum, prove the Cauchy stress tensor is symmetric. *Why:* the first use of symmetry to restrict a continuum law.
**P3** [wield · compute · tags: APM-P-018, APM-T-025] @beat-3 — Nondimensionalize Navier-Stokes with length $L$ and speed $U$ to get $\mathrm{Re}^{-1}$ in front of the Laplacian. Estimate Re for air past a car ($\nu\approx1.5\times10^{-5}\,\mathrm m^2/\mathrm s$, $U=30\,$m/s, $L=4\,$m) and for a bacterium. *Why:* numbers show which terms matter.
**P4** [wield · compute · tags: APM-P-025] @beat-3 — Solve steady flow between plates $y=\pm h$ with pressure gradient $-G$ and no-slip walls: $u=\tfrac{G}{2\mu}(h^2-y^2)$. Find the flux and its dependence on $h$. *Why:* the simplest exact solution, and the base of lubrication theory.
**P5** [forge · prove · tags: PDE-T-002] @beat-4 — On the torus show $\tfrac{d}{dt}\tfrac12\|u\|^2=-\nu\|\nabla u\|^2$ for smooth Navier-Stokes, using $\operatorname{div}u=0$ to kill the nonlinear term. Show enstrophy is conserved for 2D Euler and say which term fails in 3D. *Why:* energy and enstrophy are the two budgets of the cascade picture.
**P6** [connect · prove · tags: PDE-T-011, BOUND] @beat-6 — Mollify a solution $u$ of Euler at scale $\varepsilon$, show the energy flux is bounded by $C\|\delta_hu\|_{L^3}^3/\varepsilon$ with $|h|\sim\varepsilon$, and conclude energy conservation if $u\in L^3(B^{\alpha}_{3,\infty})$ with $\alpha>1/3$. *Why:* the easy half of Onsager's conjecture.
**P7** [probe · critique · tags: OBSTRUCT] @beat-7 — A numerical simulation shows the maximum of vorticity growing like a double exponential and levelling off. Explain what this does and does not say about blow-up. *Why:* how to read numerical evidence for singularities.

## Leaves the reader with
- Terms: flow map, Reynolds transport theorem, Cauchy stress, frame-indifference, Newtonian fluid, Reynolds number, boundary layer, vorticity, enstrophy, energy cascade, Kolmogorov spectrum, Onsager exponent $1/3$.
- Results: Navier-Stokes from balance laws and symmetry. Energy and enstrophy identities. Constantin-E-Titi (proved). Statements of Onsager's conjecture (resolved by convex integration), nonuniqueness of weak Navier-Stokes solutions, and computer-assisted blow-up.

## Removal test
Without this rung the fluid and continuum threads of D-AM have no modeling language: the reader meets Reynolds numbers, constitutive laws and Kolmogorov scalings only in papers that assume them.

## Builder notes
Follow Gurtin for beats 1 and 2, Majda-Bertozzi for 4, Ciarlet for 5, Frisch for 6, and the De Lellis-Szekelyhidi survey for the h-principle side. Check at build time the status of the recent blow-up results (see the destination file); for all claims about computer-assisted proofs distinguish a numerical profile, a rigorous approximation and a proof. Do not claim the Clay problem is solved.
