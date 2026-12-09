---
id: D-NTB
title: 'Number theory: analytic and additive'
arxiv: math.NT
msc: ['11N', '11L', '11M', '11P', '11J', '11B']
ladder: [R-NTB-01, R-NTB-02, S22, R-NTB-03, R-NTB-04, S32, R-NTB-05, F1, F2]
optional: [S31, S15]
hours: 226
as_of: '2026-12'
---
# D-NTB Number theory: analytic and additive

## Scope
This field uses analysis, probability and combinatorics to count arithmetic objects. Subfields: the distribution of primes and the zeros of $L$-functions; sieve methods and small and large gaps between primes; the circle method and exponential sums (Waring's problem, Goldbach-type problems); the analytic theory of automorphic $L$-functions (subconvexity, moments, nonvanishing); multiplicative functions and their correlations (Chowla and Sarnak conjectures); additive combinatorics and its arithmetic uses (progressions in the primes, sum-product phenomena); Diophantine approximation and transcendence. Neighbors: D-NTA (the algebraic side of $L$-functions), D-CO (additive combinatorics), D-CA (harmonic analysis, restriction and decoupling), D-DS (homogeneous dynamics), D-PR (probabilistic models of primes).

## The ladder
Trunk units a reader must have: T10.01 to T10.07 and T10.11; T06.06 and T06.07 (Fourier analysis); T07.04 (residues); T11.04 (probabilistic method).
1. R-NTB-01 Multiplicative number theory and zeros of $L$-functions (24 h): explicit formula, large sieve, Bombieri-Vinogradov, zero density.
2. R-NTB-02 Sieves and gaps between primes (24 h): Selberg sieve, parity, GPY, Maynard-Tao, Zhang, large gaps.
3. S22 Harmonic analysis: the real-variable toolkit (24 h): oscillatory integrals and stationary phase, maximal functions, interpolation, decoupling statements.
4. R-NTB-03 The circle method and exponential sums (24 h): Hardy-Littlewood, Weyl, van der Corput, Vinogradov mean value.
5. R-NTB-04 Analytic theory of $L$-functions (26 h): convexity, Petersson and Kuznetsov, Rankin-Selberg, subconvexity.
6. S32 Additive combinatorics and higher-order Fourier analysis (20 h): Freiman, Balog-Szemeredi-Gowers, Gowers norms, transference.
7. R-NTB-05 Multiplicative functions, Diophantine approximation and transcendence (24 h): pretentious methods, Chowla, Khintchine and Duffin-Schaeffer, Baker.
8. F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).
Optional: S31 (ergodic theory and homogeneous dynamics, for Ratner-type and metric Diophantine applications) and S15 (automorphic forms, for a fuller treatment of GL_n $L$-functions and for D-NTA overlap).

Total about 226 hours; with the optional rungs about 274.

## Frontier seed
All items were checked on arXiv abstract pages or API records opened in December 2026 unless marked.

### Landmark results
- **Bounded gaps between primes.** Zhang (Annals of Math. 179 (2014) 1121-1174; journal page opened): $\liminf(p_{n+1}-p_n)<7\times10^7$. Maynard (arXiv:1311.4600): bounded gaps with every number $m$ of primes in some bounded interval, and consecutive gaps at most 600; independent work of Tao. Polymath (arXiv:1407.4897): gaps at most 246 unconditionally.
- **Large gaps.** Ford, Green, Konyagin, Maynard and Tao (arXiv:1408.4505) and Maynard (arXiv:1408.5110): improvement over Rankin's lower bound on the largest gap between primes up to $x$ [exact form not opened].
- **Multiplicative functions in short intervals.** Matomaki and Radziwill (arXiv:1501.04585): the Mobius function has cancellation in almost all intervals $[x,x+\psi(x)]$, $\psi\to\infty$ arbitrarily slowly; the Liouville correlation $\lambda(n)\lambda(n+1)$ has mean at most $1-\delta$ in absolute value.
- **Erdos discrepancy.** Tao (arXiv:1509.05363): every $\pm1$ sequence has unbounded discrepancy, using a logarithmically averaged Elliott conjecture; Tao (arXiv:1605.04628) on equivalence of log-averaged Chowla and Sarnak.
- **Duffin-Schaeffer.** Koukoulopoulos and Maynard (arXiv:1907.04593): the Duffin-Schaeffer conjecture is true; also Catlin's conjecture.
- **Large values of Dirichlet polynomials.** Guth and Maynard (arXiv:2405.20552, 2024): $N(\sigma,T)\le T^{30(1-\sigma)/13+o(1)}$ and primes in intervals of length $x^{17/30+o(1)}$. Follow-ups: Tao, Trudgian and Yang (arXiv:2501.16779), new exponent pairs and a public exponent database ANTEDB.
- **Vinogradov mean value theorem.** Wooley for degree 3 (arXiv:1401.3150); Bourgain, Demeter and Guth (arXiv:1512.01565): the main conjecture for degrees above three.
- **Subconvexity.** Nelson (arXiv:2109.15230): a subconvex bound for the standard $L$-function of a cuspidal representation of $GL_n$ over $\mathbb{Q}$ in the $t$-aspect, and in the spectral aspect when parameter growth is uniform.
- **Primes with restricted digits.** Maynard (arXiv:1604.01041): infinitely many primes with any chosen decimal digit missing.
- **Primes in a quadratic form pattern.** Green and Sawhney (arXiv:2410.04189): infinitely many primes $p^2+nq^2$ with $p,q$ prime for $n\equiv0,4\pmod6$, including Friedlander and Iwaniec's Gaussian primes conjecture ($n=4$), using Type I and II sums over $\mathbb{Q}(\sqrt{-n})$ and Gowers norm results.
- **Additive combinatorics bridge.** Kelley and Meka (arXiv:2302.05537): strong bounds for sets with no three-term progression. Green, Tao and Ziegler (arXiv:1009.3998): the inverse theorem for Gowers $U^{s+1}$ norms, used in counting primes in linear patterns.
- **Fields Medal 2026** to Hong Wang for work on harmonic analysis and geometric measure theory including Kakeya in three dimensions, adjacent to the restriction and decoupling tools of S22 (Simons Foundation page).

### Active programs and open problems
- The Riemann hypothesis; the density hypothesis; the Lindelof hypothesis; zero-free regions beyond Vinogradov-Korobov.
- Twin primes and Goldbach; the parity problem; Elliott-Halberstam and its generalizations.
- The Chowla and Sarnak conjectures and the Hardy-Littlewood prime tuples conjecture.
- Subconvexity for $GL_n$ in all aspects; the Ramanujan-Petersson conjecture for $GL_n$.
- Moments of $L$-functions beyond the Keating-Snaith conjectures; Montgomery's pair correlation conjecture.
- The Hasse principle and Manin's conjecture for rational points of bounded height.
- The Littlewood conjecture; transcendence of $\pi+e$.
- Sum-product and additive energy bounds; strong bounds in Szemeredi's theorem for the primes.

### On-ramps
- Montgomery and Vaughan, Multiplicative Number Theory I (Cambridge 2007); Iwaniec and Kowalski, Analytic Number Theory (AMS 2004); Friedlander and Iwaniec, Opera de Cribro (AMS 2010).
- Soundararajan, "Small gaps between prime numbers: the work of Goldston-Pintz-Yildirim," Bull. AMS 44 (2007); Granville, "Primes in intervals of bounded length," Bull. AMS 52 (2015).
- Tao's expository blog posts on Zhang, Maynard, Chowla and entropy decrement (terrytao.wordpress.com) [not opened].
- The exponent database ANTEDB accompanying arXiv:2501.16779.

### Where the field talks
arXiv math.NT (and math.CA, math.CO cross-lists); journals Annals, Inventiones, Acta, Duke, JAMS, Forum of Math Pi and Sigma, Mathematika, Acta Arithmetica; the Analytic Number Theory seminars at Oxford, Stanford, Montreal and Princeton/IAS; Oberwolfach and AIM workshops; problem lists such as Ben Green's 100 open problems [not opened].

## F1 Frontier map: instructions for this field
Search math.NT for the last 24 months, filtered to analytic and additive topics. Cover: zero density and large values after Guth-Maynard (further exponent improvements, ANTEDB updates); primes in sparse sets and short intervals; sieves (bounded gaps, almost-primes, parity-breaking arguments); multiplicative functions (Chowla, Sarnak, Elliott, MRT); subconvexity and moments for $GL_n$; circle method and decoupling applications; additive combinatorics consequences (Kelley-Meka and successors). Recheck all seed items. Tie every technique to R-NTB-01 to R-NTB-05 or S22 and S32 and say when it is beyond the ladder (for example, Nelson's methods and Gowers norm inverse theorems).

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (refresh at build time):
- Maynard, arXiv:1311.4600: reproduce the sieve weights, the ratio of quadratic forms and the bound for the first value of $k$ with bounded gaps.
- Koukoulopoulos and Maynard, arXiv:1907.04593: reproduce the reduction of Duffin-Schaeffer to a combinatorial overlap estimate on a graph.
- Guth and Maynard, arXiv:2405.20552: reproduce one large-value estimate in a range and read the new input.
- Matomaki and Radziwill, arXiv:1501.04585: reproduce the reduction of short-interval averages to large values of Dirichlet polynomials.
Starter exercises:
1. Compute Selberg sieve weights for $k=2,3,4$ and the maximum of the Maynard ratio numerically (known; the data check the reading).
2. Using ANTEDB, trace which exponent pairs and large-value estimates give the zero-density exponent at a chosen $\sigma$; find where Guth-Maynard improves (known for the paper; extending to a different problem such as primes in progressions to large moduli may be open).
3. Test numerically how $\sum_{n\le x}\lambda(n)\lambda(n+h)$ behaves for $h\le20$ (Chowla, open; the experiment is the point).
4. Find the simplest case of the Duffin-Schaeffer theorem in higher dimensions or for restricted denominators and see what survives (some known, some probably known).
5. Variation: change the digit problem to base 3 or to missing two digits and see what fails (known cases and open ones; search before claiming).

## Honest notes
- The ladder gives the statements and first proofs but not the full proofs of Zhang, Matomaki-Radziwill, Guth-Maynard or Nelson. Those take a further year of reading; the unit teaches one key lemma of each.
- The skeleton's S15 (light) is made optional here because it needs S13 and S09, about 50 hours; R-NTB-04 teaches $GL_2$ classically instead. The skeleton's S31 is also optional. The five field-rung topics from the skeleton are kept unchanged; the fifth (multiplicative functions, Diophantine approximation, transcendence) is a wide rung and might be split by a builder.
- Not opened: Ford-Green-Konyagin-Maynard-Tao and Maynard large-gaps abstracts (titles and authors only); Tao's blog posts; Green's problem list. Helfgott's weak Goldbach theorem is mentioned in R-NTB-03 without a source being opened.
- The Fields Medal note is from the Simons Foundation announcement; check the official IMU citation at build time.
