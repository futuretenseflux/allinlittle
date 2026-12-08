---
id: R-NTB-02
title: 'Sieves and gaps between primes'
kind: field
hours: 24
requires: [R-NTB-01, T11.04, T10.07]
destinations: [D-NTB]
moves_used: [EXTREMIZE, DOUBLE-COUNT, RANDOMIZE, OBSTRUCT, BOUND]
cast: [integers, harmonic-log, roots-of-unity]
sources: ['Friedlander and Iwaniec, Opera de Cribro, AMS Colloquium Publications 57, 2010', 'Soundararajan, Small gaps between prime numbers: the work of Goldston-Pintz-Yildirim, Bull. AMS 44 (2007) 1-18', 'Granville, Primes in intervals of bounded length, Bull. AMS 52 (2015) 171-222', 'Zhang, Bounded gaps between primes, Annals of Math. 179 (2014) 1121-1174', 'Maynard, Small gaps between primes, arXiv:1311.4600', 'D. H. J. Polymath, Variants of the Selberg sieve, and bounded intervals containing many primes, arXiv:1407.4897', 'Maynard, Large gaps between primes, arXiv:1408.5110; Ford, Green, Konyagin, Maynard and Tao, arXiv:1408.4505']
---
# R-NTB-02 Sieves and gaps between primes

## Purpose
The reader can run the Selberg sieve, explain the parity problem, and follow the line from Goldston-Pintz-Yildirim through Zhang and Maynard-Tao to bounded gaps, and the opposite problem of large gaps.

## Reader arrives knowing
- Zero-free regions, the large sieve and Bombieri-Vinogradov as statements and uses (R-NTB-01).
- Linearity of expectation and the probabilistic method (T11.04).
- Euler products, Chebyshev's estimates and Mertens-type sums (T10.07).

## Narrative arc
- Hook: do primes come in packs? Twin primes would say infinitely often at distance 2. Nobody can show that. Yet in 2013 someone showed some fixed distance occurs infinitely often.
- Turn: a sieve cannot detect primes (the parity problem), but it can detect numbers with few prime factors. If many of the numbers $n+h_i$ must be almost-primes at once, one of them is prime.
- Payoff: weights built by an optimization problem that are good enough to push the argument through, and the equally recent theorem that gaps can also be very large.

## Beats
1. [MOVE:DOUBLE-COUNT] Legendre sieve by inclusion-exclusion; Brun's pure sieve and the fundamental lemma (L2); the convergence of $\sum1/p$ over twin primes (L2).
2. [MOVE:EXTREMIZE] Selberg's $\Lambda^2$ sieve: choose weights $\lambda_d$ to minimize the quadratic form $\sum\lambda_d\lambda_e/[d,e]$ subject to $\lambda_1=1$; diagonalize; the minimum is $\bigl(\sum_{k\le z}\mu^2(k)/\varphi(k)\bigr)^{-1}$ (L3). The Brun-Titchmarsh inequality (L2).
3. [MOVE:OBSTRUCT] The parity problem: why sifting cannot separate integers with an even number of prime factors from those with an odd number; Selberg's example. Chen's theorem $p+2=P_2$ (L1) and Friedlander-Iwaniec (L1).
4. [NEW] Type I and Type II sums and bilinear forms; Vaughan's identity and the Heath-Brown identity; Vinogradov's method for primes in progressions and the ternary Goldbach theorem (L2 on outline).
5. [NEW] Goldston-Pintz-Yildirim: weights $\bigl(\sum_{d\mid P(n)}\lambda_d\bigr)^2$ for an admissible tuple $\{h_1,\dots,h_k\}$; bounded gaps under the Elliott-Halberstam conjecture, and $\liminf(p_{n+1}-p_n)/\log p_n=0$ unconditionally (L2).
6. [MOVE:RANDOMIZE] Maynard-Tao: multidimensional weights $\lambda_{d_1,\dots,d_k}$ chosen to maximize a ratio of quadratic forms; if the weighted average count of primes among $n+h_i$ exceeds $m$, some $n$ has $m+1$ primes (averaging, L3); bounded gaps from Bombieri-Vinogradov alone, and for any $m$ bounded intervals with $m$ primes. Polymath8b optimization (L1).
7. [NEW] Zhang's theorem: Bombieri-Vinogradov beyond level $1/2$ for smooth moduli by Kloosterman sum and Weil-type bounds; the bound $7\times10^7$ (L1 on architecture).
8. [NEW] Large gaps: Rankin's construction; Ford-Green-Konyagin-Maynard-Tao and Maynard (arXiv:1408.4505 and 1408.5110); the long-standing Erdos question on gaps (L1-L2).

## Problems
**P1** [discover · compute · tags: DOUBLE-COUNT] @beat-1 — Evaluate by inclusion-exclusion the number of $n\le1000$ divisible by none of 2, 3, 5, 7. Compare with $1000\prod(1-1/p)$ and explain the size of the discrepancy. *Why:* the error term that stops the Legendre sieve at small $z$.
**P2** [forge · prove · tags: EXTREMIZE] @beat-2 — Using $1/[d,e]=(de)^{-1}\sum_{k\mid d,e}\varphi(k)$, diagonalize the quadratic form and find the minimum under $\lambda_1=1$ for $d,e\le z$. *Why:* the central optimization of the sieve, with an exact answer.
**P3** [wield · estimate · tags: BOUND] @beat-2 — From problem P2 with sifting range $z=y^{1/2-\varepsilon}$ show the number of primes in $(x,x+y]$ is at most $(2+o(1))y/\log y$. *Why:* Brun-Titchmarsh from the sieve.
**P4** [probe · explain · tags: OBSTRUCT] @beat-3 — Using the Liouville function $\lambda$, explain why sieve weights cannot tell primes from products of two primes: $\sum_{n\le x,\,d\mid n}\lambda(n)$ is tiny for small $d$. *Why:* the parity barrier, seen as a calculation.
**P5** [wield · construct · tags: COMPUTE] @beat-5 — Find an admissible 6-tuple of diameter at most 16 and check admissibility prime by prime; explain why only primes up to $k$ need checking. *Why:* admissibility is the one hypothesis the sieve needs.
**P6** [forge · prove · tags: RANDOMIZE] @beat-6 — Suppose $w_n\ge0$ and $\sum_nw_n\bigl(\#\{i\le k:n+h_i\text{ prime}\}-m\bigr)>0$. Show some $n$ with $w_n>0$ has at least $m+1$ primes among its shifts. *Why:* the pigeonhole step that turns a good average into a prime pattern.

## Leaves the reader with
- Terms: sieve weights, level of distribution, parity problem, admissible tuple, Type I and II sums, bilinear form, almost prime.
- Results: Selberg sieve minimum; Brun-Titchmarsh; the Maynard-Tao theorem that for each $m$ some bounded interval contains $m$ primes infinitely often; Zhang's $7\times10^7$; large gaps exceed $\log x$ by an unbounded factor.

## Removal test
Without it, D-NTB readers cannot read any paper using sieve weights, level-of-distribution arguments or Type I and II estimates, including most work on primes in sparse sets.

## Builder notes
Use Soundararajan's survey, then Maynard's paper arXiv:1311.4600. The best unconditional gap bound is a Polymath8b figure (246, verified in the abstract of arXiv:1407.4897); check at build time for improvements. Pitfall: do not claim $\liminf(p_{n+1}-p_n)=2$; say that twin primes remain open.
