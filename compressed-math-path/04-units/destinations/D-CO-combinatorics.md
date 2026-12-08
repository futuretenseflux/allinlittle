---
id: D-CO
title: 'Combinatorics'
arxiv: math.CO
msc: ['05']
ladder: [S32, S28, R-CO-01, R-CO-02, R-CO-03, R-CO-04, F1, F2]
optional: [S33, S36, S16, R-MG-02]
hours: 190
as_of: '2026-12'
---
# D-CO Combinatorics

## Scope
Combinatorics studies finite structures and the discrete side of infinite ones: graphs, set systems, designs, partitions, permutations, matroids, posets, polytopes and words. It asks how many there are, how large one can be while avoiding a pattern, whether one exists, and what a typical one looks like. In the last fifteen years the field has been reshaped by three things: probabilistic and spectral methods that give existence without construction, algebraic and Hodge-theoretic methods that explain positivity and log-concavity, and a run of old conjectures that fell (Ramsey, Kahn-Kalai, Ringel, Erdos-Faber-Lovasz, the sensitivity conjecture).

Subfields: extremal and probabilistic combinatorics; Ramsey theory; additive combinatorics; graph theory (structural, spectral, topological); design theory; algebraic combinatorics (symmetric functions, Coxeter groups, matroids, polytopes); enumerative and analytic combinatorics. Neighbors: D-NTB (additive combinatorics and sieves), D-CS (algorithms and complexity), D-PR (random graphs and statistical mechanics), D-RT and D-AG (positivity, Schubert calculus, Hodge theory), D-MG (discrete geometry).

## The ladder
Trunk units a reader must have, if the trunk was skipped: T11.01 to T11.05 (the Discrete Book), T06.11 (Markov chains), T05.11 (representations of $S_n$), T06.10 (martingales), T10.11 only if taking R-MG-02.

- S32 Additive combinatorics and higher-order Fourier analysis (20 h): sumsets, Roth to Kelley-Meka, polynomial method; the language of the Marton and 3-progression results.
- S28 Statistical mechanics and random structures (24 h): Gibbs measures, random graphs, percolation; the physics behind sampling and thresholds.
- R-CO-01 Extremal and probabilistic methods II (20 h): regularity, containers, nibble and absorption, spread; Ramsey numbers now.
- R-CO-02 Algebraic combinatorics II (22 h): symmetric functions, Coxeter groups and arrangements, matroids, Lorentzian polynomials and the Hodge theory of matroids.
- R-CO-03 Spectral and structural graph theory; the interlacing method (20 h): Huang's theorem, Ramanujan graphs, Kadison-Singer, graph minors.
- R-CO-04 Enumeration, analytic combinatorics and sampling (20 h): singularity analysis, cluster expansion, mixing, spectral independence.
- F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).

Optional: S33 (expanders, pseudorandomness, PCPs), S36 (quivers, cluster algebras, quantum groups) and S16 (Cohen-Macaulay rings, Stanley-Reisner theory) for the algebraic side; R-MG-02 for discrete geometry, which this destination does not teach as a field rung of its own.

## Frontier seed
All identifiers below were opened on arXiv in December 2026 unless marked.

### Landmark results
- Exponential improvement for diagonal Ramsey: $R(k)\le(4-\varepsilon)^k$, the first exponential gain over Erdos-Szekeres (1935). Campos, Griffiths, Morris, Sahasrabudhe, 2023, arXiv:2303.09521. Simplified and optimized to $3.8^{k+o(1)}$ by Gupta, Ndiaye, Norin, Wei, 2024, arXiv:2407.19026.
- $r(4,t)=\Omega(t^3/\log^4 t)$, matching the upper bound up to $\log^2 t$, settling a conjecture of Erdos. Mattheus and Verstraete, 2023, arXiv:2306.04007. Also $R(3,k)\ge(1/3+o(1))k^2/\log k$, Campos, Jenssen, Michelen, Sahasrabudhe, 2025, arXiv:2505.13371; and a first exponential improvement over Erdos's 1947 lower bound for $r(\ell,C\ell)$, Ma, Shen, Xie, 2025, arXiv:2507.12926.
- Kahn-Kalai conjecture: thresholds are within a logarithmic factor of expectation thresholds. Park and Pham, 2022, arXiv:2203.17207. Sunflower bound of the form $(Cp\log k)^k$: Alweiss, Lovett, Wu, Zhang, 2019, arXiv:1908.08483.
- Three-term progressions with quasi-polynomial-type density bounds, Kelley and Meka, 2023, arXiv:2302.05537. Bounds for Szemeredi's theorem for all $k$, Leng, Sah, Sawhney, 2024, arXiv:2402.17995. Polynomial Freiman-Ruzsa over $\mathbb F_2^n$ (Marton's conjecture), Gowers, Green, Manners, Tao, 2023, arXiv:2311.05762. Cap sets via the polynomial method, Ellenberg and Gijswijt, 2016, arXiv:1605.09223.
- Hodge theory for combinatorial geometries, proving Rota's log-concavity conjecture, Adiprasito, Huh, Katz, 2015, arXiv:1511.02888; Lorentzian polynomials, Branden and Huh, 2019, arXiv:1902.03719.
- Sensitivity conjecture, Huang, 2019, arXiv:1907.00847. Kadison-Singer and bipartite Ramanujan graphs by interlacing, Marcus, Spielman, Srivastava, arXiv:1306.3969 (Kadison-Singer).
- Designs and decompositions: existence of designs, Keevash, 2014, arXiv:1401.3665; high-girth Steiner triple systems, Kwan, Sah, Sawhney, Simkin, 2022, arXiv:2201.04554; Ringel's conjecture, Montgomery, Pokrovskiy, Sudakov, 2020, arXiv:2001.02665; Erdos-Faber-Lovasz for large $n$, Kang, Kelly, Kuhn, Methuku, Osthus, 2021, arXiv:2101.04698.
- Union-closed sets: a constant fraction, Gilmer, 2022, arXiv:2211.09055.
- Spectral independence and rapid mixing for the hard-core model up to the uniqueness threshold, Anari, Liu, Oveis Gharan, 2020, arXiv:2001.00303. Shayan Oveis Gharan received the 2026 Abacus Medal of the IMU (Simons Foundation report on ICM 2026). June Huh received the 2022 Fields Medal for the Hodge-theoretic work [from memory].

### Active programs and open problems
- Diagonal Ramsey: the base lies between $\sqrt2$ and about $3.8$. [status as of the papers above]
- The sunflower conjecture (bounds of the form $C_p^k$) and the union-closed sets conjecture at one half. [not re-checked]
- Polynomial Freiman-Ruzsa over the integers and the Erdos-Hajnal conjecture. [not re-checked]
- Hadwiger's conjecture beyond six colors. [not re-checked]
- Kazhdan-Lusztig and Chow-ring methods for matroids; Rota's basis conjecture. [not re-checked]
- Mixing thresholds for colorings and the Potts model; sampling from log-concave and Lorentzian distributions.
- Existence of designs with prescribed structure (high-girth, resolvable, large girth Latin squares).
- The Erdos problems collection and the Open Problem Garden list many more: both [links not opened].

### On-ramps
- Alon and Spencer, The Probabilistic Method, 4th ed. (Wiley 2016); Zhao, Graph Theory and Additive Combinatorics (Cambridge 2023).
- Conlon, Fox, Sudakov, Recent developments in graph Ramsey theory, Surveys in Combinatorics 2015.
- Balogh, Morris, Samotij, The method of hypergraph containers, Proc. ICM 2018.
- Stanley, Enumerative Combinatorics, vols. 1 and 2 (Cambridge); Bjorner and Brenti, Combinatorics of Coxeter Groups (Springer GTM 231).
- Huh, Combinatorics and Hodge theory, Proc. ICM 2022 [from memory]. Flajolet and Sedgewick, Analytic Combinatorics (Cambridge 2009).
- Tao and Vu, Additive Combinatorics (Cambridge 2006).

### Where the field talks
arXiv math.CO (with math.PR, math.NT, cs.DM cross-lists). Journals: Combinatorica, Journal of Combinatorial Theory A and B, Combinatorics Probability and Computing, Random Structures and Algorithms, Advances in Combinatorics, Forum of Mathematics Pi and Sigma, Annals of Mathematics for the largest results. Meetings: British Combinatorial Conference, Eurocomb, SIAM Discrete Mathematics, Random Structures and Algorithms conference, FPSAC (algebraic), Oberwolfach combinatorics workshops.

## F1 Frontier map: instructions for this field
Search the arXiv math.CO listing for the last 24 months and the ICM 2026 combinatorics proceedings and section programme, together with Bourbaki seminars on combinatorial topics. Select six to ten threads from: Ramsey theory (diagonal, off-diagonal, hypergraph); thresholds and spread; additive combinatorics and Freiman-type theorems; designs and absorption; matroids and Lorentzian polynomials; spectral and polynomial methods; sampling and spectral independence; structural graph theory (minors, chi-boundedness, Erdos-Hajnal); the union-closed and sunflower problems. For each: the question, current best bounds, the two or three defining papers, the technique and what is open. Re-verify every number in the seed: bounds in Ramsey and Szemeredi-type results change often. Tie each technique to a rung.

## F2 Apprenticeship: candidate papers and starter questions
Papers, chosen for being short and rewarding line by line:
- Huang, arXiv:1907.00847: reproduce the signed cube matrix and the interlacing step; compute for $n=2,3,4$.
- Ellenberg and Gijswijt, arXiv:1605.09223: reproduce the slice bound; count the monomials for small $n$ by computer.
- Park and Pham, arXiv:2203.17207: reproduce the main lemma; test on perfect matchings of $K_{2n}$.
- Alweiss, Lovett, Wu, Zhang, arXiv:1908.08483: reproduce the spread-set argument in the simplest case.
- Gilmer, arXiv:2211.09055: reproduce the entropy argument and the constant.

Starter exercises (status unchecked unless stated; search before claiming novelty):
1. Compute $p_c$ and the expectation threshold for an explicit family such as spanning trees of the cube $Q_n$ (probably known).
2. Run Huang's method on other Cayley graphs of $\mathbb F_2^n$: which admit signings with controlled spectra? (probably known in part)
3. Explore Gilmer's method with other distributions on the family and see what constant a numerical optimization gives (known; several improvements exist).
4. For small matroids, enumerate real-rootedness versus Lorentzian-ness of basis generating polynomials; find examples separating them.
5. Variation of the hard-core mixing: test spectral independence numerically on bounded-degree random regular graphs near the uniqueness threshold.

## Honest notes
- Not reached in 190 hours: the machinery of the proof of the exponential Ramsey bound beyond its architecture, the full Kelley-Meka and Leng-Sah-Sawhney arguments, the proof of the existence of designs, the Kazhdan-Lusztig theory of matroids, Robertson-Seymour theory, probabilistic combinatorics on hypergraphs in depth, and extremal combinatorics of posets.
- The skeleton listed a field rung on discrete and high-dimensional convex geometry. Research shows the discrete geometry on-ramp is nearly disjoint from the combinatorial one and belongs to D-MG, so it is offered as optional R-MG-02. The skeleton's "statistical-physics methods" topic is folded into S28 and R-CO-04, because S28 already teaches Gibbs measures and percolation.
- Not verified: the Erdos Problems site and Open Problem Garden links; the Huh Fields Medal 2022 and ICM 2022 article citation (from memory); precise constants in the Kelley-Meka, Leng-Sah-Sawhney, sunflower and Marton results; later improvements to the union-closed constant.
- Combinatorics moves fast: expect the seed to be partly stale within a year.
