---
id: R-CA-04
title: 'Differential equations in the complex domain and special functions'
kind: field
hours: 20
requires: [T07.06, T09.14, T09.03]
destinations: [D-CA]
moves_used: [LOCALIZE, SYMMETRIZE, ENCODE, TRANSLATE, EXTEND, OBSTRUCT]
cast: [exponential, harmonic-log, oscillator, string-drum-rod]
sources: ['Hille, Ordinary Differential Equations in the Complex Domain, Wiley 1976 (Dover reprint 1997)', 'Ince, Ordinary Differential Equations, Longmans 1927 (Dover reprint 1956)', 'Iwasaki, Kimura, Shimomura and Yoshida, From Gauss to Painleve: A Modern Theory of Special Functions, Vieweg, 1991', 'Andrews, Askey and Roy, Special Functions, Cambridge University Press, 1999', 'NIST Digital Library of Mathematical Functions, https://dlmf.nist.gov']
---
# R-CA-04 Differential equations in the complex domain and special functions

## Purpose
The classical special functions (Gamma, Bessel, Airy, hypergeometric, Legendre) are the solutions of linear differential equations with analytic coefficients, and their behavior is governed by singular points. This rung teaches the local theory at regular and irregular singular points, monodromy and the Stokes phenomenon, and the nonlinear Painlevé equations as the next layer. Afterwards the reader can read papers using special functions as structured objects, not as formulas.

## Reader arrives knowing
- Analytic continuation, monodromy, the Weierstrass product and the Gamma function (T07.06, T07.04).
- Asymptotic expansions, Laplace's method, steepest descent, WKB (T09.14).
- Sturm-Liouville problems and Green's functions (T09.03).

## Narrative arc
- Hook: Every named special function is a solution of an equation, and every equation hides a few points where its coefficients fail to be analytic. These points decide everything: the exponents of the solutions, how they continue, and how they grow.
- Turn: Regular singular points give convergent Frobenius series and finite-dimensional monodromy; irregular singular points give divergent series and the Stokes phenomenon.
- Payoff: the hypergeometric equation as the full theory in miniature (Riemann's three singular points), Airy functions as the first irregular example, and the Painlevé equations as nonlinear analogues with isomonodromic deformation.

## Beats
1. [NEW] Linear systems $y'=A(z)y$ on a domain; existence and uniqueness of analytic solutions by Picard iteration; continuation along paths; monodromy representation of $\pi_1$ of the punctured domain. Kernel: solutions continue along every path avoiding singularities, and their change after a loop is a constant matrix. (L3.)
2. [MOVE:LOCALIZE] Regular singular points: indicial equation, the Frobenius method, Fuchs's theorem; local exponents and logarithms when they differ by an integer. (L3 for second-order equations.)
3. [MOVE:SYMMETRIZE] The hypergeometric equation: Riemann's $P$-symbol with three regular singular points, the Fuchs relation, the Gauss series ${}_2F_1$, Euler's integral, the Gauss summation formula and Kummer's solutions; every second-order Fuchsian equation with three singular points reduces to it. (L3 for definitions and the Gauss sum, L2 for the classification.)
4. [MOVE:EXTEND] Confluence and irregular singular points: Bessel and Airy equations; formal solutions and Borel-type summation; asymptotics along rays and the Stokes phenomenon (the formula changes across Stokes rays although the function does not). Airy functions via the integral representation and steepest descent. (L2.)
5. [MOVE:OBSTRUCT] The Riemann-Hilbert correspondence: from a representation of $\pi_1$ to a Fuchsian system (Hilbert's 21st problem), and the obstruction found by Bolibruch. Why monodromy alone does not suffice at irregular points (Stokes data enter). (L1-L2.)
6. [NEW] The Painlevé property and the six Painlevé equations: movable singularities, isomonodromic deformation as a Lax pair, special function solutions and the tau function. First look at connection problems. (L1-L2.)

## Problems
**P1** [forge · compute · tags: LOCALIZE] @beat-2 — Find the indicial equation and two Frobenius solutions for Bessel's equation $z^2y''+zy'+(z^2-\nu^2)y=0$ when $2\nu$ is not an integer, and show a logarithm appears when $\nu=0$. *Why:* the reader runs the full Frobenius method once.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-3 — Show that for a second-order equation with regular singular points $0,1,\infty$ the exponents $\alpha,\alpha';\beta,\beta';\gamma,\gamma'$ satisfy $\alpha+\alpha'+\beta+\beta'+\gamma+\gamma'=1$. *Why:* the Fuchs relation forces the hypergeometric family to have three free parameters.
**P3** [wield · prove · tags: ENCODE] @beat-3 — Use Euler's integral for ${}_2F_1(a,b;c;1)$ to prove $\frac{\Gamma(c)\Gamma(c-a-b)}{\Gamma(c-a)\Gamma(c-b)}$ for $\operatorname{Re}(c-a-b)>0$. *Why:* the series is packaged as an integral and then evaluated at the boundary.
**P4** [wield · compute · tags: EXTEND] @beat-4 — Derive $\mathrm{Ai}(x)\sim\frac{e^{-\frac23x^{3/2}}}{2\sqrt\pi\,x^{1/4}}$ as $x\to+\infty$ from the integral $\frac1{2\pi i}\int e^{t^3/3-xt}dt$ by steepest descent, and explain why $\mathrm{Ai}(-x)$ oscillates. *Why:* the standard worked example of the Stokes phenomenon.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-6 — Show that $y'=y^2$ has only movable simple poles, while $y'=y^3$ has a movable branch point. Which satisfies the Painlevé property? *Why:* the property is a nonlinear analog of monodromy-triviality for moving singularities.
**P6** [connect · explain · tags: TRANSLATE] @beat-5 — Explain how Riemann's three-singular-point result is a Riemann-Hilbert statement: a rank-2 representation of $\pi_1(\hat{\mathbb C}\setminus\{0,1,\infty\})$ is determined by what data? *Why:* shows how monodromy replaces explicit formulas.

## Leaves the reader with
- Terms: regular and irregular singular point, indicial equation, Fuchsian equation, Riemann scheme, Stokes phenomenon, isomonodromy, Painlevé property.
- Results: Frobenius and Fuchs theorems (L3); the hypergeometric function and Gauss summation (L3); Airy asymptotics (L2); Riemann-Hilbert correspondence and Painlevé equations (L1).

## Removal test
Without it D-CA loses the ODE half of its name, and D-MP, D-AM and D-CV lose a working knowledge of the special functions that appear in integrable models.

## Builder notes
Follow Iwasaki et al. or Hille for beats 1 to 3 and Andrews-Askey-Roy and DLMF for formulas; for beat 4 the Airy treatment of Olver's Asymptotics and Special Functions is the standard route. Check the signs in the Airy exponent formulas against DLMF chapter 9 at build time. Keep Painlevé at the level of statements.
