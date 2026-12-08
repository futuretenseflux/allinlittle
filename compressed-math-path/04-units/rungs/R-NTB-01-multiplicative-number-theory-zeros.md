---
id: R-NTB-01
title: 'Multiplicative number theory and zeros of L-functions'
kind: field
hours: 24
requires: [T10.07, T07.04, T06.07]
destinations: [D-NTB]
moves_used: [ENCODE, BOUND, DUALIZE, APPROXIMATE, LOCALIZE]
cast: [zeta, harmonic-log, roots-of-unity, integers]
sources: ['Montgomery and Vaughan, Multiplicative Number Theory I: Classical Theory, Cambridge 2007', 'Davenport, Multiplicative Number Theory, 3rd ed., GTM 74, Springer 2000', 'Iwaniec and Kowalski, Analytic Number Theory, AMS Colloquium Publications 53, 2004, ch. 5, 10 and 11', 'Guth and Maynard, New large value estimates for Dirichlet polynomials, arXiv:2405.20552', 'Tao, Trudgian and Yang, New exponent pairs, zero density estimates, and zero additive energy estimates, arXiv:2501.16779']
---
# R-NTB-01 Multiplicative number theory and zeros of L-functions

## Purpose
The reader can turn a statement about primes into a statement about zeros, prove zero-free regions and the large sieve, state Bombieri-Vinogradov and zero-density estimates, and read the 2024 improvement of Guth and Maynard. It is the base for all the other analytic rungs.

## Reader arrives knowing
- Dirichlet series, Euler products, Dirichlet characters and $L$-functions, the zeta function with its continuation and functional equation, the prime number theorem by Newman's argument (T10.07).
- Contour integration, residues and the argument principle (T07.04).
- Fourier analysis on the circle and the line, Plancherel (T06.07).

## Narrative arc
- Hook: the prime number theorem says $\psi(x)\sim x$. Its error term is, to the letter, a sum over the zeros of $\zeta$. What we can say about primes is what we can say about where the zeros are not.
- Turn: we cannot yet locate the zeros as the Riemann hypothesis predicts. But we can count how many are far from the line, and in averages over moduli that is enough.
- Payoff: Bombieri-Vinogradov (the Riemann hypothesis on average) and zero-density estimates, with the 2024 result that moved a fifty-year-old exponent.

## Beats
1. [NEW] Perron's formula and the explicit formula $\psi(x)=x-\sum_\rho x^\rho/\rho-\log2\pi-\tfrac12\log(1-x^{-2})$; the Hadamard product (L2); the zero-free region from the 3-4-1 inequality (L3) and the Vinogradov-Korobov region (statement). The Riemann hypothesis gives $\psi(x)=x+O(x^{1/2}\log^2x)$ (L3).
2. [MOVE:ENCODE] Primitive characters; $L(s,\chi)$ and the explicit formula for $\psi(x;q,a)$ (the zeros of all $L(s,\chi)$ package the primes in a progression); the exceptional zero and Siegel's theorem (L2); the Siegel-Walfisz theorem (L2).
3. [MOVE:DUALIZE] The large sieve inequality $\sum_{q\le Q}\sum^*_{a\bmod q}\left|\sum_{n\le N}a_ne(an/q)\right|^2\le(N+Q^2)\|a\|_2^2$; proof by duality and the Gallagher inequality (L3 up to constants).
4. [NEW] Bombieri-Vinogradov: for any $A$, $\sum_{q\le x^{1/2}/\log^Bx}\max_a|\psi(x;q,a)-x/\varphi(q)|\ll x/\log^Ax$; the proof by Vaughan's identity and the large sieve (L2); the Elliott-Halberstam conjecture.
5. [MOVE:BOUND] Zero-density estimates $N(\sigma,T)$, the number of zeros with real part at least $\sigma$ and height at most $T$; Ingham and Huxley ($12/5$); the density hypothesis $N\ll T^{2(1-\sigma)+\varepsilon}$; consequences for primes in short intervals; Guth-Maynard $N(\sigma,T)\le T^{30(1-\sigma)/13+o(1)}$ and the ensuing interval length $x^{17/30+o(1)}$ (L1).
6. [NEW] Moments of zeta: $\int_0^T|\zeta(\tfrac12+it)|^{2k}dt$; the fourth moment (L2); Harper's conditional sharp upper bound (L1); the random-matrix prediction (L1).
7. [NEW] The Lindelof hypothesis and its consequences; convexity and the Weyl exponent as a preview of R-NTB-03 and R-NTB-04.

## Problems
**P1** [discover · compute · tags: COMPUTE, ENCODE] @beat-1 — Compute $\psi(100)$ directly. Using the first ten zeros (imaginary parts $14.13$, $21.02$, $25.01$, $30.42$, $32.94$, $37.59$, $40.92$, $43.33$, $48.01$, $49.77$) compute $2\operatorname{Re}\sum x^\rho/\rho$ at $x=100$ and compare with $\psi(100)-100$. *Why:* the explicit formula is believed when it is seen.
**P2** [forge · prove · tags: BOUND] @beat-1 — From $3+4\cos\theta+\cos2\theta\ge0$ prove $\zeta(1+it)\ne0$. *Why:* the first zero-free region, by a positive quantity.
**P3** [forge · prove · tags: DUALIZE, BOUND] @beat-3 — Prove Gallagher's inequality $|f(\alpha)|^2\le\delta^{-1}\int_{\alpha-\delta/2}^{\alpha+\delta/2}|f|^2+\int|ff'|$ and deduce the large sieve for $\delta$-spaced points with constant $\delta^{-1}+2\pi N$. *Why:* the large sieve in its simplest rigorous form.
**P4** [wield · compute · tags: COMPUTE] @beat-5 — If $N(\sigma,T)\ll T^{A(1-\sigma)+\varepsilon}$ holds for all $\sigma\in[\tfrac12,1]$, the standard argument gives primes in intervals of length $x^\theta$ for $\theta>1-1/A$. Check $A=12/5$ gives $7/12$ and $A=30/13$ gives $17/30$. *Why:* it ties the zero-density exponent to the prime result.
**P5** [probe · counterexample · tags: BOUND] @beat-4 — Show no statement like Bombieri-Vinogradov can hold with moduli up to $q\le x$: take $a=1$ and look at $\pi(x;q,1)$ for $q$ near $x$. *Why:* the level of distribution has a real ceiling.
**P6** [wield · estimate · tags: BOUND] @beat-6 — Using the mean value theorem $\int_0^T|\sum a_nn^{-it}|^2=\sum|a_n|^2(T+O(n))$ and a length-$\sqrt{T}$ approximation to $\zeta$, derive $\int_0^T|\zeta(\tfrac12+it)|^2dt\ll T\log T$. *Why:* the second moment, and the template for the large value estimates.

## Leaves the reader with
- Terms: explicit formula, zero-free region, exceptional zero, large sieve, level of distribution, zero-density estimate, density hypothesis, Lindelof hypothesis.
- Results: $\psi(x)-x$ is a sum over zeros; the large sieve (duality plus Gallagher); Bombieri-Vinogradov; $N(\sigma,T)\le T^{30(1-\sigma)/13+o(1)}$ (Guth-Maynard); the second moment of zeta.

## Removal test
Without it, no D-NTB reader can read an analytic paper on primes: the explicit formula, the large sieve and Bombieri-Vinogradov are the standing tools of R-NTB-02 to R-NTB-05.

## Builder notes
Follow Montgomery-Vaughan for beats 1 to 4 and Iwaniec-Kowalski ch. 10 for zero density. For beat 5 read the abstract and introduction of arXiv:2405.20552 and the exponent tables in arXiv:2501.16779. Check the best known density exponents at build time; this is a moving target. Pitfall: define $\psi$ with the Chebyshev convention and keep it.
