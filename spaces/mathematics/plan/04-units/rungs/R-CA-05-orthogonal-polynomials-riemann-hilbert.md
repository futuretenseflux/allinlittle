---
id: R-CA-05
title: 'Orthogonal polynomials, Riemann-Hilbert problems and asymptotics'
kind: field
hours: 20
requires: [R-CA-04, T09.14, T09.04]
destinations: [D-CA]
moves_used: [ENCODE, TRANSLATE, LOCALIZE, DEFORM, SPLIT, EXTREMIZE]
cast: [gaussian-bell, oscillator, function-spaces]
sources: ['Szego, Orthogonal Polynomials, AMS Colloquium Publications 23, 1939', 'Deift, Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach, Courant Lecture Notes 3, AMS, 2000', 'Deift and Zhou, A steepest descent method for oscillatory Riemann-Hilbert problems, Annals of Mathematics 137 (1993)', 'Fokas, Its and Kitaev, The isomonodromy approach to matrix models in 2D quantum gravity, Communications in Mathematical Physics 147 (1992)', 'Fokas, Its, Kapaev and Novokshenov, Painleve Transcendents: The Riemann-Hilbert Approach, AMS Mathematical Surveys and Monographs 128, 2006', 'Gamayun, Iorgov and Lisovyy, Conformal field theory of Painleve VI, arXiv:1207.0787']
---
# R-CA-05 Orthogonal polynomials, Riemann-Hilbert problems and asymptotics

## Purpose
Orthogonal polynomials connect special functions, spectral theory and random matrices. This rung brings the reader from the three-term recurrence to the Riemann-Hilbert method: encode the polynomials as the solution of a matrix boundary-value problem, then deform it by steepest descent until it becomes explicit. Afterwards the reader can read asymptotic analysis of polynomials, universality results and the recent connection of Painlevé functions with conformal blocks.

## Reader arrives knowing
- Special functions as solutions of ODE, Stokes phenomenon, Airy function (R-CA-04).
- Steepest descent and WKB for integrals and ODE (T09.14).
- The spectral theorem and Jacobi (tridiagonal) operators as examples (T09.04).
- Cauchy integrals, Plemelj formulas and Liouville's theorem (T07.02, T07.05).

## Narrative arc
- Hook: The zeros of Hermite polynomials $H_n$, scaled by $\sqrt{n}$, fill an interval with a semicircle density. Why that law, and how does one prove it with error bounds?
- Turn: Treat the polynomial as a unknown vector function, analytic off the real line and with a prescribed jump across it. Uniqueness comes from Liouville's theorem; asymptotics come from deforming contours as in steepest descent, with a local model near each endpoint.
- Payoff: Plancherel-Rotach asymptotics, universality of the sine and Airy kernels, and the connection formulas for Painlevé II.

## Beats
1. [NEW] Orthogonal polynomials for a measure on $\mathbb R$: Gram-Schmidt, three-term recurrence, Jacobi matrices, Favard's theorem, Christoffel-Darboux formula, zeros real and simple, Gauss quadrature. Kernel: $xp_n$ is orthogonal to all polynomials of degree $<n-1$. (L3.)
2. [MOVE:ENCODE] Classical families: Hermite, Laguerre, Jacobi by Rodrigues' formula and generating functions; the second-order differential equation; the link to R-CA-04 (hypergeometric). (L2.)
3. [MOVE:TRANSLATE] The Riemann-Hilbert problem of Fokas-Its-Kitaev: find a $2\times2$ matrix $Y(z)$, analytic off $\mathbb R$, with $Y_+=Y_-\begin{pmatrix}1&w\\0&1\end{pmatrix}$ on $\mathbb R$ and $Y(z)\,z^{-n\sigma_3}\to I$; its solution is built from $p_n$ and the Cauchy transform of $p_nw$. Uniqueness by Liouville. Kernel: the determinant has no jump, so it is entire and tends to 1. (L3 for uniqueness, L2 for existence.)
4. [MOVE:DEFORM] Deift-Zhou steepest descent: normalize with a $g$-function, open lenses where jumps oscillate, solve the outer model problem, glue in local parametrices (Airy at soft edges), and control the error by a small-norm argument. Result for Hermite: Plancherel-Rotach asymptotics. (L2.)
5. [MOVE:SPLIT] Universality: the Christoffel-Darboux kernel as correlation kernel of a unitary ensemble; sine kernel in the bulk and Airy kernel at the edge; Tracy-Widom law as a Fredholm determinant; its Painlevé II formula. (L1-L2.)
6. [NEW] Frontier view: Painlevé tau functions and Fredholm determinants, the expansion of $\tau_{VI}$ in conformal blocks (Gamayun-Iorgov-Lisovyy), connection constants by Riemann-Hilbert methods; Toeplitz determinants and Fisher-Hartwig singularities. (L1.)

## Problems
**P1** [forge · prove · tags: EXTREMIZE] @beat-1 — Show the monic orthogonal polynomial $p_n$ minimizes $\int q^2\,d\mu$ over monic $q$ of degree $n$, and that its zeros are real and simple and lie in the convex hull of the support. *Why:* the extremal characterization is the bridge to random matrices.
**P2** [wield · compute · tags: ENCODE] @beat-2 — From the generating function $e^{2xt-t^2}=\sum H_n(x)t^n/n!$ derive the recurrence $H_{n+1}=2xH_n-2nH_{n-1}$ and the ODE $H_n''-2xH_n'+2nH_n=0$. *Why:* shows the polynomial and differential-equation viewpoints coincide.
**P3** [forge · prove · tags: TRANSLATE] @beat-3 — Prove uniqueness for the Riemann-Hilbert problem for $Y$ above: show $\det Y\equiv1$, then that $Y_1Y_2^{-1}$ is entire and equal to $I$. *Why:* the first of the two ideas behind the method.
**P4** [wield · estimate · tags: DEFORM] @beat-4 — Apply WKB to $\psi''+(2n+1-x^2)\psi=0$ (Hermite functions) to show the oscillatory region is $|x|<\sqrt{2n+1}$ and that the zeros of $H_n$, rescaled by $\sqrt{2n}$, have the semicircle density $\frac2\pi\sqrt{1-x^2}$. *Why:* the heuristic that the Riemann-Hilbert analysis makes rigorous.
**P5** [wield · compute · tags: SPLIT] @beat-5 — Show that the Airy kernel $K(x,y)=\frac{\mathrm{Ai}(x)\mathrm{Ai}'(y)-\mathrm{Ai}'(x)\mathrm{Ai}(y)}{x-y}$ has diagonal $K(x,x)=\mathrm{Ai}'(x)^2-x\,\mathrm{Ai}(x)^2$. *Why:* the density of the edge process, using only the Airy equation.
**P6** [connect · explain · tags: LOCALIZE] @beat-6 — Read the abstract of arXiv:1207.0787 and say in two sentences what object (a Painlevé tau function) is expressed through what other object (conformal blocks). *Why:* shows how a classical special-function problem acquires a new description.

## Leaves the reader with
- Terms: Jacobi matrix, Christoffel-Darboux kernel, Riemann-Hilbert problem, $g$-function, lens opening, parametrix, sine and Airy kernel, tau function.
- Results: recurrence, Favard, Christoffel-Darboux (L3); uniqueness for the Riemann-Hilbert problem (L3); Plancherel-Rotach asymptotics by steepest descent (L2); universality and Tracy-Widom statements (L1-L2).

## Removal test
D-CA loses the Riemann-Hilbert wing; D-PR and D-MP lose the toolkit for exact asymptotics in random matrices and integrable models; D-SP loses Jacobi operator technique.

## Builder notes
Follow Deift's Courant notes for beats 1, 3 and 4, with Szegő for the classical facts. Beat 5 requires only a statement of the Tracy-Widom law; its derivation is outside the rung. Check the formula for the semicircle density against Deift's normalization. In P4 verify the turning-point value $\sqrt{2n+1}$ at build time.
