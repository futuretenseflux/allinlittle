---
id: R-PR-01
title: 'Random matrices and universality'
kind: field
hours: 22
requires: [S27, S28, S29]
destinations: [D-PR]
moves_used: [SPLIT, APPROXIMATE, BOUND, RANDOMIZE, FIX, TRANSFER]
cast: [gaussian-bell, random-walk, zeta]
sources: ['Anderson, Guionnet and Zeitouni, An Introduction to Random Matrices, Cambridge University Press, 2010', 'Erdos and Yau, A Dynamical Approach to Random Matrix Theory, Courant Lecture Notes 28, AMS, 2017', 'Tao, Topics in Random Matrix Theory, Graduate Studies in Mathematics 132, AMS, 2012', 'Yau and Yin, Delocalization of one-dimensional random band matrices, arXiv:2501.01718']
---
# R-PR-01 Random matrices and universality

## Purpose
S28 stated Wigner's law and the Tracy-Widom law. This rung proves the semicircle law by two methods, computes the Gaussian ensembles exactly, and then teaches the modern strategy for universality: prove a local law, let Dyson Brownian motion equilibrate, compare with the Gaussian case. Afterwards the reader can read the Erdos-Yau programme and the recent work on band matrices and localization.

## Reader arrives knowing
- Wigner's law and the Gaussian ensembles as statements (S28); Hermite polynomials as eigenfunctions of the oscillator (T09.04).
- Concentration of Lipschitz functions and norm bounds for random matrices (S29).
- Stochastic differential equations, Ito's formula, generators (S27).
- Stieltjes transforms are Cauchy integrals (T07.04); weak convergence of measures (T06.09).

## Narrative arc
- Hook: Eigenvalue gaps of a random symmetric matrix, of the zeros of the zeta function and of heavy nuclei look the same, and look nothing like independent points.
- Turn: Exact formulas for the Gaussian ensemble give the sine kernel. Then the question: why should matrices with no Gaussian structure obey the same law at the scale of one gap?
- Payoff: a three-step proof of universality, and the open frontier where it fails or is unproved: sparse and band matrices, the Anderson model.

## Beats
1. [NEW] The semicircle law by moments and by resolvents. Moments count non-crossing pairings (Catalan numbers); the Stieltjes transform $m_N(z)=\frac1N\operatorname{tr}(H-z)^{-1}$ satisfies, by the Schur complement, $m=-1/(z+m)+\text{error}$. Kernel: the $(1,1)$ entry of an inverse is $(h_{11}-z-\sum h_{1j}G^{(1)}_{jk}h_{k1})^{-1}$, and the quadratic form concentrates around $\frac1N\operatorname{tr}G^{(1)}$. (L3.)
2. [MOVE:SPLIT] GUE exactly. The Weyl integration formula gives the density $\prod_{i<j}|\lambda_i-\lambda_j|^2e^{-\sum\lambda_i^2/2}$; orthogonalizing against the Gaussian weight yields Hermite polynomials and a determinantal point process with kernel $K_N$. Bulk scaling gives the sine kernel, edge scaling the Airy kernel. Kernel: the Vandermonde determinant squared is a Gram determinant of orthonormal polynomials. (L3 for the determinant structure, L2 for the limits.)
3. [MOVE:APPROXIMATE] Local laws. Control $G(z)$ for $\operatorname{Im}z=\eta$ down to $\eta\gg N^{-1}$, i.e. below the eigenvalue spacing; the self-consistent equation is stable away from the edge, and a bootstrap in $\eta$ (continuity from large $\eta$) closes the argument. Consequence: rigidity, each eigenvalue sits within $N^{-1+\varepsilon}$ of its classical location in the bulk. Kernel: stability of $m=-1/(z+m)$ under perturbation, with a gain of $\eta$ at each scale. (L2.)
4. [MOVE:FIX] Dyson Brownian motion. Eigenvalues of a matrix-valued Ornstein-Uhlenbeck process solve $d\lambda_i=dB_i+\sum_{j\ne i}\frac{dt}{\lambda_i-\lambda_j}+\text{drift}$; the GUE is its invariant law. After time $t\gg N^{-1}$ local statistics equal those of GUE. The three steps (local law, Dyson flow, Green function comparison, with Tao and Vu's four-moment theorem as the alternative) give universality for Wigner matrices. Kernel: a relative-entropy decay (log-Sobolev) estimate for the log gas with convex confinement. (L2.)
5. [NEW] Beyond Wigner. Sparse graphs, deformed ensembles, the edge and the Tracy-Widom law for general entries. Band matrices of width $W$: localized for $W\ll N^{1/2}$ and delocalized for $W\gg N^{1/2}$ conjecturally; Yau and Yin (2025) prove bulk delocalization, quantum unique ergodicity and GUE statistics for $W>N^{1/2+c}$. Contrast with the Anderson model. (L1-L2.)
6. [RETURN:zeta] Montgomery's pair-correlation of zeros, Odlyzko's numerics, the Katz-Sarnak heuristic for families. A statement of what is proved (pair correlation under the Riemann hypothesis, for restricted test functions) and what is conjecture. (L1.)

## Problems
**P1** [forge · prove · tags: COMPUTE] @beat-1 — Show $\mathbb E\operatorname{tr}(H^{2k})/N\to C_k$ for a Wigner matrix with entries of variance $1/N$ and all moments finite, by counting closed walks on a tree. *Why:* the moment method with its combinatorial heart.
**P2** [wield · compute · tags: LINEARIZE] @beat-1 — Solve $m^2+zm+1=0$ for the branch with $m\to0$ at infinity and recover the semicircle density from $\lim_{\eta\downarrow0}\operatorname{Im}m(E+i\eta)/\pi$. *Why:* inversion of the Stieltjes transform.
**P3** [wield · compute · tags: SPLIT] @beat-2 — For the $2\times2$ GUE find the joint law of the eigenvalues and the density of their gap. Compare with independent points of the same density. *Why:* level repulsion appears exactly; the Wigner surmise.
**P4** [wield · compute · tags: SPLIT] @beat-2 — From the sine kernel $\frac{\sin\pi(x-y)}{\pi(x-y)}$ compute the two-point function $1-\big(\frac{\sin\pi x}{\pi x}\big)^2$ and its small-$x$ expansion. *Why:* quadratic repulsion read off the kernel.
**P5** [forge · prove · tags: LINEARIZE] @beat-4 — For Hermitian Brownian motion, use second-order perturbation theory and Ito's formula to show eigenvalues satisfy $d\lambda_i=dB_i+\sum_{j\ne i}\frac{dt}{\lambda_i-\lambda_j}$ (off-diagonal variances $t$). *Why:* the derivation behind the three-step strategy.
**P6** [probe · counterexample · tags: BOUND] @beat-1 — Show the semicircle law fails for a symmetric matrix with i.i.d. Cauchy entries scaled by $1/N$ and for the adjacency matrix of $G(N,c/N)$ with $c$ fixed. Which hypothesis does each violate? *Why:* sharpness of finite variance and of growing degree.

## Leaves the reader with
- Terms: Stieltjes transform, self-consistent equation, determinantal point process, sine and Airy kernels, local law, rigidity, Dyson Brownian motion, band matrix, delocalization.
- Results: the semicircle law (kernel: Schur complement and concentration); GUE eigenvalues form a determinantal process (kernel: Vandermonde squared is a Gram determinant); universality of local statistics for Wigner matrices by local law, Dyson flow and comparison (L2).

## Removal test
Without it, D-PR loses the exactly solvable half of integrable probability (R-PR-03 uses determinantal processes and the Airy kernel) and the whole universality methodology; D-SP and D-MP lose their link to random operators.

## Builder notes
Follow Anderson-Guionnet-Zeitouni ch. 2-3 for beats 1-2, Erdos-Yau for beats 3-4, Tao ch. 2-3 for the comparison step. Check the current state of the band-matrix literature (Yau-Yin, and work on $W\ll N^{1/2}$ by Schenker, Bourgade and others) at build time. Normalization of Dyson's SDE depends on the variance convention: fix one and say so.
