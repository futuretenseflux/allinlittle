---
id: R-NTB-05
title: 'Multiplicative functions, Diophantine approximation and transcendence'
kind: field
hours: 24
requires: [R-NTB-01, R-NTB-02, S32, S22]
destinations: [D-NTB]
moves_used: [BOUND, TRANSLATE, RANDOMIZE, APPROXIMATE, SPLIT]
cast: [maps-of-circle, cantor-set, zeta, integers]
sources: ['Tenenbaum, Introduction to Analytic and Probabilistic Number Theory, 3rd ed., GSM 163, AMS 2015', 'Harman, Metric Number Theory, Oxford 1998', 'Baker, Transcendental Number Theory, Cambridge 1975', 'Matomaki and Radziwill, Multiplicative functions in short intervals, arXiv:1501.04585', 'Tao, Equivalence of the logarithmically averaged Chowla and Sarnak conjectures, arXiv:1605.04628; The Erdos discrepancy problem, arXiv:1509.05363', 'Koukoulopoulos and Maynard, On the Duffin-Schaeffer conjecture, arXiv:1907.04593', 'Green and Sawhney, Primes of the form p^2+nq^2, arXiv:2410.04189']
---
# R-NTB-05 Multiplicative functions, Diophantine approximation and transcendence

## Purpose
The reader meets the mean value theory of multiplicative functions, the Chowla and Sarnak conjectures and what is known, the metric theory of Diophantine approximation, and transcendence methods. It reaches several recent landmarks that the earlier rungs do not.

## Reader arrives knowing
- Zero-free regions, large sieve and Bombieri-Vinogradov (R-NTB-01); sieve weights and Type I and II sums (R-NTB-02).
- Additive combinatorics basics: Fourier analysis on $\mathbb{Z}/N$, sumsets, Gowers norms as statements (S32).
- Maximal functions, Littlewood-Paley and singular integrals as tools (S22).
- Continued fractions, Liouville numbers, Dirichlet's approximation theorem (T10.01).

## Narrative arc
- Hook: the Liouville function $\lambda(n)=(-1)^{\Omega(n)}$ should look like a random sign. Chowla predicts that $\lambda(n)\lambda(n+1)$ averages to zero. Nobody has proved it, but there are proofs about averages over almost all short intervals and over logarithmic averages.
- Turn: a multiplicative function either correlates with a character times a power $n^{it}$ ("pretends") or has mean zero; the same dichotomy governs primes and Diophantine questions.
- Payoff: Matomaki-Radziwill, Tao on the Erdos discrepancy problem, the Duffin-Schaeffer theorem, and the result that primes $p^2+nq^2$ are infinite in number.

## Beats
1. [MOVE:BOUND] Mean values of multiplicative functions $|f|\le1$; Turan-Kubilius by a second-moment computation (L3); Erdos-Wintner (L2); Halasz-Delange (statement) and the distance $\mathbb{D}(f,g;x)^2=\sum_{p\le x}(1-\operatorname{Re}f(p)\bar g(p))/p$; pretentious multiplicative functions (L2).
2. [NEW] Short intervals: Matomaki-Radziwill, averages of multiplicative functions over $[x,x+h]$ for almost all $x$ with $h\to\infty$ slowly; the proof idea via large values of Dirichlet polynomials (L1).
3. [MOVE:TRANSLATE] Chowla and Sarnak conjectures, Tao's equivalence for logarithmic averages, entropy decrement, and the Erdos discrepancy theorem (L1 on proofs, L2 on statements).
4. [MOVE:SPLIT] Fourier uniformity and Gowers norms: $\|f\|_{U^2}^4=\sum_\xi|\hat f(\xi)|^4$ (L3); the inverse theorem of Green-Tao-Ziegler as a statement (L1); primes in arithmetic progressions and transference (statement); Green-Sawhney (L1).
5. [MOVE:RANDOMIZE] Metric Diophantine approximation: Borel-Cantelli, Khintchine's theorem, the Duffin-Schaeffer conjecture and the Koukoulopoulos-Maynard theorem (L2 on statement, L1 on proof); Jarnik-Besicovitch and Hausdorff dimension (L2).
6. [NEW] Dynamics enters: badly approximable numbers, the Littlewood conjecture and flows on $SL_2(\mathbb{R})/SL_2(\mathbb{Z})$ (L1; S31 is the optional prerequisite).
7. [MOVE:APPROXIMATE] Transcendence: Liouville, Hermite-Lindemann, Gelfond-Schneider (L2); Baker's theorem on linear forms in logarithms and its effective consequences for Diophantine equations (L2 on statements); Roth and the Schmidt subspace theorem (L1).
8. [RETURN:irrational] The irrationality of $\zeta(3)$ (Apery) and what the methods share with Roth and Baker (L1).

## Problems
**P1** [forge · prove · tags: BOUND, DOUBLE-COUNT] @beat-1 — Prove the Turan-Kubilius inequality $\sum_{n\le x}(\omega(n)-\log\log x)^2\ll x\log\log x$ by expanding the square over primes. *Why:* the first probabilistic statement about prime factors.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Compute the mean value $\prod_p(1-1/p)\bigl(1+\sum_kf(p^k)p^{-k}\bigr)$ for $f=\mu^2$ and for the function that is $1$ except $f(2^k)=0$ for $k\ge1$. *Why:* what the answer is when the function pretends to be 1.
**P3** [forge · prove · tags: RANDOMIZE] @beat-5 — If $\sum\psi(q)<\infty$, prove by Borel-Cantelli that almost every $\alpha$ has only finitely many $q$ with $\|q\alpha\|<\psi(q)$. *Why:* the convergence half of Khintchine.
**P4** [forge · prove · tags: RANDOMIZE] @beat-5 — Show the set of $\alpha\in[0,1)$ with $|\alpha-a/q|<\psi(q)/q$ for some reduced $a/q$ has measure at most $2\varphi(q)\psi(q)/q$. For monotone $\psi$ show $\sum\psi(q)\varphi(q)/q$ and $\sum\psi(q)$ diverge together. *Why:* the correction that makes the Duffin-Schaeffer conjecture the right statement.
**P5** [wield · prove · tags: APPROXIMATE] @beat-7 — Assume $|x\log2-y\log3|>\max(x,y)^{-C}$ for $\max(x,y)\ge2$. Deduce $|2^x-3^y|\gg2^x/x^{C'}$ and explain why $2^x-3^y=n$ has finitely many solutions. *Why:* how Baker's theorem yields effective finiteness.
**P6** [probe · critique · tags: RANDOMIZE] @beat-3 — A student says Chowla's conjecture implies the twin prime conjecture because $\lambda(n)\lambda(n+2)$ averages to zero. Find the gap. *Why:* the parity problem again; sign correlations are not prime correlations.
**P7** [forge · prove · tags: SPLIT, DUALIZE] @beat-4 — For $f\colon\mathbb{Z}/N\to\mathbb{C}$ prove $\|f\|_{U^2}^4=\sum_\xi|\hat f(\xi)|^4$ and deduce that $U^2$-uniform functions have small Fourier coefficients. *Why:* the level at which Gowers norms are Fourier analysis.

## Leaves the reader with
- Terms: pretentious function, distance $\mathbb{D}$, Chowla and Sarnak conjectures, Gowers norm, Khintchine, Duffin-Schaeffer, Hausdorff dimension of a limit set, linear form in logarithms.
- Results: Turan-Kubilius; Khintchine (monotone case) and Duffin-Schaeffer as a theorem; Matomaki-Radziwill as a statement; Baker's theorem as a statement and the finiteness it yields.

## Removal test
Without it, D-NTB readers cannot read papers on multiplicative function correlations, metric Diophantine approximation or transcendence, a third of the field's recent landmarks.

## Builder notes
Use Tenenbaum for beat 1 and Harman for beat 5. The papers in beats 2 to 5 have long proofs; the unit teaches statements and one key lemma each. S31 is optional for beat 6. Pitfall: logarithmic and ordinary averages are different hypotheses; keep them apart.
