---
id: R-AP-03
title: 'Kinetic theory and hydrodynamic limits'
kind: field
hours: 20
requires: [S24, T06.11]
destinations: [D-AP]
moves_used: [BOUND, DOUBLE-COUNT, SPLIT, TRANSFER, COMPACTIFY, LINEARIZE]
cast: [random-walk, gaussian-bell, delta-and-bump]
sources: ['Villani, A review of mathematical topics in collisional kinetic theory, Handbook of Mathematical Fluid Dynamics, vol. 1, Elsevier, 2002', 'Saint-Raymond, Hydrodynamic Limits of the Boltzmann Equation, Lecture Notes in Mathematics 1971, Springer, 2009', 'Mouhot and Villani, On Landau damping, arXiv:0904.2760', 'Deng, Hani and Ma, Long time derivation of the Boltzmann equation from hard sphere dynamics, arXiv:2408.07818', 'Guillen and Silvestre, The Landau equation does not blow up, arXiv:2311.09420']
---
# R-AP-03 Kinetic theory and hydrodynamic limits

## Purpose
Kinetic equations describe a gas by a density $f(t,x,v)$ on phase space. The rung teaches the equations (Vlasov, Boltzmann, Landau), their entropy structure, and the three research questions around them: derivation from particles, regularity, and convergence to fluid equations. Afterwards the reader can read the work behind Hilbert's sixth problem, nonlinear Landau damping and regularity of the Landau equation.

## Reader arrives knowing
- Transport equations and characteristics (T09.06); Strichartz-type dispersion for free transport and the Fourier transform in $v$ (S24, T06.07).
- Markov chains and entropy; relative entropy and Jensen (T06.11, T06.09).
- Weak compactness and the direct method (T09.02).

## Narrative arc
- Hook: A gas of $10^{23}$ molecules obeys Newton's laws, yet air obeys Navier-Stokes. Hilbert (1900) asked for an axiomatic derivation of the second from the first.
- Turn: Boltzmann inserted the assumption of molecular chaos and found an irreversible equation. Lanford (1975) proved that it follows from hard-sphere dynamics, but only for a fraction of a mean free time.
- Payoff: the long-time derivation of Deng-Hani-Ma, nonlinear Landau damping, global regularity for the homogeneous Landau equation, and the hydrodynamic limit scheme.

## Beats
1. [NEW] The free transport and Vlasov equations; the Vlasov-Poisson system; the Boltzmann equation with hard-sphere kernel; the Landau equation as the grazing limit. Conservation laws. (L2.)
2. [MOVE:BOUND] Boltzmann's $H$-theorem as monotone entropy; equilibria are Maxwellians. Kernel: symmetrize the collision integral over pre- and post-collision pairs to expose $(\log f'f_*'-\log ff_*)(f'f_*'-ff_*)\ge0$. (L3.)
3. [MOVE:LINEARIZE] Linear Landau damping: plasma echo-free decay of the electric field for the linearized Vlasov-Poisson around a Maxwellian; phase mixing; the role of analytic or Gevrey regularity. Nonlinear statement of Mouhot-Villani and the Bedrossian-Masmoudi-Mouhot approach. (L2.)
4. [NEW] Regularity: for Landau, the Fisher information is a Lyapunov quantity for the space-homogeneous equation (Guillen-Silvestre); contrast with the open large-data problem for the full Boltzmann equation. (L1-L2.)
5. [MOVE:TRANSFER] From particles to Boltzmann: BBGKY hierarchy, Boltzmann-Grad scaling, Lanford's theorem; the cumulant and diagram expansion of Deng-Hani-Ma that extends it to the lifetime of the Boltzmann solution. Dictionary: Wick expansion in wave kinetic theory, collision trees here. (L2, statements and architecture.)
6. [MOVE:SPLIT] Hydrodynamic limits: Hilbert expansion, Chapman-Enskog, moment method; the scaling of the Knudsen number; the formal derivation of compressible Euler and incompressible Navier-Stokes-Fourier; the rigorous scheme (relative entropy, Bardos-Golse-Levermore programme), and the particle-to-fluid derivation of Deng-Hani-Ma. (L1-L2.)

## Problems
**P1** [forge · prove · tags: DOUBLE-COUNT] @beat-2 — Using the change of variables $(v,v_*)\leftrightarrow(v',v_*')$ and the swap $(v,v')\leftrightarrow(v_*,v_*')$, prove $\int Q(f,f)\log f\,dv\le0$ and find all $f$ with equality. *Why:* the reader reproves the $H$-theorem from its kernel.
**P2** [wield · compute · tags: SPLIT] @beat-3 — Linearize Vlasov-Poisson in one space dimension around the Maxwellian and take the Fourier transform in $x$ and Laplace transform in $t$. Show the electric field decays if the dispersion relation has no zero in the right half plane. *Why:* a short computation reveals why decay needs no collisions.
**P3** [probe · counterexample · tags: LINEARIZE] @beat-3 — Show that if the initial perturbation is only $C^k$ in $v$ the Fourier decay in $t$ is only polynomial. Where does the $C^\omega$ or Gevrey condition enter? *Why:* regularity is the whole difficulty of the nonlinear theory.
**P4** [forge · explain · tags: BOUND] @beat-4 — Define the Fisher information $\int|\nabla f|^2/f$. Show that for the heat flow it decreases, and say why one expects an analog for Landau. *Why:* trains the reader to recognize a Lyapunov functional before reading the proof.
**P5** [wield · estimate · tags: TRANSFER] @beat-5 — Estimate the mean free path of $N$ hard spheres of radius $\varepsilon$ in the Boltzmann-Grad limit $N\varepsilon^{d-1}=1$ in $\mathbb T^d$, and the probability that a given particle collides in time $O(1)$. *Why:* the scaling that makes the limit meaningful.
**P6** [connect · explain · tags: SPLIT] @beat-6 — State in one paragraph how incompressible Navier-Stokes arises from Boltzmann by diffusive scaling, and which conserved quantities drive the closure. *Why:* the reader owns the formal derivation before reading rigorous ones.

## Leaves the reader with
- Terms: Boltzmann-Grad limit, molecular chaos, Maxwellian, Knudsen number, phase mixing, Gevrey regularity, cumulant.
- Results: the $H$-theorem (L3); linear Landau damping (L2); Lanford's and Deng-Hani-Ma's derivation statements (L1-L2); Landau global regularity statement (L1).

## Removal test
D-AP loses kinetic theory, and D-MP loses the link from mechanics to fluid equations.

## Builder notes
Follow Villani's review for beats 1 and 2, Mouhot-Villani for beat 3, Saint-Raymond for beat 6. The arXiv:2408.07818 and arXiv:2503.01800 papers (Deng-Hani-Ma) are the research end; check their publication status at build time. Do not sketch more than the architecture of the long-time proof.
