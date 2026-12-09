---
id: R-AM-04
title: 'Multiscale methods and homogenization'
kind: field
hours: 22
requires: [S23, S27, T09.14, T09.10]
destinations: [D-AM]
moves_used: [SPLIT, COMPACTIFY, RANDOMIZE, BOUND, APPROXIMATE]
cast: [function-spaces, random-walk, delta-and-bump]
sources: ['Bensoussan, Lions and Papanicolaou, Asymptotic Analysis for Periodic Structures, North-Holland, 1978', 'Jikov, Kozlov and Oleinik, Homogenization of Differential Operators and Integral Functionals, Springer, 1994', 'Armstrong, Kuusi and Mourrat, Quantitative Stochastic Homogenization and Large-Scale Regularity, Springer, 2019, doi:10.1007/978-3-030-15545-2', 'Pavliotis and Stuart, Multiscale Methods: Averaging and Homogenization, Springer, 2008', 'Gloria and Otto, The corrector in stochastic homogenization: optimal rates, stochastic integrability, and fluctuations, arXiv:1510.08290']
---
# R-AM-04 Multiscale methods and homogenization

## Purpose
The reader can replace a PDE or a stochastic system with rapidly oscillating or random coefficients by an effective one, prove the replacement is correct, and read the modern quantitative theory. This is the mathematics behind effective conductivity, composite materials, porous media and coarse-graining, and it connects to the derivation of fluid equations from particles.

## Reader arrives knowing
- Weak convergence, compactness, Sobolev spaces and the Lax-Milgram theorem (T09.02, T09.07).
- Elliptic regularity, maximum principle, Harnack and Schauder estimates (S23).
- Markov processes, generators and diffusions (S27).
- Asymptotic expansions, scaling and perturbation theory (T09.14); the ergodic theorem (T09.10).

## Narrative arc
- Hook: Layers of two materials conduct heat across the layers like resistors in series and along them like resistors in parallel. The average of the conductivities is wrong in one direction and right in the other.
- Stakes: A model with microstructure at scale $\varepsilon$ cannot be simulated at that scale. One needs an effective equation, and the question is whether the limit is determined by averages or by something subtler.
- Turn: The oscillating coefficient converges only weakly, so products of weakly convergent sequences do not behave. The cell problem and the corrector repair this.
- Payoff: The reader derives the homogenized matrix, proves convergence by oscillating test functions, and sees that for random media the same limit holds by the ergodic theorem, with rates governed by the corrector.
- Cliffhanger: How fast does the corrector grow? The answer depends on dimension, and the rate of convergence is the subject of current research.

## Beats
1. [NEW] The one-dimensional problem $-(a(x/\varepsilon)u_\varepsilon')'=f$: $a_\varepsilon\rightharpoonup\langle a\rangle$ weakly, but $u_\varepsilon$ converges to the solution with the harmonic mean $\langle a^{-1}\rangle^{-1}$, because the flux $a_\varepsilon u'_\varepsilon$ converges strongly (L3).
2. [MOVE:SPLIT] Two-scale expansion $u_\varepsilon=u_0(x)+\varepsilon u_1(x,x/\varepsilon)+\cdots$, the cell problem, the effective matrix $A^{\mathrm{hom}}$, and the variational formula $A^{\mathrm{hom}}\xi\cdot\xi=\min_\phi\int(\xi+\nabla\phi)\cdot A(\xi+\nabla\phi)$; Voigt and Reuss bounds (L3).
3. [MOVE:COMPACTIFY] Rigorous convergence: Tartar's method of oscillating test functions, the div-curl lemma, H-convergence; two-scale convergence of Nguetseng and Allaire; the first-order corrector estimate in $H^1$ (L2).
4. [MOVE:RANDOMIZE] Stochastic homogenization: stationary ergodic coefficients, the sublinear corrector, the Papanicolaou-Varadhan and Kozlov theorems; effective diffusivity of random walks in random environments (L2).
5. [MOVE:BOUND] Quantitative theory: variance and Efron-Stein-type estimates for the corrector, sensitivity and spectral gap; large-scale regularity of $a$-harmonic functions (Armstrong-Kuusi-Mourrat; Gloria-Otto); fluctuations of the corrector depend on dimension (statements; L1).
6. [NEW] Averaging and homogenization for ODEs and SDEs: fast-slow systems, Khasminskii averaging, diffusions with periodic drift, Taylor dispersion (L2).
7. [MOVE:APPROXIMATE] Numerical and learned multiscale methods: heterogeneous multiscale method, multiscale finite elements, localized orthogonal decomposition, machine-learned closures; coarse-graining of particle systems as homogenization (L1).

## Problems
**P1** [discover · counterexample · tags: ANA-P-031] @beat-1 — Show $\sin(x/\varepsilon)\rightharpoonup0$ weakly in $L^2(0,1)$ but $\sin^2(x/\varepsilon)\rightharpoonup\tfrac12$. Give two weakly convergent sequences whose product has the wrong weak limit. *Why:* the obstruction the whole theory has to handle.
**P2** [forge · prove · tags: SPLIT] @beat-1 — For $-(a_\varepsilon u_\varepsilon')'=f$ on $(0,1)$ with $u_\varepsilon(0)=u_\varepsilon(1)=0$, show $a_\varepsilon u_\varepsilon'$ is bounded in $H^1$, hence precompact in $L^2$, and deduce $u_\varepsilon\to u_0$ with $a^*=\langle a^{-1}\rangle^{-1}$. *Why:* the fully rigorous one-dimensional proof.
**P3** [wield · compute · tags: COMPUTE] @beat-2 — For laminates $a=a(y_1)$ in $\mathbb R^2$ compute $A^{\mathrm{hom}}=\operatorname{diag}(\langle a^{-1}\rangle^{-1},\langle a\rangle)$. Interpret in terms of resistors. *Why:* a fully explicit effective matrix.
**P4** [forge · prove · tags: EXTREMIZE, DUALIZE] @beat-2 — Using the variational formula and the test function $\phi=0$, show $A^{\mathrm{hom}}\le\langle A\rangle$. State the dual variational principle and use it to obtain $A^{\mathrm{hom}}\ge\langle A^{-1}\rangle^{-1}$. *Why:* Voigt and Reuss bounds from two variational principles.
**P5** [forge · compute · tags: RANDOMIZE] @beat-4 — Let $a(x,\omega)$ be i.i.d. positive random variables on cells of the line, with $\mathbb E[a],\mathbb E[a^{-1}]<\infty$. Show the effective coefficient is $\mathbb E[a^{-1}]^{-1}$, not $\mathbb E[a]$, by the ergodic theorem. *Why:* the stochastic analog of beat 1.
**P6** [wield · estimate · tags: BOUND] @beat-5 — With $a_L=(\tfrac1L\int_0^La^{-1}(x)dx)^{-1}$ in the setting of P5, use the delta method to show $\operatorname{Var}(a_L)\approx(a^*)^4\operatorname{Var}(a^{-1})/L$. *Why:* the central-limit scaling that quantitative theory must reproduce.
**P7** [connect · explain · tags: APPROXIMATE] @beat-7 — Explain how the passage from the Boltzmann equation to the Euler or Navier-Stokes equations (Hilbert's sixth problem; see D-MP) is a homogenization problem. Identify the small parameter, the fast and slow variables and the cell problem. *Why:* connects applied homogenization to a landmark theorem in the destination for mathematical physics.

## Leaves the reader with
- Terms: oscillating coefficient, cell problem, corrector, effective matrix, H-convergence, two-scale convergence, stationary ergodic medium, large-scale regularity, averaging principle.
- Results: One-dimensional harmonic-mean law (proved). Variational formula and Voigt-Reuss bounds. Statement of periodic and stochastic homogenization. Statements of quantitative rates and large-scale regularity.

## Removal test
Without this rung, D-AM loses multiscale modeling, and D-AP and D-NA lose the link between homogenization and numerical multiscale methods.

## Builder notes
Follow Bensoussan-Lions-Papanicolaou and Jikov-Kozlov-Oleinik for beats 1 to 3; Pavliotis-Stuart for 6; Armstrong-Kuusi-Mourrat for 4 and 5. Dimension-dependence of the corrector (bounded in high dimension, growing slowly in two) is [from memory]: verify against Gloria-Otto and the AKM book before writing it. Do not prove any quantitative result; state them with their hypotheses.
