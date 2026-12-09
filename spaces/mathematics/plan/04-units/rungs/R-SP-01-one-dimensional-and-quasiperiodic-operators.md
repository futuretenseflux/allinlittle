---
id: R-SP-01
title: 'One-dimensional Schrodinger operators and quasi-periodic spectra'
kind: field
hours: 22
requires: [S26, T09.03, T09.04]
destinations: [D-SP]
moves_used: [SPLIT, SYMMETRIZE, LINEARIZE, EXTEND, OBSTRUCT]
cast: [circle, oscillator, maps-of-circle]
sources: ['Damanik and Fillman, One-Dimensional Ergodic Schrodinger Operators I: General Theory, GSM 221, AMS 2022', 'Teschl, Mathematical Methods in Quantum Mechanics, 2nd ed., GSM 157, AMS 2014', 'Avila and Jitomirskaya, The Ten Martini Problem, arXiv:math/0503363 (Ann. Math. 2009)', 'Avila, Global theory of one-frequency Schrodinger operators I, arXiv:0905.3902 (Acta Math. 2015)', 'Reed and Simon, Methods of Modern Mathematical Physics IV: Analysis of Operators, Academic Press 1978']
---
# R-SP-01 One-dimensional Schrodinger operators and quasi-periodic spectra

## Purpose
The reader learns the one-dimensional theory completely: spectral measures through transfer matrices and Weyl functions, periodic and quasi-periodic potentials, Lyapunov exponents, and Avila's global theory. It is the part of spectral theory where sharp, complete answers exist, and it supplies the vocabulary of the random-operator and quasi-periodic literature.

## Reader arrives knowing
- Self-adjointness, the spectral theorem and spectral measures for unbounded operators, quadratic forms, perturbation theory (S26).
- Compact and Sturm-Liouville operators, resolvent (T09.03, T09.04).
- Rotations of the circle as dynamics (maps-of-circle).

## Narrative arc
- Hook: electrons in a crystal fill energy bands; with a second incommensurate period the spectrum becomes a Cantor set (Hofstadter's butterfly).
- Turn: the spectrum is controlled by one number, the Lyapunov exponent of a product of random-looking $2\times2$ matrices.
- Payoff: the Ten Martini problem, and the trichotomy subcritical, critical, supercritical from Avila's global theory.
- Cliffhanger: in dimension two everything above breaks, because transfer matrices disappear.

## Beats
1. [NEW] Jacobi matrices and Weyl theory (L3): $H=\Delta+V$ on $\ell^2(\mathbb Z)$ and $\ell^2(\mathbb N)$; the spectral measure of $\delta_0$, the $m$-function as a Herglotz function; limit point and limit circle for the continuum case (L2). Kernel: the resolvent matrix element is a Stieltjes transform of the spectral measure.
2. [MOVE:SYMMETRIZE] Periodic potentials (L3): Floquet-Bloch theory, the discriminant $\operatorname{tr}M(E)$, spectrum $=\{|{\operatorname{tr}M}|\le2\}$ as bands, a.c. spectrum only, gaps open at crossings; the group action of translation is diagonalized by Bloch waves.
3. [MOVE:LINEARIZE] Transfer matrices and Lyapunov exponent (L2): the cocycle $(\alpha,A_E)$; Furstenberg's theorem and the Thouless formula linking $L(E)$ and the integrated density of states; Johnson's theorem: $E$ is outside the spectrum iff the cocycle is uniformly hyperbolic; Kotani theory: a.c. spectrum lives on $\{L=0\}$ (L1).
4. [NEW] The almost Mathieu operator (L2): the potential $2\lambda\cos 2\pi(\theta+n\alpha)$; Aubry-Andre duality exchanging $\lambda$ and $1/\lambda$; Herman's subharmonicity argument for $L\ge\log\lambda$; $L(E)=\max(0,\log\lambda)$ on the spectrum; the Ten Martini theorem (spectrum is a Cantor set for $\alpha$ irrational, $\lambda\ne0$) with the idea of the proof (L1).
5. [MOVE:EXTEND] Avila's global theory (L2): complexify the phase $\theta\to\theta+i\varepsilon$; $\varepsilon\mapsto L(E,\varepsilon)$ is convex and piecewise affine with quantized slope (the acceleration); subcritical, critical and supercritical energies; the critical set is typically countable and lies at the boundary of nonuniform hyperbolicity. Kernel: $L(\varepsilon)$ is a limit of averages of subharmonic functions.
6. [MOVE:OBSTRUCT] Spectral type and dynamics (L2): pure point, singular continuous, absolutely continuous; the RAGE theorem; Gordon's criterion excluding eigenvalues for approximately periodic potentials; what the spectral type does to wave-packet spreading. The obstruction to clean answers is that the three types coexist in one family.

## Problems
**P1** [forge · prove · tags: SPLIT] @beat-1 — Show that for a Jacobi matrix $J$ with bounded coefficients the $m$-function $m(z)=\langle\delta_0,(J-z)^{-1}\delta_0\rangle$ is Herglotz and satisfies $m(z)=(b_0-z-a_0^2m_1(z))^{-1}$ with $m_1$ the $m$-function of the shifted operator. *Why:* the recursion that drives all of Weyl theory.
**P2** [wield · compute · tags: SYMMETRIZE] @beat-2 — For the discrete Laplacian with period-two potential $\pm v$, compute the discriminant and the spectrum as two bands with a gap. *Why:* the smallest example of gap opening.
**P3** [wield · compute · tags: LINEARIZE] @beat-3 — Compute the Lyapunov exponent of the free Laplacian for $E\notin[-2,2]$ and show it vanishes on $(-2,2)$. *Why:* the baseline against which positive exponents are measured.
**P4** [forge · prove · tags: SYMMETRIZE] @beat-4 — Show that the Fourier transform on $\ell^2(\mathbb Z)$ sends the almost Mathieu operator with coupling $\lambda$ to $\lambda$ times the one with coupling $1/\lambda$. *Why:* proves the duality that organizes the whole model.
**P5** [wield · prove · tags: OBSTRUCT] @beat-6 — Use Gordon's lemma to show that a potential approximated by periodic ones to superexponential accuracy over growing windows has no $\ell^2$ eigenvalues. *Why:* the standard way to rule out point spectrum.
**P6** [forge · prove · tags: EXTEND] @beat-5 — Show that $\varepsilon\mapsto L(E,\varepsilon)$ is convex and even for a cocycle analytic in a strip. *Why:* the structural step that makes global theory possible.
**P7** [connect · explain · tags: EXTEND] @beat-5 — From the abstract of Avila's paper, say what "boundary of nonuniform hyperbolicity" and "stratified analyticity" mean for the almost Mathieu family. *Why:* practice in reading a major abstract with a new vocabulary.

## Leaves the reader with
- Terms: Jacobi matrix, $m$-function, Floquet-Bloch, transfer matrix, Lyapunov exponent, cocycle, uniform hyperbolicity, integrated density of states, almost Mathieu, acceleration.
- Results: Weyl's alternative (L2); band structure of periodic operators (L3); Thouless formula (L2); Johnson's theorem (L2); Ten Martini (L1).

## Removal test
Without this rung the reader cannot read the quasi-periodic or the random one-dimensional literature, both core to D-SP and D-MP.

## Builder notes
Follow Damanik-Fillman chapters on Weyl theory, Lyapunov exponents and Johnson's theorem; Teschl for Weyl theory in the continuum. Check the value $L(E)=\max(0,\log\lambda)$ against the normalization $2\lambda\cos$ at build time; sources use different normalizations. For Ten Martini, give the proof idea only (Avila-Jitomirskaya).
