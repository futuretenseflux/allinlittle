---
id: R-NTB-04
title: 'Analytic theory of L-functions: subconvexity and moments'
kind: field
hours: 26
requires: [R-NTB-01, S22, T10.11]
destinations: [D-NTB]
moves_used: [ENCODE, SPLIT, SYMMETRIZE, BOUND, DUALIZE]
cast: [zeta, hyperbolic-plane, matrices-2x2, roots-of-unity]
sources: ['Iwaniec and Kowalski, Analytic Number Theory, AMS Colloquium Publications 53, 2004, ch. 5, 14, 15 and 16', 'Iwaniec, Topics in Classical Automorphic Forms, GSM 17, AMS 1997', 'Iwaniec, Spectral Methods of Automorphic Forms, 2nd ed., GSM 53, AMS 2002', 'Duke, Friedlander and Iwaniec, Bounds for automorphic L-functions, Invent. Math. 112 (1993) 1-8', 'Nelson, Bounds for standard L-functions, arXiv:2109.15230']
---
# R-NTB-04 Analytic theory of $L$-functions: subconvexity and moments

## Purpose
The reader can state and use the approximate functional equation, convexity and subconvexity, work with Petersson and Kuznetsov formulas, and place recent subconvexity results for $GL_n$ and moment conjectures on a map.

## Reader arrives knowing
- Dirichlet series, functional equations, Hecke operators and $q$-expansions of modular forms (T10.07, T10.11).
- The large sieve, the explicit formula and zero density (R-NTB-01).
- Exponential sums and Kloosterman sums (R-NTB-03).
- Real-variable harmonic analysis: stationary phase and oscillatory integrals (S22).

## Narrative arc
- Hook: at the center of its critical strip an $L$-function is believed to be small (Lindelof). What is easy to prove is a power too large, the convexity bound.
- Turn: shave the exponent by finding a family where the function is large only rarely: amplify the value you care about inside the family, then bound the family by a mean value theorem.
- Payoff: Burgess, Duke-Friedlander-Iwaniec, and a subconvexity theorem for standard $L$-functions of $GL_n$ in the $t$-aspect; and the random-matrix prediction for moments.

## Beats
1. [MOVE:ENCODE] Degree, conductor and analytic conductor; approximate functional equation; convexity bound by Phragmen-Lindelof (L3). The Selberg class (L1).
2. [MOVE:SPLIT] Spectral decomposition of $L^2(\Gamma\backslash\mathbb{H})$: Maass forms and Eisenstein series, Fourier-Whittaker expansions, Hecke eigenforms; Weyl's law (statement, L2).
3. [MOVE:SYMMETRIZE] Poincare series and the Petersson formula (L3); Kloosterman sums and the Weil bound; Kuznetsov formula (statement, L2); the spectral large sieve (statement).
4. [NEW] Rankin-Selberg convolutions by unfolding (L3); non-vanishing on $\operatorname{Re}s=1$ and Ramanujan on average; Deligne's bound as input from etale cohomology; the Kim-Sarnak exponent $7/64$ toward Ramanujan for Maass forms (L1).
5. [MOVE:BOUND] Subconvexity: Weyl for $\zeta$; Burgess for Dirichlet $L$-functions; the amplification method of Duke-Friedlander-Iwaniec (L2); Nelson's subconvexity for standard $L$-functions of $GL_n$ over $\mathbb{Q}$ in the $t$-aspect, and in the spectral aspect with uniform parameter growth (L1).
6. [NEW] Moments and non-vanishing: Lindelof on average, cubic moment of Conrey-Iwaniec (L1), random-matrix conjectures for moments (L1), Katz-Sarnak symmetry types for low-lying zeros (L1).
7. [MOVE:DUALIZE] The relation to the adelic setting of S15 and to Rankin-Selberg for $GL_n\times GL_m$ (statement); optional.

## Problems
**P1** [forge · prove · tags: BOUND, TRANSLATE] @beat-1 — From the functional equation and bounds on $\operatorname{Re}s=1+\varepsilon$ and $-\varepsilon$ derive $L(\tfrac12+it,\chi)\ll(q(1+|t|))^{1/4+\varepsilon}$ for primitive $\chi$ mod $q$. *Why:* the convexity bound, the baseline for every improvement.
**P2** [forge · prove · tags: DOUBLE-COUNT] @beat-4 — Unfold $\int_{\Gamma\backslash\mathbb{H}}|f|^2y^kE(z,s)\,d\mu$ for a cusp form $f$ of weight $k$ and obtain the Rankin-Selberg Dirichlet series $\sum|a(n)|^2n^{-s-k+1}$. *Why:* the standard unfolding, used throughout.
**P3** [wield · compute · tags: COMPUTE] @beat-3 — Compute the Kloosterman sum $S(1,1;5)=\sum_{x\bmod5}^*e((x+\bar x)/5)$ and compare with the Weil bound $d(5)\sqrt5$. *Why:* the arithmetic input of Petersson and Kuznetsov in a case small enough to do by hand.
**P4** [forge · prove · tags: BOUND] @beat-2 — For a cusp form $f$ of weight $k$ show $y^{k/2}|f(z)|$ is bounded on $\mathbb{H}$ and deduce Hecke's bound $a(n)\ll n^{k/2}$. *Why:* the trivial bound that Deligne's theorem improves.
**P5** [connect · explain · tags: TRANSLATE] @beat-1 — By modularity, $L(E,s)$ for $E=11a$ has a functional equation with conductor 11 and sign $+1$. Write the completed $L$-function and state what the sign says about the parity of the rank. *Why:* the bridge from R-NTA-02.
**P6** [wield · compute · tags: ENCODE, SPLIT] @beat-4 — Using multiplicativity and $\tau(p^2)=\tau(p)^2-p^{11}$ compute $\tau(4)$ and $\tau(6)$ from $\tau(2)=-24$, $\tau(3)=252$. *Why:* the Euler product of $L(s,\Delta)$ in use.

## Leaves the reader with
- Terms: analytic conductor, convexity bound, subconvexity, Maass form, Petersson formula, Kuznetsov formula, amplification, spectral large sieve, low-lying zeros.
- Results: convexity from Phragmen-Lindelof; Petersson formula; Rankin-Selberg unfolding; Burgess and DFI as statements; the shape of Nelson's theorem (arXiv:2109.15230).

## Removal test
Without it, readers cannot follow papers on subconvexity, moments or equidistribution of automorphic objects, which make up a large part of recent analytic number theory.

## Builder notes
Iwaniec-Kowalski is the main source; use Iwaniec's two books for the spectral material. S15 is optional here. Pitfall: normalizations of $a(n)$ differ (weight-normalized or arithmetic); fix one.
