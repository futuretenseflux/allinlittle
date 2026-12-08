---
id: D-PR
title: 'Probability'
arxiv: math.PR
msc: ['60']
ladder: [S27, S28, S29, R-PR-01, R-PR-03, R-PR-02, R-PR-04, R-PR-05, F1, F2]
optional: [S31, S34, S22, S25]
hours: 250
as_of: '2026-12'
---
# D-PR Probability

## Scope
Probability studies random objects with many degrees of freedom, and the laws that emerge when their size grows: random matrices and their eigenvalues, random walks and random surfaces, growth and interface models, interacting particle systems, random graphs, Markov chains and their approach to equilibrium, and equations driven by noise. Much of the current field asks one question in several forms: which large-scale behavior is universal, and which models can be solved exactly enough to prove it. Neighbors: D-MP (statistical and quantum field theory), D-AP (stochastic and kinetic PDE), D-CO (random graphs, thresholds), D-ST and D-ML (high-dimensional probability), D-DS (ergodic theory), D-CV and D-DG (random geometry, conformal invariance).

## The ladder
A reader should arrive with the trunk through Book 6 (T06.09 to T06.12 are the real prerequisites), T07.05 for conformal maps and T09.05 to T09.07 for PDE.
- S27 Stochastic analysis (24 h): stochastic integration, SDEs, martingale problems, generators; the language of everything below.
- S28 Statistical mechanics and random structures (24 h): Gibbs measures, Ising, percolation, random graphs, Wigner's law and SLE stated; the map of the field.
- S29 High-dimensional probability (22 h): concentration, chaining, random matrix bounds; the non-asymptotic toolkit.
- R-PR-01 Random matrices and universality (22 h): semicircle law, GUE exactly, local laws, Dyson Brownian motion.
- R-PR-03 Integrable probability and KPZ universality (22 h): TASEP, last passage, RSK, Airy processes, directed landscape. Uses R-PR-01.
- R-PR-02 Gaussian free field, SLE and Liouville quantum gravity (26 h): conformally invariant models and random surfaces.
- R-PR-04 Mixing times, interacting particle systems and sharp thresholds (22 h): cutoff, duality, hydrodynamic limits, percolation sharpness.
- R-PR-05 Singular SPDEs and regularity structures (24 h): rough paths, paracontrolled calculus, regularity structures.
- F1 Frontier map (20 h) and F2 Apprenticeship (40 h).
Optional: S31 (ergodic theory, for dynamics of particle systems and for stationary measures), S34 (optimal transport, for Ricci curvature of Markov chains and gradient flows), S22 (harmonic analysis, for Besov spaces in R-PR-05), S25 (operator algebras, for free probability).
The field rungs are ordered to put integrable models before the conformal ones; the five are largely independent and a reader may reorder them after R-PR-01 as interest dictates.

## Frontier seed
All identifiers below were opened (arXiv listing or journal page) in December 2026 unless marked.

### Landmark results
1. Regularity structures. Hairer built a theory that gives meaning and solutions to subcritical singular stochastic PDEs, including KPZ and the dynamical $\Phi^4_3$ model: A theory of regularity structures, arXiv:1303.5113 (2013). The paracontrolled alternative is Gubinelli-Imkeller-Perkowski, arXiv:1210.2684.
2. The Brownian map as a quantum surface. Miller and Sheffield identified the $\sqrt{8/3}$-Liouville quantum gravity sphere with Le Gall and Miermont's Brownian map: arXiv:1507.00719 and arXiv:1605.03563 (2015-16); the uniqueness of the Brownian map is Le Gall, arXiv:1105.4842 (Ann. Probab. 2013).
3. The Liouville metric for all $\gamma$. Ding-Dubedat-Dunlap-Falconet proved tightness (arXiv:1904.08021) and Gwynne-Miller proved existence and uniqueness of the $\gamma$-LQG metric for $\gamma\in(0,2)$ (arXiv:1905.00383), 2019.
4. Liouville conformal field theory. Kupiainen-Rhodes-Vargas proved the DOZZ formula for the three-point function (arXiv:1707.08785, 2017) and, with Guillarmou, the conformal bootstrap (arXiv:2005.11530, 2020).
5. KPZ fixed point and directed landscape. Matetski-Quastel-Remenik constructed the KPZ fixed point from TASEP (arXiv:1701.00018, Acta Math. 227, 2021); Dauvergne-Ortmann-Virag constructed the directed landscape (arXiv:1812.00309, Acta Math. 229, 2022); Dauvergne-Virag proved the longest increasing subsequence of a uniform permutation converges to it (arXiv:2104.08210).
6. Triviality in four dimensions. Aizenman and Duminil-Copin proved that the scaling limits of critical 4D Ising and $\varphi^4_4$ are Gaussian (arXiv:1912.07973, Ann. of Math. 194, 2021).
7. Rotational invariance. Duminil-Copin, Kozlowski, Krachun, Manolescu and Oulamara proved that critical random-cluster models with $1\le q\le4$ on the square lattice are rotationally invariant at large scales, including percolation (arXiv:2012.11672, 2020).
8. Satisfiability threshold. Ding-Sly-Sun proved the threshold of random $k$-SAT for large $k$, matching the one-step replica-symmetry-breaking prediction (arXiv:1411.0650, 2014).
9. Locality of percolation thresholds. Easo and Hutchcroft proved Schramm's locality conjecture: $p_c$ is continuous on infinite vertex-transitive graphs (arXiv:2310.10983, 2023). Diskin-Easo-Radhakrishnan-Sudakov-Tassion proved sharpness of the supercritical phase on every transitive graph (arXiv:2603.03257, 2026).
10. Band matrices. Yau and Yin proved bulk delocalization, quantum unique ergodicity and GUE statistics for one-dimensional random band matrices of width $W>N^{1/2+c}$ (arXiv:2501.01718, 2025).
11. Thresholds and cutoff. Park-Pham proved the Kahn-Kalai conjecture (arXiv:2203.17207, 2022); Salez proved cutoff for non-negatively curved Markov chains (arXiv:2102.05597, 2021).
12. Hilbert's sixth problem. Deng-Hani-Ma derived the Boltzmann equation from hard-sphere dynamics for as long as its solution exists (arXiv:2408.07818, 2024); Deng received a 2026 Fields Medal (Simons Foundation announcement, 23 July 2026).

### Active programs and open problems
- Conformal invariance and CLE for all critical random-cluster models with $q\in(1,4]$, beyond rotational invariance (item 7); full convergence statements for $q\ne2$ [status from memory, unverified].
- Convergence of random planar maps decorated with statistical models to $\gamma$-LQG, and the relation to Liouville CFT's bootstrap [conjectural, from memory].
- Critical percolation in dimensions $3\le d\le10$: is $\theta(p_c)=0$? Open [from memory].
- Universality for KPZ: convergence to the directed landscape for general models, beyond last passage [Dauvergne-Virag give a framework; general case open].
- Random band matrices through the predicted transition $W\sim N^{1/2}$ and delocalization for the Anderson model in $d\ge3$ [open, from memory].
- Peres's product condition and cutoff for general reversible chains; the "second" Kahn-Kalai conjecture, where Dubroff-Kahn-Park prove a $\log^2n$ fractional version (arXiv:2508.14269, 2025).
- Sharp thresholds and locality for non-transitive graphs; dependence of percolation on geometry beyond transitivity [from memory].
- Global well-posedness and stationary measures for singular SPDE in critical and supercritical regimes (outside regularity structures) [from memory].

### On-ramps
- Berestycki and Powell, Gaussian free field and Liouville quantum gravity, arXiv:2404.16642.
- Borodin and Gorin, Lectures on integrable probability, arXiv:1212.3351; Corwin, arXiv:1106.1596.
- Duminil-Copin, Sixty years of percolation (ICM 2018), arXiv:1712.04651.
- Hairer, Introduction to regularity structures, arXiv:1401.3014; Friz and Hairer, A Course on Rough Paths (Springer, 2nd ed. 2020).
- Erdos and Yau, A Dynamical Approach to Random Matrix Theory (AMS, 2017); Levin and Peres, Markov Chains and Mixing Times (AMS, 2nd ed. 2017).
- Gwynne, Random surfaces and Liouville quantum gravity, arXiv:1908.05573; Rhodes-Vargas on multiplicative chaos, arXiv:1305.6221; Sheffield, arXiv:math/0312099.

### Where the field talks
arXiv math.PR (with math-ph and cond-mat.stat-mech cross-lists); Annals of Probability, Probability Theory and Related Fields, Communications in Mathematical Physics, Forum of Mathematics Pi and Sigma, Annals and Acta for the largest results; Saint-Flour lecture notes; the Bernoulli-IMS World Congress; the probability sections of the ICM; Oberwolfach and IAS/PCMI programmes [event lists unverified].

## F1 Frontier map: instructions for this field
Search the arXiv math.PR listing for the last 24 months and the ICM 2026 probability and mathematical physics talks. Organize by question, not by paper: (1) universality in random matrices and growth; (2) conformal invariance, SLE, LQG and Liouville CFT; (3) percolation, thresholds and mixing on general graphs; (4) singular SPDE and stochastic quantization; (5) kinetic and hydrodynamic limits; (6) random constraint satisfaction and statistical-physics predictions made rigorous. Refresh items 1 to 12 above, especially any 2025-26 successors to the Yau-Yin, Easo-Hutchcroft and Deng-Hani-Ma papers. Tie each technique to R-PR-01 to R-PR-05 or say it is beyond the ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidates (the reader reproduces the named part):
- Park and Pham, arXiv:2203.17207: the main lemma on covers by random restriction, and the deduction of the theorem.
- Salez, arXiv:2102.05597: the entropic concentration principle, for the hypercube as a test case.
- Hairer, Solving the KPZ equation, arXiv:1109.6811 (or Gubinelli-Imkeller-Perkowski's treatment of the 2D parabolic Anderson model): the renormalized products.
- Sheffield, arXiv:math/0312099: Markov property and circle averages of the GFF, then the Kahane argument for multiplicative chaos.
Starter exercises:
1. Estimate by simulation the finite-size correction to the Tracy-Widom limit for exponential last passage percolation (known in the literature; compare with published rates).
2. For band matrices, measure eigenvector localization length against $W$ and compare with the physical prediction $\sim W^2$ (rigorous status open).
3. For which $p$ is $\mathbb E\mu_\gamma(A)^p$ finite? Derive the answer from the multifractal spectrum and compare with the known Kahane moment theorem (known).
4. Find the cutoff window for the lazy walk on the hypercube with a fixed fraction of coordinates frozen (probably known).

## Honest notes
A ladder of about 250 hours reaches the language and the main techniques of each of the five subfields, not the proofs of the landmark theorems: items 2 to 5 and 9 to 12 are read for architecture. Probability is wide and this ladder omits large areas: large deviations and queueing, branching and coalescence, extremal processes and branching random walks, random walks in random media, rough analysis of random graphs beyond S28, free probability (S25 only optionally), stochastic control (D-OC). The field rungs follow the skeleton's topics with one change: random-geometry material is split between R-PR-02 and R-PR-05. Unverified items are marked. No open-problem status was checked beyond the papers cited.
