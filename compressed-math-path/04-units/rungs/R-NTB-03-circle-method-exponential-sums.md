---
id: R-NTB-03
title: 'The circle method and exponential sums'
kind: field
hours: 24
requires: [R-NTB-01, S22]
destinations: [D-NTB]
moves_used: [SPLIT, LOCALIZE, APPROXIMATE, BOUND, ENCODE]
cast: [circle, roots-of-unity, integers, harmonic-log]
sources: ['Vaughan, The Hardy-Littlewood Method, 2nd ed., Cambridge Tracts in Math. 125, 1997', 'Iwaniec and Kowalski, Analytic Number Theory, AMS Colloquium Publications 53, 2004, ch. 8 and 11', 'Davenport, Analytic Methods for Diophantine Equations and Diophantine Inequalities, 2nd ed., Cambridge 2005', 'Titchmarsh, The Theory of the Riemann Zeta-Function, 2nd ed., Oxford 1986, ch. 5', 'Wooley, The cubic case of the main conjecture in Vinogradov’s mean value theorem, arXiv:1401.3150', 'Bourgain, Demeter and Guth, arXiv:1512.01565']
---
# R-NTB-03 The circle method and exponential sums

## Purpose
The reader can set up the circle method for Waring's problem, bound exponential sums by Weyl differencing and van der Corput, state the Vinogradov mean value theorem with its decoupling proof, and read papers that use these on primes and Diophantine equations.

## Reader arrives knowing
- Fourier series on the circle (characters $e_n$) (T06.06).
- The oscillatory-integral and stationary-phase toolkit (S22).
- Zero-free regions and the Siegel-Walfisz theorem (R-NTB-01).
- Gauss sums and quadratic reciprocity (T10.01).

## Narrative arc
- Hook: to count solutions of $x_1^k+\dots+x_s^k=n$, write the count as an integral over the circle of $f(\alpha)^se(-n\alpha)$, $f(\alpha)=\sum e(\alpha x^k)$. The integral is large near rationals with small denominators and tiny elsewhere.
- Turn: the main term is a product of local densities, one per prime and one for the real place; its vanishing is exactly a local obstruction.
- Payoff: Vinogradov's mean value theorem, proven in 2015, and the three-primes theorem; the same toolkit that appears in the analytic theory of $L$-functions.

## Beats
1. [MOVE:ENCODE] Hardy-Littlewood: the number of representations as an integral over $\mathbb{R}/\mathbb{Z}$ of a product of exponential sums; major and minor arcs; the singular integral. Dirichlet's approximation theorem as the dividing line (L3).
2. [MOVE:SPLIT] The singular series is a product over primes of local densities; positivity from local solubility; Jacobi's formula for four squares reproduced by the method (L2).
3. [MOVE:BOUND] Quadratic Gauss sums exactly (L3); Weyl differencing and Weyl's inequality (L3 for squares, L2 for general $k$); Kloosterman sums and the Weil bound (statement, L2).
4. [MOVE:APPROXIMATE] van der Corput: Kusmin-Landau, the second-derivative test, the $A$ and $B$ processes and exponent pairs (L2); the Weyl bound $\zeta(1/2+it)\ll t^{1/6+\varepsilon}$ as the first non-convex estimate (L2 with the exponent pair).
5. [NEW] The Vinogradov mean value theorem: $J_{s,k}(X)=\int|\sum_{x\le X}e(\alpha_1x+\dots+\alpha_kx^k)|^{2s}d\alpha$ counts solutions to a system; the main conjecture $J_{s,k}\ll X^{s+\varepsilon}+X^{2s-k(k+1)/2+\varepsilon}$; efficient congruencing (Wooley) and decoupling (Bourgain-Demeter-Guth) (L1-L2 on the structure of the proof).
6. [NEW] Vinogradov's three primes theorem: major arcs by Siegel-Walfisz, minor arcs by Vaughan's identity; Helfgott's theorem for all odd $n>5$ (L1 for the status).
7. [NEW] Heath-Brown's delta method and Birch's theorem on forms in many variables; Hasse principle for diagonal forms (L1-L2).
8. [RETURN:circle] The circle again: inverse theorems say that a large exponential sum is near a rational, anticipating the Gowers inverse theorems of R-NTB-05.

## Problems
**P1** [discover · compute · tags: SPLIT, LOCALIZE] @beat-2 — The singular integral for $r_4(n)$ is $\pi^2n$. Compute the density at odd $p$ of solutions to $x^2+y^2+z^2+w^2\equiv n$ and show the product is $8/\pi^2$ for $n=1$; compare $r_4(1)=8$. *Why:* the singular series seen as a product of local factors.
**P2** [forge · prove · tags: BOUND] @beat-3 — For odd $q$ and $\gcd(a,q)=1$ prove $|\sum_{x\bmod q}e(ax^2/q)|^2=q$ for squarefree $q$ by squaring the sum. *Why:* the exact bound that Weyl's inequality approximates.
**P3** [forge · prove · tags: BOUND] @beat-3 — Carry out one Weyl differencing step for $\sum_{n\le N}e(\alpha n^2)$ and bound the resulting geometric sums when $|\alpha-a/q|\le q^{-2}$. *Why:* the engine of every minor arc estimate.
**P4** [forge · prove · tags: APPROXIMATE] @beat-4 — Prove the Kusmin-Landau inequality: if $f'$ is monotone and $\|f'(x)\|\ge\lambda>0$ then $\sum_{a<n\le b}e(f(n))\ll\lambda^{-1}$. *Why:* the first of the van der Corput tests.
**P5** [probe · explain · tags: LOCALIZE] @beat-2 — For sums of three squares show the singular series vanishes for $n=4^a(8b+7)$ and explain why the singular integral does not rescue it. *Why:* a local obstruction is the only way for the method's main term to vanish.
**P6** [wield · estimate · tags: BOUND] @beat-5 — Prove $J_{s,k}(X)\gg X^s+X^{2s-k(k+1)/2}$ by taking diagonal solutions and by Cauchy-Schwarz over the number of possible power sums. *Why:* the two terms of the main conjecture.
**P7** [probe · prove · tags: COMPUTE] @beat-1 — Show that 23 is not a sum of fewer than 9 positive cubes, and generalize to the lower bound $g(k)\ge2^k+\lfloor(3/2)^k\rfloor-2$. *Why:* an elementary lower bound for Waring's problem that the circle method must match.

## Leaves the reader with
- Terms: major arc, minor arc, singular series, singular integral, Weyl sum, exponent pair, Vinogradov mean value, delta method.
- Results: Weyl's inequality; van der Corput's tests; Weyl's $t^{1/6}$ bound; the Vinogradov mean value theorem (decoupling proof, statement); the three primes theorem.

## Removal test
Without it, D-NTB readers cannot read papers on equations in many variables, on prime patterns by exponential sums, or the subconvexity arguments in R-NTB-04.

## Builder notes
Follow Vaughan for beats 1 to 3 and 6 and Titchmarsh ch. 5 for beat 4. For beat 5 read the introductions of arXiv:1401.3150 and arXiv:1512.01565. The trunk's S22 supplies decoupling statements; do not reprove them. Pitfall: the exponent in Weyl's bound depends on $k$; keep the $k=2$ computation explicit.
