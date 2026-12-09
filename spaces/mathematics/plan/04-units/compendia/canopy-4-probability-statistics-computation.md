# canopy-4-probability-statistics-computation: destinations and their field rungs

Reading copy; originals are in `04-units/destinations/` and `04-units/rungs/`.


---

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

---

---
id: R-PR-01
title: 'Random matrices and universality'
kind: field
hours: 22
requires: [S27, S28, S29]
destinations: [D-PR]
moves_used: [SPLIT, APPROXIMATE, BOUND, RANDOMIZE, FIX, TRANSFER]
cast: [gaussian-bell, random-walk, zeta]
sources: ['Anderson, Guionnet and Zeitouni, An Introduction to Random Matrices, Cambridge University Press, 2010', 'Erdos and Yau, A Dynamical Approach to Random Matrix Theory, Courant Lecture Notes 28, AMS, 2017', 'Tao, Topics in Random Matrix Theory, Graduate Studies in Mathematics 132, AMS, 2012', 'Yau and Yin, Delocalization of one-dimensional random band matrices, arXiv:2501.01718']
---
# R-PR-01 Random matrices and universality

## Purpose
S28 stated Wigner's law and the Tracy-Widom law. This rung proves the semicircle law by two methods, computes the Gaussian ensembles exactly, and then teaches the modern strategy for universality: prove a local law, let Dyson Brownian motion equilibrate, compare with the Gaussian case. Afterwards the reader can read the Erdos-Yau programme and the recent work on band matrices and localization.

## Reader arrives knowing
- Wigner's law and the Gaussian ensembles as statements (S28); Hermite polynomials as eigenfunctions of the oscillator (T09.04).
- Concentration of Lipschitz functions and norm bounds for random matrices (S29).
- Stochastic differential equations, Ito's formula, generators (S27).
- Stieltjes transforms are Cauchy integrals (T07.04); weak convergence of measures (T06.09).

## Narrative arc
- Hook: Eigenvalue gaps of a random symmetric matrix, of the zeros of the zeta function and of heavy nuclei look the same, and look nothing like independent points.
- Turn: Exact formulas for the Gaussian ensemble give the sine kernel. Then the question: why should matrices with no Gaussian structure obey the same law at the scale of one gap?
- Payoff: a three-step proof of universality, and the open frontier where it fails or is unproved: sparse and band matrices, the Anderson model.

## Beats
1. [NEW] The semicircle law by moments and by resolvents. Moments count non-crossing pairings (Catalan numbers); the Stieltjes transform $m_N(z)=\frac1N\operatorname{tr}(H-z)^{-1}$ satisfies, by the Schur complement, $m=-1/(z+m)+\text{error}$. Kernel: the $(1,1)$ entry of an inverse is $(h_{11}-z-\sum h_{1j}G^{(1)}_{jk}h_{k1})^{-1}$, and the quadratic form concentrates around $\frac1N\operatorname{tr}G^{(1)}$. (L3.)
2. [MOVE:SPLIT] GUE exactly. The Weyl integration formula gives the density $\prod_{i<j}|\lambda_i-\lambda_j|^2e^{-\sum\lambda_i^2/2}$; orthogonalizing against the Gaussian weight yields Hermite polynomials and a determinantal point process with kernel $K_N$. Bulk scaling gives the sine kernel, edge scaling the Airy kernel. Kernel: the Vandermonde determinant squared is a Gram determinant of orthonormal polynomials. (L3 for the determinant structure, L2 for the limits.)
3. [MOVE:APPROXIMATE] Local laws. Control $G(z)$ for $\operatorname{Im}z=\eta$ down to $\eta\gg N^{-1}$, i.e. below the eigenvalue spacing; the self-consistent equation is stable away from the edge, and a bootstrap in $\eta$ (continuity from large $\eta$) closes the argument. Consequence: rigidity, each eigenvalue sits within $N^{-1+\varepsilon}$ of its classical location in the bulk. Kernel: stability of $m=-1/(z+m)$ under perturbation, with a gain of $\eta$ at each scale. (L2.)
4. [MOVE:FIX] Dyson Brownian motion. Eigenvalues of a matrix-valued Ornstein-Uhlenbeck process solve $d\lambda_i=dB_i+\sum_{j\ne i}\frac{dt}{\lambda_i-\lambda_j}+\text{drift}$; the GUE is its invariant law. After time $t\gg N^{-1}$ local statistics equal those of GUE. The three steps (local law, Dyson flow, Green function comparison, with Tao and Vu's four-moment theorem as the alternative) give universality for Wigner matrices. Kernel: a relative-entropy decay (log-Sobolev) estimate for the log gas with convex confinement. (L2.)
5. [NEW] Beyond Wigner. Sparse graphs, deformed ensembles, the edge and the Tracy-Widom law for general entries. Band matrices of width $W$: localized for $W\ll N^{1/2}$ and delocalized for $W\gg N^{1/2}$ conjecturally; Yau and Yin (2025) prove bulk delocalization, quantum unique ergodicity and GUE statistics for $W>N^{1/2+c}$. Contrast with the Anderson model. (L1-L2.)
6. [RETURN:zeta] Montgomery's pair-correlation of zeros, Odlyzko's numerics, the Katz-Sarnak heuristic for families. A statement of what is proved (pair correlation under the Riemann hypothesis, for restricted test functions) and what is conjecture. (L1.)

## Problems
**P1** [forge · prove · tags: COMPUTE] @beat-1 — Show $\mathbb E\operatorname{tr}(H^{2k})/N\to C_k$ for a Wigner matrix with entries of variance $1/N$ and all moments finite, by counting closed walks on a tree. *Why:* the moment method with its combinatorial heart.
**P2** [wield · compute · tags: LINEARIZE] @beat-1 — Solve $m^2+zm+1=0$ for the branch with $m\to0$ at infinity and recover the semicircle density from $\lim_{\eta\downarrow0}\operatorname{Im}m(E+i\eta)/\pi$. *Why:* inversion of the Stieltjes transform.
**P3** [wield · compute · tags: SPLIT] @beat-2 — For the $2\times2$ GUE find the joint law of the eigenvalues and the density of their gap. Compare with independent points of the same density. *Why:* level repulsion appears exactly; the Wigner surmise.
**P4** [wield · compute · tags: SPLIT] @beat-2 — From the sine kernel $\frac{\sin\pi(x-y)}{\pi(x-y)}$ compute the two-point function $1-\big(\frac{\sin\pi x}{\pi x}\big)^2$ and its small-$x$ expansion. *Why:* quadratic repulsion read off the kernel.
**P5** [forge · prove · tags: LINEARIZE] @beat-4 — For Hermitian Brownian motion, use second-order perturbation theory and Ito's formula to show eigenvalues satisfy $d\lambda_i=dB_i+\sum_{j\ne i}\frac{dt}{\lambda_i-\lambda_j}$ (off-diagonal variances $t$). *Why:* the derivation behind the three-step strategy.
**P6** [probe · counterexample · tags: BOUND] @beat-1 — Show the semicircle law fails for a symmetric matrix with i.i.d. Cauchy entries scaled by $1/N$ and for the adjacency matrix of $G(N,c/N)$ with $c$ fixed. Which hypothesis does each violate? *Why:* sharpness of finite variance and of growing degree.

## Leaves the reader with
- Terms: Stieltjes transform, self-consistent equation, determinantal point process, sine and Airy kernels, local law, rigidity, Dyson Brownian motion, band matrix, delocalization.
- Results: the semicircle law (kernel: Schur complement and concentration); GUE eigenvalues form a determinantal process (kernel: Vandermonde squared is a Gram determinant); universality of local statistics for Wigner matrices by local law, Dyson flow and comparison (L2).

## Removal test
Without it, D-PR loses the exactly solvable half of integrable probability (R-PR-03 uses determinantal processes and the Airy kernel) and the whole universality methodology; D-SP and D-MP lose their link to random operators.

## Builder notes
Follow Anderson-Guionnet-Zeitouni ch. 2-3 for beats 1-2, Erdos-Yau for beats 3-4, Tao ch. 2-3 for the comparison step. Check the current state of the band-matrix literature (Yau-Yin, and work on $W\ll N^{1/2}$ by Schenker, Bourgade and others) at build time. Normalization of Dyson's SDE depends on the variance convention: fix one and say so.

---

---
id: R-PR-02
title: 'Gaussian free field, SLE and Liouville quantum gravity'
kind: field
hours: 26
requires: [T07.05, S27, S28]
destinations: [D-PR]
moves_used: [ENCODE, GLUE, SYMMETRIZE, APPROXIMATE, TRANSFER, LOCALIZE]
cast: [random-walk, gaussian-bell, sphere, hyperbolic-plane]
sources: ['Sheffield, Gaussian free fields for mathematicians, arXiv:math/0312099', 'Lawler, Conformally Invariant Processes in the Plane, Mathematical Surveys and Monographs 114, AMS, 2005', 'Berestycki and Powell, Gaussian free field and Liouville quantum gravity, arXiv:2404.16642', 'Duplantier, Miller and Sheffield, Liouville quantum gravity as a mating of trees, arXiv:1409.7055', 'Rhodes and Vargas, Gaussian multiplicative chaos and applications: a review, arXiv:1305.6221', 'Gwynne, Random surfaces and Liouville quantum gravity, arXiv:1908.05573']
---
# R-PR-02 Gaussian free field, SLE and Liouville quantum gravity

## Purpose
Two-dimensional statistical mechanics at criticality has scaling limits that are conformally invariant. This rung builds the three objects that describe them: the Gaussian free field, the Schramm-Loewner evolution, and Liouville quantum gravity, and shows how they fit together. Afterwards the reader can read the papers of Miller-Sheffield, Duplantier-Miller-Sheffield, Kupiainen-Rhodes-Vargas and Gwynne-Miller.

## Reader arrives knowing
- Conformal maps, the Riemann mapping theorem, automorphisms of the disc (T07.05).
- Brownian motion, Ito calculus, the Dirichlet problem by exit points (T06.12, S27).
- The Ising and percolation models, the conformal-invariance conjecture and SLE as a statement (S28).
- Gaussian vectors and Hilbert space isometries (T06.05, T06.09).

## Narrative arc
- Hook: A critical percolation interface is a random fractal curve, yet its law is conformally invariant. What one-parameter family of random curves can have that property?
- Turn: Schramm's answer: only SLE, because conformal invariance plus a domain Markov property force the Loewner driving function to be Brownian motion. Then a surprise: random curves and random surfaces are two faces of one object, glued along a field.
- Payoff: the mating-of-trees encoding, the Brownian map as a quantum-gravity surface, the proof of the DOZZ formula.

## Beats
1. [NEW] The Gaussian free field $h$ on a planar domain $D$: the Gaussian process with covariance the Dirichlet Green function. It is a distribution, not a function; circle averages $h_\varepsilon(z)$ are Brownian in $\log(1/\varepsilon)$. Markov property: $h=h_{\text{harmonic}}+h_0$ with $h_0$ independent and zero on the boundary. Discrete GFF and its scaling limit. Kernel (Markov): conditional on the values outside $A$, the field inside is harmonic extension plus an independent zero-boundary field. (L3.)
2. [MOVE:ENCODE] Loewner evolution packs a growing slit in $\mathbb H$ into a real function $W_t$ via $\partial_tg_t(z)=2/(g_t(z)-W_t)$. SLE$_\kappa$ is the case $W_t=\sqrt\kappa B_t$. Phase transitions at $\kappa=4$ and $8$ (simple, self-touching, space-filling), dimension $1+\kappa/8$, locality at $\kappa=6$, restriction at $8/3$. Kernel: a conformally invariant random curve with the domain Markov property has independent, stationary, scale-invariant increments of its driving function. (L3 for the Loewner equation and the characterization; L2 for phase properties.)
3. [NEW] Convergence of discrete models: critical percolation interface to SLE$_6$ (Smirnov, via Cardy's formula), Ising to SLE$_3$ (Chelkak-Smirnov), loop-erased random walk to SLE$_2$ (Lawler-Schramm-Werner). Level lines of the GFF are SLE$_4$ (Schramm-Sheffield). Statements and architecture. (L1-L2.)
4. [MOVE:APPROXIMATE] Gaussian multiplicative chaos: $\mu_\gamma(dz)=\lim_{\varepsilon\to0}\varepsilon^{\gamma^2/2}e^{\gamma h_\varepsilon(z)}dz$ for $0\le\gamma<2$. Kernel: for fixed $A$ the approximants are a positive martingale, and uniform integrability holds exactly below the critical value by a truncation (Kahane) argument. Consequence: a random area measure on a field that is not a function. (L2.)
5. [MOVE:GLUE] Liouville quantum gravity: the pair $(D,h)$ modulo conformal maps with $h\mapsto h\circ\phi+Q\log|\phi'|$, $Q=\frac2\gamma+\frac\gamma2$. Quantum wedges and spheres; conformal welding (Sheffield): gluing two independent quantum surfaces along their boundary produces an SLE curve. Mating of trees (Duplantier-Miller-Sheffield): a space-filling SLE on a quantum surface is encoded by a pair of correlated Brownian motions, with correlation $-\cos(\pi\gamma^2/4)$. Delta from the GLUE of T07.07: the glued object carries a field. (L2, statements and architecture.)
6. [MOVE:TRANSFER] The metric. For $\gamma=\sqrt{8/3}$, the quantum surface is the Brownian map of Le Gall and Miermont (Miller-Sheffield, LQG and the Brownian map I-III). For all $\gamma\in(0,2)$ the metric exists and is unique (Ding-Dubedat-Dunlap-Falconet tightness; Gwynne-Miller uniqueness). Dictionary: planar maps with a weight $\leftrightarrow$ $\gamma$-LQG; random-walk bridges $\leftrightarrow$ mating of trees. (L1.)
7. [NEW] Liouville conformal field theory: correlation functions of $e^{\alpha\phi}$ as Gaussian multiplicative chaos integrals; the DOZZ formula for the three-point function (proved by Kupiainen-Rhodes-Vargas) and the conformal bootstrap (Guillarmou-Kupiainen-Rhodes-Vargas). (L1.)

## Problems
**P1** [forge · prove · tags: SYMMETRIZE] @beat-1 — Show that the circle-average process $t\mapsto h_{e^{-t}}(0)$ of the whole-plane GFF (suitably normalized) is Brownian motion. *Why:* the source of the $\log$-correlated structure behind multiplicative chaos.
**P2** [forge · prove · tags: ENCODE] @beat-2 — Solve the Loewner equation for the driving function $W_t=0$ and for $W_t=c\sqrt{1-t}$ with small $c$; identify the hulls. *Why:* the encoding in two explicit cases.
**P3** [wield · compute · tags: LINEARIZE] @beat-2 — With Ito's formula show that $\log g_t'(x)$ and $g_t(x)-W_t$ give the Bessel-type process $X_t=(g_t(x)-W_t)/\sqrt\kappa$, and use it to see that SLE$_\kappa$ hits the real line iff $\kappa>4$. *Why:* the phase transition at 4 from a one-dimensional diffusion.
**P4** [wield · compute · tags: APPROXIMATE] @beat-4 — Compute $\mathbb E[\varepsilon^{\gamma^2/2}e^{\gamma h_\varepsilon(z)}]$ and the second moment of $\mu_\gamma(A)$ for a small ball; for which $\gamma$ is the second moment finite? *Why:* the $L^2$ range $\gamma<\sqrt2$ against the true range $\gamma<2$.
**P5** [connect · explain · tags: TRANSFER] @beat-5 — Check that $\mu_\gamma$ transforms under a conformal map $\phi$ so that area is preserved when $h\mapsto h\circ\phi+Q\log|\phi'|$. Explain where the number $Q$ comes from. *Why:* the coordinate-change rule that makes LQG a surface and not a field.
**P6** [probe · explain · tags: TRANSFER] @beat-6 — Using only the correlation $-\cos(\pi\gamma^2/4)$ of the mating-of-trees pair, say what happens as $\gamma\to0$ and $\gamma\to2$ and interpret each limit. *Why:* the geometry hidden in one number.

## Leaves the reader with
- Terms: GFF, circle average, Loewner chain, SLE$_\kappa$, multiplicative chaos, quantum surface, conformal welding, mating of trees, Brownian map, Liouville CFT.
- Results: the GFF has a Markov property; SLE is the only conformally invariant domain-Markov curve family (kernel: Brownian driving function); multiplicative chaos is nondegenerate for $\gamma<2$ (kernel: martingale plus truncation); welding of LQG surfaces yields SLE (statement).

## Removal test
Without it, D-PR loses conformally invariant models and random geometry; D-MP loses its route to Liouville and constructive field theory; D-CV loses a probabilistic view of conformal maps.

## Builder notes
Follow Berestycki-Powell for beats 1, 4, 5 and Lawler for beat 2. Beats 5 to 7 are architecture: give statements, the picture, and the dictionary, and send the reader to the papers. Normalizations of $\gamma$, $\kappa$ and $Q$ vary; fix $\kappa=\gamma^2$ for curves with $\kappa\le4$ and $\kappa'=16/\gamma^2$ for the dual curves. Check the three Brownian-map papers' current arXiv versions at build time.

---

---
id: R-PR-03
title: 'Integrable probability and KPZ universality'
kind: field
hours: 22
requires: [S27, R-PR-01]
destinations: [D-PR]
moves_used: [ENCODE, SPLIT, EXTREMIZE, DOUBLE-COUNT, TRANSLATE, APPROXIMATE]
cast: [random-walk, gaussian-bell, fibonacci-catalan]
sources: ['Borodin and Gorin, Lectures on integrable probability, arXiv:1212.3351', 'Corwin, The Kardar-Parisi-Zhang equation and universality class, arXiv:1106.1596', 'Matetski, Quastel and Remenik, The KPZ fixed point, arXiv:1701.00018', 'Dauvergne, Ortmann and Virag, The directed landscape, arXiv:1812.00309', 'Dauvergne and Virag, The scaling limit of the longest increasing subsequence, arXiv:2104.08210', 'Stanley, Enumerative Combinatorics, vol. 2, Cambridge University Press, 1999, ch. 7']
---
# R-PR-03 Integrable probability and KPZ universality

## Purpose
A large class of growth, last-passage and interface models share one set of fluctuation exponents ($1/3$ for height, $2/3$ for space) and one family of limit laws. A few of these models can be solved exactly. The rung teaches the solvable ones (TASEP, last passage percolation, Plancherel measure), the limit objects (Airy process, KPZ fixed point, directed landscape), and the meaning of "universality" here. Afterwards the reader can read the work of Baik-Deift-Johansson, Matetski-Quastel-Remenik and Dauvergne-Ortmann-Virag.

## Reader arrives knowing
- Determinantal point processes, the Airy kernel and the Tracy-Widom law (R-PR-01).
- Markov processes, generators, martingale problems (S27).
- Random walks and the central limit theorem, the contrast between $\sqrt n$ and other exponents (T06.09, T06.11).
- Young diagrams and partitions (T01.05, T05.10).

## Narrative arc
- Hook: The longest increasing subsequence of a random permutation of $N$ letters has length about $2\sqrt N$, with fluctuations of order $N^{1/6}$ and a Tracy-Widom law. A question about sorting is a question about random matrices.
- Turn: The bridge is the Robinson-Schensted-Knuth correspondence. Once last passage times are determinantal, the same limit appears in growth models that have nothing to do with permutations. What explains this?
- Payoff: the directed landscape, a random metric on space-time that is the universal scaling limit.

## Beats
1. [NEW] Exponential last passage percolation and TASEP. The last passage time $G(m,n)=\max_\pi\sum_{(i,j)\in\pi}w_{ij}$ over up-right paths; TASEP particles hopping right with exclusion; the coupling between them. Law of large numbers by the shape function $(\sqrt m+\sqrt n)^2$ (Rost). Kernel: $G(m,n)=w_{mn}+\max(G(m-1,n),G(m,n-1))$ and the exponential's lack of memory give a Burke-type stationarity. (L2.)
2. [MOVE:ENCODE] The Robinson-Schensted correspondence packs a permutation into a pair of standard Young tableaux whose common shape has first row equal to the longest increasing subsequence (Schensted). Plancherel measure on partitions, $\sum_\lambda(\dim\lambda)^2=N!$. Poissonization turns it into a determinantal process with the discrete Bessel kernel; Baik-Deift-Johansson: $(L_N-2\sqrt N)/N^{1/6}\to$ Tracy-Widom. Kernel (Schensted): row insertion never decreases the length of the first row and tracks increasing subsequences. (L3 for Schensted; L2 for the limit.)
3. [MOVE:SPLIT] Fredholm determinants and Airy processes. Correlation functions as $\det[K(x_i,x_j)]$; gap probabilities as $\det(1-K)_{L^2(A)}$; the Airy$_2$ process and the Airy line ensemble as limits of the top lines of Dyson-type dynamics; Brownian Gibbs property. Distribution of a last passage time as a Fredholm determinant. (L2.)
4. [NEW] The KPZ equation $\partial_th=\frac12\partial_x^2h+\frac12(\partial_xh)^2+\xi$ with space-time white noise $\xi$; Hopf-Cole $Z=e^h$ solving the stochastic heat equation with multiplicative noise; Bertini-Giacomin; directed polymers. Scaling argument for $1/3$ and $2/3$: Galilean invariance fixes $\chi+z=2$ hence $\chi=1/3$, $z=3/2$. The equation is ill-posed as written (renormalization; see R-PR-05). (L2.)
5. [MOVE:TRANSLATE] The KPZ fixed point (Matetski-Quastel-Remenik): a Markov process on functions whose transition law is a Fredholm determinant, obtained from TASEP with arbitrary initial data. The directed landscape (Dauvergne-Ortmann-Virag): a random function $\mathcal L(x,s;y,t)$ with metric composition $\mathcal L(x,s;y,t)=\max_z[\mathcal L(x,s;z,r)+\mathcal L(z,r;y,t)]$, whose one-time marginal is the Airy sheet; the fixed point is its action on initial data. Convergence of last passage models and of the longest increasing subsequence to it (Dauvergne-Virag). Dictionary: last passage times $\leftrightarrow$ directed distances. (L1-L2.)
6. [NEW] What universality means and what is known. Exact results for few models (solvable by RSK, Schur and Macdonald processes, Bethe ansatz), then invariance principles that transfer them. Open: general KPZ-class models such as ballistic deposition and random polymers at intermediate disorder. (L1.)

## Problems
**P1** [forge · prove · tags: INDUCT] @beat-2 — Prove Schensted's theorem: the length of the first row of $P(\sigma)$ equals the length of the longest increasing subsequence of $\sigma$. *Why:* the combinatorial heart of the bridge to random matrices.
**P2** [wield · estimate · tags: DOUBLE-COUNT] @beat-2 — Using the expected number of increasing subsequences of length $k$ in a uniform permutation, show $\mathbb P(L_N\ge e^2\sqrt N)\to0$. *Why:* the easy upper bound, with an explicit first moment.
**P3** [wield · algorithm · tags: RANDOMIZE] @beat-1 — Simulate TASEP with step initial condition and exponential last passage percolation in the Sampler; estimate the fluctuation exponent of $G(n,n)$ and compare the histogram with the Tracy-Widom density. *Why:* experiment before theorem.
**P4** [forge · prove · tags: EXTREMIZE] @beat-5 — Prove metric composition for exponential last passage percolation and find the analogous identity for TASEP. *Why:* the discrete shadow of the directed landscape.
**P5** [probe · compute · tags: LINEARIZE] @beat-4 — Apply Ito's formula formally to $h=\log Z$ where $dZ=\frac12Z''dt+Z\,dW$ and identify the divergent constant needed to match KPZ. *Why:* it shows why renormalization is unavoidable.
**P6** [connect · explain · tags: TRANSLATE] @beat-4 — Derive $\chi=1/3$ and $z=3/2$ from the relations $\chi+z=2$ and $h\sim t^{\chi}$, $x\sim t^{1/z}$, and say what each hypothesis encodes. *Why:* the exponents as a consequence of one symmetry.

## Leaves the reader with
- Terms: last passage percolation, TASEP, RSK, Plancherel measure, discrete Bessel kernel, Airy process, KPZ equation, Hopf-Cole transform, KPZ fixed point, directed landscape, Airy sheet.
- Results: Schensted's theorem (kernel: row insertion); Baik-Deift-Johansson (L2); $1/3$ and $2/3$ exponents by Galilean invariance; metric composition for last passage times.

## Removal test
Without it, D-PR loses the KPZ class and integrable probability; D-MP loses the link to solvable models; D-CO loses the probabilistic side of Young tableaux and increasing subsequences.

## Builder notes
Follow Borodin-Gorin sections 1-3 for beats 1-3 and Corwin for beat 4. Beat 5 follows the introductions of the two papers; check the current best statement of the Airy sheet and of convergence results at build time. Stanley chapter 7 is the source for RSK.

---

---
id: R-PR-04
title: 'Mixing times, interacting particle systems and sharp thresholds'
kind: field
hours: 22
requires: [T06.11, S28, S29]
destinations: [D-PR]
moves_used: [RANDOMIZE, BOUND, DUALIZE, SPLIT, LOCALIZE, TRANSFER]
cast: [graphs, random-walk]
sources: ['Levin and Peres, Markov Chains and Mixing Times, 2nd edition, AMS, 2017', 'Liggett, Interacting Particle Systems, Springer, 1985', 'Kipnis and Landim, Scaling Limits of Interacting Particle Systems, Springer, 1999', 'Salez, Cutoff for non-negatively curved Markov chains, arXiv:2102.05597', 'Duminil-Copin, Sixty years of percolation, arXiv:1712.04651', 'Easo and Hutchcroft, The critical percolation probability is local, arXiv:2310.10983', 'Park and Pham, A proof of the Kahn-Kalai conjecture, arXiv:2203.17207']
---
# R-PR-04 Mixing times, interacting particle systems and sharp thresholds

## Purpose
Three neighboring topics share one question: how fast, and how abruptly, does a large random system change? Mixing times ask how long a Markov chain takes to forget its start. Particle systems are Markov chains on huge state spaces whose large-scale behavior is a PDE. Sharp thresholds ask when a monotone property switches from unlikely to certain. Afterwards the reader can read the cutoff literature, hydrodynamic limit proofs, and the recent work on percolation on general graphs.

## Reader arrives knowing
- Markov chains, coupling, spectral gap, reversibility, the hypercube walk (T06.11).
- Percolation, the Ising model, Peierls arguments, random graphs (S28).
- Concentration of measure and the entropy method (S29).
- Entropy and relative entropy (T06.09).

## Narrative arc
- Hook: Shuffle a deck by riffle shuffles. For six or so shuffles it is far from random, and one shuffle later it is almost uniform. Why is the transition so sharp?
- Turn: Sharpness is a theme, not an accident: cutoff in mixing, thresholds in random graphs, sharp phase transitions in percolation, and the same inequalities drive each.
- Payoff: the recent theorems that the critical probability of percolation is a local quantity and that the supercritical phase is sharp on every transitive graph.

## Beats
1. [MOVE:BOUND] Total-variation mixing time $t_{\rm mix}(\varepsilon)$, relaxation time, and the sandwich $t_{\rm rel}\log\frac1{2\varepsilon}\le t_{\rm mix}\le t_{\rm rel}\log\frac1{\varepsilon\pi_{\min}}$. Conductance and Cheeger's inequality (easy direction proved). Canonical paths and comparison. Kernel (upper bound): expand in the orthonormal eigenbasis of $L^2(\pi)$ for a reversible chain. (L3.)
2. [MOVE:RANDOMIZE] Coupling and path coupling; Glauber dynamics of the Ising model on a graph of bounded degree and the high-temperature regime where mixing takes order $n\log n$; Dobrushin's uniqueness condition; colorings. Kernel (path coupling): contraction for neighboring states implies contraction for the whole space by summing along a geodesic. (L3.)
3. [NEW] Cutoff: the hypercube walk and the riffle shuffle (Bayer-Diaconis); Lubetzky-Sly for random regular graphs; Salez's theorem that Markov chains with non-negative curvature cut off under a suitably refined product condition (a gap between mixing and relaxation times), proved by an entropic concentration principle. Ollivier-Ricci curvature as a Wasserstein contraction (link S34). (L1-L2.)
4. [MOVE:DUALIZE] Interacting particle systems on $\mathbb Z^d$: the symmetric and asymmetric exclusion processes, the voter model, the contact process, constructed from Poisson clocks. Duality: the SSEP is self-dual, the voter model is dual to coalescing random walks; correlation functions solve closed finite equations. Kernel: an identity $\mathbb E_\eta H(\eta,A)=\mathbb E_AH(\eta,A_t)$ between two Markov processes and a function $H$. (L3.)
5. [MOVE:TRANSFER] Hydrodynamic limits. Local equilibrium, the entropy method and the relative-entropy method of Yau; SSEP gives the heat equation, ASEP the Burgers equation with shocks selected by the entropy condition (T09.06), with fluctuations in the KPZ class (R-PR-03). Dictionary with kinetic theory: particles with exclusion $\leftrightarrow$ Boltzmann gas; limits differ in scaling. (L2.)
6. [MOVE:LOCALIZE] Sharp thresholds. The Margulis-Russo formula, influences, KKL, and the OSSS inequality, which gives sharpness of Bernoulli percolation (Duminil-Copin-Raoufi-Tassion). Easo-Hutchcroft: $p_c$ of transitive graphs is locally determined; Diskin-Easo-Radhakrishnan-Sudakov-Tassion: supercritical sharpness on all transitive graphs. The Kahn-Kalai conjecture (Park-Pham): the threshold is within a logarithm of the "expectation threshold". (L1-L2.)

## Problems
**P1** [forge · prove · tags: SPLIT] @beat-1 — Prove the upper bound $t_{\rm mix}(\varepsilon)\le t_{\rm rel}\log\frac1{\varepsilon\pi_{\min}}$ for a reversible chain and find the chain on the cycle $\mathbb Z/n$ where it is close to sharp. *Why:* the spectral side of mixing.
**P2** [wield · compute · tags: SPLIT] @beat-3 — For the lazy walk on the hypercube $Q_n$ compute the eigenvalues by characters of $\mathbb F_2^n$ and show $t_{\rm mix}\sim\frac12n\log n$ with window of order $n$. *Why:* the standard picture of cutoff.
**P3** [forge · prove · tags: RANDOMIZE] @beat-2 — Use path coupling to show that Glauber dynamics for proper colorings of a graph with maximum degree $\Delta$ and $q>2\Delta$ colors mixes in $O(n\log n)$ steps. *Why:* the coupling method end to end.
**P4** [forge · prove · tags: DUALIZE] @beat-4 — Prove the duality of the voter model with coalescing random walks and deduce that on $\mathbb Z^2$ the voter model clusters, while on $\mathbb Z^3$ it does not. *Why:* duality converts a many-body problem into recurrence, and recurrence (T06.11) decides.
**P5** [wield · compute · tags: LINEARIZE] @beat-5 — For the SSEP find the equation satisfied by $\rho(t,x)=\mathbb E\eta_t(x)$ and the limit of its diffusively rescaled version. *Why:* the first hydrodynamic limit, exact because of duality.
**P6** [probe · counterexample · tags: DOUBLE-COUNT] @beat-6 — Show that the Margulis-Russo identity $\frac{d}{dp}\mathbb P_p(A)=\sum_e\mathbb P_p(e\text{ pivotal})$ fails to give a sharp threshold when influences are not small, using the dictator and the parity functions. *Why:* the role of small influences in sharpness.

## Leaves the reader with
- Terms: mixing time, relaxation time, cutoff, path coupling, Ollivier-Ricci curvature, exclusion process, duality, local equilibrium, hydrodynamic limit, pivotal edge, influence.
- Results: the spectral bounds on mixing time (kernel: eigenbasis expansion); path coupling; duality for SSEP and the voter model; Russo's formula and the idea of sharp thresholds.

## Removal test
Without it, D-PR loses Markov chain theory at research level and interacting particles; D-CO and D-CS lose their sampling and threshold toolkit.

## Builder notes
Follow Levin-Peres for beats 1-3, Liggett and Kipnis-Landim for beats 4-5, and Duminil-Copin's survey for beat 6. The newest results in beats 3 and 6 are one to three years old: check statements against the arXiv versions at build time.

---

---
id: R-PR-05
title: 'Singular SPDEs and regularity structures'
kind: field
hours: 24
requires: [S27, T09.07, T06.07]
destinations: [D-PR]
moves_used: [LOCALIZE, EXTEND, LINEARIZE, FIX, APPROXIMATE, BOUND]
cast: [string-drum-rod, gaussian-bell, delta-and-bump, random-walk]
sources: ['Hairer, A theory of regularity structures, arXiv:1303.5113', 'Hairer, Introduction to regularity structures, arXiv:1401.3014', 'Friz and Hairer, A Course on Rough Paths, 2nd edition, Springer Universitext, 2020', 'Gubinelli, Imkeller and Perkowski, Paracontrolled distributions and singular PDEs, arXiv:1210.2684', 'Hairer, Solving the KPZ equation, arXiv:1109.6811', 'Hairer and Quastel, A class of growth models rescaling to KPZ, arXiv:1512.07845']
---
# R-PR-05 Singular SPDEs and regularity structures

## Purpose
Many equations from physics are driven by noise so rough that their nonlinearity multiplies distributions. This rung explains why those products are the problem, how rough paths and paracontrolled calculus solve it in the first cases, and how regularity structures solve it in the subcritical class. Afterwards the reader can read Hairer's theory, the KPZ and $\Phi^4_3$ results and the papers on stochastic quantization.

## Reader arrives knowing
- White noise, Brownian motion, Ito integration, SDEs (T06.12, S27).
- Distributions, Fourier transform, Sobolev spaces, the heat kernel (T06.07, T09.07, T09.05).
- Fixed-point arguments for evolution equations (T09.08).
- KPZ equation and the Gaussian free field as objects (R-PR-03, R-PR-02, or the descriptions in S28).

## Narrative arc
- Hook: What is $\xi^2$ when $\xi$ is white noise? In one dimension the heat equation smooths enough to make the square of its solution meaningful; in two, three it does not, and the obvious approximations diverge.
- Turn: Subtract the infinite constant honestly (Wick ordering, renormalization), and show the answer does not depend on how you approximated. The mechanism is local: expand the solution near each point in a few explicit random functions.
- Payoff: the reconstruction theorem and a general existence theory; solutions to KPZ and $\Phi^4_3$ and the first large-scale results that use it.

## Beats
1. [NEW] The problem and the easy case. Besov-Holder spaces $C^\alpha$ for $\alpha\in\mathbb R$ with the Littlewood-Paley characterization (from S22 or defined here); products of $C^\alpha$ and $C^\beta$ exist iff $\alpha+\beta>0$; Schauder estimates (the heat kernel gains two derivatives). The 2D equation $\partial_tu=\Delta u-u^3+\xi$: Wick ordering and the Da Prato-Debussche trick $u=Z+v$ with $Z$ the linear solution. Kernel: $v$ solves a PDE with a more regular right-hand side because $Z^k$ (Wick powers) are well-defined as random distributions. (L3.)
2. [NEW] Subcriticality and power counting: parabolic scaling dimension $d+2$, noise regularity $-(d+2)/2-$, the equation is locally subcritical iff the solution's regularity gain beats the nonlinearity's loss ($d<4$ for $\Phi^4$, all KPZ). Where the Da Prato-Debussche trick stops: KPZ and $\Phi^4_3$ need more. Hopf-Cole as a lucky exception. (L2.)
3. [MOVE:LOCALIZE] Rough paths. Young integration for $\alpha+\beta>1$ by the sewing lemma; controlled paths; the Levy area as the data beyond the path; Ito and Stratonovich as two lifts; continuity of the solution map. Kernel (sewing): dyadic refinement; the error of one halving telescopes to a convergent geometric series when $\alpha+\beta>1$. (L3.)
4. [MOVE:EXTEND] Paracontrolled distributions: the Bony decomposition $fg=f\prec g+f\circ g+f\succ g$ and the commutator estimate; solving the two-dimensional parabolic Anderson model and $\Phi^4_3$ (Catellier-Chouk) by controlling the solution by the noise. Hairer-Quastel and Hairer: KPZ with a general nonlinearity. (L2.)
5. [MOVE:LINEARIZE] Regularity structures: a vector space of abstract symbols graded by homogeneity (polynomials, noise, iterated integrals), a structure group acting by re-centering, models assigning each symbol to a distribution at each point, the reconstruction theorem producing a genuine distribution from a modeled one, and the abstract fixed point. Renormalization: a finite-dimensional group acts on the models and on the equation; the BPHZ model converges (Chandra-Hairer, Bruned-Hairer-Zambotti). (L1-L2; statements and one worked example.)
6. [NEW] Consequences and neighbors. Stochastic quantization: the dynamic $\Phi^4_3$ model has the (renormalized) $\Phi^4_3$ measure as an invariant law, links to constructive field theory (D-MP), global-in-time dynamics; discretizations and universality results such as Hairer-Quastel; the limit of the Ising and Glauber dynamics near criticality. (L1.)

## Problems
**P1** [discover · compute · tags: APPROXIMATE] @beat-1 — Let $\xi_\varepsilon$ be a mollified space white noise on the torus $\mathbb T^2$. Compute the order in $\varepsilon$ of $\mathbb E\xi_\varepsilon(x)^2$, and of $\mathbb E[(\Delta^{-1}\xi_\varepsilon)^2]$ in $d=1,2,3$. *Why:* shows exactly where products fail, and the size of the renormalization constant.
**P2** [probe · counterexample · tags: BOUND] @beat-1 — For $\alpha<0$ exhibit $f\in C^{\alpha}$ and $g\in C^{-\alpha}$ whose mollified product does not converge. *Why:* sharpness of the condition $\alpha+\beta>0$.
**P3** [forge · prove · tags: INDUCT] @beat-3 — Prove the sewing lemma for a function $\Xi$ with $|\delta\Xi_{sut}|\le C|t-s|^\theta$, $\theta>1$, and deduce Young integration of $C^\alpha$ against $C^\beta$ when $\alpha+\beta>1$. *Why:* the engine of all pathwise stochastic analysis.
**P4** [wield · compute · tags: LINEARIZE] @beat-3 — Compute $\int_0^TB\,dB$ in the Ito and Stratonovich senses and the difference between the two rough-path lifts of a Brownian path. *Why:* the Levy area is not determined by the path.
**P5** [wield · compute · tags: LINEARIZE] @beat-2 — Show that $\partial_tu=\Delta u-u^3+\xi$ with space-time white noise on $\mathbb R^d$ has a locally subcritical scaling iff $d<4$, by comparing the regularity $1-d/2$ of the solution with the regularity of $u^3$. *Why:* power counting as the definition of the class.
**P6** [wield · explain · tags: TRANSFER] @beat-4 — Write the product $u\,\partial_xu$ for KPZ's solution as a paraproduct plus resonant term and say which term is ill-defined and why renormalization cancels it. *Why:* the paracontrolled version of the KPZ difficulty.

## Leaves the reader with
- Terms: Besov-Holder space of negative order, Wick power, Da Prato-Debussche trick, sewing lemma, controlled path, paraproduct, resonant product, regularity structure, model, reconstruction theorem, subcriticality, renormalization group.
- Results: product of $C^\alpha$ and $C^\beta$ exists iff $\alpha+\beta>0$; the sewing lemma (kernel: dyadic telescoping); solution of 2D $\Phi^4$ by the Da Prato-Debussche trick; the reconstruction theorem (statement).

## Removal test
Without it, D-PR loses singular SPDE; D-AP loses stochastic PDE and homogenization's rough side; D-MP loses stochastic quantization.

## Builder notes
Beats 1 and 3 are fully proved; beats 4 to 6 follow the introductions of Hairer's papers and of Gubinelli-Imkeller-Perkowski, giving statements and one worked example. Check Hairer's theory against the current literature on algebraic renormalization at build time, and the status of global-in-time results for $\Phi^4_3$.

---

---
id: D-ST
title: 'Statistics theory'
arxiv: math.ST
msc: ['62']
ladder: [R-ST-01, S29, S30, R-ST-02, R-ST-03, R-ST-04, R-ST-05, F1, F2]
optional: [S27, S34]
hours: 228
as_of: '2026-12'
---
# D-ST Statistics theory

## Scope
Statistics theory asks what can be learned from data and at what cost. It proves that an estimator or test has a stated error, and that no procedure can do better. Its classical core is estimation, testing and decision theory in parametric models. Its modern core has four threads: nonparametric and minimax theory (rates of convergence, adaptation); high-dimensional statistics, where the number of parameters is comparable to the sample size; the gap between what is statistically possible and what is computable in polynomial time; and valid inference under minimal assumptions (conformal prediction, e-values, selective and causal inference).

Neighbors: probability (D-PR, which supplies limit theorems and concentration), the mathematics of machine learning (D-ML), optimization (D-OC), information theory (D-IT), and theoretical computer science (D-CS) for hardness.

## The ladder
Trunk prerequisites: T06.13 and T06.14 (statistics), T06.10 (martingales), T06.09 (limit laws), T09.13 (optimization). A reader who skipped the probability trunk needs T06.01 to T06.12 first.
1. R-ST-01 Classical statistical theory completed (30 h). It closes the gap the trunk left (UMPU and invariance, decision theory at L3, shrinkage, asymptotic efficiency, $M$-estimators, rank tests, generalized linear models). It comes first because everything else assumes it.
2. S29 High-dimensional probability and learning theory (22 h). Concentration, chaining, uniform laws and minimax lower bounds, the toolkit of every later rung.
3. S30 Convex optimization and first-order methods (20 h). Needed for the lasso and for computational arguments.
4. R-ST-02 Asymptotic statistics and empirical processes (26 h). Local asymptotic normality, efficiency, Donsker classes, the bootstrap, Bernstein-von Mises.
5. R-ST-03 Nonparametric estimation and minimax theory (22 h). Pinsker, rates, adaptation, posterior contraction.
6. R-ST-04 High-dimensional statistics and computational limits (24 h). Lasso, spiked models, proportional asymptotics, low-degree hardness, robust estimation.
7. R-ST-05 Valid inference without models (24 h). Multiple testing, conformal prediction, e-values, selective and causal inference, debiased machine learning.
8. F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).

Optional: S27 (stochastic analysis, light) for sequential and diffusion-based statistics; S34 for Wasserstein methods.

## Frontier seed
Dated December 2026. Every identifier below was opened except where marked.

### Landmark results
- **Interpolation can be harmless.** Belkin, Hsu, Ma and Mandal described the double-descent risk curve ([arXiv:1812.11118](https://arxiv.org/abs/1812.11118), 2018). Bartlett, Long, Lugosi and Tsigler characterized exactly when minimum-norm interpolation in linear regression is consistent, in terms of the covariance spectrum ([arXiv:1906.11300](https://arxiv.org/abs/1906.11300), 2019). Hastie, Montanari, Rosset and Tibshirani computed the risk of ridgeless regression in the proportional regime ([arXiv:1903.08560](https://arxiv.org/abs/1903.08560), 2019).
- **Sharp thresholds for logistic regression.** Candes and Sur found the phase transition at which the maximum likelihood estimate exists in high dimensions ([arXiv:1804.09753](https://arxiv.org/abs/1804.09753), 2018); the approximate message passing machinery behind such results is Bayati-Montanari ([arXiv:1001.3448](https://arxiv.org/abs/1001.3448), IEEE Trans. Inform. Theory 2011).
- **Debiased machine learning.** Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey and Robins gave orthogonal scores and cross-fitting, so flexible nuisance estimates still give root-$n$ intervals ([arXiv:1608.00060](https://arxiv.org/abs/1608.00060), 2016). Kennedy's review covers the semiparametric theory ([arXiv:2203.06469](https://arxiv.org/abs/2203.06469)); heterogeneous effects: Kennedy ([arXiv:2004.14497](https://arxiv.org/abs/2004.14497)).
- **Distribution-free prediction.** Lei, G'Sell, Rinaldo, Tibshirani and Wasserman ([arXiv:1604.04173](https://arxiv.org/abs/1604.04173)); jackknife+ by Barber, Candes, Ramdas and Tibshirani ([arXiv:1905.02928](https://arxiv.org/abs/1905.02928)); conformal prediction beyond exchangeability ([arXiv:2202.13415](https://arxiv.org/abs/2202.13415)); the limits of conditional coverage ([arXiv:1903.04684](https://arxiv.org/abs/1903.04684)). The book Theoretical Foundations of Conformal Prediction (Angelopoulos, Barber, Bates; [arXiv:2411.11824](https://arxiv.org/abs/2411.11824), version of March 2026) collects the proof techniques.
- **Anytime-valid inference.** Ramdas, Grunwald, Vovk and Shafer, game-theoretic statistics ([arXiv:2210.01948](https://arxiv.org/abs/2210.01948)); Grunwald, de Heide and Koolen, safe testing ([arXiv:1906.07801](https://arxiv.org/abs/1906.07801)); Waudby-Smith and Ramdas, betting confidence sequences ([arXiv:2010.09686](https://arxiv.org/abs/2010.09686)); Wang and Ramdas, e-BH for false discovery rate control under arbitrary dependence ([arXiv:2009.02824](https://arxiv.org/abs/2009.02824)); the monograph by Ramdas and Wang ([arXiv:2410.23614](https://arxiv.org/abs/2410.23614), 2024, last revised September 2025).
- **Prediction-powered inference.** Angelopoulos, Bates, Fannjiang, Jordan and Zrnic combine a small labeled set with machine-learned labels for valid intervals ([arXiv:2301.09633](https://arxiv.org/abs/2301.09633), 2023).
- **Selective inference and knockoffs.** Lee, Sun, Sun and Taylor, exact post-selection inference for the lasso ([arXiv:1311.6238](https://arxiv.org/abs/1311.6238), Annals of Statistics 2016); Barber and Candes, knockoffs ([arXiv:1404.5609](https://arxiv.org/abs/1404.5609), Annals 2015); model-X knockoffs ([arXiv:1610.02351](https://arxiv.org/abs/1610.02351)).
- **Robust and heavy-tailed estimation in high dimension.** Diakonikolas, Kamath, Kane, Li, Moitra and Stewart ([arXiv:1604.06443](https://arxiv.org/abs/1604.06443)) and Lai, Rao and Vempala ([arXiv:1604.06968](https://arxiv.org/abs/1604.06968)) gave the first polynomial-time estimators with dimension-independent error; Hopkins gave sub-Gaussian mean estimation in polynomial time ([arXiv:1809.07425](https://arxiv.org/abs/1809.07425)); Lugosi and Mendelson's survey ([arXiv:1906.04280](https://arxiv.org/abs/1906.04280)); the book by Diakonikolas and Kane (Cambridge, 2023).
- **Statistical-computational gaps.** Berthet and Rigollet, sparse PCA from planted clique ([arXiv:1304.0828](https://arxiv.org/abs/1304.0828)); Hopkins and Steurer ([arXiv:1710.00264](https://arxiv.org/abs/1710.00264)); Kunisky, Wein and Bandeira, the low-degree method ([arXiv:1907.11636](https://arxiv.org/abs/1907.11636)); Schramm and Wein, low-degree barriers for estimation ([arXiv:2008.02269](https://arxiv.org/abs/2008.02269), Annals 2022); statistical query lower bounds for robust estimation ([arXiv:1611.03473](https://arxiv.org/abs/1611.03473)).
- **The low-degree conjecture falls in part.** Buhai, Hsieh, Jain and Kothari showed the quasi-polynomial low-degree conjecture is false ([arXiv:2505.17360](https://arxiv.org/abs/2505.17360), May 2025). Hsieh, Kane, Kothari, Li, Mohanty and Tiegel developed rigorous consequences of low-degree bounds ([arXiv:2601.05850](https://arxiv.org/abs/2601.05850), January 2026). A single-author preprint claims the polynomial-time version is also false ([arXiv:2607.20318](https://arxiv.org/abs/2607.20318), July 2026, revised October 2026); I read only the abstract and it has not been checked by me or, as far as I know, by referees.

### Active programs and open problems
- What is the correct general form of the low-degree conjecture, and how do the low-degree, statistical query and sum-of-squares predictions relate?
- Conditional coverage in conformal prediction: which relaxations (group-conditional, local) are optimal, and how to calibrate under distribution shift.
- Optimal e-processes and admissibility of procedures built from e-values; combining e-values with side information.
- Beyond Gaussian designs: universality of proportional-regime limits for empirical risk minimization, and benign overfitting beyond linear and kernel models.
- Efficient robust estimation under adaptive contamination, and robust regression and mixtures with optimal sample complexity.
- Inference after non-polyhedral selection; data fission and splitting variants.
- Nonparametric Bernstein-von Mises and adaptation for Bayesian methods with deep-learning priors.
- Semiparametric efficiency with machine-learned nuisances when rates are slower than $n^{-1/4}$.

### On-ramps
- Lehmann and Romano, Testing Statistical Hypotheses, 4th ed., Springer 2022; Lehmann and Casella, Theory of Point Estimation, 2nd ed., Springer 1998.
- van der Vaart, Asymptotic Statistics, Cambridge 1998; van der Vaart and Wellner, Weak Convergence and Empirical Processes, 2nd ed., Springer 2023.
- Tsybakov, Introduction to Nonparametric Estimation, Springer 2009; Ghosal and van der Vaart, Fundamentals of Nonparametric Bayesian Inference, Cambridge 2017.
- Wainwright, High-Dimensional Statistics, Cambridge 2019; Vershynin, High-Dimensional Probability, Cambridge 2018.
- Angelopoulos and Bates, A gentle introduction to conformal prediction ([arXiv:2107.07511](https://arxiv.org/abs/2107.07511)); Bartlett, Montanari and Rakhlin, Deep learning: a statistical viewpoint ([arXiv:2103.09177](https://arxiv.org/abs/2103.09177)).

### Where the field talks
arXiv math.ST, stat.ME and stat.ML. Annals of Statistics, Journal of the Royal Statistical Society B, Journal of the American Statistical Association, Bernoulli, Biometrika, IEEE Transactions on Information Theory. COLT, NeurIPS and ICML for the learning-flavored side; IMS and Bernoulli Society meetings, Joint Statistical Meetings and Oberwolfach workshops.

## F1 Frontier map: instructions for this field
Search arXiv math.ST and stat.ME for the last 24 months; read the Annals and JRSSB tables of contents for the same period. Check each seed item: in particular whether the polynomial-time low-degree conjecture preprint has been confirmed, retracted or refuted; whether conformal prediction and e-value books exist in print; whether new impossibility results on conditional coverage have appeared. Select six to ten threads from: interpolation and proportional asymptotics; conformal prediction and calibration; e-values and sequential inference; selective inference and data fission; debiased and causal machine learning; prediction-powered inference; robust and heavy-tailed estimation; statistical-computational gaps; nonparametric Bayes. For each thread tie the technique to R-ST-01 to R-ST-05. Problems: reconstruct a theorem from its abstract, find the simplest case of an open problem.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers, each readable from this ladder:
1. Barber, Candes, Ramdas and Tibshirani, Predictive inference with the jackknife+ (arXiv:1905.02928). Reproduce the coverage proof and its $1-2\alpha$ guarantee, and find where exchangeability is used.
2. Wang and Ramdas, False discovery rate control with e-values (arXiv:2009.02824). Reproduce the e-BH proof.
3. Schramm and Wein, Computational barriers to estimation from low-degree polynomials (arXiv:2008.02269). Reproduce the low-degree lower bound for one model.
4. Bartlett, Long, Lugosi and Tsigler, Benign overfitting in linear regression (arXiv:1906.11300). Reproduce the variance bound in one covariance model.
5. Chernozhukov et al., Double/debiased machine learning (arXiv:1608.00060). Reproduce the orthogonality argument for the partially linear model.

Starter exercises:
- Compute the exact finite-sample coverage law of jackknife+ for a simple model (probably known in special cases; search before claiming).
- Find the optimal e-BH variant when the e-values are known to be positively correlated (partly known; check Ramdas-Wang).
- For the spiked Wigner model, compare the low-degree prediction with the known information threshold (known; the exercise is to reproduce it).
- Extend the benign-overfitting variance bound from isotropic noise to a heteroscedastic model (may be open in generality).
- Study conformal prediction for time series with a specified mixing rate (partly known; a literature search is part of the task).

## Honest notes
- The ladder does not reach Bayesian computation (MCMC and variational theory), time series and survival analysis, spatial statistics, graphical-model structure learning, causal discovery, or the Bayesian nonparametric theory beyond posterior contraction. Each is a valid on-ramp of its own.
- The first rung is large (30 hours) because it carries material the trunk left out (see `07-working-notes/notes/trunk_B11.md`). A reader with a theory qualifying-exam background can skip parts by the gate.
- The skeleton listed "Bayesian nonparametrics and computation" as one field rung; I made contraction rates a beat of R-ST-03 and dropped computation. The skeleton's causal and selective inference rung was merged with conformal and e-values, since they share the validity viewpoint. Asymptotic theory was given its own rung, because it is a prerequisite for the later ones.
- Unverified: the journal and year of several papers cited by arXiv number only (journal references were not checked unless stated); the Science 2023 appearance of prediction-powered inference; the ICM 2026 statistics speaker list (not found); the publication date and contents of the Diakonikolas-Kane book beyond the publisher's page. The 2026 low-degree preprint should be treated as a lead.

---

---
id: R-ST-01
title: 'Classical statistical theory completed'
kind: field
hours: 30
requires: [T06.14]
destinations: [D-ST]
moves_used: [EXTREMIZE, SYMMETRIZE, BOUND, DUALIZE, LINEARIZE, RANDOMIZE, TRANSLATE]
cast: [gaussian-bell, random-walk]
sources: ['Lehmann and Romano, Testing Statistical Hypotheses, 4th ed., Springer 2022', 'Lehmann and Casella, Theory of Point Estimation, 2nd ed., Springer 1998', 'van der Vaart, Asymptotic Statistics, Cambridge 1998, ch. 5, 8, 13, 14', 'Huber and Ronchetti, Robust Statistics, 2nd ed., Wiley 2009', 'McCullagh and Nelder, Generalized Linear Models, 2nd ed., Chapman and Hall 1989', 'Hajek, Sidak and Sen, Theory of Rank Tests, 2nd ed., Academic Press 1999', 'Stein, Estimation of the mean of a multivariate normal distribution, Annals of Statistics 9 (1981), 1135-1151']
---
# R-ST-01 Classical statistical theory completed

## Purpose
The trunk units T06.13 and T06.14 reach the Casella-Berger core of a qualifying exam. This rung supplies what they left out (see `07-working-notes/notes/trunk_B11.md`): unbiased and invariant tests, decision theory with admissibility, shrinkage, asymptotic efficiency, M-estimators, rank tests and generalized linear models. Afterwards the reader can sit a theory qualifying exam at a research university, and can read Lehmann-Romano and the first chapters of van der Vaart without gaps. The rest of the ladder assumes this vocabulary.

## Reader arrives knowing
- Sufficiency, completeness, exponential families, Rao-Blackwell, Cramer-Rao and maximum likelihood asymptotics (T06.13).
- Neyman-Pearson, uniformly most powerful tests, likelihood ratio tests and Wilks, the linear model as projection (T06.14).
- Risk, Bayes rules, and that a constant-risk Bayes rule is minimax (T06.14, at L2).
- Conditional expectation (T06.10) and characteristic functions and the delta method (T06.09, T06.13).

## Narrative arc
- Hook: for three or more normal means, the sample mean, unbiased, maximum likelihood and minimax, is beaten everywhere by a rule that shrinks it toward zero.
- Turn: decision theory is a game against nature, and DUALIZE (Bayes against minimax) explains both the shrinkage and the tests: unbiasedness and invariance are the two ways to cut a test problem down until a best test exists.
- Payoff: one framework in which the t test, Wilcoxon test, Huber estimator, logistic regression and the James-Stein estimator are all instances of the same few moves.

## Beats
1. [NEW] Decision theory at L3: loss, risk function, randomized rules, Bayes rules, minimax, admissibility, complete classes (L2). Admissibility by Blyth's method (a sequence of priors whose Bayes-risk gaps vanish relative to the prior mass of balls) and by uniqueness of Bayes rules. Bayes factors and Jeffreys priors (L2). Kernel: a rule that is Bayes for a sequence of priors with vanishing excess risk cannot be dominated.
2. [NEW] Shrinkage. Stein's lemma $\mathbb E[(X_i-\theta_i)g(X)]=\mathbb E[\partial_i g(X)]$ for $X\sim N(\theta,I_d)$, by integration by parts. Stein's unbiased risk estimate. The James-Stein estimator has risk $d-(d-2)^2\,\mathbb E[|X|^{-2}]<d$ for $d\ge3$, so the maximum likelihood estimate is inadmissible; positive-part version; empirical Bayes reading. Admissibility for $d=1,2$ (L2). Kernel: BOUND the risk by writing the squared error as an identity plus a divergence term.
3. [NEW] Unbiased tests. Similar tests and the Neyman structure; completeness of the conditioning statistic makes every similar test conditionally of fixed size. Uniformly most powerful unbiased tests for one parameter of an exponential family with nuisance parameters, by conditioning on the sufficient statistic of the nuisance part. Examples: ratio of two Poisson means (reduces to a binomial test), Fisher's exact test, the two-sided $t$ test. Locally most powerful tests (L2).
4. [MOVE:SYMMETRIZE] Invariance. A group acting on sample and parameter space; maximal invariants; uniformly most powerful invariant tests ($t$, $F$, tests of the correlation); equivariant estimation and the Pitman estimator of location; the Hunt-Stein theorem (amenable groups give minimax invariant tests, stated, L2). Delta: the group now acts on the data, not on a polygon.
5. [NEW] Rank and permutation tests. Ranks are the maximal invariant under monotone transformations; null distribution of rank statistics is free of the underlying law; Wilcoxon-Mann-Whitney and signed-rank tests; normality by Hajek's projection; Pitman asymptotic relative efficiency, with the surprising lower bound $0.864$ for Wilcoxon against the $t$ test. Kolmogorov-Smirnov test (L2). Sequential probability ratio test (L2).
6. [NEW] Asymptotic efficiency at classical level. Fisher efficiency and Hodges' superefficient example, which is why the theory needs local uniformity (the full convolution theorem is in R-ST-02). One-step estimators from a root-$n$ consistent start. Wald, score and likelihood ratio tests agree to first order; local alternatives $\theta_0+h/\sqrt n$ give a noncentral chi-square limit.
7. [MOVE:LINEARIZE] $M$-estimators and robustness. Estimating equations $\sum\psi(X_i,\theta)=0$; consistency by the argmax argument; Taylor expansion of the equation gives the sandwich variance $A^{-1}BA^{-1}$; behavior under misspecification (the limit is the Kullback-Leibler projection). Influence function, gross-error sensitivity, breakdown point; Huber's estimator as a minimax answer for contamination.
8. [NEW] Generalized linear models. Exponential dispersion families, link functions, canonical link; score and Fisher information $X^{\mathsf T}WX$; Fisher scoring is iteratively reweighted least squares; deviance; asymptotics; logistic regression and the existence of the maximum likelihood estimate (it fails under separation). Quasi-likelihood, estimability and generalized least squares (L2).

## Problems
**P1** [discover · compute · tags: STA-T-024, STA-P-024] @beat-2 — Simulate the squared-error risk of $X$ and of the James-Stein estimator for $N(\theta,I_d)$, $d=1,\dots,6$, for several $\theta$, and state what you see. Then prove the risk formula using Stein's lemma. *Why:* the reader meets inadmissibility as data before proving it.
**P2** [wield · prove · tags: STA-T-009, EXTREMIZE] @beat-1 — Show that $X$ is admissible for $\theta$ in $N(\theta,1)$ under squared error, by Blyth's method with priors $N(0,n)$. *Why:* the one case where the maximum likelihood estimate survives, and the first use of Blyth's argument.
**P3** [wield · construct · tags: STA-T-011, STA-P-009, STA-T-028] @beat-3 — For independent Poisson counts with means $\lambda_1,\lambda_2$, construct the UMPU test of $\lambda_1=\lambda_2$ and relate it to Fisher's exact test. *Why:* conditioning on the sufficient statistic of the nuisance parameter in full.
**P4** [forge · prove · tags: STA-T-031, SYMMETRIZE] @beat-4 — Under scale and shift, show $t=\sqrt n\bar X/S$ is a maximal invariant for the one-sample normal problem up to sign and derive the UMP invariant test. *Why:* the reader performs the reduction by invariance.
**P5** [wield · compute · tags: STA-P-028] @beat-5 — Compute the exact null law of the Wilcoxon rank-sum statistic for sample sizes 3 and 4, and the Pitman efficiency against the $t$ test for normal, uniform and Laplace shifts ($3/\pi$, $1$, $3/2$). *Why:* distribution-free and efficiency in one calculation.
**P6** [probe · counterexample · tags: STA-P-021] @beat-6 — Let $T_n=\bar X$ if $|\bar X|>n^{-1/4}$ and $0$ otherwise. Show it beats the Cramer-Rao bound at $\theta=0$, and that $n\sup_{|\theta|\le n^{-1/4}}\mathbb E(T_n-\theta)^2\to\infty$. *Why:* shows where pointwise asymptotic efficiency stops being true.
**P7** [wield · compute · tags: STA-T-015, STA-T-018] @beat-7 — Derive the sandwich variance for a general $\psi$; show the sample median has asymptotic variance $\pi/2$ under $N(0,1)$, and compare with Huber's estimator. *Why:* the standard exam calculation for $M$-estimators.
**P8** [connect · prove · tags: STA-T-026, STA-P-019] @beat-8 — Show that Fisher scoring for logistic regression is iteratively reweighted least squares, and give data with complete separation for which the likelihood has no maximizer. *Why:* joins exponential families to the numerical method and to its failure.

## Leaves the reader with
- Terms: risk set, admissible, complete class, Blyth sequence, SURE, shrinkage, similar test, Neyman structure, unbiased test, maximal invariant, equivariant, rank statistic, Pitman efficiency, superefficiency, one-step estimator, $M$-estimator, influence function, breakdown point, link function, deviance.
- Results: James-Stein inadmissibility (kernel: Stein's lemma turns the cross term into a divergence); UMPU tests by conditioning (kernel: completeness makes similar tests conditionally of size $\alpha$); sandwich variance (kernel: Taylor expansion of the estimating equation); Wilcoxon efficiency is at least $0.864$.

## Removal test
Without this rung, D-ST has no decision-theoretic or invariance vocabulary, and R-ST-02 to R-ST-05 lose their baseline: Stein's estimator feeds R-ST-03, $M$-estimators feed R-ST-02 and R-ST-04, rank tests feed R-ST-05. D-ML loses nothing directly, but readers of S29 meet the same estimators.

## Builder notes
Follow Lehmann-Romano chapters 3-6 and 8 for beats 3-5, Lehmann-Casella chapters 4-5 for beats 1-2, van der Vaart chapters 5, 8, 13 for beats 6-7. The skeleton places this at 30 hours, the top of the usual range, because it carries a missing trunk unit; if a reader's school covers decision theory, skip beat 1 by the gate. Pitfall: the sign and normalization of the Pitman ARE; check the three values in P5 by computation. The Hunt-Stein theorem is stated, not proved. Check the logistic existence theorem (Albert and Anderson, Biometrika 71 (1984)) against the source.

---

---
id: R-ST-02
title: 'Asymptotic statistics and empirical processes'
kind: field
hours: 26
requires: [R-ST-01, S29]
destinations: [D-ST]
moves_used: [LINEARIZE, APPROXIMATE, COMPACTIFY, BOUND, SPLIT, TRANSLATE]
cast: [gaussian-bell, monsters]
sources: ['van der Vaart, Asymptotic Statistics, Cambridge 1998', 'van der Vaart and Wellner, Weak Convergence and Empirical Processes, 2nd ed., Springer 2023', 'Kosorok, Introduction to Empirical Processes and Semiparametric Inference, Springer 2008', 'Bickel, Klaassen, Ritov and Wellner, Efficient and Adaptive Estimation for Semiparametric Models, Springer 1998']
---
# R-ST-02 Asymptotic statistics and empirical processes

## Purpose
After this rung the reader can prove that an estimator is asymptotically efficient, derive the limit law of an estimator that is not a smooth function of a mean (medians, isotonic regression, bootstrap statistics), and read the asymptotic parts of any current paper in semiparametric or high-dimensional inference. It supplies the efficient influence function used by causal inference in R-ST-05 and the empirical-process bounds used in R-ST-03.

## Reader arrives knowing
- Fisher efficiency, Hodges' estimator, one-step estimators, $M$-estimators and the sandwich variance (R-ST-01).
- Sub-Gaussian tails, chaining, Vapnik-Chervonenkis classes and Rademacher complexity (S29).
- Convergence in distribution, Prokhorov, Slutsky and the delta method (T06.09, T06.13).

## Narrative arc
- Hook: for a smooth model the maximum likelihood estimate is "optimal", but the Hodges estimator shows a pointwise statement cannot be the right one. What statement is?
- Turn: a model is locally a Gaussian shift. Once the likelihood ratio process is seen to converge to that of one Gaussian observation, every efficiency theorem becomes a theorem about the Gaussian.
- Payoff: a single recipe: find the influence function, project it onto the tangent space, check the empirical process is tight, and the limit is known.

## Beats
1. [NEW] Contiguity and Le Cam's three lemmas. Likelihood ratios under the null converge to a log-normal; mutual contiguity; the third lemma moves a joint limit from null to alternative by adding a covariance shift. Kernel: if the likelihood ratio has mean one in the limit, the alternatives do not escape from the null.
2. [NEW] Local asymptotic normality. A model is LAN if the log likelihood ratio at $\theta+h/\sqrt n$ is quadratic in $h$ plus a normal score term. Differentiable in quadratic mean implies LAN. Hajek's convolution theorem and the local asymptotic minimax theorem (statements, with the idea of the proof by the Gaussian shift). Regular estimators, efficiency as attaining the Gaussian bound.
3. [MOVE:LINEARIZE] Semiparametric efficiency. Tangent sets, pathwise differentiability, the efficient influence function as a gradient of minimal norm (L2). Worked examples: the mean in a nonparametric model, a functional of a distribution function, the Cox model (L1). The delta method reappears as the chain rule for influence functions.
4. [NEW] Empirical processes. Glivenko-Cantelli and Donsker classes; bracketing and uniform entropy integrals; Donsker's theorem in $\ell^\infty(\mathcal F)$ via chaining (the S29 machinery used as a black box); permanence of Donsker classes. Kernel: a finite entropy integral lets chaining sum over scales.
5. [MOVE:COMPACTIFY] $M$- and $Z$-estimators in general. Consistency by uniform convergence; asymptotic normality by asymptotic equicontinuity (no smoothness of $\psi$ needed); the argmax continuous mapping theorem; rates of convergence from modulus bounds. Cube-root asymptotics: the shorth, isotonic regression and Chernoff's distribution (L2).
6. [NEW] Resampling. Consistency of the bootstrap via the functional delta method and Hadamard differentiability; failure of the bootstrap for the maximum and for non-smooth functionals; $m$-out-of-$n$ and subsampling (L2); confidence-interval corrections (Edgeworth, L1).
7. [NEW] $U$-statistics and the Hajek projection. Hoeffding decomposition; degenerate kernels and non-normal limits (weighted chi-square); asymptotics of rank statistics recovered as a corollary of R-ST-01 beat 5.
8. [NEW] Bayesian asymptotics. The Bernstein-von Mises theorem under LAN, with the proof idea (posterior is close to normal centered at an efficient estimator); consequence: credible sets are asymptotic confidence sets in regular models. Failure in infinite dimensions (pointer to R-ST-03). Model selection by BIC and AIC (L2).

## Problems
**P1** [discover · conjecture · tags: STA-P-012, STA-T-015] @beat-1 — For $H_0:N(0,1)$ against $N(h/\sqrt n,1)$, compute the log likelihood ratio, find its limit under both laws, and show the means differ by exactly the variance. Conjecture a general rule. *Why:* creates the third lemma from a calculation.
**P2** [wield · prove · tags: STA-P-012, LINEARIZE] @beat-2 — Show the Poisson family is differentiable in quadratic mean and write the LAN expansion. Show the uniform location family $U(\theta,\theta+1)$ is not, and say which rate replaces $\sqrt n$. *Why:* shows where LAN stops and non-regular problems start.
**P3** [forge · prove · tags: STA-T-016, STA-T-017] @beat-3 — For the functional $\theta(P)=P(X>c)$, compute the efficient influence function and show the empirical estimate attains the bound. *Why:* a nonparametric efficiency bound by hand.
**P4** [forge · prove · tags: STA-T-018, BOUND] @beat-4 — Prove the Glivenko-Cantelli theorem for a class with finite bracketing numbers; deduce it for half-lines. *Why:* the finite-bracket proof is the smallest case of the whole theory.
**P5** [wield · compute · tags: STA-T-018, STA-P-021] @beat-5 — Show the sample median satisfies a central limit theorem with variance $1/(4f(m)^2)$ without differentiating the score, by asymptotic equicontinuity of $x\mapsto\mathbf 1\{X\le x\}$. *Why:* the standard example where smoothness fails and empirical processes work.
**P6** [probe · counterexample · tags: STA-T-027, STA-P-023] @beat-6 — Show the naive bootstrap is inconsistent for the maximum of a uniform sample. *Why:* locates the limit of the bootstrap theorem.
**P7** [wield · compute · tags: STA-T-016, STA-P-012] @beat-7 — Find the limit law of the sample variance's $U$-statistic form and of the degenerate Cramer-von Mises statistic. *Why:* contrasts non-degenerate and degenerate limits.
**P8** [connect · explain · tags: STA-T-034, STA-P-022] @beat-8 — Explain why the Bernstein-von Mises theorem makes Bayesian and frequentist intervals agree to first order, and give a model where it fails. *Why:* ties Bayes (T06.14) to the efficiency theory.

## Leaves the reader with
- Terms: contiguity, LAN, regular estimator, tangent set, efficient influence function, Donsker class, bracketing number, asymptotic equicontinuity, argmax continuous mapping, Hadamard differentiability, $U$-statistic.
- Results: Le Cam's third lemma (kernel: change of measure shifts the mean by the covariance with the log likelihood ratio); Hajek-Le Cam convolution theorem; Donsker theorem for bracketing classes; Bernstein-von Mises.

## Removal test
Without this rung D-ST cannot meet semiparametric efficiency, the bootstrap theory, or the proofs behind debiased machine learning (R-ST-05) and the Gaussian-process limits of R-ST-03. D-ML loses the bridge from S29 to learning-theoretic uniform laws.

## Builder notes
Follow van der Vaart chapters 6-9, 18-19, 23 and 25. Beats 4-5 draw on van der Vaart and Wellner part 2. Pitfalls: measurability in $\ell^\infty$ (state the outer-expectation convention once and move on); the convolution theorem needs regularity, and the minimax theorem does not. Check the P2 rate against the source.

---

---
id: R-ST-03
title: 'Nonparametric estimation and minimax theory'
kind: field
hours: 22
requires: [S29, R-ST-01]
destinations: [D-ST]
moves_used: [BOUND, APPROXIMATE, EXTREMIZE, SPLIT, LOCALIZE, TRANSLATE]
cast: [gaussian-bell, function-spaces]
sources: ['Tsybakov, Introduction to Nonparametric Estimation, Springer 2009', 'Johnstone, Gaussian Estimation: Sequence and Wavelet Models, draft book, Stanford', 'Gine and Nickl, Mathematical Foundations of Infinite-Dimensional Statistical Models, Cambridge 2016', 'Ghosal and van der Vaart, Fundamentals of Nonparametric Bayesian Inference, Cambridge 2017']
---
# R-ST-03 Nonparametric estimation and minimax theory

## Purpose
The reader learns what a rate of convergence is, how to prove an upper bound by bias-variance and a lower bound by reduction to testing, and how adaptation and Bayesian priors on function spaces fit in. This is the minimax half of D-ST and is the language in which approximation by neural networks (D-ML, R-ML-03) is judged statistically.

## Reader arrives knowing
- Minimax lower bounds by Le Cam, Fano and Assouad, and Rademacher/chaining bounds (S29).
- James-Stein, SURE and Stein's lemma (R-ST-01).
- Fourier series and Sobolev spaces (T06.06, T09.07); the Gaussian shift.

## Narrative arc
- Hook: to estimate a smooth function from noisy samples you must choose a smoothing level. The right one depends on the smoothness you do not know.
- Turn: the problem has an exactly solvable core, the Gaussian sequence model, where Pinsker's theorem gives the sharp constant. Everything else reduces to it.
- Payoff: adaptation: a procedure that does not know the smoothness yet attains the optimal rate, by Stein's risk estimate or by thresholding.

## Beats
1. [NEW] The Gaussian white noise model and its sequence form; equivalence to regression (L1, Brown-Low); ellipsoids as Sobolev balls via Fourier coefficients; linear estimators and their bias-variance risk. Kernel: orthonormal expansion turns function estimation into estimating many means.
2. [MOVE:EXTREMIZE] Pinsker's theorem: exact minimax risk over a Sobolev ellipsoid among linear estimators, and the fact that no nonlinear estimator does better asymptotically (statement; proof of the linear part). The least favorable prior is Gaussian.
3. [NEW] Classical rates. Holder and Sobolev classes; kernel density and regression estimators; the rate $n^{-2s/(2s+d)}$; projection estimators. Upper bounds by bias-variance, lower bounds by the multiple-hypothesis methods of S29, applied here to produce the matching rate. Curse of dimensionality.
4. [MOVE:LOCALIZE] Adaptation. Stein's unbiased risk estimate for choosing the cutoff (oracle inequality); Lepski's method for bandwidth selection; wavelet thresholding and Besov spaces (L2): thresholds at $\sqrt{2\log n}$ and why the log factor is the price of spatial adaptation (L2).
5. [NEW] Nonparametric testing. Minimax separation rates for goodness-of-fit and two-sample problems; chi-square type statistics and the $n^{-2s/(4s+d)}$ rate (L2); the role of the second-moment method.
6. [NEW] Shape constraints (L2). Monotone density and regression: the Grenander estimator, isotonic regression and the cube-root rate; log-concave densities (L1).
7. [NEW] Bayesian posterior contraction. The Ghosal-Ghosh-van der Vaart theorem: prior mass near the truth, sieve entropy and tests give a contraction rate; Gaussian process priors and rescaled priors (L2); Dirichlet process mixtures (L1); nonparametric Bernstein-von Mises, with the Castillo-Nickl theorem as the model example (L1).
8. [RETURN:function-spaces] Statistical rates of neural networks: Schmidt-Hieber's theorem that deep ReLU networks attain minimax rates over compositional classes (statement and the use of the approximation result from R-ML-03; L1). Which function classes the Sobolev and Besov balls miss.

## Problems
**P1** [discover · compute · tags: STA-P-005, BOUND] @beat-1 — For $f$ with Fourier coefficients decaying like $k^{-s}$, simulate a projection estimator with cutoff $m$ and plot the risk against $m$. Find the best $m$. *Why:* the reader finds the rate before proving it.
**P2** [forge · prove · tags: EXTREMIZE, STA-T-008] @beat-2 — In the sequence model with $\theta_k$ in an ellipsoid, find the best diagonal linear estimator by Lagrange multipliers, and match it with a Bayes risk to show Pinsker's constant. *Why:* a minimax answer by the Bayes-minimax duality of R-ST-01.
**P3** [forge · prove · tags: STA-T-022, STA-P-026] @beat-3 — Prove the lower bound $n^{-2s/(2s+1)}$ for Holder functions on $[0,1]$ by Assouad's lemma with bump functions. *Why:* the lower-bound technique from S29 applied to produce a rate.
**P4** [wield · prove · tags: STA-T-024, STA-P-024] @beat-4 — State and prove an oracle inequality for the SURE-chosen cutoff in the sequence model. *Why:* adaptation as an exact inequality.
**P5** [probe · counterexample · tags: STA-P-021] @beat-6 — Show the Grenander estimator has $n^{-1/3}$ rate at a point with positive derivative and a faster rate at a flat piece. *Why:* where the usual rate theory fails.
**P6** [wield · estimate · tags: STA-P-026] @beat-5 — Find the separation rate for testing uniformity against a Sobolev alternative in $L^2$ distance and show why it is faster than the estimation rate. *Why:* testing is easier than estimation, with a computation to show it.
**P7** [connect · explain · tags: STA-T-034, STA-P-006] @beat-7 — Explain how the Gaussian process prior with the smoothness of the truth gives the minimax rate, and what goes wrong with mismatched smoothness. *Why:* the Bayesian version of the adaptation question.

## Leaves the reader with
- Terms: white noise model, ellipsoid, Pinsker constant, oracle inequality, adaptation, Besov space, separation rate, posterior contraction rate, sieve.
- Results: Pinsker's theorem (kernel: the least favorable Gaussian prior makes the linear estimator Bayes and minimax); rate $n^{-2s/(2s+d)}$ with matching lower bound; posterior contraction theorem.

## Removal test
Without this rung D-ST has no minimax or adaptation theory, and D-ML loses the statistical benchmark against which approximation and generalization results are compared.

## Builder notes
Tsybakov chapters 1-2 and 3 for beats 3-4; Johnstone chapters 2-9 for beats 1, 2, 4; Ghosal-van der Vaart chapters 6-8 for beat 7. The wavelet material may be shortened to a statement. Pitfall: the exponent $-2s/(4s+d)$ for testing uses an $L^2$ separation; check normalizations. The Brown-Low equivalence is a pointer only.

---

---
id: R-ST-04
title: 'High-dimensional statistics and computational limits'
kind: field
hours: 24
requires: [S29, S30, R-ST-01]
destinations: [D-ST]
moves_used: [BOUND, RANDOMIZE, LINEARIZE, DUALIZE, COMPUTE, TRANSLATE]
cast: [gaussian-bell, graphs]
sources: ['Wainwright, High-Dimensional Statistics: A Non-Asymptotic Viewpoint, Cambridge 2019', 'Buhlmann and van de Geer, Statistics for High-Dimensional Data, Springer 2011', 'Kunisky, Wein and Bandeira, Notes on computational hardness of hypothesis testing: predictions using the low-degree likelihood ratio, arXiv:1907.11636', 'Diakonikolas and Kane, Algorithmic High-Dimensional Robust Statistics, Cambridge 2023', 'Hastie, Montanari, Rosset and Tibshirani, Surprises in high-dimensional ridgeless least squares interpolation, arXiv:1903.08560']
---
# R-ST-04 High-dimensional statistics and computational limits

## Purpose
When the number of parameters $p$ is comparable to or larger than the sample size $n$, the classical theory of R-ST-02 fails and new tools take over. After this rung the reader can prove lasso and covariance bounds, compute the proportional-regime limits that give double descent, say what a statistical-computational gap is and how hardness is argued, and read current papers on robust and heavy-tailed estimation. It opens the live frontier threads of D-ST.

## Reader arrives knowing
- Sub-Gaussian and sub-exponential tails, operator-norm bounds for random matrices, Fano's method (S29).
- Convex duality, KKT conditions, proximal algorithms (S30).
- Ridge regression, $M$-estimators and the effect of misspecification (R-ST-01).
- Spectral decomposition and Davis-Kahan-type perturbation ideas (T03.07).

## Narrative arc
- Hook: with $p>n$ least squares interpolates the data exactly, yet the minimum-norm interpolator can generalize, and a sparse signal can be recovered from far fewer equations than unknowns.
- Turn: the information-theoretic limits and the limits of efficient algorithms can differ. For some problems the best polynomial-time procedure needs many more samples than the best procedure at all.
- Payoff: the reader sees statistics and complexity theory meet in one question, and meets the low-degree method, the main tool of that meeting, together with its current limits.

## Beats
1. [NEW] Sparse regression. The lasso; basic inequality; restricted eigenvalue condition; the bound $\sigma\sqrt{s\log p/n}$ in prediction and estimation; matching lower bound by Fano (S29); support recovery and the irrepresentable condition (L2); debiasing the lasso for confidence intervals (L2). Kernel: optimality of the minimizer gives an inequality, and the cone condition makes the design restricted-strongly-convex on the error.
2. [NEW] Covariance and principal components. Sample covariance in operator norm (S29); the spiked model; the Baik-Ben Arous-Peche transition at $\ell=\sqrt{p/n}$, with the limit $(1+\ell)(1+\gamma/\ell)$ of the top sample eigenvalue above the threshold and the Marchenko-Pastur edge below it (statement, L2); eigenvector overlap; sparse PCA rates.
3. [NEW] Proportional asymptotics. Gordon's Gaussian comparison and the convex Gaussian minimax theorem for lasso and ridge risk (L2); approximate message passing and state evolution (L2); ridgeless regression, the double-descent curve and benign overfitting (link to R-ML-01); the existence threshold for the logistic regression maximum likelihood estimate (Candes-Sur, L2).
4. [MOVE:RANDOMIZE] Detection and the second moment method. Testing a null against a mixture of alternatives; bounding total variation by the chi-square divergence; sparse signal detection and the higher criticism (L1); planted structures. Delta: the alternative is itself random, and the lower bound is an average over it.
5. [NEW] Statistical-computational gaps. Planted clique, sparse PCA, tensor PCA, community detection: the information threshold and the algorithmic threshold differ. Evidence of hardness: reductions from planted clique (Berthet-Rigollet), statistical query lower bounds, the low-degree likelihood ratio and the low-degree conjecture of Hopkins, with its recent counterexamples (quasi-polynomial version false, 2025; see Honest notes in D-ST); sum-of-squares and the overlap gap property (L1).
6. [NEW] Robust estimation. Huber contamination; Tukey's median and the optimal error $\Theta(\epsilon)$; why the coordinate median loses a $\sqrt d$ factor; filtering and spectral algorithms with dimension-free error in polynomial time (Diakonikolas et al., Lai-Rao-Vempala); statistical query lower bounds showing which error is the price of efficiency.
7. [NEW] Heavy tails. Median of means, Catoni's estimator, sub-Gaussian mean estimation under a variance assumption; multivariate mean estimation at optimal rate (Lugosi-Mendelson; Hopkins's polynomial-time algorithm).

## Problems
**P1** [discover · compute · tags: STA-P-025] @beat-1 — With $n=200$ and $p=1000$, fit the lasso for $s=5,10,20,40$ and plot exact support recovery against $s\log p/n$. State the phase transition. *Why:* creates the need for the restricted eigenvalue bound.
**P2** [forge · prove · tags: STA-P-025, BOUND] @beat-1 — Prove the lasso bound under the restricted eigenvalue condition with regularization $2\sigma\sqrt{2\log p/n}$. *Why:* the proof the field reuses constantly.
**P3** [wield · compute · tags: STA-T-032, STA-P-012] @beat-2 — For population covariance $I+\ell uu^{\mathsf T}$, $p/n\to\gamma$, compute the limit of the top sample eigenvalue and of the squared overlap with $u$, above and below $\ell=\sqrt\gamma$. *Why:* the first sharp high-dimensional phase transition.
**P4** [forge · prove · tags: STA-T-022, STA-P-026] @beat-4 — One observation $x\in\mathbb R^n$ is $N(0,I)$ or $N(\theta,I)$ with $\theta$ uniform on $\{\pm a\}^n$. Compute the second moment of the likelihood ratio and show testing is impossible when $a\ll n^{-1/4}$. *Why:* a worked second moment method.
**P5** [wield · compute · tags: STA-P-024, STA-P-003] @beat-3 — For isotropic ridgeless regression with $p/n\to\gamma$, derive the risk for $\gamma<1$ and $\gamma>1$ and locate the peak at $\gamma=1$. *Why:* explains double descent by a computation.
**P6** [probe · counterexample · tags: STA-P-030] @beat-6 — In the Huber model with fraction $\epsilon$ of contamination, show no estimator of the mean of $N(\mu,1)$ has worst-case error below order $\epsilon$. *Why:* the lower bound that fixes what "optimal" means in robust statistics.
**P7** [forge · prove · tags: BOUND, STA-T-021] @beat-7 — Show the median of means with $k\approx\log(1/\delta)$ blocks has error $O(\sigma\sqrt{\log(1/\delta)/n})$ with probability $1-\delta$ under finite variance. *Why:* a sub-Gaussian rate without sub-Gaussian data.
**P8** [connect · critique · tags: STA-P-030] @beat-5 — A paper claims low-degree hardness proves no polynomial-time algorithm exists. Using the 2025 counterexample, say what hypothesis the claim needs and why it fails without it. *Why:* trains the reader to read a hardness claim carefully.

## Leaves the reader with
- Terms: restricted eigenvalue, spiked model, proportional regime, state evolution, planted clique, statistical-computational gap, low-degree likelihood ratio, contamination model, filter, median of means.
- Results: lasso rate (kernel: basic inequality plus cone condition); spiked eigenvalue transition; second moment method bounds total variation by chi-square; optimal robust error order $\epsilon$.

## Removal test
Without this rung D-ST cannot reach its main frontier threads, and D-ML loses the double-descent and proportional-regime computations of R-ML-01.

## Builder notes
Follow Wainwright chapters 7-9 and 15 for beats 1 and 2; the Gaussian comparison material is in Thrampoulidis-Oymak-Hassibi and Montanari's notes; take beat 5 from Kunisky-Wein-Bandeira and Schramm-Wein; take beats 6 and 7 from Diakonikolas-Kane and the Lugosi-Mendelson survey (arXiv:1906.04280). Refresh the status of the low-degree conjecture at build time: it is moving.

---

---
id: R-ST-05
title: 'Valid inference without models: testing, conformal, causal'
kind: field
hours: 24
requires: [S29, R-ST-02]
destinations: [D-ST]
moves_used: [RANDOMIZE, SYMMETRIZE, BOUND, DUALIZE, LINEARIZE, TRANSLATE]
cast: [random-walk, gaussian-bell]
sources: ['Angelopoulos, Barber and Bates, Theoretical Foundations of Conformal Prediction, arXiv:2411.11824', 'Ramdas and Wang, Hypothesis Testing with E-values, arXiv:2410.23614', 'Efron, Large-Scale Inference, Cambridge 2010', 'Hernan and Robins, Causal Inference: What If, Chapman and Hall 2020', 'Chernozhukov et al., Double/debiased machine learning for treatment and structural parameters, Econometrics Journal 21 (2018), arXiv:1608.00060', 'Imbens and Rubin, Causal Inference for Statistics, Social, and Biomedical Sciences, Cambridge 2015']
---
# R-ST-05 Valid inference without models: testing, conformal, causal

## Purpose
The reader learns how to state and prove a guarantee that holds under almost no assumptions on the data, and how to combine flexible machine learning with an honest confidence interval. These are the most active practical threads of D-ST: multiple and selective testing, conformal prediction, e-values and anytime-valid inference, causal estimation and debiased machine learning.

## Reader arrives knowing
- Neyman-Pearson, $p$-values, duality of tests and intervals, permutation tests, and the Benjamini-Hochberg idea at L2 (T06.14, R-ST-01).
- Martingales, optional stopping and Ville's maximal inequality (T06.10).
- Efficient influence functions, Donsker classes and cross-fitting-style arguments (R-ST-02).
- Concentration and uniform laws (S29).

## Narrative arc
- Hook: a predictive interval whose coverage is exactly $1-\alpha$ for any data distribution and any black-box model, from nothing but exchangeability.
- Turn: validity comes from symmetry of the data, SYMMETRIZE, or from a game with no loss, a nonnegative supermartingale; both produce guarantees stable under peeking and selection.
- Payoff: a causal estimate whose error is a product of two nuisance errors, so machine learning at slow rates still gives a root-$n$ interval.

## Beats
1. [NEW] Multiple testing. Family-wise error, Bonferroni and Holm; false discovery rate and the Benjamini-Hochberg procedure, with the proof of control at level $\pi_0\alpha$ under independence; positive dependence (L2); knockoffs for controlled variable selection (L2); e-values and the e-BH procedure, valid under arbitrary dependence (L2).
2. [MOVE:SYMMETRIZE] Conformal prediction. Exchangeability makes the rank of a test score uniform; split conformal with finite-sample coverage $\ge1-\alpha$, and the exact Beta law of the coverage; full conformal, jackknife+ (L2); covariate shift and weighting (L2); the impossibility of distribution-free conditional coverage and what replaces it (L2); conformal risk control (L1). Kernel: if the scores are exchangeable, the test score is equally likely to land in any rank position.
3. [NEW] E-values and anytime-valid inference. An e-value is a nonnegative statistic with null mean at most one; test supermartingales and Ville's inequality; e-processes; universal inference by split likelihood ratios; betting confidence sequences for bounded means; Wald's SPRT recovered (L2). Delta: optional stopping now helps instead of hurting.
4. [NEW] Selective inference. The winner's curse; inference conditional on the selection event; the polyhedral lemma and truncated normal pivot for the lasso (L2); data splitting and data fission (L2).
5. [NEW] Causal inference. Potential outcomes, ignorability and positivity, identification; outcome regression, inverse propensity weighting, the doubly robust (AIPW) estimator and its efficient influence function; instrumental variables (L2); graphical models and the do-calculus (L1).
6. [MOVE:LINEARIZE] Debiased machine learning. Neyman orthogonality as first-order insensitivity to nuisance error; cross-fitting removes the Donsker condition; the product-of-rates condition; heterogeneous effects with causal forests and the DR-learner (L1); prediction-powered inference with a small labeled set and a large machine-labeled one (L2).
7. [NEW] Honest limits. No model-free guarantee holds conditionally on a covariate value; no test is valid for all alternatives; what valid inference costs in power. Pointer to the live threads of F1.

## Problems
**P1** [discover · compute · tags: STA-P-023, RANDOMIZE] @beat-2 — Simulate split-conformal coverage for $n=19$, $\alpha=0.1$ over many calibration sets. Plot the histogram of coverage and identify its law. *Why:* shows that the guarantee is marginal over calibration draws and finds the Beta law.
**P2** [forge · prove · tags: STA-P-027, STA-T-030] @beat-1 — Prove that Benjamini-Hochberg controls the false discovery rate at $\pi_0\alpha$ for independent $p$-values. *Why:* the classical proof, which beat 3 will compare with an e-value proof.
**P3** [forge · prove · tags: SYMMETRIZE, STA-T-028] @beat-2 — Prove that split conformal prediction has coverage at least $1-\alpha$ when calibration and test scores are exchangeable, including ties. *Why:* the central theorem in full.
**P4** [wield · prove · tags: STA-P-022, BOUND] @beat-3 — Build the betting wealth process for testing a bounded mean $\le\mu_0$, show it is a nonnegative supermartingale, and derive an anytime-valid confidence sequence. *Why:* Ville's inequality in use.
**P5** [wield · compute · tags: STA-P-027] @beat-4 — Pick the largest of 100 sample means from $N(0,1)$ draws; compare the naive 95% interval's coverage with the interval from the truncated normal given selection. *Why:* measures the winner's curse.
**P6** [wield · prove · tags: STA-T-016, LINEARIZE] @beat-6 — Show the doubly robust score for the average treatment effect is Neyman orthogonal and that the bias is bounded by a product of nuisance errors. *Why:* the algebra behind debiased machine learning.
**P7** [probe · counterexample · tags: STA-P-030] @beat-2 — For discrete covariates, show distribution-free conditional coverage is possible by conformalizing within each value, and explain why the argument fails for continuous covariates. *Why:* finds where the impossibility result bites.
**P8** [connect · critique · tags: STA-P-030] @beat-6 — A claim says cross-fitting is unnecessary because the nuisance estimator is consistent. Find the missing assumption using R-ST-02's empirical-process theory. *Why:* connects the new topic to the asymptotics of the previous rung.

## Leaves the reader with
- Terms: false discovery rate, e-value, e-process, confidence sequence, conformal score, exchangeability, selective inference, propensity score, doubly robust, Neyman orthogonality, cross-fitting.
- Results: Benjamini-Hochberg control; conformal coverage (kernel: ranks of exchangeable scores are uniform); Ville's inequality for anytime-valid tests; product-rate bias of the doubly robust estimator.

## Removal test
Without this rung D-ST cannot reach conformal, anytime-valid, selective or causal threads, which form most of its applied frontier; D-ML loses only the uncertainty-quantification side of F1.

## Builder notes
Follow Angelopoulos-Barber-Bates for beat 2 and Ramdas-Wang for beats 1 and 3. Beat 4 follows Lee-Sun-Sun-Taylor (arXiv:1311.6238) and Fithian-Sun-Taylor (arXiv:1410.2597). Beat 6 follows Chernozhukov et al. and Kennedy's review (arXiv:2203.06469). Pitfall: marginal versus conditional coverage; never write "coverage given $X$" for split conformal. Check the Beta parameters in P1 against Angelopoulos-Bates.

---

---
id: D-ML
title: 'Mathematics of machine learning'
arxiv: stat.ML, cs.LG
msc: ['68T07', '68Q32', '62']
ladder: [S29, S30, S27, R-ML-01, R-ML-02, R-ML-03, R-ML-04, R-ML-05, F1, F2]
optional: [S28, S34]
hours: 238
as_of: '2026-12'
---
# D-ML Mathematics of machine learning

## Scope
This destination studies machine learning as mathematics: theorems about when and why learning algorithms work. Its main questions are generalization (why do models that fit the training data exactly still predict well), optimization (why does gradient descent on a non-convex loss succeed, and what does it find), approximation (what can a given architecture represent, and at what size), generative modeling (how to sample from a learned distribution, with diffusion models as the leading example) and sequential decision making (bandits and reinforcement learning). A newer thread asks how learning systems can help with mathematics itself.

Neighbors: statistics theory (D-ST), probability (D-PR), optimization and control (D-OC), theoretical computer science (D-CS), information theory (D-IT), numerical analysis (D-NA). The tools are those of probability and analysis; very little of the field uses algebra or geometry beyond linear algebra, though optimal transport (S34) and random matrices (S28) enter.

## The ladder
Trunk prerequisites: T06.10 (martingales), T06.12 (Brownian motion and stochastic calculus), T06.14 (statistics II), T09.13 (optimization), T09.07 (Sobolev spaces).
1. S29 High-dimensional probability and learning theory (22 h). Concentration, chaining, VC dimension, Rademacher complexity and minimax bounds: the common language.
2. S30 Convex optimization and first-order methods (20 h). Gradient descent, acceleration, stochastic gradient, mirror descent and online learning.
3. S27 Stochastic analysis (24 h). Itô calculus, Girsanov and SDEs, required by the diffusion rung.
4. R-ML-01 Generalization: from uniform bounds to interpolation (24 h). PAC-Bayes, stability, double descent, benign overfitting.
5. R-ML-02 Optimization and training dynamics (22 h). Lazy training, mean-field limits, implicit bias, feature learning.
6. R-ML-03 Approximation theory and architectures (20 h). Universal approximation, Barron spaces, deep ReLU rates, depth separation, expressivity of transformers.
7. R-ML-04 Generative models and diffusion (24 h). Score matching, reverse SDE, convergence theory, flow matching.
8. R-ML-05 Online learning, bandits and reinforcement learning (22 h). Regret, UCB, Markov decision processes, policy gradient.
9. F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).

Optional: S28 (random matrices and statistical mechanics, which helps with proportional-regime and spin-glass methods); S34 (optimal transport, for Wasserstein gradient flows and flow matching).

## Frontier seed
Dated December 2026. All identifiers were opened unless marked.

### Landmark results
- **Neural tangent kernel.** Jacot, Gabriel and Hongler showed that in the infinite-width limit training is kernel gradient descent ([arXiv:1806.07572](https://arxiv.org/abs/1806.07572), NeurIPS 2018). Du, Lee, Li, Wang and Zhai ([arXiv:1811.03804](https://arxiv.org/abs/1811.03804)) and Allen-Zhu, Li and Song ([arXiv:1811.03962](https://arxiv.org/abs/1811.03962)) proved that gradient descent reaches zero training loss for wide networks.
- **Mean-field limits.** Mei, Montanari and Nguyen ([arXiv:1804.06561](https://arxiv.org/abs/1804.06561)), Chizat and Bach ([arXiv:1805.09545](https://arxiv.org/abs/1805.09545)), and Rotskoff and Vanden-Eijnden ([arXiv:1805.00915](https://arxiv.org/abs/1805.00915)) showed two-layer network training is a Wasserstein gradient flow.
- **Interpolation.** Belkin et al. (double descent, [arXiv:1812.11118](https://arxiv.org/abs/1812.11118)); Bartlett, Long, Lugosi, Tsigler (benign overfitting, [arXiv:1906.11300](https://arxiv.org/abs/1906.11300)); Mei and Montanari, random features ([arXiv:1908.05355](https://arxiv.org/abs/1908.05355)). Survey: Bartlett, Montanari and Rakhlin ([arXiv:2103.09177](https://arxiv.org/abs/2103.09177)).
- **Implicit bias and edge of stability.** Soudry et al., max-margin ([arXiv:1710.10345](https://arxiv.org/abs/1710.10345)); Lyu and Li for homogeneous networks ([arXiv:1906.05890](https://arxiv.org/abs/1906.05890)); Chizat and Bach, two-layer logistic loss ([arXiv:2002.04486](https://arxiv.org/abs/2002.04486)); Cohen et al., edge of stability ([arXiv:2103.00065](https://arxiv.org/abs/2103.00065)).
- **Feature learning in high dimension.** Ben Arous, Gheissari and Jagannath, online stochastic gradient descent and the information exponent ([arXiv:2003.10409](https://arxiv.org/abs/2003.10409)); Abbe, Boix-Adsera and Misiakiewicz, merged-staircase property ([arXiv:2202.08658](https://arxiv.org/abs/2202.08658)); Damian, Lee and Soltanolkotabi ([arXiv:2206.15144](https://arxiv.org/abs/2206.15144)); Dandi et al., batch reuse beats information exponents ([arXiv:2402.03220](https://arxiv.org/abs/2402.03220)); Yang and Hu, infinite-width feature learning ([arXiv:2011.14522](https://arxiv.org/abs/2011.14522)).
- **Diffusion models.** Convergence from $L^2$ score error with no smoothness assumption: Chen, Chewi, Li, Li, Salim and Zhang ([arXiv:2209.11215](https://arxiv.org/abs/2209.11215)); Lee, Lu and Tan ([arXiv:2206.06227](https://arxiv.org/abs/2206.06227)); dimension-linear bounds by stochastic localization: Benton, De Bortoli, Doucet and Deligiannidis ([arXiv:2308.03686](https://arxiv.org/abs/2308.03686)); minimax optimality: Oko, Akiyama and Suzuki ([arXiv:2303.01861](https://arxiv.org/abs/2303.01861)); flow matching: Lipman et al. ([arXiv:2210.02747](https://arxiv.org/abs/2210.02747)).
- **In-context learning.** Garg, Tsipras, Liang and Valiant, transformers learn simple function classes in context ([arXiv:2208.01066](https://arxiv.org/abs/2208.01066)); von Oswald et al. ([arXiv:2212.07677](https://arxiv.org/abs/2212.07677)); Zhang, Frei and Bartlett, a convergence proof for one-layer linear attention ([arXiv:2306.09927](https://arxiv.org/abs/2306.09927)).
- **Scaling laws and their theory.** Kaplan et al. ([arXiv:2001.08361](https://arxiv.org/abs/2001.08361)); Hoffmann et al. ([arXiv:2203.15556](https://arxiv.org/abs/2203.15556)); Bahri et al. (PNAS 2024, [arXiv:2102.06701](https://arxiv.org/abs/2102.06701)); Paquette et al., solvable model with four-plus-three phases ([arXiv:2405.15074](https://arxiv.org/abs/2405.15074)).
- **Approximation and expressivity.** Yarotsky ([arXiv:1610.01145](https://arxiv.org/abs/1610.01145)); Telgarsky ([arXiv:1602.04485](https://arxiv.org/abs/1602.04485)); Schmidt-Hieber, Annals of Statistics 2020 ([arXiv:1708.06633](https://arxiv.org/abs/1708.06633)); Merrill and Sabharwal, log-precision transformers ([arXiv:2207.00729](https://arxiv.org/abs/2207.00729)).
- **Reinforcement learning theory.** Jin, Allen-Zhu, Bubeck and Jordan ([arXiv:1807.03765](https://arxiv.org/abs/1807.03765)); Agarwal, Kakade, Lee and Mahajan on policy gradient ([arXiv:1908.00261](https://arxiv.org/abs/1908.00261)); Foster, Kakade, Qian and Rakhlin, the decision-estimation coefficient ([arXiv:2112.13487](https://arxiv.org/abs/2112.13487)).
- **AI for mathematics.** FunSearch: Romera-Paredes et al., Nature 625 (2024) 468-475, published 14 December 2023, new large cap sets. AlphaGeometry: Trinh et al., Nature 625 (2024) 476-482. AlphaProof: Hubert et al., Nature 2025 (DOI 10.1038/s41586-025-09833-y), silver-medal level at the 2024 International Mathematical Olympiad together with AlphaGeometry 2. AlphaEvolve ([arXiv:2506.13131](https://arxiv.org/abs/2506.13131)); and its use on open mathematical problems by Georgiev, Gomez-Serrano, Tao and Wagner ([arXiv:2511.02864](https://arxiv.org/abs/2511.02864)).

### Active programs and open problems
- A theory of feature learning for deep (more than two layers) networks at practical scaling.
- Why scaling laws hold, why their exponents take the values they do, and when they break.
- Convergence theory for diffusion models with discrete state spaces, manifold data, and memorization: when does a diffusion model generalize rather than copy?
- Theory of in-context learning beyond linear regression; what transformers can and cannot learn by gradient descent.
- Optimization with adaptive methods (Adam-type) and with large step sizes, past the edge of stability.
- Sample-optimal exploration in reinforcement learning with function approximation.
- Verification, reproducibility and credit in AI-assisted mathematics; formal proof by learned systems.

### On-ramps
- Bach, Learning Theory from First Principles, MIT Press 2024.
- Roberts, Yaida and Hanin, The Principles of Deep Learning Theory, Cambridge 2022 ([arXiv:2106.10165](https://arxiv.org/abs/2106.10165)).
- Wainwright, High-Dimensional Statistics, Cambridge 2019.
- Lattimore and Szepesvari, Bandit Algorithms, Cambridge 2020; Agarwal, Jiang, Kakade and Sun, Reinforcement Learning: Theory and Algorithms (book draft).
- Lu, A Mathematical Introduction to Diffusion Models ([arXiv:2607.01693](https://arxiv.org/abs/2607.01693), July 2026); Tang and Zhao tutorial ([arXiv:2402.07487](https://arxiv.org/abs/2402.07487)); Chen, Mei, Fan and Wang overview ([arXiv:2404.07771](https://arxiv.org/abs/2404.07771)).
- DeVore, Hanin and Petrova, Neural network approximation ([arXiv:2012.14501](https://arxiv.org/abs/2012.14501)).

### Where the field talks
arXiv stat.ML, cs.LG, math.ST and math.OC. Conferences: COLT, NeurIPS, ICML, ICLR, ALT. Journals: Journal of Machine Learning Research, Annals of Statistics, Foundations of Computational Mathematics, SIAM Journal on Mathematics of Data Science, Information and Inference. Workshops: the Simons Institute programs, IPAM and Oberwolfach.

## F1 Frontier map: instructions for this field
Search arXiv stat.ML, cs.LG and math.ST for the last 12 months (this field moves faster than a year); read the COLT and NeurIPS theory tracks. Check every seed item. Pay particular attention to: the status of the single-author or very recent preprints (unreviewed); any new results on sharper diffusion rates; theory of training with Adam and large step sizes; and the AI-for-mathematics line, where systems and claims change every few months. For AI-for-mathematics threads, read the paper and the problem the system solved, not a press summary. Select six to ten threads, tie each to R-ML-01 through R-ML-05, and say plainly where a technique is beyond the ladder. Problems: reconstruct a theorem from its abstract; for a "scaling law" claim, state what is proved and what is empirical.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Chen et al., Sampling is as easy as learning the score (arXiv:2209.11215). Reproduce the Girsanov step and the final bound for a Gaussian target.
2. Soudry et al., The implicit bias of gradient descent on separable data (arXiv:1710.10345). Reproduce the linear case and the $1/\log t$ rate.
3. Ben Arous, Gheissari and Jagannath (arXiv:2003.10409). Reproduce the sample complexity of online SGD for a degree-three single-index model in a simplified setting.
4. Zhang, Frei and Bartlett, Trained transformers learn linear models in-context (arXiv:2306.09927). Reproduce the global convergence for a one-layer linear attention model.
5. Yarotsky, Error bounds for approximations with deep ReLU networks (arXiv:1610.01145). Reproduce the squaring construction and the Sobolev rate for $d=1$.

Starter exercises:
- Compute the exact diffusion sampling error for a Gaussian mixture target as a function of step size (partly known; check the literature).
- Compare the NTK and mean-field scaling for a toy two-neuron problem and find the crossover (known qualitatively).
- Prove or disprove: the information exponent of $\mathrm{He}_2+\mathrm{He}_4$ is two (the first is easy; the second asks about samples).
- Formulate a version of the max-margin theorem for $\ell_p$ geometry (probably known for coordinate descent; search first).
- Find a family of environments where UCB-style regret and the decision-estimation coefficient differ by a polynomial factor (may be open).

## Honest notes
- The skeleton's sixth field-rung topic, AI for mathematics, has no rung: it is a fast-moving survey of systems, not a body of mathematics a reader can learn in 20 hours, so it is placed in F1 instead.
- The ladder does not reach: learning with graphs and symmetries (geometric deep learning), privacy and fairness, causal representation learning, theory of reinforcement learning from human feedback, clustering and spectral methods, kernel methods beyond R-ML-01, optimal transport methods in depth (S34 optional), and computational learning theory in its complexity form (S33 is not in the ladder; a reader interested in learnability and cryptographic hardness should add it, with D-CS).
- S27 is on the ladder in full rather than "light" (the skeleton's label) because the diffusion rung uses Girsanov and SDE theory directly.
- Verification limits: journal venues for several papers are cited from arXiv numbers only. Nature references for FunSearch and AlphaGeometry were read on PubMed Central; AlphaProof's venue and authors were read on a Google Research page, not on Nature's page (which would not load). The Lu notes, the AlphaEvolve papers and the 2026 items are recent and unreviewed by me; confirm before building on them.

---

---
id: R-ML-01
title: 'Generalization: from uniform bounds to interpolation'
kind: field
hours: 24
requires: [S29]
destinations: [D-ML]
moves_used: [BOUND, RANDOMIZE, SYMMETRIZE, APPROXIMATE, LINEARIZE]
cast: [gaussian-bell, random-walk]
sources: ['Shalev-Shwartz and Ben-David, Understanding Machine Learning, Cambridge 2014', 'Alquier, User-friendly introduction to PAC-Bayes bounds, Foundations and Trends in Machine Learning 17 (2024), arXiv:2110.11216', 'Bartlett, Long, Lugosi and Tsigler, Benign overfitting in linear regression, PNAS 117 (2020), arXiv:1906.11300', 'Bartlett, Montanari and Rakhlin, Deep learning: a statistical viewpoint, Acta Numerica 2021, arXiv:2103.09177', 'Belkin, Hsu, Ma and Mandal, Reconciling modern machine learning practice and the bias-variance trade-off, arXiv:1812.11118']
---
# R-ML-01 Generalization: from uniform bounds to interpolation

## Purpose
The reader meets the central puzzle of modern learning theory: networks with more parameters than data fit random labels exactly and still predict well. Afterwards the reader can prove the classical bounds (uniform, PAC-Bayes, stability, margin), say exactly where they fail for interpolators, and compute the two simplest models in which interpolation is harmless: ridgeless linear regression and random features.

## Reader arrives knowing
- Rademacher complexity, VC dimension, uniform laws, chaining (S29).
- Concentration for sums and Lipschitz functions (S29, T06.10).
- Least squares as projection, ridge regression, bias against variance (T06.14).
- Gaussian and Wishart-type matrix bounds in operator norm (S29).

## Narrative arc
- Hook: a network that fits pure noise perfectly (Zhang et al. 2016) still generalizes on real labels. A uniform bound over the class cannot explain both.
- Turn: control the algorithm instead of the class, via stability or a prior-posterior pair (PAC-Bayes); or analyze the interpolator in an exactly solvable model.
- Payoff: a theorem with a proof: minimum-norm interpolation can be statistically optimal when the covariance has a long tail of small eigenvalues, so the extra directions absorb the noise.

## Beats
1. [NEW] The uniform-convergence program and its failure. Excess risk by Rademacher complexity (S29 recalled); the random-label experiment; Nagarajan-Kolter: uniform convergence of the learned class can be vacuous (L1). Kernel: a bound that holds for every function in the class cannot see that the algorithm picks a benign one.
2. [NEW] PAC-Bayes. Prior $P$, posterior $Q$, the change-of-measure inequality $\mathbb E_Q f\le \mathrm{KL}(Q\|P)+\log\mathbb E_P e^{f}$; McAllester-type bound with $\sqrt{(\mathrm{KL}+\log(n/\delta))/n}$; Catoni form; the use of data-dependent priors (L2); information-theoretic bounds in terms of mutual information (L1).
3. [MOVE:SYMMETRIZE] Algorithmic stability. Uniform stability implies expected generalization gap at most $\beta$ (swap one sample); stability of regularized empirical risk minimization; stability of stochastic gradient descent for convex smooth losses with step $\alpha_t$: $\epsilon\le 2L^2\sum_t\alpha_t/n$ (Hardt-Recht-Singer). Delta: the symmetry is swapping a single training point, not a group action.
4. [NEW] Margins and norms. Margin bounds via Rademacher complexity of the margin loss; spectral-norm and path-norm bounds for networks (Bartlett-Foster-Telgarsky, L2); why such bounds are still often vacuous (L1).
5. [NEW] Double descent. Risk of minimum-norm least squares against $p/n$; the peak at $p=n$; the second descent; examples beyond linear models (Belkin et al.). Computing the isotropic case in the proportional regime (Hastie et al.).
6. [NEW] Benign overfitting. Statement of the Bartlett-Long-Lugosi-Tsigler theorem: the minimum-norm interpolator is consistent iff effective ranks $r_0(\Sigma)=o(n)$, and $r_{k^*}\gg n$ with $k^*=o(n)$; proof of the upper bound: bias and variance of the interpolator, with the variance sum of the tail eigenvalues. Examples: isotropic (fails), polynomially decaying spectrum with log factor (works).
7. [NEW] Random features and kernel regression. Random-features regression in the proportional regime: the generalization error and its double descent curve (Mei-Montanari, statement); kernel ridge regression and its eigenvalue-based risk; connection to the neural tangent kernel (R-ML-02).

## Problems
**P1** [discover · compute · tags: STA-P-005, RANDOMIZE] @beat-5 — Fit minimum-norm least squares with $n=40$ and $p=1,\dots,200$ features chosen from a larger covariate set; plot test error against $p$ and describe the peak. *Why:* the reader meets double descent as data.
**P2** [forge · prove · tags: BOUND] @beat-2 — Prove the change-of-measure inequality (Donsker-Varadhan) and deduce a finite-class PAC-Bayes bound. *Why:* the single inequality behind all PAC-Bayes bounds.
**P3** [forge · prove · tags: SYMMETRIZE] @beat-3 — Show uniform $\beta$-stability implies expected generalization gap at most $\beta$, then show ridge regression with parameter $\lambda$ is stable with $\beta=O(1/(\lambda n))$ for bounded data. *Why:* the swap argument in its cleanest form.
**P4** [wield · compute · tags: STA-T-032, STA-P-024] @beat-5 — Derive the isotropic ridgeless risk for $\gamma=p/n$ in both regimes and show the variance term $\sigma^2\gamma/(1-\gamma)$ below the threshold. *Why:* the explicit double-descent curve.
**P5** [probe · counterexample · tags: STA-P-030] @beat-6 — Show the minimum-norm interpolator is inconsistent for the isotropic covariance with $p=\Theta(n)$, and consistent for an infinite-dimensional spectrum $\lambda_k=k^{-1}\log^{-2}(k+1)$. *Why:* the dividing line between benign and harmful.
**P6** [probe · critique · tags: STA-P-029] @beat-4 — A paper reports a norm-based bound of order $10^{3}$ for a network with 0.1 test error. List the places the bound can be loose and what a nonvacuous bound needs. *Why:* trains reading of bound claims.
**P7** [connect · prove · tags: BOUND, STA-T-021] @beat-7 — Prove that kernel ridge regression with a fixed kernel is stable and relate its bound to the bound for $m$ random features as $m\to\infty$. *Why:* ties stability to the kernel limit.

## Leaves the reader with
- Terms: interpolator, PAC-Bayes bound, KL complexity, uniform stability, margin, effective rank, double descent, benign overfitting, random features.
- Results: PAC-Bayes bound (kernel: change of measure, then concentration for a fixed prior); stability implies generalization; benign overfitting criterion; isotropic double-descent curve.

## Removal test
Without this rung D-ML has no generalization theory beyond the classical, and cannot read the interpolation papers that dominate its frontier.

## Builder notes
Follow Shalev-Shwartz and Ben-David for classical beats, Alquier for beat 2, Bartlett-Montanari-Rakhlin for the program, the original paper for beat 6. The statement of the benign-overfitting condition uses effective ranks: copy it from the paper, and check P5's spectrum against its examples before use. Pitfall: PAC-Bayes constants differ between papers.

---

---
id: R-ML-02
title: 'Optimization and training dynamics of neural networks'
kind: field
hours: 22
requires: [S29, S30]
destinations: [D-ML]
moves_used: [LINEARIZE, APPROXIMATE, COMPACTIFY, FIX, BOUND, SPLIT]
cast: [oscillator, function-spaces]
sources: ['Roberts, Yaida and Hanin, The Principles of Deep Learning Theory, Cambridge 2022, arXiv:2106.10165', 'Jacot, Gabriel and Hongler, Neural tangent kernel, NeurIPS 2018, arXiv:1806.07572', 'Chizat and Bach, On the global convergence of gradient descent for over-parameterized models using optimal transport, NeurIPS 2018, arXiv:1805.09545', 'Mei, Montanari and Nguyen, A mean field view of the landscape of two-layer neural networks, PNAS 2018, arXiv:1804.06561', 'Soudry, Hoffer, Nacson, Gunasekar and Srebro, The implicit bias of gradient descent on separable data, JMLR 2018, arXiv:1710.10345', 'Ben Arous, Gheissari and Jagannath, Online stochastic gradient descent on non-convex losses from high-dimensional inference, JMLR 2021, arXiv:2003.10409']
---
# R-ML-02 Optimization and training dynamics of neural networks

## Purpose
Training a neural network is a non-convex optimization that nevertheless succeeds. The reader learns the four mathematical regimes in which this can be proved: lazy (kernel) training, mean-field training, implicit bias at late times, and feature learning in high dimension. After the rung the reader can read the main papers on training dynamics and knows which regime each result lives in.

## Reader arrives knowing
- Gradient descent and its rates for smooth and strongly convex problems, and stochastic gradient descent (S30).
- Concentration, Gaussian matrix bounds, Hermite expansions as used in S29.
- Gradient flows and ODE stability (T04.12); Fourier modes and eigenfunction expansions (T06.06).
- The kernel and random-features pictures of R-ML-01, beat 7.

## Narrative arc
- Hook: the loss of a deep network has saddles and bad regions, yet gradient descent from random initialization reaches zero training loss.
- Turn: widen the network. In one scaling the network barely moves and is a kernel machine (linear model in the parameters); in another the neurons behave as a cloud of particles obeying a gradient flow on measures.
- Payoff: the dichotomy between lazy and feature-learning regimes, and a sample-complexity theorem in the latter: the number of samples a single neuron needs is governed by a Hermite index of the target.

## Beats
1. [NEW] The landscape and its limits. Saddles and strict-saddle escape by perturbed gradient descent (S30 recalled); matrix factorization has no spurious local minima (L2); the lack of such a theorem for general networks.
2. [MOVE:LINEARIZE] Lazy training and the neural tangent kernel. At width $m\to\infty$ with standard scaling, the network's output stays near its linearization at initialization and the tangent kernel is constant. Theorem (Du et al.; Allen-Zhu et al.): for a two-layer ReLU network of width $\mathrm{poly}(n,1/\lambda_0)$ gradient descent converges linearly to zero training loss; kernel at initialization has least eigenvalue $\lambda_0>0$. Kernel: the Jacobian changes by a small relative amount, so the Gram matrix stays positive definite.
3. [NEW] The cost of laziness. The trained network equals kernel regression with the tangent kernel, so no features are learned; generalization is that of kernel methods (link R-ML-01); a rescaling parameter interpolates between lazy and non-lazy training (Chizat-Bach, L2).
4. [MOVE:COMPACTIFY] Mean-field limit. A two-layer network $\frac1m\sum_i a_i\sigma(\langle w_i,x\rangle)$ is a function of the empirical measure of its neurons; as $m\to\infty$ the dynamics converge to a Wasserstein gradient flow (statement, with the propagation-of-chaos idea); global convergence under homogeneity and separation assumptions (Chizat-Bach; Mei-Montanari-Nguyen), L2. Needs the gradient flow on measures, introduced at L1 in S34 if read.
5. [NEW] Implicit bias. Gradient descent on separable data with exponential-tailed loss: the direction converges to the maximum-margin classifier at rate $1/\log t$ (Soudry et al., proof of the linear case); homogeneous networks converge in direction to a KKT point of the margin problem (Lyu-Li, L2); edge of stability: the sharpness hovers near $2/\eta$ (Cohen et al., L1).
6. [NEW] Feature learning in high dimension. Information exponent of a single-index target; online stochastic gradient descent finds the direction after about $d^{k-1}$ samples when the information exponent $k\ge3$ (Ben Arous-Gheissari-Jagannath); the leap complexity of multi-index functions and the merged-staircase property (Abbe et al., L2); reusing batches breaks the information-exponent barrier (Dandi et al., L1).
7. [NEW] Parameterization and transformers. Maximal-update parameterization and hyperparameter transfer (Yang et al., L1); gradient flow for one-layer linear attention on in-context regression converges to a global minimizer that implements a gradient-descent step (Zhang-Frei-Bartlett, L2).

## Problems
**P1** [discover · compute · tags: LINEARIZE] @beat-2 — Train two-layer ReLU nets of width $m=10,100,1000,10^4$ on 20 points; measure the relative change of the weights and of the tangent kernel. State how both scale with $m$. *Why:* lets the reader see laziness.
**P2** [forge · prove · tags: FIX, BOUND] @beat-2 — For a two-layer net, show that if the Gram matrix has least eigenvalue $\ge\lambda_0/2$ along the trajectory, gradient flow decays the loss like $e^{-\lambda_0 t}$. Then show the condition persists for large width. *Why:* the proof skeleton of NTK convergence.
**P3** [wield · compute · tags: SPLIT] @beat-3 — Compute the NTK of an infinitely wide two-layer ReLU net on the sphere in terms of arc-cosine kernels and find its eigenvalues by spherical harmonics. *Why:* connects the kernel to Fourier modes.
**P4** [forge · prove · tags: APPROXIMATE] @beat-4 — Show a two-layer network with $m$ neurons trained by gradient flow has output evolving through its empirical measure, and write the PDE the limiting density satisfies. *Why:* derives the mean-field equation.
**P5** [forge · prove · tags: EXTREMIZE, STA-T-029] @beat-5 — On separable data prove the logistic loss gradient descent iterate satisfies $\|w_t\|\to\infty$ and its direction converges to the max-margin direction (linear case). *Why:* the cleanest implicit bias theorem.
**P6** [wield · compute · tags: STA-T-025] @beat-6 — Compute the information exponent of $f(z)=\mathrm{He}_3(z)$ and $f(z)=\mathrm{He}_2(z)+\mathrm{He}_4(z)$ and say what sample size online SGD needs. *Why:* uses Hermite expansions as a diagnosis.
**P7** [probe · counterexample · tags: STA-P-030] @beat-3 — Show a kernel regime network cannot learn a single-index function of degree higher than the kernel's smoothness allows with $n=O(d)$ samples. *Why:* marks where lazy training stops being enough.

## Leaves the reader with
- Terms: neural tangent kernel, lazy training, mean-field limit, Wasserstein gradient flow, implicit bias, max-margin, edge of stability, information exponent, leap complexity.
- Results: linear convergence of wide-network gradient descent (kernel: stability of the Gram matrix); mean-field global convergence; implicit bias to max margin.

## Removal test
Without this rung D-ML cannot read any training-dynamics paper; D-OC and D-ST lose nothing directly.

## Builder notes
Follow Roberts-Yaida-Hanin and Bach's Learning Theory from First Principles for beats 2-3; the original Chizat-Bach and Mei-Montanari-Nguyen papers for beat 4; Soudry et al. for beat 5; Ben Arous et al. and Abbe et al. for beat 6. Pitfall: scaling conventions (NTK, mean-field, muP) differ between papers: fix one at the start of each beat. Refresh beats 6 and 7 at build time; this area moves fastest.

---

---
id: R-ML-03
title: 'Approximation theory and architectures'
kind: field
hours: 20
requires: [S29, T09.07]
destinations: [D-ML]
moves_used: [APPROXIMATE, DUALIZE, DENSIFY, RANDOMIZE, BOUND, ENCODE]
cast: [function-spaces, delta-and-bump]
sources: ['Pinkus, Approximation theory of the MLP model in neural networks, Acta Numerica 8 (1999)', 'Barron, Universal approximation bounds for superpositions of a sigmoidal function, IEEE Trans. Inform. Theory 39 (1993)', 'Yarotsky, Error bounds for approximations with deep ReLU networks, Neural Networks 94 (2017), arXiv:1610.01145', 'DeVore, Hanin and Petrova, Neural network approximation, Acta Numerica 30 (2021), arXiv:2012.14501', 'Telgarsky, Benefits of depth in neural networks, COLT 2016, arXiv:1602.04485', 'Schmidt-Hieber, Nonparametric regression using deep neural networks with ReLU activation function, Annals of Statistics 48 (2020), arXiv:1708.06633']
---
# R-ML-03 Approximation theory and architectures

## Purpose
What can a network represent, and at what size? The reader learns the universal approximation theorem, Barron's dimension-free rate, the sharp rates of deep ReLU networks, depth separation, and what is known about the expressivity of attention. These results tie to estimation (R-ST-03) and to scaling laws.

## Reader arrives knowing
- Hahn-Banach, Riesz representation, density arguments (T09.01, T06.05); Sobolev spaces (T09.07).
- Fourier transform and approximate identities (T06.07).
- Maurey-type sampling arguments and VC dimension (S29, T11.04).

## Narrative arc
- Hook: one hidden layer can approximate any continuous function, yet the theorem says nothing about size.
- Turn: size is the question. Smoothness buys rates exponentially bad in dimension, the curse; function classes with structure (Barron, compositional) escape it; depth buys exponentially fewer units for some functions.
- Payoff: a complete picture for ReLU networks: matching upper and lower bounds on parameters against error over Sobolev balls, and a theorem that depth strictly helps.

## Beats
1. [MOVE:DUALIZE] Universal approximation. Cybenko and Hornik for sigmoids; Leshno-Lin-Pinkus-Schocken: a continuous activation is universal iff it is not a polynomial (statement). Proof for sigmoids: if the span were not dense, a nonzero measure annihilates all ridge functions; Fourier analysis forces it to be zero. Kernel: not dense means a separating functional exists.
2. [MOVE:RANDOMIZE] Barron spaces. Functions whose Fourier transform has $\int|\omega||\hat f(\omega)|\,d\omega<\infty$ are mixtures of ridge functions; sampling neurons from the mixing measure and Maurey's lemma give a squared error $O(1/m)$ with $m$ neurons, independent of dimension; lower bounds show the class is small; Barron and variation-norm spaces (L2).
3. [NEW] Deep ReLU networks. Construct $x^2$ on $[0,1]$ by composing sawtooth functions with error $4^{-L}$; multiplication, polynomials, then local Taylor approximation with a partition of unity gives Yarotsky's bound of order $\epsilon^{-d/s}$ parameters for $W^{s,\infty}$. Kernel: composition doubles the number of linear pieces, so depth buys exponentially many pieces for linearly many units.
4. [NEW] Lower bounds. VC-dimension and covering arguments show $\epsilon^{-d/s}$ is optimal for continuous weight selection (Yarotsky, DeVore-Hanin-Petrova, L2); bit-extraction constructions beat it with discontinuous selection (L1).
5. [NEW] Depth separation. Telgarsky's sawtooth: a network of depth $k^3$ with constant width computes a function with $2^{k^3}$ pieces that a network with $O(k)$ layers and $o(2^{k})$ units cannot approximate; Eldan-Shamir: a radial function approximable by three layers needs exponential width in two (statement, L2).
6. [NEW] Structure beats the curse. Compositional and hierarchical functions, functions on a low-dimensional manifold, and the estimation rate of Schmidt-Hieber (link to R-ST-03).
7. [NEW] Transformers and expressivity. What fixed-depth attention cannot compute: hard-attention limitations (Hahn), log-precision transformers in uniform $\mathsf{TC}^0$ (Merrill-Sabharwal); positive results for sequence-to-sequence approximation (L1). Scaling laws as the empirical counterpart of approximation rates: neural scaling laws with data-manifold dimension (Bahri et al.), and solvable models (Paquette et al.) (L1).

## Problems
**P1** [discover · construct · tags: APPROXIMATE] @beat-3 — Build, by hand, a ReLU network that approximates $x^2$ on $[0,1]$ to error $4^{-L}$ with $O(L)$ units. Conjecture how many units a one-hidden-layer net needs. *Why:* the reader finds why depth helps.
**P2** [forge · prove · tags: DUALIZE, DENSIFY] @beat-1 — Show that the span of $\{\sigma(a\cdot x+b)\}$ for $\sigma$ a bounded sigmoid is dense in $C([0,1]^d)$, via Hahn-Banach and Fourier uniqueness. *Why:* the classical proof as an instance of DUALIZE.
**P3** [forge · prove · tags: RANDOMIZE, BOUND] @beat-2 — Prove Maurey's lemma and deduce the $O(m^{-1/2})$ rate for functions of the form $\int \sigma(\langle w,x\rangle)\,d\mu(w)$ with $\|\mu\|\le1$. *Why:* the probabilistic method returning in approximation.
**P4** [wield · compute · tags: BOUND] @beat-3 — Count parameters and depth in the construction of multiplication of two numbers from squares, to error $\epsilon$. *Why:* the building block for polynomial approximation.
**P5** [forge · prove · tags: BOUND, STA-T-022] @beat-5 — Show that a network of $k$ ReLU layers with $n$ units total computes at most $(2n/k)^k$ pieces; deduce a depth-separation statement for the sawtooth function. *Why:* the counting step of Telgarsky's theorem.
**P6** [probe · counterexample · tags: STA-P-030] @beat-1 — Show that polynomial activation functions give a finite-dimensional space for fixed degree, so universality needs width growth with degree. *Why:* shows why "not a polynomial" is needed.
**P7** [connect · explain · tags: STA-P-026] @beat-6 — Using the lower bound of beat 4 and the minimax rate of R-ST-03, explain why the same exponent $s/d$ appears and where the equivalence breaks. *Why:* ties approximation to estimation.

## Leaves the reader with
- Terms: ridge function, universal approximation, Barron space, variation norm, linear region, sawtooth, depth separation, $\mathsf{TC}^0$.
- Results: universality iff non-polynomial (kernel: a separating functional vanishes); Barron rate $O(m^{-1/2})$ by sampling; Yarotsky's rate and its optimality; depth separation.

## Removal test
Without this rung D-ML cannot meet approximation and expressivity results, and R-ST-03's final beat and the F1 threads on transformers lose their basis.

## Builder notes
Follow Pinkus for beat 1, DeVore-Hanin-Petrova for beats 2-4, Telgarsky for beat 5. Pitfall: Yarotsky's $\epsilon^{-d/s}$ counts weights, not neurons; keep the two straight. Check P5's counting bound against the paper.

---

---
id: R-ML-04
title: 'Generative models and diffusion'
kind: field
hours: 24
requires: [S27, S30]
destinations: [D-ML]
moves_used: [APPROXIMATE, DUALIZE, TRANSLATE, BOUND, FIX, RANDOMIZE]
cast: [gaussian-bell, random-walk]
sources: ['Song, Sohl-Dickstein, Kingma, Kumar, Ermon and Poole, Score-based generative modeling through stochastic differential equations, ICLR 2021, arXiv:2011.13456', 'Chen, Chewi, Li, Li, Salim and Zhang, Sampling is as easy as learning the score, ICLR 2023, arXiv:2209.11215', 'Benton, De Bortoli, Doucet and Deligiannidis, Nearly d-linear convergence bounds for diffusion models via stochastic localization, arXiv:2308.03686', 'Lu, A Mathematical Introduction to Diffusion Models, lecture notes, arXiv:2607.01693', 'Lipman, Chen, Ben-Hamu, Nickel and Le, Flow matching for generative modeling, arXiv:2210.02747', 'Chewi, Log-Concave Sampling, book in preparation (location not checked at writing)']
---
# R-ML-04 Generative models and diffusion

## Purpose
Diffusion models turn the sampling problem into an estimation problem (the score) plus a stochastic differential equation. The reader learns the construction, proves a convergence theorem that needs only an $L^2$ score error, sees what the best known rates are and what is still open, and meets flow matching. The rung is the point where stochastic analysis (S27) enters machine learning.

## Reader arrives knowing
- Itô calculus, stochastic differential equations, Girsanov's theorem and the Fokker-Planck equation (S27).
- Relative entropy, total variation, Pinsker's inequality (T06.09).
- Gradient methods and convexity (S30); Langevin dynamics as the gradient flow of entropy (T06.12, with S34 optional).
- Neural network approximation and generalization (R-ML-01, R-ML-03) in the form of "a learned function with small $L^2$ error".

## Narrative arc
- Hook: to sample from an unknown distribution, noise it into a Gaussian by a simple SDE, then run the time reversal, which depends on one function, the score of the noised data.
- Turn: the guarantee has to hold when the score is learned only in mean square, and the data distribution may have no smoothness or log-concavity. Girsanov turns the approximation error of the score into a bound on the distance of path measures.
- Payoff: a theorem: if the score is learned to $L^2$ error $\varepsilon$ along the path, sampling is $\tilde O(\varepsilon)$-close in total variation after polynomially many steps, for any data law with finite second moment.

## Beats
1. [NEW] Score matching. The score $\nabla\log p$; Hyvarinen's integration-by-parts loss; denoising score matching (Vincent): regress the noise; why the denoiser is the score of the noised law (Tweedie's formula). Kernel: the cross term in the squared error becomes a divergence, as in Stein's lemma of R-ST-01.
2. [MOVE:DUALIZE] The reverse process. Forward Ornstein-Uhlenbeck process $dX=-X\,dt+\sqrt2\,dW$; time reversal (Anderson 1982): the reverse SDE has drift $Y+2\nabla\log p_{T-t}(Y)$; the probability-flow ODE with the same marginals. Derivation from the Fokker-Planck equation. Delta: reversing time dualizes the drift by the score.
3. [MOVE:APPROXIMATE] Discretization and the main theorem. Exponential integrator; sources of error: initialization at the Gaussian, score error, step size. The KL bound by Girsanov applied to path measures (Chen et al.): for any data law with finite second moment, the total variation error is bounded by terms in the score error, step size and mixing time, with polynomial dependence on dimension and no log-concavity assumption. Kernel: Girsanov bounds KL between two SDEs with the same noise by the integrated squared drift difference.
4. [NEW] Sharper rates. Stochastic localization and the dimension-linear bound of Benton et al.: $\tilde O(d/\varepsilon^2)$ steps for KL error $\varepsilon^2$ under finite second moment (statement and idea, L2); probability flow ODE theory (L1); lower bounds and open problems.
5. [NEW] Why diffusion models can work statistically. The score network as a nonparametric estimator; minimax optimality over Besov densities with ReLU networks (Oko-Akiyama-Suzuki, L1); adaptation to low-dimensional structure (L1); memorization versus generalization as an open question.
6. [MOVE:TRANSLATE] Flows and interpolants. Continuity equation, vector fields transporting a base law to the data; flow matching and stochastic interpolants (Lipman; Albergo-Vanden-Eijnden): regress the conditional velocity; diffusion as a special case; connection to optimal transport (S34, L1).
7. [NEW] Guidance, conditioning and inference-time control (L1); GANs and normalizing flows as comparison points (L1); discrete diffusion (L1).

## Problems
**P1** [discover · compute · tags: RANDOMIZE] @beat-2 — For the data law $N(m,\sigma^2)$ in dimension one, solve the forward OU process, write the exact score at time $t$, and simulate the reverse SDE. Compare with the probability flow ODE. *Why:* the exactly solvable case that lets the reader see all pieces.
**P2** [forge · prove · tags: DUALIZE] @beat-2 — Derive the reverse-time drift from the Fokker-Planck equation without invoking Anderson's theorem. *Why:* the proof the reader will reuse.
**P3** [forge · prove · tags: STA-T-024, BOUND] @beat-1 — Prove the identity between the explicit score matching loss and the denoising loss up to a constant. *Why:* Stein's lemma in new clothes.
**P4** [forge · prove · tags: BOUND, APPROXIMATE] @beat-3 — Use Girsanov to bound $\mathrm{KL}$ between two diffusions with the same noise and drifts differing by $\delta_t$ in terms of $\int\mathbb E|\delta_t|^2\,dt$. *Why:* the single inequality the main theorem rests on.
**P5** [wield · estimate · tags: BOUND, FIX] @beat-3 — Bound the error from initializing at $N(0,I)$ instead of the true marginal at time $T$, via the exponential decay of KL along the OU flow. *Why:* the second error term.
**P6** [probe · counterexample · tags: STA-P-030] @beat-3 — Show that without a finite second moment no polynomial bound in $d$ can hold uniformly, and explain what happens for a heavy-tailed target. *Why:* finds the assumption's role.
**P7** [connect · explain · tags: TRANSLATE] @beat-6 — Write diffusion as a flow-matching problem with a particular interpolant, and identify which choice gives optimal-transport paths for Gaussian data. *Why:* the dictionary between the two frameworks.

## Leaves the reader with
- Terms: score, denoising score matching, forward and reverse process, probability-flow ODE, Tweedie's formula, interpolant, flow matching, stochastic localization.
- Results: reverse-time SDE; diffusion convergence from $L^2$ score error (kernel: Girsanov turns drift error into KL between path measures); dimension-linear step count.

## Removal test
Without this rung D-ML cannot read any recent paper on generative modeling theory; D-PR and D-AP lose their only route to ML sampling.

## Builder notes
Follow Chen et al. for beat 3 in full, Lu's notes for beats 1-2 and the proof structure (opened 2026-12; re-check the version), Chewi's book for Langevin background. This is the fastest-moving topic in D-ML: at build time search arXiv for newer rates (for example for the probability flow ODE and for discrete spaces) and cite only papers opened. Pitfall: the time convention (forward time versus reverse time) differs between papers.

---

---
id: R-ML-05
title: 'Online learning, bandits and reinforcement learning'
kind: field
hours: 22
requires: [S29, S30]
destinations: [D-ML]
moves_used: [BOUND, EXTREMIZE, DUALIZE, FIX, RANDOMIZE, COMPUTE]
cast: [random-walk, graphs]
sources: ['Lattimore and Szepesvari, Bandit Algorithms, Cambridge 2020', 'Hazan, Introduction to Online Convex Optimization, Foundations and Trends in Optimization 2016, arXiv:1909.05207', 'Bubeck and Cesa-Bianchi, Regret analysis of stochastic and nonstochastic multi-armed bandit problems, arXiv:1204.5721', 'Agarwal, Jiang, Kakade and Sun, Reinforcement Learning: Theory and Algorithms, book draft, https://rltheorybook.github.io', 'Jin, Allen-Zhu, Bubeck and Jordan, Is Q-learning provably efficient?, NeurIPS 2018, arXiv:1807.03765', 'Foster, Kakade, Qian and Rakhlin, The statistical complexity of interactive decision making, arXiv:2112.13487']
---
# R-ML-05 Online learning, bandits and reinforcement learning

## Purpose
Learning from data that depend on past actions needs a different theory from learning from an i.i.d. sample. The reader learns regret as the right measure, proves the standard upper and lower bounds for experts, bandits and Markov decision processes, and sees the modern unification through the decision-estimation coefficient. The rung also supplies the theory behind policy gradient and exploration.

## Reader arrives knowing
- Convex optimization, mirror descent and online gradient descent at L2 (S30).
- Concentration inequalities and martingale methods (S29, T06.10); Azuma-Hoeffding.
- Markov chains and stationary distributions; fixed points by contraction (T06.11, T04.03).
- Zero-sum games and the minimax theorem (T09.13).

## Narrative arc
- Hook: a gambler faces $K$ slot machines with unknown payouts. Playing the best-looking one forever fails; playing at random wastes time. What is the best tradeoff?
- Turn: define regret against the best fixed arm; the optimal regret is $\sqrt{KT}$ up to logarithms, proved matched by an upper bound with optimism and a lower bound by a change-of-measure argument.
- Payoff: the same ideas, optimism and change of measure, extend to Markov decision processes and to policy gradient, and a single quantity characterizes the complexity of interactive learning.

## Beats
1. [NEW] Online convex optimization. Regret; online gradient descent with regret $O(GD\sqrt T)$; follow-the-regularized-leader and mirror descent with the Bregman divergence; the experts problem and Hedge with regret $\sqrt{(T\log N)/2}$; lower bounds by a random-walk argument; online-to-batch conversion. Kernel: regret telescopes against a potential function.
2. [MOVE:EXTREMIZE] Stochastic bandits. Explore-then-commit; UCB with regret $O(\sum_i\log T/\Delta_i)$ by concentration and a union bound; Thompson sampling (L2). Lower bound of Lai and Robbins by change of measure: $\liminf\mathrm{Regret}/\log T\ge\sum_i\Delta_i/\mathrm{KL}_i$; minimax $\sqrt{KT}$ lower bound by a two-point or Fano argument. Delta: the lower bound is Le Cam's method of S29 for sequential data.
3. [NEW] Adversarial and linear bandits. EXP3 with regret $O(\sqrt{TK\log K})$; importance weighting; linear bandits and LinUCB with regret $\tilde O(d\sqrt T)$ (L2); contextual bandits and the reduction to regression oracles (L1).
4. [MOVE:FIX] Markov decision processes. Value functions, Bellman equations as fixed points; value and policy iteration converge by contraction with factor $\gamma$; performance difference lemma; planning cost. Kernel: the Bellman operator is a $\gamma$-contraction in sup norm.
5. [NEW] Sample complexity with a generative model. The minimax rate $\tilde\Theta(SA/((1-\gamma)^3\varepsilon^2))$ samples (statement, with the plug-in proof idea, L2); tabular exploration: UCB-VI and optimistic Q-learning with regret $\tilde O(\sqrt{H^3SAT})$ (Jin et al.), L2; lower bounds by reduction to bandits.
6. [NEW] Policy gradient. The policy gradient theorem; gradient domination and global convergence in the tabular softmax case; failure with function approximation and the role of distribution shift (Agarwal-Kakade-Lee-Mahajan, L2).
7. [NEW] A unifying view. Function approximation: Bellman rank, eluder dimension (L1); the decision-estimation coefficient of Foster et al. as a necessary and sufficient measure for interactive learning (L1); games and no-regret dynamics (L2); preference learning and learning from human feedback (L1).

## Problems
**P1** [discover · compute · tags: RANDOMIZE] @beat-2 — Simulate $\epsilon$-greedy, explore-then-commit and UCB on a 10-armed Gaussian bandit and plot regret against $\log T$. *Why:* the reader sees the log and square-root regimes.
**P2** [forge · prove · tags: BOUND] @beat-1 — Prove the regret bound for Hedge with learning rate $\sqrt{8\log N/T}$ using a potential function. *Why:* the potential method in its simplest form.
**P3** [forge · prove · tags: BOUND, STA-T-021] @beat-2 — Prove UCB's regret bound by conditioning on the good event that all confidence intervals hold. *Why:* the template for all optimism proofs.
**P4** [forge · prove · tags: EXTREMIZE, STA-T-022] @beat-2 — Prove the $\Omega(\sqrt{KT})$ minimax lower bound via a change of measure between $K$ bandit instances. *Why:* the lower bound technique of S29 on interactive data.
**P5** [forge · prove · tags: FIX] @beat-4 — Show the Bellman optimality operator is a $\gamma$-contraction and that the greedy policy for $\varepsilon$-accurate $Q$ is $2\gamma\varepsilon/(1-\gamma)$-optimal. *Why:* the standard planning guarantee.
**P6** [wield · prove · tags: BOUND] @beat-6 — Prove the performance difference lemma, and use it to derive the policy gradient theorem. *Why:* the identity every policy-gradient proof uses.
**P7** [probe · counterexample · tags: STA-P-030] @beat-5 — Construct a MDP where a greedy exploration policy has regret linear in $T$ while UCB-style exploration has sublinear regret. *Why:* shows why exploration needs optimism, not just data.

## Leaves the reader with
- Terms: regret, experts, exploration-exploitation, optimism, UCB, importance weighting, Bellman operator, performance difference, policy gradient, decision-estimation coefficient.
- Results: Hedge and mirror descent regret; UCB regret and the Lai-Robbins bound (kernel: change of measure); contraction of the Bellman operator; global convergence of tabular policy gradient.

## Removal test
Without this rung D-ML cannot read bandit or reinforcement learning theory, and D-OC (stochastic control) and D-IT (sequential decision) lose a route into sequential learning.

## Builder notes
Follow Lattimore-Szepesvari chapters 7-8, 15-16 for beat 2-3; Hazan for beat 1; the RL theory book chapters 1-4 and 8 for beats 4-6; Foster et al. for beat 7. Pitfall: the horizon convention (discounted versus episodic) differs; fix one per beat. Check the generative-model sample-complexity statement against the source.

---

---
id: D-IT
title: 'Information theory'
arxiv: cs.IT (math.IT)
msc: ['94A', '94B', '81P']
ladder: [S29, S33, R-IT-01, R-IT-02, R-IT-03, R-IT-04, R-IT-05, F1, F2]
optional: [S30]
hours: 215
as_of: '2026-12'
---
# D-IT Information theory

## Scope
Information theory studies how much can be communicated, compressed or learned, and by what constructions. It began with Shannon's 1948 theorems on source and channel coding. Its main parts today are Shannon theory (limits of compression, channel coding, multi-user and network problems, finite-blocklength refinements), coding theory (explicit codes and their decoders: algebraic, sparse-graph, polar, list-decodable), quantum information (entropy, channels and codes for quantum systems) and the use of entropy and information inequalities as proof tools in statistics, combinatorics and probability. The destination is mathematical: the subject, as arXiv's math.IT mirror of cs.IT, shades into discrete mathematics and probability. Its neighbors here are D-CS (complexity and pseudorandomness), D-CO (entropy methods and codes from graphs), D-ST (minimax theory), D-ML (generalization), D-OA and D-MP (quantum information), and D-NTA (codes from curves).

## The ladder
Trunk prerequisites: T11.08 (information, codes and cryptography), T11.07 (quantum computation), T06.09 and T06.10 (limit theorems and martingales), T09.13 (convexity), T05.06 (finite fields), T03.07 (singular values) and T05.12 (tensor products).

1. **S29 High-dimensional probability and learning theory** (22 h). Concentration and VC theory for R-IT-01 and R-IT-03.
2. **S33 Advanced complexity and pseudorandomness** (22 h; used lightly). Expanders and PCPs for R-IT-02 and R-IT-05.
3. **R-IT-01 Shannon theory in depth** (22 h). Types, finite blocklength, Gaussian and multi-user channels, rate-distortion, zero-error capacity.
4. **R-IT-02 Coding theory II** (22 h). List decoding, codes from curves, LDPC and polar codes, Reed-Muller codes.
5. **R-IT-03 Information-theoretic methods in statistics, combinatorics and probability** (20 h). Shearer, entropic additive combinatorics, minimax lower bounds, entropy power.
6. **R-IT-04 Quantum information theory** (22 h). Channels, quantum entropy, Holevo-Schumacher-Westmoreland, entanglement, stabilizer codes.
7. **R-IT-05 High-dimensional expanders, locally testable codes and quantum LDPC codes** (22 h). The 2021 to 2022 breakthroughs.
8. **F1 Frontier map** (20 h). **F2 Apprenticeship** (40 h or more).

Optional: S30 Convex optimization (20 h), for readers who will work on capacity computation, the Lovasz theta function or information-theoretic optimization (used lightly in R-IT-01). The rungs R-IT-01 to R-IT-03 can be read in any order after S29 except that R-IT-03 needs R-IT-01.

## Frontier seed
Each item below was checked against its arXiv abstract page (or the cited page) in December 2026, unless marked.

### Landmark results
- **Polar codes.** Arikan showed that channel polarization yields capacity-achieving codes with $O(N\log N)$ encoding and decoding and block error probability $O(N^{-1/4})$ for binary-input symmetric channels. arXiv:0807.3917 (2008; IEEE Transactions on Information Theory 2009).
- **Reed-Muller codes achieve capacity.** Kudekar, Mondelli, Sasoglu and Urbanke proved it for the binary erasure channel under MAP decoding, for all rates (arXiv:1505.05831, 2015); Abbe and Sandon proved it for symmetric channels (arXiv:2304.02509, 2023), work that received the 2025 IEEE Information Theory Society Paper Award according to an EPFL news item.
- **Quantum additivity fails.** Hastings constructed random counterexamples to additivity of minimum output entropy, so entangled inputs can increase classical capacity of a quantum channel. arXiv:0809.3972 (Nature Physics 5, 2009).
- **Locally testable codes with constant rate, distance and locality.** Dinur, Evra, Livne, Lubotzky and Mozes, using left-right Cayley complexes. arXiv:2111.04808 (2021).
- **Asymptotically good quantum LDPC codes.** Panteleev and Kalachev, by lifted products over non-abelian groups, also giving good classical locally testable LDPC codes. arXiv:2111.03654 (2021).
- **Quantum Tanner codes.** Leverrier and Zemor gave a simplified variant with linear distance and better distance estimates. arXiv:2202.13641 (2022).
- **List-decoding capacity for Reed-Solomon codes.** Brakensiek, Gopi and Makam showed generic Reed-Solomon codes achieve list-decoding capacity (arXiv:2206.05256); Alrabiah, Guo, Guruswami, Li and Zhang improved the field size to linear (arXiv:2304.09445, with a version dated 2025).
- **Marton's conjecture in characteristic 2.** Gowers, Green, Manners and Tao proved the polynomial Freiman-Ruzsa conjecture over $\mathbb{F}_2$. arXiv:2311.05762 (2023). The proof uses entropy; that is the reason this item is on a destination for information theory, but the abstract page I opened does not itself mention entropy, so confirm in R-IT-03.
- **Sparse quantum codes near the hashing bound.** Komoto and Kasai built quantum LDPC codes approaching the hashing bound with decoding cost linear in the number of qubits. arXiv:2412.21171 (version of 2025).
- **Courtade-Kumar in the high-noise regime.** Samorodnitsky proved the conjecture for noise level within a constant of 1/2; the general case remains open per the abstract. arXiv:1508.01464.

### Active programs and open problems
- The Courtade-Kumar conjecture on the most informative Boolean function.
- Capacity of the deletion channel and of other channels with synchronization errors; the interference channel and general broadcast channel.
- Explicit codes with list-decoding at capacity over small alphabets, and optimal list sizes.
- Quantum LDPC codes with good parameters and practical decoders; fault tolerance with constant overhead.
- Do Reed-Muller codes achieve capacity on all binary-input memoryless symmetric channels at all rates, and with what error probability? Check the literature for the current state.
- Quantum capacity: is there a computable formula; how large is the gap between known bounds?
- Entropic and information-theoretic proofs of further combinatorial conjectures, extending the Marton proof to odd characteristic and integers.

### On-ramps
- Cover and Thomas, *Elements of Information Theory*, 2nd edition, Wiley, 2006.
- Polyanskiy and Wu, *Information Theory: From Coding to Learning*, Cambridge University Press (prepublication version at people.lids.mit.edu/yp/homepage/data/itbook-export.pdf; I opened it).
- Guruswami, Rudra and Sudan, *Essential Coding Theory*, free draft at cse.buffalo.edu/faculty/atri/courses/coding-theory/book/.
- Richardson and Urbanke, *Modern Coding Theory*, Cambridge University Press, 2008.
- Wilde, *Quantum Information Theory*, 2nd edition, Cambridge University Press, 2017.
- Vasic, Savin, Pacenti, Borah and Raveendran, *Quantum low-density parity-check codes*, arXiv:2510.14090 (2025), a review aimed at information theorists.
- Breuckmann and Eberhardt, *Quantum low-density parity-check codes*, PRX Quantum 2 (2021) 040101.

### Where the field talks
arXiv cs.IT (math.IT), quant-ph and cs.CC; journals IEEE Transactions on Information Theory, Information and Inference, Quantum, Communications in Mathematical Physics (for quantum information); conferences ISIT, ITW, Allerton, and for theory-leaning coding results STOC, FOCS and QIP. The IEEE Information Theory Society newsletter lists open problems and award papers.

## F1 Frontier map: instructions for this field
Search the last 24 months of cs.IT, quant-ph and cs.CC; the programs of ISIT, STOC, FOCS and QIP; and the IEEE Information Theory Society award pages. Verify every seed item, especially the status of capacity results for Reed-Muller and polar codes, the state of quantum LDPC codes (parameters, decoders, hardware proposals), and further list-decoding results. Select six to ten threads: finite-blocklength and dispersion; polar and RM codes; list decoding; sparse-graph codes and spatial coupling; high-dimensional expanders and locally testable codes; quantum LDPC codes and decoders; quantum capacity and additivity; entropy methods in combinatorics; information and learning. Open every paper cited. Tie each technique to a rung: types and information density to R-IT-01, algebraic and polarization arguments to R-IT-02, entropy inequalities to R-IT-03, stabilizer and CSS methods to R-IT-04, expansion to R-IT-05. Say plainly when a method (random matrix methods for capacity, proofs by recursive boosting and the deeper homological methods for codes) lies beyond the ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Arikan, *Channel polarization* (arXiv:0807.3917), the erasure-channel case. Reproduce the martingale argument and implement encoding for $N=16$.
2. Leverrier and Zemor, *Quantum Tanner codes* (arXiv:2202.13641). Reproduce the commutation of $X$ and $Z$ checks and the structure of the distance proof on a small group.
3. Brakensiek, Gopi and Makam, *Generic Reed-Solomon codes achieve list-decoding capacity* (arXiv:2206.05256), reading the reduction from list decoding to the existence of a generic matrix with a prescribed zero pattern (this needs the paper's own background, so the builder must prepare a reading guide).
4. Samorodnitsky, *On the entropy of a noisy function* (arXiv:1508.01464), if the reader is drawn to analysis on the cube.

Starter exercises:
- For $N=64$ and the erasure channel, compute the exact erasure probabilities of the polarized channels and compare the good fraction with $1-\delta$. Known; computation sharpens intuition.
- Test the Courtade-Kumar conjecture by computer for all Boolean functions on 4 and 5 variables at several noise levels. Probably known; check the literature before claiming anything.
- Compute the distance and rate of hypergraph products of small classical codes and compare with the quantum Gilbert-Varshamov bound. Known.
- Find the smallest $L$ at which some stabilizer code on the torus beats the toric code in $kd^2/n$. Open-ended; examine the Bravyi-Poulin-Terhal bound first.
- Estimate by simulation the finite-blocklength rate gap for polar codes against the normal approximation. Known qualitatively; quantities depend on the decoder.

## Honest notes
A 215-hour ladder reaches the main theorems of Shannon theory, the principal code families and the quantum basics, and the main ideas of the 2021 to 2022 breakthroughs, but not their full proofs; nor does it reach network information theory beyond the basics, information theory of learning and inference as a full subject, or the analytic methods (such as spatial coupling and scaling-exponent analysis) of modern coding research. Algebraic-geometry codes are taught in R-IT-02 with Riemann-Roch stated, because the trunk's curve theory (Book 10) is not a prerequisite; a reader who has it can skip the statement. The orchestrator's topic list also named information-theoretic methods in statistics and combinatorics, now R-IT-03, and quantum information, now R-IT-04 with the code part also in R-IT-05; I made locally testable codes a separate rung because the 2021 results sit between coding theory and complexity. Not verified: Polyanskiy-Poor-Verdu and Lovasz cited from memory of their standard references; the identification of the Marton proof as entropic. The EPFL page confirms the 2025 award; I did not open an IEEE page.

---

---
id: R-IT-01
title: 'Shannon theory in depth'
kind: field
hours: 22
requires: [T11.08, S29]
destinations: [D-IT]
moves_used: [BOUND, RANDOMIZE, SPLIT, EXTREMIZE, DUALIZE, DOUBLE-COUNT]
cast: [random-walk, gaussian-bell, graphs]
sources: ['Cover and Thomas, Elements of Information Theory, 2nd ed., Wiley (2006)', 'Csiszar and Korner, Information Theory: Coding Theorems for Discrete Memoryless Systems, 2nd ed., Cambridge University Press (2011)', 'Polyanskiy and Wu, Information Theory: From Coding to Learning, Cambridge University Press (2025), prepublication version at people.lids.mit.edu/yp/homepage/data/itbook-export.pdf', 'Polyanskiy, Poor and Verdu, Channel coding rate in the finite blocklength regime, IEEE Transactions on Information Theory 56 (2010) 2307-2359', 'El Gamal and Kim, Network Information Theory, Cambridge University Press (2011)', 'Lovasz, On the Shannon capacity of a graph, IEEE Transactions on Information Theory 25 (1979) 1-7']
---
# R-IT-01 Shannon theory in depth

## Purpose
T11.08 proved Shannon's theorems for one source and one channel in the limit of long blocks. This rung teaches the toolkit that research papers use: types, information density, finite-blocklength bounds, Gaussian and multi-user channels, rate-distortion, and the zero-error theory with its link to semidefinite programming. The reader can read the first half of a current information theory paper and know every standard step.

## Reader arrives knowing
- Entropy, mutual information, relative entropy, the noisy channel coding theorem by random coding (T11.08).
- Concentration inequalities and large deviations (S29, T06.09).
- Lagrangian duality and KKT conditions (T09.13).
- Graph theory and Shannon-style counting (T11.02).

## Narrative arc
- Hook: Shannon's theorem says rate below capacity is achievable as block length goes to infinity. A communication engineer asks: at length 1000 and error $10^{-3}$, how much rate do I lose?
- Turn: The answer is a Gaussian approximation, $C-\sqrt{V/n}\,Q^{-1}(\varepsilon)$, with a second constant (dispersion) that measures the fluctuation of information density.
- Payoff: The reader owns a one-page proof of the capacity theorem from a single inequality, a finite-length refinement, and a surprising semidefinite bound on graph capacity that settled a problem open for twenty years.

## Beats
1. [MOVE:DOUBLE-COUNT] Types (L3). Number of types is polynomial in $n$; the type class of $P$ has size between $(n+1)^{-|\mathcal X|}2^{nH(P)}$ and $2^{nH(P)}$; Sanov's theorem and the Chernoff-Stein lemma: the best error exponent for testing $P_0$ against $P_1$ with the other error bounded is $D(P_0\Vert P_1)$. Kernel: count sequences by their type, and each type class by multinomials.
2. [MOVE:RANDOMIZE] One-shot channel coding (L2). Feinstein's threshold bound; the converse by the meta-converse; information density and its variance. Finite blocklength: $\log M^*(n,\varepsilon)=nC-\sqrt{nV}Q^{-1}(\varepsilon)+O(\log n)$ for the binary symmetric channel and others (statement, L2). Strong converse (L2).
3. [MOVE:EXTREMIZE] Gaussian channels (L3). Capacity $\tfrac12\log(1+P/N)$; parallel channels and water-filling by KKT; colored noise; the entropy power inequality stated.
4. [MOVE:SPLIT] Multiple users. Slepian-Wolf theorem for distributed source coding (L3); the multiple-access channel capacity region (L2), with time-sharing and convexity; the degraded broadcast channel (L2); the interference channel as an open problem (L1); network coding and the max-flow min-cut theorem for multicast (Ahlswede, Cai, Li and Yeung; L2).
5. [NEW] Rate-distortion (L2). $R(D)=\min I(X;\hat X)$ over test channels; the Gaussian case $\tfrac12\log(\sigma^2/D)$; achievability by random codebooks and typicality; source-channel separation.
6. [MOVE:BOUND] Zero-error information theory (L2 for the cycle $C_5$). The Shannon capacity $\Theta(G)$ of a graph; Lovasz's theta function $\vartheta(G)$ as a semidefinite program with $\Theta(G)\le\vartheta(G)$; $\Theta(C_5)=\sqrt5$. Kernel: $\vartheta$ is multiplicative under the strong product and bounds the independence number.

## Problems
**P1** [forge · prove · tags: TCS-T-028, DOUBLE-COUNT] @beat-1 — Prove that the number of sequences of type $P$ is at least $(n+1)^{-|\mathcal X|}2^{nH(P)}$. *Why:* the lower bound that makes all type arguments sharp up to polynomial factors.
**P2** [wield · prove · tags: TCS-T-019, PRB-T-011] @beat-1 — Derive Sanov's theorem for a finite alphabet and apply it to the probability that a fair coin shows more than $0.6n$ heads. *Why:* compares the type method with Chernoff.
**P3** [forge · prove · tags: TCS-P-020, RANDOMIZE] @beat-2 — Prove Feinstein's bound: there is a code with $M$ codewords and error at most $\Pr[i(X;Y)\le\log M+\gamma]+2^{-\gamma}$. *Why:* the one-shot form behind every finite-length result.
**P4** [wield · compute · tags: TCS-P-019, EXTREMIZE] @beat-2 — For a binary symmetric channel with crossover $0.11$ compute $C$ and $V$ and estimate the largest rate at $n=1000$, $\varepsilon=10^{-3}$. *Why:* turns the Gaussian approximation into a number.
**P5** [forge · prove · tags: EXTREMIZE, TCS-P-019] @beat-3 — Maximize $\sum_i\tfrac12\log(1+P_i/N_i)$ subject to $\sum P_i=P$ and $P_i\ge0$; derive water-filling. *Why:* the KKT conditions of T09.13 in a classical setting.
**P6** [forge · prove · tags: TCS-T-029] @beat-4 — Prove the converse part of the Slepian-Wolf theorem: lossless coding of correlated $X,Y$ with separate encoders needs rates $R_X\ge H(X\mid Y)$, $R_Y\ge H(Y\mid X)$, $R_X+R_Y\ge H(X,Y)$. *Why:* the standard use of the chain rule and Fano.
**P7** [forge · prove · tags: BOUND] @beat-6 — Prove that $\Theta(C_5)\ge\sqrt5$ by showing the strong square of $C_5$ has an independent set of size 5. Then state what $\vartheta$ gives for the upper bound. *Why:* the zero-error problem Shannon posed and Lovasz solved.
**P8** [probe · counterexample · tags: TCS-T-028] @beat-4 — The multiple-access capacity region of the binary adder channel is not a rectangle. Compute the corner points and explain what time-sharing adds. *Why:* shows why multi-user capacity regions have shape.

## Leaves the reader with
- Terms: type, type class, information density, dispersion, water-filling, test channel, Slepian-Wolf region, capacity region, strong product, Lovasz theta, Shannon capacity of a graph.
- Results: types are polynomial in number; Chernoff-Stein exponent is $D(P_0\Vert P_1)$; Gaussian capacity and water-filling; Slepian-Wolf; $\Theta(C_5)=\sqrt5$ (kernel: lower bound by an explicit 5-set, upper bound by the semidefinite $\vartheta$).

## Removal test
Without this rung D-IT has no route to modern papers on channel coding, multi-user information theory or finite-blocklength limits; D-ST loses a source for minimax lower bounds (via R-IT-03).

## Builder notes
Beats 1 to 3: Cover-Thomas and Csiszar-Korner. Beat 2: Polyanskiy-Poor-Verdu for the dispersion statements. Beats 4 to 5: El Gamal-Kim. Beat 6: Lovasz (1979). Pitfall: give the dispersion formula for each channel exactly, and say that the $O(\log n)$ term does depend on the channel. Check the status of Polyanskiy-Wu: the CUP edition may be out.

---

---
id: R-IT-02
title: 'Coding theory II: list decoding, algebraic-geometry codes and capacity-achieving codes'
kind: field
hours: 22
requires: [T11.08, T05.06, S33]
destinations: [D-IT, D-CS]
moves_used: [TRANSLATE, SPLIT, RANDOMIZE, BOUND, FIX, DUALIZE]
cast: [finite-fields, polynomials, graphs, cubics]
sources: ['Guruswami, Rudra and Sudan, Essential Coding Theory, draft at cse.buffalo.edu/faculty/atri/courses/coding-theory/book/', 'Richardson and Urbanke, Modern Coding Theory, Cambridge University Press (2008)', 'Arikan, Channel polarization: a method for constructing capacity-achieving codes for symmetric binary-input memoryless channels, IEEE Transactions on Information Theory 55 (2009) 3051-3073 (arXiv:0807.3917)', 'Stichtenoth, Algebraic Function Fields and Codes, 2nd ed., Springer (2009)', 'Sipser and Spielman, Expander codes, IEEE Transactions on Information Theory 42 (1996) 1710-1722', 'Abbe and Sandon, A proof that Reed-Muller codes achieve Shannon capacity on symmetric channels, arXiv:2304.02509 (FOCS 2023)']
---
# R-IT-02 Coding theory II

## Purpose
T11.08 gave Hamming, Reed-Solomon and the bounds, and mentioned LDPC and polar codes. This rung proves the main constructions behind modern error correction: unique and list decoding of algebraic codes, codes from curves, iterative decoding of sparse codes, and polar codes. It ends at the 2023 proof that Reed-Muller codes achieve capacity, so the reader sees the open front.

## Reader arrives knowing
- Linear codes, Hamming, Singleton, Gilbert-Varshamov, Reed-Solomon (T11.08).
- Finite fields and polynomial rings (T05.06, T01.09).
- Expanders and the expander mixing lemma (S33).
- Martingale convergence (T06.10), which polar codes use.

## Narrative arc
- Hook: Reed-Solomon codes correct up to half the minimum distance. Can anything correct more? Yes, if one allows a short list of candidates.
- Turn: Algebra and probability trade places. Polynomials give the list-decoding radius; sparse graphs give capacity-approaching codes with linear-time decoders; a martingale gives polar codes.
- Payoff: The reader can prove that polar codes achieve capacity on the erasure channel, and read statements about which classical code families are known to achieve capacity and which only conjecturally.

## Beats
1. [NEW] List decoding (L3 for the counting theorem). Radius $\rho$ is achievable at rate $1-H_q(\rho)-\varepsilon$ by random codes, and no code beats this (list-decoding capacity). Berlekamp-Welch unique decoding of Reed-Solomon as linear algebra (L3); Guruswami-Sudan list decoding to radius $1-\sqrt R$ by multiplicity interpolation (L2); folded Reed-Solomon codes reaching $1-R-\varepsilon$ (L2). Recent: random Reed-Solomon codes achieve list-decoding capacity (L1).
2. [MOVE:TRANSLATE] Codes from curves (L2). A curve over $\mathbb{F}_q$ and a divisor $D$ give the code of evaluations of $L(G)$; Riemann-Roch gives $k\ge\deg G-g+1$ and $d\ge n-\deg G$ (statement of Riemann-Roch only); the Tsfasman-Vladut-Zink theorem gives families beating Gilbert-Varshamov for square $q\ge49$.
3. [MOVE:RANDOMIZE] Sparse codes. Gallager's low-density parity-check codes, Tanner graphs; the Sipser-Spielman bit-flipping decoder for expander codes corrects a linear fraction of errors (L3); belief propagation and density evolution on the erasure channel with its threshold (L3 for the recursion, L2 beyond); spatial coupling (L1).
4. [MOVE:SPLIT] Polar codes (L3 on the erasure channel). The Arikan transform $G_N=B_NF^{\otimes n}$; channel combining and splitting; on the erasure channel the erasure probabilities satisfy $z\mapsto 2z-z^2$ and $z\mapsto z^2$; $Z_n$ is a martingale converging to $\{0,1\}$ almost surely; the fraction of good channels is the capacity. General channels (L2); successive-cancellation decoding with complexity $O(N\log N)$; speed of polarization (L1).
5. [NEW] Reed-Muller codes (L2). Evaluations of low-degree polynomials on $\mathbb{F}_2^m$; distance $2^{m-r}$; affine invariance; the relationship to polar codes; recent results that they achieve capacity on the erasure channel and on symmetric channels (L1).
6. [MOVE:BOUND] Beyond Hamming (L2). Delsarte's linear programming bound by duality; the MRRW bound stated (L1); concatenated codes and Justesen's explicit asymptotically good codes (L2).

## Problems
**P1** [forge · prove · tags: TCS-P-021, RANDOMIZE] @beat-1 — Prove that a random binary code of rate $R<1-H_2(\rho)-\varepsilon$ is $(\rho,L)$ list-decodable with $L=O(1/\varepsilon)$ with high probability, and that rate above this fails. *Why:* the counting theorem that defines the target.
**P2** [forge · algorithm · tags: TCS-P-021, COMPUTE] @beat-1 — Implement Berlekamp-Welch on $[16,8]$ Reed-Solomon over $\mathbb{F}_{17}$ with 4 errors, and say where the argument fails with 5. *Why:* the standard error-locator trick.
**P3** [wield · prove · tags: TCS-P-021] @beat-1 — Show how Guruswami-Sudan interpolation with multiplicity $s$ proves that the degree of the interpolating polynomial is small enough to give radius $1-\sqrt R$. *Why:* the numerology of the algorithm.
**P4** [wield · prove · tags: TCS-P-020] @beat-2 — For a curve of genus $g$ with $n$ rational points, prove the bounds $k\ge\deg G-g+1$ and $d\ge n-\deg G$ for the evaluation code, given Riemann-Roch. *Why:* shows how the genus enters the Singleton gap.
**P5** [forge · prove · tags: TCS-P-021, DOUBLE-COUNT] @beat-3 — Prove that the bit-flipping decoder corrects $\Omega(n)$ errors on a bipartite expander code with expansion above $3/4$. *Why:* the core argument of Sipser-Spielman.
**P6** [wield · compute · tags: TCS-P-019, FIX] @beat-3 — Compute the erasure threshold of the $(3,6)$ regular LDPC ensemble by solving the density evolution fixed-point equation. *Why:* the first density evolution calculation.
**P7** [forge · prove · tags: TCS-P-019, EXTREMIZE] @beat-4 — On the erasure channel with erasure probability $\delta$, the polarization step sends $z$ to $2z-z^2$ or $z^2$ with probability $\tfrac12$ each. Show that $Z_n$ is a bounded martingale, deduce that it converges almost surely, and show the limit lies in $\{0,1\}$ because $2z-z^2=z^2$ only when $z\in\{0,1\}$. *Why:* the proof that polarization happens.
**P8** [probe · explain · tags: TCS-P-021] @beat-5 — Reed-Muller codes have a rate that is not known to achieve capacity on every channel. Which rates and channels are covered by the results in beat 5, and which are open? Check the literature. *Why:* separates what is proved from what is believed.

## Leaves the reader with
- Terms: list decoding, list-decoding capacity, interpolation with multiplicity, folded Reed-Solomon code, algebraic-geometry code, Tanner graph, density evolution, polarization, channel combining and splitting, Reed-Muller code.
- Results: list-decoding capacity $1-H_q(\rho)$; Guruswami-Sudan radius $1-\sqrt R$; Sipser-Spielman linear-fraction decoding; polarization on the erasure channel (kernel: the erasure probability is a bounded martingale with fixed points 0 and 1).

## Removal test
Without this rung D-IT cannot reach coding theory papers from the last twenty years; D-CS loses the coding side of pseudorandomness and LPN.

## Builder notes
Follow Guruswami-Rudra-Sudan for beats 1, 3 and 6; Stichtenoth for beat 2 if the reader has seen curves (otherwise state Riemann-Roch); Arikan for beat 4; Richardson-Urbanke for density evolution. For P7, note that the average of $z^2$ and $2z-z^2$ is $z$, which makes $Z_n$ a bounded martingale; check this against Arikan. The recent random Reed-Solomon results are arXiv:2206.05256 and arXiv:2304.09445; re-check status.

---

---
id: R-IT-03
title: 'Information-theoretic methods in statistics, combinatorics and probability'
kind: field
hours: 20
requires: [R-IT-01, S29]
destinations: [D-IT, D-CO, D-ST]
moves_used: [DOUBLE-COUNT, BOUND, TRANSLATE, EXTREMIZE, DUALIZE, APPROXIMATE]
cast: [graphs, finite-fields, gaussian-bell, random-walk]
sources: ['Polyanskiy and Wu, Information Theory: From Coding to Learning, Cambridge University Press (2025), parts I, V and VI (prepublication version at people.lids.mit.edu/yp/homepage/data/itbook-export.pdf)', 'Radhakrishnan, Entropy and counting, in Computational Mathematics, Modeling and Algorithms, Narosa (2003)', 'Tao, Sumset and inverse sumset theory for Shannon entropy, Combinatorics, Probability and Computing 19 (2010) 603-639', 'Gowers, Green, Manners and Tao, On a conjecture of Marton, arXiv:2311.05762', 'Yu, Assouad, Fano, and Le Cam, in Festschrift for Lucien Le Cam, Springer (1997) 423-435', 'Samorodnitsky, On the entropy of a noisy function, arXiv:1508.01464 (IEEE Transactions on Information Theory 2016)']
---
# R-IT-03 Information-theoretic methods in statistics, combinatorics and probability

## Purpose
Entropy is a tool for proof far outside communication. This rung teaches the main applications: counting by entropy, the entropic route to the polynomial Freiman-Ruzsa theorem, lower bounds for statistical estimation, noise and Boolean functions, the entropy power inequality, and transport-entropy and generalization bounds. The reader leaves able to turn a counting or estimation problem into an entropy inequality.

## Reader arrives knowing
- Entropy, mutual information, Fano's inequality, types and Sanov's theorem (R-IT-01).
- Concentration of measure and VC theory (S29).
- Fourier analysis on $\mathbb{F}_2^n$ and the Gaussian (T05.10, T06.09).
- Minimax risk and decision theory (T06.14).

## Narrative arc
- Hook: How many cubes can you stack so that each of the three coordinate shadows is small? A counting problem about boxes is answered by a three-line inequality for entropy.
- Turn: Entropy is subadditive, and subadditivity, applied to the right random variable, replaces a hard combinatorial argument. Choose the variable cleverly and the answer follows.
- Payoff: The same idea proves the Loomis-Whitney inequality, sharp counts of matchings, and (with a new notion of distance for random variables) the 2023 resolution of Marton's conjecture in characteristic 2.

## Beats
1. [MOVE:DOUBLE-COUNT] Shearer's lemma (L3). If every coordinate lies in at least $k$ of the sets $S_1,\dots,S_m$, then $k\,H(X)\le\sum_jH(X_{S_j})$. Consequences: the Loomis-Whitney inequality $|A|^{2}\le|\pi_{12}(A)||\pi_{13}(A)||\pi_{23}(A)|$ (L3), bounds on triangle counts, and Radhakrishnan's entropy proof of the Bregman-Minc bound on permanents of 0-1 matrices (L2). Kernel: chain rule and "conditioning reduces entropy".
2. [MOVE:TRANSLATE] Entropy in additive combinatorics (L2). The entropic Ruzsa distance $d(X,Y)=H(X'-Y')-\tfrac12H(X)-\tfrac12H(Y)$ for independent copies; it is a pseudo-metric (L3 proof of the triangle inequality using submodularity); Tao's entropic Plunnecke-Ruzsa calculus; the polynomial Freiman-Ruzsa theorem in $\mathbb{F}_2^n$ of Gowers, Green, Manners and Tao with the idea: an entropic decrease argument shows that a random variable with small doubling is close to a uniform subgroup coset.
3. [MOVE:BOUND] Lower bounds in statistics (L3). Fano's method, Le Cam's two-point method, Assouad's lemma; the mutual information method (L2); metric entropy and Yang-Barron (L1). Application: minimax rate of estimating a mean of a Gaussian vector in an $\ell_2$ ball.
4. [NEW] Noise and Boolean functions (L2). Strong data processing inequality; the contraction coefficient of binary symmetric channels; Mrs. Gerber's lemma; the Courtade-Kumar conjecture that the dictator function maximizes $I(f(X);Y)$ for $Y$ a noisy copy of $X\in\{0,1\}^n$; Samorodnitsky's proof for high noise and the status of the conjecture in general (open).
5. [MOVE:APPROXIMATE] Entropy power inequality (L2). Statement $e^{2h(X+Y)}\ge e^{2h(X)}+e^{2h(Y)}$; Fisher information and de Bruijn's identity; entropic central limit theorem (Barron) with idea; the heat equation (T09.05) as monotone flow of entropy.
6. [MOVE:DUALIZE] Transport-entropy and generalization (L2). Pinsker's inequality and the Donsker-Varadhan variational formula; Marton's and Talagrand's transport-entropy inequalities; generalization error of a learning algorithm bounded by $\sqrt{I(S;W)/n}$ (Xu and Raginsky), via the variational formula.

## Problems
**P1** [forge · prove · tags: TCS-T-028, DOUBLE-COUNT] @beat-1 — Prove Shearer's lemma for a cover in which every coordinate is covered at least $k$ times, then deduce Loomis-Whitney. *Why:* the central lemma and its first application.
**P2** [wield · prove · tags: DOUBLE-COUNT] @beat-1 — Use Shearer's lemma on a uniformly random ordered triangle $(x,y,z)$, with each pair an ordered edge among $2m$ choices, to show that a graph with $m$ edges has at most $(2m)^{3/2}$ ordered triangles. *Why:* an entropy proof of a graph-counting result.
**P3** [forge · prove · tags: TCS-T-028, BOUND] @beat-2 — Prove that $d(X,Y)\ge0$ and the triangle inequality $d(X,Z)\le d(X,Y)+d(Y,Z)$ for the entropic Ruzsa distance, using submodularity of entropy. *Why:* the structural fact the PFR argument rests on.
**P4** [probe · counterexample · tags: TCS-T-028] @beat-2 — Show that $d(X,Y)=0$ does not force $X=Y$; find all $X$ in $\mathbb{F}_2^n$ with $d(X,X)=0$. *Why:* exposes that $d$ is a pseudo-distance and identifies the cosets of subgroups as the equality case.
**P5** [forge · prove · tags: STA-P-026, STA-T-008] @beat-3 — Prove Fano's method: if $M$ hypotheses are separated and $\tfrac1M\sum I(\theta;X)\le\beta$, any estimator errs with probability at least $1-(\beta+\log2)/\log M$. Apply to the Gaussian mean problem to get a minimax lower bound. *Why:* the first minimax lower bound by information.
**P6** [wield · estimate · tags: STA-P-026] @beat-3 — Use Le Cam's method to show that estimating the bias of a coin to accuracy $\varepsilon$ with error $1/3$ needs $\Omega(\varepsilon^{-2})$ flips. *Why:* the simplest information lower bound.
**P7** [probe · explain · tags: TCS-T-028] @beat-4 — State the Courtade-Kumar conjecture and check it by hand for $n=2$ and $n=3$ with majority and dictator. *Why:* learn the question from small cases.
**P8** [forge · prove · tags: TCS-T-028, APPROXIMATE] @beat-5 — Verify de Bruijn's identity $\tfrac{d}{dt}h(X+\sqrt t Z)=\tfrac12J(X+\sqrt tZ)$ for a Gaussian $X$, where $Z$ is standard Gaussian and $J$ is Fisher information. *Why:* the simplest case of the heat-flow identity.

## Leaves the reader with
- Terms: Shearer's lemma, Ruzsa distance, doubling, Fano method, Le Cam method, Assouad lemma, strong data processing inequality, Fisher information, entropy power, Donsker-Varadhan formula, transport-entropy inequality.
- Results: Shearer's lemma (kernel: subadditivity from the chain rule); Loomis-Whitney; Fano lower bounds; entropy power inequality (statement); the Xu-Raginsky generalization bound.

## Removal test
Without this rung D-IT loses its links to combinatorics and learning; D-CO loses an entropic route to PFR and counting results; D-ST loses an information view of minimax bounds.

## Builder notes
Beat 2: follow the abstract and introduction of arXiv:2311.05762 and Tao (2010); check which version states which constants. Beat 4: Samorodnitsky (2016). Beat 6: Polyanskiy-Wu chapters on transport and the mutual information method. Pitfall: the entropic proof of PFR needs conditional versions of the triangle inequality; present only the statement if hours run short.

---

---
id: R-IT-04
title: 'Quantum information theory'
kind: field
hours: 22
requires: [T11.07, T03.07, R-IT-01]
destinations: [D-IT, D-CS, D-OA, D-MP]
moves_used: [BOUND, RANDOMIZE, SPLIT, DUALIZE, FIX, TRANSLATE, LINEARIZE]
cast: [matrices-2x2, finite-fields, graphs]
sources: ['Wilde, Quantum Information Theory, 2nd ed., Cambridge University Press (2017)', 'Watrous, The Theory of Quantum Information, Cambridge University Press (2018)', 'Nielsen and Chuang, Quantum Computation and Quantum Information, 10th anniversary ed., Cambridge University Press (2010)', 'Hastings, Superadditivity of communication capacity using entangled inputs, Nature Physics 5 (2009) 255-257 (arXiv:0809.3972)', 'Gottesman, Stabilizer codes and quantum error correction, Caltech PhD thesis (1997), arXiv:quant-ph/9705052', 'Calderbank and Shor, Good quantum error-correcting codes exist, Physical Review A 54 (1996) 1098-1105']
---
# R-IT-04 Quantum information theory

## Purpose
Classical information theory has a quantum counterpart in which entropy, channels and codes survive in changed form, and one theorem (additivity of capacity) breaks. The reader learns states and channels, quantum entropies, the Holevo-Schumacher-Westmoreland theorem, entanglement as a resource, and stabilizer codes. This rung supplies the language of quantum error correction used in R-IT-05 and R-CS-04.

## Reader arrives knowing
- Qubits, unitary gates, measurement (T11.07).
- Spectral theorem and positive semidefinite matrices (T03.07).
- Entropy, capacity, typical sets, random coding (R-IT-01).
- Tensor products of vector spaces (T05.12).

## Narrative arc
- Hook: Classical capacity is additive: using two channels together does not beat using each alone. Hastings showed in 2008 that for quantum channels it fails.
- Turn: States are positive matrices of trace one, channels are completely positive maps, and entropy is $-\operatorname{tr}\rho\log\rho$. Almost every classical inequality has a quantum version, with the strong subadditivity of entropy as the hard one.
- Payoff: A proof of the classical capacity of a quantum channel as a regularized formula, a clear statement of what is and is not additive, and the stabilizer formalism that turns binary codes into quantum codes.

## Beats
1. [NEW] States and channels (L2). Density operators, partial trace, purification; Kraus representation and the Choi matrix; Stinespring dilation (L2, with the idea); trace distance and fidelity.
2. [MOVE:BOUND] Quantum entropy (L3 for the first items). Von Neumann entropy; Klein's inequality $D(\rho\Vert\sigma)\ge0$; subadditivity and the Araki-Lieb inequality; strong subadditivity of Lieb and Ruskai (statement, L2); monotonicity of relative entropy under channels (statement, L2).
3. [MOVE:RANDOMIZE] Compression and classical capacity (L3 for Schumacher). Typical subspaces and Schumacher compression; the Holevo bound $I(X;B)\le\chi$ from monotonicity of relative entropy; the Holevo-Schumacher-Westmoreland theorem: $C(\mathcal N)=\lim_n\tfrac1n\chi(\mathcal N^{\otimes n})$ (L2, with random coding and the pretty good measurement).
4. [MOVE:SPLIT] Entanglement (L3). Schmidt decomposition; teleportation and superdense coding; entropy of entanglement; monogamy (L1); why a pure state's marginals have equal entropy.
5. [MOVE:FIX] Quantum capacity and the failure of additivity (L2). Coherent information; the Lloyd-Shor-Devetak theorem for quantum capacity (statement); additivity of minimum output entropy violated by Hastings, with random-unitary channels whose output entropy is lowered by entangled inputs, which by known equivalences violates additivity of the Holevo quantity (statements only); superactivation (L1); degenerate codes.
6. [NEW] Stabilizer and CSS codes (L3). The Knill-Laflamme conditions; Pauli group and stabilizer subgroups; CSS construction from classical codes $C_2\subseteq C_1$, giving $[[n,k_1-k_2,d]]$ with $d\ge\min(d(C_1),d(C_2^\perp))$; the toric code on an $L\times L$ torus as $[[2L^2,2,L]]$ with stabilizers acting on 4 qubits (L2); the hypergraph product (L2).

## Problems
**P1** [forge · prove · tags: TCS-T-028, BOUND] @beat-2 — Prove Klein's inequality $D(\rho\Vert\sigma)\ge0$ by diagonalizing and applying the classical inequality to a doubly stochastic matrix. *Why:* the quantum entropy toolkit begins here.
**P2** [wield · compute · tags: TCS-P-022, SPLIT] @beat-4 — Compute the reduced states and entropies of the Bell state and of a three-qubit GHZ state. *Why:* first sight of entanglement entropy.
**P3** [forge · prove · tags: TCS-P-022] @beat-4 — Prove the Schmidt decomposition by the singular value decomposition of the coefficient matrix. *Why:* SVD (T03.07) becomes the main tool of entanglement.
**P4** [wield · prove · tags: TCS-P-022, DUALIZE] @beat-4 — Write the teleportation circuit and prove that Bob's state equals Alice's input after the correction. *Why:* an exact calculation with linear algebra.
**P5** [forge · prove · tags: TCS-T-029, BOUND] @beat-3 — Derive the Holevo bound from monotonicity of relative entropy under the partial trace and under measurement. *Why:* the bound that limits what a qubit can carry.
**P6** [wield · prove · tags: TCS-P-021] @beat-6 — From the $[7,4,3]$ Hamming code $C_1$ and its dual $C_2=C_1^\perp\subseteq C_1$, derive the Steane code and give its parameters. *Why:* the first CSS code.
**P7** [forge · prove · tags: TCS-P-021, OBSTRUCT] @beat-6 — On the $L\times L$ toric code, show that stabilizers commute, that $k=2$, and that $d=L$. *Why:* homology of the torus (T07.09) appears as logical operators.
**P8** [probe · explain · tags: TCS-T-028] @beat-5 — Explain what additivity of the Holevo quantity would have said, and why its failure forces the regularized formula in HSW. *Why:* pins down what the Hastings theorem changes.

## Leaves the reader with
- Terms: density operator, channel, Kraus operators, Choi matrix, von Neumann entropy, fidelity, Holevo quantity, Schmidt decomposition, coherent information, stabilizer, logical operator, CSS code, toric code.
- Results: Klein's inequality; Schumacher compression; Holevo bound; HSW theorem (regularized formula); Knill-Laflamme conditions; CSS parameters (kernel: classical $X$ and $Z$ checks commute when $C_2\subseteq C_1$).

## Removal test
Without this rung D-IT has no quantum information; R-IT-05 cannot be read; D-OA loses a bridge to nonlocal games.

## Builder notes
Follow Wilde for beats 2 to 5 and Gottesman or Nielsen-Chuang for beat 6. Beat 5: describe the Hastings example only as a statement; the full proof is beyond the rung. Do not call strong subadditivity "proved here". Check the status of the quantum capacity formula.

---

---
id: R-IT-05
title: 'High-dimensional expanders, locally testable codes and quantum LDPC codes'
kind: field
hours: 22
requires: [R-IT-02, R-IT-04]
destinations: [D-IT, D-CS]
moves_used: [LOCALIZE, OBSTRUCT, SPLIT, SYMMETRIZE, BOUND, DUALIZE]
cast: [graphs, finite-fields, torus]
sources: ['Dinur, Evra, Livne, Lubotzky and Mozes, Locally testable codes with constant rate, distance, and locality, arXiv:2111.04808 (STOC 2022)', 'Panteleev and Kalachev, Asymptotically good quantum and locally testable classical LDPC codes, arXiv:2111.03654 (STOC 2022)', 'Leverrier and Zemor, Quantum Tanner codes, arXiv:2202.13641 (FOCS 2022)', 'Breuckmann and Eberhardt, Quantum low-density parity-check codes, PRX Quantum 2 (2021) 040101', 'Bravyi and Terhal, A no-go theorem for a two-dimensional self-correcting quantum memory based on stabilizer codes, New Journal of Physics 11 (2009) 043029', 'Vasic et al., Quantum low-density parity-check codes, arXiv:2510.14090']
---
# R-IT-05 High-dimensional expanders, locally testable codes and quantum LDPC codes

## Purpose
In 2021 two long-open problems were solved at once: the existence of locally testable codes with constant rate, distance and locality, and of asymptotically good quantum LDPC codes. The tools were Cayley graphs, products of codes and expanding square complexes. The reader learns these tools and reaches the papers.

## Reader arrives knowing
- Tanner graphs, expander codes, linear-time decoding (R-IT-02).
- Stabilizer and CSS codes, homology of the torus (R-IT-04, T07.09).
- Expanders and the expander mixing lemma (S33).
- Cayley graphs and groups acting on graphs (T05.01, T11.05).

## Narrative arc
- Hook: A quantum code must satisfy two conditions at once, one for bit flips and one for phase flips. Can a code with both conditions be sparse, have linear distance and constant rate?
- Turn: Place the code on a square complex built from a group with two generating sets. Local codes live on corners, expansion forces global distance, and the two checks commute by construction.
- Payoff: The reader can follow the structure of the left-right Cayley complex, explain why the classical locally testable code and the quantum Tanner code come from the same object, and see what remains open.

## Beats
1. [NEW] Locally testable codes (L2). Definition: a code is testable with $q$ queries and soundness $\rho$ if a random check of $q$ positions rejects words at distance $\delta$ with probability at least $\rho\delta$; Hadamard code and linearity test (L3); the "$c^3$" problem: constant rate, distance and locality; relations to PCPs (S33).
2. [MOVE:SPLIT] Tanner codes and expansion (L3). A Tanner code on a $d$-regular graph with local code of relative distance $\delta$ has relative distance at least $\delta(\delta-\lambda/d)$ by the expander mixing lemma; products of codes and their robustness; the difference between robust and non-robust products (L2).
3. [MOVE:SYMMETRIZE] Left-right Cayley complexes (L2). For a group $G$ with two symmetric generating sets $A$ and $B$ the squares $\{g,ag,gb,agb\}$ form a complex; the left and right actions commute (kernel); the corner structure gives two Tanner graphs sharing edges; the lifted-product viewpoint (L1).
4. [NEW] Quantum Tanner codes and lifted products (L2). The Leverrier-Zemor code: qubits on squares, $X$ and $Z$ checks given by two classical local codes on rows and columns; why commutation follows from tensor structure; the proof idea for linear distance by an expansion argument; Panteleev-Kalachev lifted products (L1).
5. [MOVE:OBSTRUCT] Homological view (L2). A CSS code as a chain complex $\mathbb{F}_2^{C_2}\to\mathbb{F}_2^{C_1}\to\mathbb{F}_2^{C_0}$; $k$ equals $\dim H_1$; distance as systole and cosystole; hypergraph product of two classical codes gives distance of order $\sqrt n$; Bravyi-Terhal limits on locality (statement). Why geometric locality in two dimensions forbids linear distance.
6. [MOVE:BOUND] Decoding and the road to hardware (L1-L2). Small-set-flip decoding of expander codes; capacity-approaching sparse quantum codes with linear-time decoding (Komoto and Kasai); open problems: practical decoders, fault tolerance with constant overhead; what is known about the hashing bound.

## Problems
**P1** [forge · prove · tags: TCS-P-021, BOUND] @beat-2 — Prove that a Tanner code on a $d$-regular graph with local codes of relative distance $\delta$ and second eigenvalue $\lambda$ has relative distance at least $\delta(\delta-\lambda/d)$. *Why:* the central expansion argument, reused in every beat.
**P2** [wield · prove · tags: TCS-T-015] @beat-1 — Show that the tensor product of two linear codes with minimum distances $d_1,d_2$ has minimum distance $d_1d_2$, and explain why this loss of relative distance to $\delta_1\delta_2$ shows that iterated products cannot give constant distance with constant locality. *Why:* explains why products alone do not suffice.
**P3** [forge · construct · tags: SYMMETRIZE] @beat-3 — For $G=\mathbb{Z}/n\times\mathbb{Z}/n$ with generating sets $A=\{\pm e_1\}$, $B=\{\pm e_2\}$ describe the square complex and identify it with a familiar surface. *Why:* the smallest example, a torus.
**P4** [forge · prove · tags: DUALIZE, TCS-P-021] @beat-5 — Show that for classical parity-check matrices $H_1,H_2$ the hypergraph-product matrices $H_X=(H_1\otimes I\mid I\otimes H_2^{\mathsf T})$ and $H_Z=(I\otimes H_2\mid H_1^{\mathsf T}\otimes I)$ satisfy $H_XH_Z^{\mathsf T}=0$ over $\mathbb{F}_2$. *Why:* commutation of the $X$ and $Z$ checks is the content of the construction.
**P5** [wield · compute · tags: TCS-P-021] @beat-5 — Compute $n$, $k$ and $d$ for the hypergraph product of two copies of the $[7,4,3]$ Hamming code. *Why:* a worked example with a good ratio.
**P6** [probe · explain · tags: OBSTRUCT] @beat-5 — Explain why the Bravyi-Terhal bound for stabilizer codes on a 2D lattice rules out linear distance and what feature of the Cayley complex avoids the obstruction. *Why:* locates the geometric obstruction.
**P7** [connect · critique · tags: TCS-P-021] @beat-6 — A paper claims a quantum code with rate $0.5$ and linear-time decoding near the hashing bound. List what a referee should check (assumed noise model, decoder, distance versus threshold behavior). *Why:* trains reading claims about codes.

## Leaves the reader with
- Terms: locally testable code, soundness, robust product, left-right Cayley complex, quantum Tanner code, lifted product, hypergraph product, systole, cosystole, qLDPC conjecture.
- Results: Tanner-code distance by expander mixing; hypergraph product commutes; statement of the $c^3$-LTC theorem and of the asymptotically good qLDPC theorem (with the structure of their proofs).

## Removal test
Without this rung D-IT stops at the classical theory and the reader cannot read papers on locally testable or quantum LDPC codes; D-CS loses the HDX thread behind new PCP results.

## Builder notes
Read the abstracts and introductions of the three 2021-22 papers listed, and Breuckmann-Eberhardt for context. Do not reproduce the distance proofs in full. The construction details differ among the three papers (lifted products over non-abelian groups versus squares); say so. Check recent follow-ups and decoder results at build time. The cast slug torus is used for P3.

---

---
id: D-CS
title: 'Theoretical computer science'
arxiv: cs.CC, cs.DS, cs.CR
msc: ['68', '03D15', '94A60']
ladder: [S30, S29, S33, R-CS-01, R-CS-02, R-CS-03, R-CS-04, R-CS-05, F1, F2]
optional: [S32]
hours: 230
as_of: '2026-12'
---
# D-CS Theoretical computer science

## Scope
Theoretical computer science asks what can be computed, at what cost, and what can be proved about the answer. Its main subfields are algorithms (how fast can a problem be solved), complexity (why some problems seem to resist every algorithm), cryptography (using that resistance as a resource), quantum computation (what changes if the machine obeys quantum mechanics) and learning theory (what can be inferred from examples, and at what computational cost). It is mathematics in method: theorems, reductions, and lower bounds proved by algebra, combinatorics, analysis and probability. Its nearest neighbors here are D-CO (extremal and spectral methods), D-IT (coding and entropy), D-OC (convex optimization), D-ML (learning), D-LO (computability and proof complexity) and D-OA (through nonlocal games).

## The ladder
The trunk units a reader must have are T11.04 to T11.08, T06.10 and T06.14, T09.13, T05.10, T03.07 and T05.06.

1. **S30 Convex optimization and first-order methods** (20 h). Supplies the optimization used in modern graph algorithms.
2. **S29 High-dimensional probability and learning theory** (22 h). Concentration, VC theory and sketching tools.
3. **S33 Advanced complexity and pseudorandomness** (22 h). PCP theorem, expanders, derandomization, communication and quantum classes. The common core of the field.
4. **R-CS-01 Algorithms II: spectral, continuous and sublinear methods** (20 h). Multiplicative weights, sketching, Laplacian solvers, SDP rounding, interior-point flows, property testing.
5. **R-CS-02 Complexity II: lower bounds, meta-complexity and proof complexity** (22 h). Circuit lower bounds, the algorithmic method, time versus space, resolution, the sensitivity theorem.
6. **R-CS-03 Foundations of cryptography** (20 h). Reductions as proofs, pseudorandomness, zero knowledge, lattices, obfuscation.
7. **R-CS-04 Quantum computing theory** (22 h). Polynomial method, hidden subgroup, QMA, nonlocal games and MIP*.
8. **R-CS-05 Average-case complexity, learning and computational-statistical gaps** (20 h). Learning, planted problems, the low-degree method, unique games.
9. **F1 Frontier map** (20 h). **F2 Apprenticeship** (40 h or more).

Optional: S32 Additive combinatorics and higher-order Fourier analysis (20 h), for readers heading to communication complexity lifting, pseudorandomness from additive combinatorics and lower bounds via Gowers norms. A reader may take R-CS-01 to R-CS-05 in any order after S33, except that R-CS-03 is best read before R-CS-05.

## Frontier seed
Each item below was checked against its arXiv, ECCC, ePrint or journal abstract page in December 2026, unless marked.

### Landmark results
- **MIP*=RE.** Ji, Natarajan, Vidick, Wright and Yuen proved that a classical verifier with entangled provers can decide every recursively enumerable language; this refutes Connes' embedding conjecture. arXiv:2001.04383 (2020).
- **Maximum flow in almost-linear time.** Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva compute exact maximum and minimum-cost flows in $m^{1+o(1)}$ time. arXiv:2203.00671 (2022).
- **The 2-to-2 games theorem.** Khot, Minzer and Safra proved that pseudorandom sets in the Grassmann graph expand almost perfectly, completing the 2-to-2 conjecture. Annals of Mathematics 198 (2023), 1-92.
- **Sensitivity conjecture.** Huang showed that every induced subgraph of the $n$-cube on more than half the vertices has maximum degree at least $\sqrt n$; sensitivity and degree of a Boolean function are polynomially related. arXiv:1907.00847 (2019).
- **Indistinguishability obfuscation from well-founded assumptions.** Jain, Lin and Sahai built obfuscation from subexponential hardness of four assumptions. IACR ePrint 2020/1003 (STOC 2021).
- **One-way functions and Kolmogorov complexity.** Liu and Pass showed one-way functions exist exactly when time-bounded Kolmogorov complexity is mildly hard on average. arXiv:2009.11514 (2020).
- **Near-maximum circuit lower bounds.** Chen, Hirahara and Ren: a language in symmetric exponential time with one bit of advice needs circuits of size at least $2^n/n$. arXiv:2309.12912 (2023).
- **Tree Evaluation and square-root space.** Cook and Mertz put Tree Evaluation in space $O(\log n\log\log n)$ (ECCC TR23-174, 2023); building on it, Williams proved that time $t$ can be simulated in space about $\sqrt{t\log t}$ (arXiv:2502.17779, 2025; STOC 2025 best paper per the SIGACT page).
- **Beating Dijkstra's sorting barrier.** Duan, Mao, Mao, Shu and Yin gave a deterministic $O(m\log^{2/3}n)$ algorithm for single-source shortest paths with non-negative weights in directed graphs. arXiv:2504.17033 (2025; STOC 2025 best paper).
- **Faster matrix multiplication.** Alman, Duan, Vassilevska Williams, Xu, Xu and Zhou: $\omega<2.371177$. arXiv:2404.16349v2 (2024). Later bounds may exist.
- **Efficient quantum factoring.** Regev: a quantum algorithm for factoring with about $\sqrt n$ runs of a circuit of $n^{3/2}$ gates, under a number-theoretic heuristic. arXiv:2308.06572 (2023).
- **QMA versus QCMA.** Bostanci, Haferkamp, Nirkhe and Zhandry constructed a classical oracle separating the two (arXiv:2511.09551; reported as a STOC 2026 best paper on the Columbia news page). The same listing names Chen, Chen, Cui, Pires and Stockwell on monotonicity testing needing almost $\sqrt n$ queries; I did not open that paper.
- Also named in the SIGACT best-paper list for STOC 2025: Bafna, Minzer, Vyas and Yun, *Quasi-linear size PCPs with small soundness from HDX*; I have the title only.

### Active programs and open problems
- P versus NP, and superlinear circuit lower bounds for any explicit function in NP.
- Is $\omega=2$? Is there a combinatorial route to fast matrix multiplication?
- Derandomization: is $\mathrm{BPP}=\mathrm{P}$? Is Tree Evaluation in $\mathrm{L}$?
- The Unique Games Conjecture, and its relation to the 2-to-2 theorem.
- Obfuscation and public-key cryptography from standard lattice assumptions alone; post-quantum security.
- The quantum PCP conjecture.
- The log-rank conjecture in communication complexity.
- Whether almost-linear algorithms extend to shortest paths with negative weights, matching and other flow-like problems.
- Computational-statistical gaps: the low-degree conjecture and planted clique.

### On-ramps
- Arora and Barak, *Computational Complexity: A Modern Approach*, Cambridge University Press, 2009.
- Wigderson, *Mathematics and Computation*, Princeton University Press, 2019.
- Goldreich, *Computational Complexity: A Conceptual Perspective*, Cambridge University Press, 2008; and *Foundations of Cryptography*, 2001 and 2004.
- de Wolf, *Quantum Computing: Lecture Notes*, arXiv:1907.09415.
- Rao and Yehudayoff, *Communication Complexity and Applications*, Cambridge University Press, 2020.
- O'Donnell, *Analysis of Boolean Functions*, Cambridge University Press, 2014.
- Goldreich's "My Choices" pages at wisdom.weizmann.ac.il/~oded/MC list and annotate recent papers.

### Where the field talks
arXiv cs.CC, cs.DS, cs.CR and quant-ph; the Electronic Colloquium on Computational Complexity (eccc.weizmann.ac.il); IACR ePrint (eprint.iacr.org). Conferences STOC, FOCS, SODA, CCC, ITCS, CRYPTO, QIP. Journals: Journal of the ACM, SIAM Journal on Computing, Computational Complexity, Theory of Computing. Simons Institute programs.

## F1 Frontier map: instructions for this field
Search the last 24 months of cs.CC, cs.DS, cs.CR and quant-ph, ECCC and ePrint, and the accepted-paper lists and best-paper pages of STOC, FOCS and CCC. Check each seed item: has the matrix multiplication bound moved, has the shortest-path result been extended, has the square-root space simulation been improved or applied, and has any open problem above fallen? Choose six to ten threads, one per cluster: flows and shortest paths; matrix multiplication; time versus space; circuit lower bounds and meta-complexity; PCPs and hardness of approximation with high-dimensional expanders; cryptography after iO; quantum complexity; average-case hardness. Open every paper cited. Tie each technique to a rung: spectral and SDP methods to R-CS-01, lower-bound methods to R-CS-02, reductions to R-CS-03, polynomial method to R-CS-04, low-degree method to R-CS-05. Say plainly when a technique, such as high-dimensional expanders or the dynamic data structures behind maximum flow, lies beyond the ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Huang, *Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture* (arXiv:1907.00847). Short and self-contained. Reproduce the interlacing argument and the signed matrix.
2. Liu and Pass, *On one-way functions and Kolmogorov complexity* (arXiv:2009.11514). Reproduce the direction from one-way functions to hardness of $K^t$ and the key lemma that links them.
3. Cook and Mertz, *Tree Evaluation is in space $O(\log n\log\log n)$* (ECCC TR23-174), then Williams (arXiv:2502.17779) if time allows. Reproduce the algebraic encoding of the tree's values and the space bound for a small tree.
4. Goemans and Williamson max-cut analysis as a warm-up for a more recent SDP paper, chosen with the reader at build time.

Starter exercises:
- Find the largest induced subgraph of the $n$-cube with maximum degree below $\sqrt n$ for small $n$ by computer and compare with Huang's bound. Known question; counting for small $n$ is new to the reader.
- Compute the CHSH-like quantum value of another two-player XOR game by semidefinite programming. Known theory (Tsirelson), small cases are exercises.
- Run multiplicative weights on random zero-sum games and plot regret against $\sqrt{T\log N}$; vary learning rates. Known.
- For small circuits, compute the minimum circuit size of all Boolean functions on four inputs, and compare with the counting bound. Probably known; check the literature before claiming anything.
- Compare the rate of the sweep-cut spectral partitioning with the optimum on small random graphs. Known folklore; novelty is unlikely.

## Honest notes
A 230-hour ladder reaches the language and main tools of the field, not its machinery: it does not teach the data structures behind almost-linear flows, the proof that PCPs exist with high-dimensional expanders, the details of lattice-based obfuscation, or the proof of MIP*=RE. The field-rung topics differ from the orchestrator's first list in one way: PCPs, hardness of approximation and unique games are split between S33 and R-CS-05 instead of forming a separate rung. Not verified: the claims "almost linear for negative weights", "BPP=P" and similar open-problem statements rest on my general knowledge, not on a source opened here. The STOC 2026 best-paper claims come from a university news page; the SIGACT page did not yet list 2026. The abstract page for MIP*=RE showed a version dated late 2026; the original submission was January 2020.

---

---
id: R-CS-01
title: 'Algorithms II: spectral, continuous and sublinear methods'
kind: field
hours: 20
requires: [T11.06, T11.05, S30, S29]
destinations: [D-CS]
moves_used: [LINEARIZE, SPLIT, RANDOMIZE, APPROXIMATE, DUALIZE, BOUND, COMPUTE]
cast: [graphs, random-walk, function-spaces]
sources: ['Arora, Hazan, Kale, The multiplicative weights update method: a meta-algorithm and applications, Theory of Computing 8 (2012) 121-164', 'Vishnoi, Lx = b: Laplacian solvers and their algorithmic applications, Foundations and Trends in Theoretical Computer Science 8 (2012)', 'Williamson and Shmoys, The Design of Approximation Algorithms, Cambridge University Press (2011), ch. 6 and 26', 'Goldreich, Introduction to Property Testing, Cambridge University Press (2017)', 'Woodruff, Sketching as a tool for numerical linear algebra, Foundations and Trends in Theoretical Computer Science 10 (2014)']
---
# R-CS-01 Algorithms II: spectral, continuous and sublinear methods

## Purpose
Classical algorithms (T11.06) are discrete: sort, search, augment. Since about 2004 the fastest algorithms for graph problems have come from continuous mathematics: eigenvectors, convex optimization and random projections. The reader learns this toolkit and can then read recent papers on nearly-linear-time graph algorithms, streaming and sketching, semidefinite rounding and property testing.

## Reader arrives knowing
- Graph algorithms, flows as linear programs, randomized algorithms, approximation ratios (T11.06, T11.02).
- Spectral graph theory, Cheeger's inequality, expanders (T11.05).
- Convex duality and gradient methods; mirror descent as an idea (T09.13, S30).
- Concentration inequalities and the Johnson-Lindenstrauss lemma (S29).

## Narrative arc
- Hook: Max-flow on a graph with a million edges once took minutes with augmenting paths. Today's fastest algorithms never augment: they solve a sequence of electrical-flow problems, that is, linear systems.
- Turn: A graph is a matrix. LINEARIZE a combinatorial problem, solve a Laplacian system, round the answer back.
- Payoff: A reader can follow the architecture of the almost-linear-time maximum flow algorithm (2022) and can place sketching, streaming and testing results on one map: trade exactness for time or space, and say how much.

## Beats
1. [NEW] Multiplicative weights (L3). A learner reweights experts by $e^{-\eta\cdot\text{loss}}$ and loses at most $O(\sqrt{T\log N})$ more than the best expert. Consequences: approximate zero-sum games and LP feasibility. Kernel: the total weight shrinks by a factor controlled by the loss, and the best expert's weight is a lower bound on it.
2. [MOVE:RANDOMIZE] Sketching and streaming (L2 with L3 for the first example). Count the second moment $F_2$ of a stream with the AMS sketch; Johnson-Lindenstrauss as a sketch; count-min for heavy hitters; lower bounds by reduction from communication complexity, stated.
3. [MOVE:SPLIT] Spectral graph algorithms. Cheeger's inequality as an algorithm: sort the second eigenvector and cut at the best threshold (L3). Effective resistance and electrical flow (L3). Spectral sparsification: every graph has a weighted subgraph with $O(n/\varepsilon^2)$ edges approximating the Laplacian quadratic form (L2, with the barrier-potential idea).
4. [MOVE:COMPUTE] Laplacian solvers (L2). A system $Lx=b$ is solved in $\tilde O(m)$ time: preconditioning by a sparser graph, recursive chains, and why Laplacians (unlike general matrices) admit this.
5. [MOVE:APPROXIMATE] Semidefinite rounding (L3 for max-cut). Relax $\pm1$ variables to unit vectors, round by a random hyperplane, and obtain ratio $\alpha_{GW}=\min_\theta \tfrac{2\theta}{\pi(1-\cos\theta)}\approx0.878$. Kernel: a random hyperplane separates two unit vectors with probability angle over $\pi$.
6. [MOVE:LINEARIZE] Interior-point and electrical-flow methods (L2). Newton's method on a barrier gives a path to the optimum; for flows each Newton step is a Laplacian solve. Then the architecture of almost-linear-time max-flow (L1): repeatedly find an approximate minimum-ratio cycle in a dynamic data structure.
7. [NEW] Property testing and fast matrix multiplication. The linearity test of Blum, Luby and Rubinfeld (L3, by Fourier analysis on the cube); testing in the dense graph model (L2). Tensor rank, Strassen, the exponent $\omega$ and the laser method as a statement of what is known (L1).

## Problems
**P1** [forge · prove · tags: TCS-T-018, BOUND] @beat-1 — Prove the multiplicative weights regret bound by the potential argument, then set $\eta$ to optimize it. *Why:* the reader builds the one lemma behind half the algorithms of the unit.
**P2** [wield · algorithm · tags: TCS-P-004, DUALIZE] @beat-1 — Use multiplicative weights to find an $\varepsilon$-optimal strategy in a zero-sum game with payoff matrix entries in $[0,1]$ and bound the iterations. *Why:* connects to the minimax theorem of T09.13.
**P3** [forge · prove · tags: TCS-T-019, TCS-P-012] @beat-2 — Show that the AMS estimator is unbiased for $F_2$ and bound its variance; deduce a $(1\pm\varepsilon)$ estimate with probability $1-\delta$ in $O(\varepsilon^{-2}\log\delta^{-1}\log n)$ space. *Why:* median-of-means is the standard amplification.
**P4** [wield · prove · tags: SPLIT, TCS-P-001] @beat-3 — Prove that the sweep cut of the second eigenvector of the normalized Laplacian finds a set of conductance at most $\sqrt{2\lambda_2}$. *Why:* turns Cheeger's inequality (T11.05) into an algorithm.
**P5** [forge · prove · tags: TCS-T-023, APPROXIMATE] @beat-5 — Prove that random-hyperplane rounding cuts an edge with probability $\theta/\pi$, and deduce ratio $\alpha_{GW}$. Find a graph on which the vector relaxation has gap close to $\alpha_{GW}$ or explain why the 5-cycle gives a gap of about $0.884$. *Why:* the reader meets an integrality gap.
**P6** [wield · compute · tags: LINEARIZE, TCS-T-007] @beat-6 — On a path with one extra edge, compute the electrical flow from one end to the other and read off effective resistance. Say why electrical flow is not a maximum flow. *Why:* the reader sees what an interior-point step actually computes.
**P7** [forge · prove · tags: TCS-P-011] @beat-7 — Write the acceptance probability of the linearity test as $\tfrac12+\tfrac12\sum_S\hat f(S)^3$ and deduce that a function rejected with probability $\varepsilon$ is $\varepsilon$-close to a linear function. *Why:* a first property-testing proof.
**P8** [probe · explain · tags: COMPUTE] @beat-4 — A solver for $Lx=b$ needs $L$ to be a Laplacian. Give a symmetric positive semidefinite matrix for which the sparsification step of beat 3 cannot work as stated, and say what property fails. *Why:* clarifies what Laplacians have.

## Leaves the reader with
- Terms: regret, multiplicative weights, sketch, stream, heavy hitter, spectral sparsifier, Laplacian solver, effective resistance, electrical flow, SDP relaxation, integrality gap, property tester, tensor rank, $\omega$.
- Results: multiplicative weights regret $O(\sqrt{T\log N})$ (kernel: potential argument); Goemans-Williamson ratio 0.878 (kernel: hyperplane cuts with probability angle over $\pi$); sweep cuts realize Cheeger's inequality; BLR linearity test.

## Removal test
Without this rung D-CS loses the modern algorithmic toolkit and the reader cannot parse any paper on flows, solvers, sketching or SDP rounding. D-OC loses no required rung.

## Builder notes
Follow Arora-Hazan-Kale for beat 1; Vishnoi for beats 3 to 4; Williamson-Shmoys for beat 5; Goldreich for beat 7. For beat 6 read the abstract and introduction of Chen, Kyng, Liu, Peng, Probst Gutenberg, Sachdeva, Maximum flow and minimum-cost flow in almost-linear time (arXiv:2203.00671, FOCS 2022), and state only what it states. The current value of the matrix multiplication exponent changes often; check arXiv:2404.16349 and later versions. Pitfall: do not claim solvers are $O(m)$; they are $m\cdot\mathrm{polylog}$.

---

---
id: R-CS-02
title: 'Complexity II: lower bounds, meta-complexity and proof complexity'
kind: field
hours: 22
requires: [S33]
destinations: [D-CS]
moves_used: [TRANSLATE, EXTREMIZE, BOUND, FIX, APPROXIMATE, SPLIT]
cast: [machines, graphs, finite-fields, polynomials]
sources: ['Arora and Barak, Computational Complexity: A Modern Approach, Cambridge University Press (2009), ch. 6, 14, 22', 'Jukna, Boolean Function Complexity, Springer (2012)', 'Williams, Nonuniform ACC circuit lower bounds, Journal of the ACM 61 (2014), article 2', 'Ben-Sasson and Wigderson, Short proofs are narrow: resolution made simple, Journal of the ACM 48 (2001) 149-169', 'Williams, Simulating time with square-root space, arXiv:2502.17779 (STOC 2025)', 'Huang, Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture, Annals of Mathematics 190 (2019) 949-955']
---
# R-CS-02 Complexity II: lower bounds, meta-complexity and proof complexity

## Purpose
S33 explains why strong circuit lower bounds are hard (natural proofs) and surveys proof complexity at the level of recognition. This rung teaches the lower bounds that do exist, the algorithmic method that produced the best of them, the study of complexity of complexity itself, and the new results on time versus space. After it the reader can read current complexity papers and knows which techniques have been proved to fail.

## Reader arrives knowing
- Complexity classes, reductions, diagonalization and the natural-proofs barrier (T11.07, S33).
- Expanders, pseudorandom generators and derandomization (S33).
- Fields and polynomial interpolation over $\mathbb{F}_q$ (T05.06, T01.09).
- The Fourier transform on $\mathbb{F}_2^n$ and spectra of graphs (T05.10, T11.05).

## Narrative arc
- Hook: We cannot prove that SAT needs more than linear-size circuits, yet we can prove that parity needs exponential size for constant-depth circuits. What exactly is different about the models where we win?
- Turn: Lower bounds come from algorithms. A slightly-better-than-brute-force algorithm for a circuit class yields a lower bound against it (TRANSLATE).
- Payoff: The 2025 theorem that time $t$ can be simulated in space about $\sqrt{t}$, and the sensitivity theorem, one page of linear algebra after a decade open.

## Beats
1. [NEW] Constant-depth circuits (L3 for the Razborov-Smolensky argument, L2 for the switching lemma). Parity is not in $\mathrm{AC}^0$ by H\aa stad's switching lemma (idea); MOD$_3$ is not in $\mathrm{AC}^0[2]$ by approximating circuits with low-degree polynomials over $\mathbb{F}_2$. Kernel: each gate is approximated by a low-degree polynomial, but parity-like functions are far from all of them.
2. [MOVE:TRANSLATE] The algorithmic method (L2). A faster-than-$2^n$ satisfiability algorithm for ACC circuits implies $\mathrm{NEXP}\not\subseteq\mathrm{ACC}^0$ (Williams). Kernel: if NEXP had small circuits, nondeterministic time hierarchy plus the SAT algorithm would contradict itself. Then near-maximum circuit lower bounds for symmetric exponential time with one bit of advice (Chen, Hirahara, Ren) as a statement (L1).
3. [MOVE:FIX] Hardness versus randomness, reversed (L2). Derandomizing polynomial identity testing implies circuit lower bounds (Kabanets-Impagliazzo, stated); the two directions together say algorithms and lower bounds are the same subject.
4. [NEW] Meta-complexity (L2). The minimum circuit size problem and time-bounded Kolmogorov complexity $K^t$; the equivalence of one-way functions with mild average-case hardness of $K^t$ (Liu-Pass, stated, used in R-CS-03); hardness of MCSP and why it is not known to be NP-hard (L1).
5. [MOVE:BOUND] Proof complexity (L2). Resolution; the width-size relationship (Ben-Sasson and Wigderson, L3 on the main inequality); exponential lower bounds for pigeonhole principle (Haken, L2); cutting planes and polynomial calculus (L1); what a SAT solver is proving.
6. [NEW] Space and time (L2). Tree Evaluation in space $O(\log n\log\log n)$ (Cook-Mertz); the new simulation of time $t$ by space $\tilde O(\sqrt t)$ (Williams): the proof idea of block-respecting computations and tree evaluation as a subroutine; what this does to the picture of P versus PSPACE.
7. [MOVE:SPLIT] Query complexity and the sensitivity theorem (L3). Block sensitivity, degree, certificate complexity; Huang's proof via a signed adjacency matrix $A_n$ of the cube with $A_n^2=nI$ and Cauchy interlacing. Kernel: an induced subgraph on more than half the vertices has largest eigenvalue at least $\sqrt n$, hence a vertex of degree at least $\sqrt n$.

## Problems
**P1** [forge · prove · tags: TCS-T-015, BOUND] @beat-1 — Show that the OR of $m$ bits is computed, on all but a $2^{-k}$ fraction of inputs, by the degree-$k$ polynomial $1-\prod_{j=1}^{k}(1-\langle r_j,x\rangle)$ over $\mathbb{F}_2$ for suitably chosen vectors $r_j$ (choose them at random and average). *Why:* the gate-approximation lemma at the heart of Razborov-Smolensky.
**P2** [wield · prove · tags: TCS-T-012] @beat-2 — Use the nondeterministic time hierarchy to prove that if SAT on circuits of size $m$ can be solved in time $2^n/n^{\omega(1)}$ for $n$-bit inputs, some language in NEXP lacks polynomial-size circuits of the corresponding kind. Where is the speedup used? *Why:* the reader traces the TRANSLATE step.
**P3** [probe · critique · tags: TCS-T-014] @beat-2 — A student claims the algorithmic method proves $\mathrm{P}\ne\mathrm{NP}$ from any algorithm for circuit SAT. Find the error. *Why:* distinguishes what class the speedup applies to.
**P4** [wield · prove · tags: TCS-T-011] @beat-4 — Show that the minimum circuit size problem is in NP, and that a polynomial-time algorithm for it would break any pseudorandom function. *Why:* the first fact in meta-complexity.
**P5** [forge · prove · tags: TCS-P-010, INDUCT] @beat-5 — Prove that any resolution refutation of an unsatisfiable $k$-CNF has size at least $\exp(\Omega((w-k)^2/n))$, where $w$ is the least width of any refutation of the formula, $k$ the width of its initial clauses and $n$ the number of variables (Ben-Sasson and Wigderson). *Why:* reduces size lower bounds to width.
**P6** [wield · estimate · tags: COMPUTE] @beat-6 — Given an algorithm using $T$ steps, compare $T/\log T$, $\sqrt{T\log T}$ and $T^{1/3}$ for $T=2^{60}$, and say which bound each result gives. *Why:* calibrates what "square-root space" buys.
**P7** [forge · prove · tags: SPLIT, EXTREMIZE] @beat-7 — Define $A_n$ recursively by $A_1=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$ and $A_{n}=\begin{psmallmatrix}A_{n-1}&I\\I&-A_{n-1}\end{psmallmatrix}$; prove $A_n^2=nI$ and that $A_n$ has trace zero, so eigenvalues $\pm\sqrt n$ each with multiplicity $2^{n-1}$. *Why:* the algebraic engine of Huang's proof.
**P8** [connect · prove · tags: TCS-T-028] @beat-7 — Finish Huang's proof: use interlacing to show that an induced subgraph on $2^{n-1}+1$ vertices has an eigenvalue at least $\sqrt n$, then bound its largest degree. *Why:* completes a recent theorem from one lemma.

## Leaves the reader with
- Terms: switching lemma, ACC, algorithmic method, easy witness, MCSP, $K^t$, resolution width, block-respecting computation, sensitivity, certificate complexity.
- Results: parity not in $\mathrm{AC}^0$; $\mathrm{NEXP}\not\subseteq\mathrm{ACC}^0$ (kernel: speedup contradicts hierarchy); width-size resolution; sensitivity theorem (kernel: signed cube matrix squares to $nI$).

## Removal test
Without this rung D-CS has no route into the lower-bound literature. D-CO loses a source of spectral technique but no required rung.

## Builder notes
Beat 2: follow Williams (2014); the Chen-Hirahara-Ren result is arXiv:2309.12912. Beat 6: Cook-Mertz is ECCC TR23-174 and STOC 2024; Williams is arXiv:2502.17779. Check later versions, since this is a young result. Pitfall: the Razborov-Smolensky bound is for MOD$_q$ against $\mathrm{AC}^0[p]$ with $p,q$ distinct primes; state it exactly.

---

---
id: R-CS-03
title: 'Foundations of cryptography'
kind: field
hours: 20
requires: [T11.08, S33]
destinations: [D-CS]
moves_used: [TRANSLATE, RANDOMIZE, OBSTRUCT, FIX, BOUND]
cast: [machines, finite-fields, integers]
sources: ['Goldreich, Foundations of Cryptography, vol. 1 (2001) and vol. 2 (2004), Cambridge University Press', 'Katz and Lindell, Introduction to Modern Cryptography, 3rd ed., CRC Press (2020)', 'Regev, On lattices, learning with errors, random linear codes, and cryptography, Journal of the ACM 56(6) (2009), article 34', 'Peikert, A decade of lattice cryptography, Foundations and Trends in Theoretical Computer Science 10 (2016) 283-424', 'Liu and Pass, On one-way functions and Kolmogorov complexity, arXiv:2009.11514 (FOCS 2020)', 'Jain, Lin and Sahai, Indistinguishability obfuscation from well-founded assumptions, IACR ePrint 2020/1003 (STOC 2021)']
---
# R-CS-03 Foundations of cryptography

## Purpose
T11.08 showed RSA and Diffie-Hellman as constructions. This rung shows cryptography as a theory: definitions that can be proved against, assumptions ranked by strength, and reductions that carry them. The reader can read a paper on lattice schemes, zero knowledge or obfuscation and judge what its security claim means.

## Reader arrives knowing
- One-way functions, RSA, discrete logarithm (T11.08); reductions and NP-completeness (T11.07).
- Randomized and non-uniform complexity, pseudorandom generators (S33).
- Finite fields and polynomial interpolation (T05.06, T01.09).
- Concentration bounds (T06.10, T11.04).

## Narrative arc
- Hook: "This scheme is secure" is meaningless without saying against whom, from what assumption, and what security means. A definition is a game.
- Turn: Everything in private-key cryptography follows from one assumption, a one-way function, by a chain of reductions TRANSLATE-ing hardness into randomness, then into encryption.
- Payoff: A map of the field into five worlds ranked by the strength of what is assumed, and the news that one point on the map is now reached from standard assumptions.

## Beats
1. [NEW] Definitions (L3). Negligible functions; computational indistinguishability; one-way function; the hybrid argument. A security proof is a reduction: an adversary against the scheme becomes an adversary against the assumption, with polynomial overhead.
2. [MOVE:TRANSLATE] Hardness into randomness (L3 for the first two items). Hard-core bits and the Goldreich-Levin theorem: if an adversary predicts $\langle r,x\rangle$ better than guessing from $f(x)$ and $r$, it can list-decode and invert $f$. Then pseudorandom generators from one-way permutations; the HILL theorem for general one-way functions (L2, idea only); pseudorandom functions by the GGM tree (L3).
3. [NEW] Encryption and authentication (L3 on definitions). CPA security from a pseudorandom function; message authentication codes; the gap between secure against passive and against active adversaries. Public-key encryption from trapdoor permutations (L2).
4. [NEW] Zero knowledge (L2). Interactive proofs for graph isomorphism and the three-coloring protocol of Goldreich, Micali and Wigderson; simulator definition; commitment schemes; the Fiat-Shamir transform and what is lost (L1).
5. [NEW] Lattices (L2). Short integer solution and learning with errors; Regev's reduction from worst-case lattice problems to LWE (idea, L2); public-key encryption from LWE; fully homomorphic encryption and bootstrapping (L1).
6. [MOVE:RANDOMIZE] Secrets and computation. Shamir secret sharing (L3, by interpolation); oblivious transfer and Yao's garbled circuits (L2); the BGW protocol (L1). Information-theoretic security versus computational security.
7. [MOVE:OBSTRUCT] The map of worlds (L2). Impagliazzo's five worlds; black-box separations (L1); one-way functions are equivalent to mild average-case hardness of time-bounded Kolmogorov complexity (Liu-Pass, L2 statement); indistinguishability obfuscation and its construction from four well-founded assumptions (Jain-Lin-Sahai, L1); what post-quantum security means after Shor.

## Problems
**P1** [forge · prove · tags: TCS-T-027, BOUND] @beat-1 — Use a hybrid argument to prove that if $G$ is a length-doubling generator and $G'(s)=G(G(s)_{\text{left}})\Vert G(s)_{\text{right}}$ then $G'$ is a pseudorandom generator stretching further. *Why:* the standard form of every hybrid proof.
**P2** [forge · prove · tags: TCS-T-026, TRANSLATE] @beat-2 — Prove Goldreich-Levin for the case where the predictor is correct with probability $3/4+\varepsilon$. *Why:* the pairwise-independence step is the whole idea.
**P3** [wield · prove · tags: TCS-T-026] @beat-2 — Build a pseudorandom function from a length-doubling generator by the GGM tree and prove its security with a hybrid over tree levels. *Why:* the reader builds the standard reduction.
**P4** [wield · critique · tags: TCS-P-018] @beat-3 — A scheme encrypts by $c=m\oplus F_k(0)$ with the same key each time. Give the attack and state which definition it violates. *Why:* separates deterministic from CPA-secure encryption.
**P5** [forge · construct · tags: RANDOMIZE] @beat-4 — Write a simulator for the three-coloring protocol and explain which assumption makes the simulated transcript indistinguishable. *Why:* the reader meets a simulator proof.
**P6** [wield · prove · tags: TCS-P-017] @beat-6 — Prove that Shamir sharing with threshold $t$ over $\mathbb{F}_p$ leaks nothing to $t-1$ parties and allows reconstruction by $t$. *Why:* secrecy and recovery are two facts about interpolation.
**P7** [probe · counterexample · tags: TCS-T-017] @beat-7 — Show that if pseudorandom generators exist with security against all polynomial-time adversaries, then no such generator is secure against adversaries running in exponential time. *Why:* sets the stage for derandomization versus cryptography.
**P8** [connect · explain · tags: OBSTRUCT] @beat-7 — Place each of RSA, LWE encryption, one-way functions, indistinguishability obfuscation on the map of worlds and say what would follow if each failed. *Why:* turns the map into a tool.

## Leaves the reader with
- Terms: negligible, indistinguishability, hybrid argument, hard-core predicate, pseudorandom function, CPA security, zero knowledge, simulator, commitment, LWE, SIS, garbled circuit, obfuscation.
- Results: Goldreich-Levin (kernel: predicting an inner product lets one list-decode a Hadamard codeword); pseudorandom function from generator (kernel: tree of generators with hybrid by level); Shamir sharing; one-way functions and $K^t$ (statement).

## Removal test
Without this rung D-CS has no cryptography; the reader cannot read a paper from CRYPTO, Eurocrypt or the cryptography track of STOC. D-IT loses nothing required.

## Builder notes
Beats 1 to 4 follow Goldreich vol. 1 and vol. 2 or Katz-Lindell. Beat 5: Regev (2009) and Peikert (2016). Beat 7: the Liu-Pass theorem is a statement about mild average-case hardness, not worst-case; state it carefully, and check the current status of obfuscation constructions, which have seen follow-up work. Do not write security claims about concrete parameters.

---

---
id: R-CS-04
title: 'Quantum computing theory'
kind: field
hours: 22
requires: [T11.07, T03.07, S33]
destinations: [D-CS]
moves_used: [BOUND, SPLIT, LINEARIZE, DUALIZE, FIX, TRANSLATE, RANDOMIZE]
cast: [roots-of-unity, matrices-2x2, graphs]
sources: ['de Wolf, Quantum Computing: Lecture Notes, arXiv:1907.09415', 'Watrous, The Theory of Quantum Information, Cambridge University Press (2018)', 'Nielsen and Chuang, Quantum Computation and Quantum Information, 10th anniversary ed., Cambridge University Press (2010)', 'Kitaev, Shen and Vyalyi, Classical and Quantum Computation, American Mathematical Society (2002)', 'Aaronson and Arkhipov, The computational complexity of linear optics, Theory of Computing 9 (2013) 143-252', 'Ji, Natarajan, Vidick, Wright and Yuen, MIP*=RE, arXiv:2001.04383']
---
# R-CS-04 Quantum computing theory

## Purpose
T11.07 gave qubits, Grover and Shor. S33 listed the quantum classes. This rung builds the proof techniques of the field: lower bounds for quantum queries, the hidden subgroup framework, the quantum analog of NP, nonlocal games, and error correction in outline. The reader can read current quantum complexity papers, including the 2020 theorem that entangled provers decide every recursively enumerable language.

## Reader arrives knowing
- Qubits, unitary gates, measurement, Grover and Shor (T11.07).
- Spectral theorem and singular values (T03.07); characters of finite abelian groups (T05.10).
- Complexity classes with oracles, QMA and BQP as definitions (S33).
- Semidefinite programming as an idea (T09.13).

## Narrative arc
- Hook: Grover finds a needle in $\sqrt N$ steps. Why not $\log N$? A proof that no quantum algorithm can, is a proof about polynomials.
- Turn: Algorithms and proofs both live in the Fourier analysis of finite abelian groups. DUALIZE the group, and the hidden subgroup problem becomes sampling from characters.
- Payoff: A proof architecture for MIP*=RE and for oracle separations between QMA and QCMA, with the reader knowing what each ingredient is for.

## Beats
1. [MOVE:BOUND] Quantum query lower bounds (L3 for the polynomial method). After $T$ queries the acceptance probability is a real polynomial of degree at most $2T$ in the input bits; Grover is optimal by comparing with the degree of symmetrized OR. The adversary method as a semidefinite bound (L2).
2. [MOVE:SPLIT] Phase estimation and the hidden subgroup problem (L3 for abelian groups). Simon's problem and Shor's algorithm as sampling a character orthogonal to the hidden subgroup, then solving linear equations. Non-abelian cases and the connection to lattice problems (L1). Regev's 2023 multi-dimensional factoring idea (L1).
3. [MOVE:LINEARIZE] Hamiltonian simulation and linear algebra (L2). Product formulas; the idea of qubitization and quantum singular value transformation; the HHL linear-system algorithm and why input and output assumptions matter; dequantization of recommendation systems (Tang) (L1).
4. [NEW] QMA and local Hamiltonians (L2). The class QMA; the local Hamiltonian problem is QMA-complete (Kitaev, via a history-state construction); Hamiltonians as the quantum analog of constraint satisfaction; the quantum PCP conjecture stated (L1); the 2025 oracle separation of QMA from QCMA (L1).
5. [MOVE:FIX] Nonlocal games (L3 for CHSH and Tsirelson). The CHSH game has classical value $3/4$ and quantum value $\cos^2(\pi/8)$; Tsirelson's bound by vectors and semidefinite programming. Then MIP*, the entangled value, the compression idea of MIP*=RE, and the refutation of Connes' embedding conjecture (L1).
6. [NEW] Error correction in outline (L2). Stabilizer codes, Knill-Laflamme conditions, CSS codes, the threshold theorem stated; a pointer to R-IT-04 and R-IT-05 for the coding side.
7. [MOVE:RANDOMIZE] Quantum advantage (L2). Boson sampling and the permanent; why exact sampling is hard unless the polynomial hierarchy collapses; what is not known for noisy devices.

## Problems
**P1** [forge · prove · tags: TCS-T-031, BOUND] @beat-1 — Show that after $T$ queries to a bit string $x$ each amplitude of the final state is a polynomial of degree at most $T$ in the $x_i$, so the acceptance probability has degree at most $2T$. *Why:* the first lemma of the polynomial method.
**P2** [wield · prove · tags: TCS-T-031] @beat-1 — Use the symmetrization of a polynomial that approximates OR on $\{0,1\}^N$ to prove that approximate degree is $\Omega(\sqrt N)$, citing Markov's inequality. *Why:* the quantitative form of Grover's optimality.
**P3** [wield · compute · tags: TCS-T-030, SPLIT] @beat-2 — Run Simon's algorithm by hand for $n=3$ and hidden string $s=101$; list the constraints obtained and recover $s$. *Why:* the hidden subgroup pattern in the smallest example.
**P4** [forge · prove · tags: TCS-P-023] @beat-2 — For $f(x)=a^x\bmod N$, express the reduction from factoring to order finding, and say which step is quantum. *Why:* locates the quantum content of Shor.
**P5** [wield · compute · tags: TCS-T-030] @beat-5 — Write the quantum strategy for CHSH explicitly as measurements on a Bell pair and compute its winning probability. *Why:* the value $\cos^2(\pi/8)$ is derived, not quoted.
**P6** [forge · prove · tags: DUALIZE, TCS-P-022] @beat-5 — Prove that the quantum value of CHSH is at most $\cos^2(\pi/8)$ using unit vectors and a $2\times2$ argument. *Why:* Tsirelson's bound, in the form that generalizes to SDP.
**P7** [probe · critique · tags: TCS-P-023] @beat-3 — A paper claims an exponential quantum speedup for solving $Ax=b$. List the assumptions on $A$ and on the output that must hold for the claim to be meaningful. *Why:* trains reading of speedup claims.
**P8** [connect · explain · tags: TCS-T-014] @beat-4 — Explain why an oracle separation of QMA from QCMA does not show that the two classes differ without an oracle, and what it does show about any future proof that they are equal. *Why:* the meaning of relativized results.

## Leaves the reader with
- Terms: approximate degree, adversary bound, hidden subgroup, history state, local Hamiltonian, nonlocal game, entangled value, stabilizer code, boson sampling.
- Results: polynomial method (kernel: acceptance probability has degree at most twice the number of queries); abelian hidden subgroup algorithm; CHSH quantum value $\cos^2(\pi/8)$; statements of MIP*=RE and Kitaev's theorem.

## Removal test
Without this rung D-CS has no quantum computing theory; D-OA loses its link to nonlocal games through MIP*=RE.

## Builder notes
Beats 1 to 2 and 6: de Wolf. Beat 4: Kitaev-Shen-Vyalyi and Watrous; the QMA versus QCMA oracle result is arXiv:2511.09551 (Bostanci, Haferkamp, Nirkhe, Zhandry), which the builder must re-check, since oracle separations of this kind have a history of revisions. Beat 5 follows the abstract and introduction of MIP*=RE only. Check the current status of Regev's factoring algorithm and quantum advantage claims at build time.

---

---
id: R-CS-05
title: 'Average-case complexity, learning and computational-statistical gaps'
kind: field
hours: 20
requires: [S29, S33]
destinations: [D-CS]
moves_used: [BOUND, TRANSLATE, SPLIT, RANDOMIZE, APPROXIMATE]
cast: [graphs, finite-fields, gaussian-bell]
sources: ['Kearns and Vazirani, An Introduction to Computational Learning Theory, MIT Press (1994)', 'O’Donnell, Analysis of Boolean Functions, Cambridge University Press (2014)', 'Kunisky, Wein and Bandeira, Notes on computational hardness of hypothesis testing: predictions using the low-degree likelihood ratio, arXiv:1907.11636', 'Bogdanov and Trevisan, Average-case complexity, Foundations and Trends in Theoretical Computer Science 2(1) (2006)', 'Khot, Minzer and Safra, Pseudorandom sets in Grassmann graph have near-perfect expansion, Annals of Mathematics 198 (2023) 1-92']
---
# R-CS-05 Average-case complexity, learning and computational-statistical gaps

## Purpose
Worst-case hardness says nothing about the random instance, and random instances are what statistics, learning and cryptography use. The reader learns the language of average-case hardness and learning, the evidence by which a problem is believed hard, and the 2-to-2 and Unique Games thread that organizes hardness of approximation.

## Reader arrives knowing
- Concentration, VC dimension and sample complexity (S29).
- PCP theorem, hardness of approximation, expanders, pseudorandomness (S33).
- Fourier analysis on $\mathbb{F}_2^n$ (T05.10).
- Hypothesis testing and the likelihood ratio (T06.14).

## Narrative arc
- Hook: Finding a clique of size $\log n$ in a random graph is easy. Finding one of size $\tfrac12\log n$ planted in it seems hard, and nobody can prove it. Why believe it?
- Turn: Evidence of hardness comes in layers: reductions, lower bounds in restricted algorithm families, and predictions by low-degree polynomials.
- Payoff: The reader can state the conjectured computational-statistical gap for a problem and say which proof technique supports it.

## Beats
1. [NEW] PAC learning with computation (L3). Learnability needs sample complexity from VC dimension and also an efficient algorithm; improper versus proper learning; hardness of learning from cryptographic assumptions (Kearns-Valiant, L2); the statistical query model (L2).
2. [MOVE:SPLIT] Learning by Fourier analysis (L3). The low-degree algorithm of Linial, Mansour and Nisan learns $\mathrm{AC}^0$ functions in quasipolynomial time, using that their Fourier weight concentrates on low degrees. Boosting (L2).
3. [MOVE:TRANSLATE] Noise as hardness (L2). Learning parity with noise, learning with errors, decoding random linear codes; LPN as a bridge to coding theory (R-IT-02).
4. [NEW] Average-case theory (L2). Distributional problems; random self-reducibility of the permanent (L3: interpolation of a degree-$n$ polynomial); Levin's average-case completeness (L1); the limits of worst-case to average-case reductions within NP (L1).
5. [MOVE:BOUND] Planted problems and the low-degree method (L2). Planted clique, community detection, sparse PCA; the second-moment method; low-degree likelihood ratio: if no low-degree polynomial distinguishes planted from null, conjecture no efficient algorithm does. Sum-of-squares as a proof system and its lower bounds (L1).
6. [MOVE:APPROXIMATE] Unique Games and noise stability (L2). The Unique Games Conjecture; the Majority-is-Stablest theorem; why UGC would give optimal approximation for max-cut; the 2-to-2 games theorem of Khot, Minzer and Safra (L1), proved through expansion of the Grassmann graph.

## Problems
**P1** [forge · prove · tags: TCS-T-015, BOUND] @beat-1 — Show that a statistical query of tolerance $\tau$ can be answered from $O(\tau^{-2}\log(1/\delta))$ random labeled examples with failure probability $\delta$, and say why this makes SQ algorithms into PAC algorithms. *Why:* the bridge between the two models.
**P2** [wield · prove · tags: SPLIT, TCS-P-001] @beat-2 — Show that a Boolean function with Fourier weight $1-\varepsilon$ on degrees at most $d$ can be learned from random examples by estimating the low-degree coefficients, and bound the sample size. *Why:* the low-degree algorithm in its simplest form.
**P3** [forge · prove · tags: TCS-T-018] @beat-4 — Prove that if the permanent of $n\times n$ matrices over $\mathbb{F}_p$ ($p>n+1$) can be computed correctly on a $1-1/(3n)$ fraction of inputs, it can be computed on all inputs by a randomized algorithm. *Why:* the polynomial self-reduction used for worst-to-average-case results.
**P4** [wield · estimate · tags: TCS-T-019, TCS-P-012] @beat-5 — In a random graph $G(n,1/2)$ show that with high probability the largest clique has size about $2\log_2 n$, and that degree counting finds a planted clique of size $c\sqrt{n\log n}$. *Why:* the baseline for the planted clique gap.
**P5** [wield · compute · tags: TCS-T-018] @beat-5 — For planted clique with clique size $k$, compute the squared norm of the degree-one part of the likelihood ratio (a sum over single edges) and show that it is large exactly when $k\gg\sqrt n$. *Why:* the first calculation of the low-degree method.
**P6** [probe · explain · tags: TCS-P-016] @beat-6 — Explain what Majority is Stablest says about the Gaussian noise-stability of balanced sets, and why dictators are not the extremizers among low-influence functions. *Why:* the reader sees why influence matters.
**P7** [connect · conjecture · tags: TCS-T-025] @beat-6 — State the Unique Games Conjecture and the 2-to-2 theorem, and list which hardness-of-approximation consequences of the former have been obtained from the latter. Check the literature. *Why:* a first small literature question, to be answered by search.

## Leaves the reader with
- Terms: PAC learning, statistical query, noise sensitivity, low-degree algorithm, distributional problem, planted clique, low-degree likelihood ratio, sum of squares, unique game, small-set expansion.
- Results: low-degree learning of $\mathrm{AC}^0$ (kernel: low-degree Fourier concentration); random self-reducibility of the permanent (kernel: restriction to a line gives a low-degree polynomial); statement of the 2-to-2 theorem.

## Removal test
Without this rung D-CS cannot talk about average-case hardness or why statistical problems have computational barriers; D-ML and D-ST lose a bridge but need no rung.

## Builder notes
Beats 1 and 2: Kearns-Vazirani and O'Donnell. Beat 5: Kunisky-Wein-Bandeira. Beat 6: state the 2-to-2 result as in the Annals paper's abstract; the UGC itself remains open, as does whether the consequences extend. Check whether the Unique Games Conjecture has been resolved since this was written.

---

---
id: D-NA
title: 'Numerical analysis'
arxiv: math.NA
msc: ['65', '41', '68W']
ladder: [S29, S30, R-NA-01, R-NA-02, R-NA-03, R-NA-04, R-NA-05, F1, F2]
optional: [S23]
hours: 210
as_of: '2026-12'
---
# D-NA Numerical analysis

## Scope
Numerical analysis designs algorithms for problems of continuous mathematics and proves that they work: that the computed answer is close to the true one, at a stated cost, in finite-precision arithmetic. Its main subfields are numerical linear algebra, approximation and quadrature, numerical solution of ordinary and partial differential equations (finite differences, finite elements, spectral and finite volume methods), optimization algorithms, inverse problems and uncertainty quantification, and since about 2017 learning-based solvers. Its neighbors are D-OC (optimization), D-AM (modeling), D-AP (PDE analysis, which supplies the continuous theory), D-ST and D-ML (randomized algorithms and learning), D-DS (long-time behavior of integrators) and D-CS (complexity of algebraic and linear-algebra computations).

The trunk (T09.11 to T09.13) already teaches direct and Krylov solvers, quadrature, ODE and finite-difference theory, and basic finite elements. This ladder starts after that and takes five directions, one rung each.

## The ladder
A reader who skipped the trunk needs T09.11 and T09.12 (numerical linear algebra, ODE and PDE schemes), T09.07 (Sobolev spaces), T09.03 (compact operators), T08.08 (differential forms) and T08.09 (Hamiltonian mechanics).

1. **S29 High-dimensional probability and learning theory** (22 h, light use). Concentration, random matrices, uniform laws. Needed for randomized methods, learning-based solvers and Bayesian inversion.
2. **S30 Convex optimization and first-order methods** (20 h, light use). Rates and nonconvexity. Needed for training-error analysis in R-NA-04.
3. **R-NA-01 Finite element methods II and finite element exterior calculus** (22 h). Aubin-Nitsche, a posteriori estimates and adaptivity, mixed methods and inf-sup, Hilbert complexes and FEEC.
4. **R-NA-02 Numerical linear algebra II and randomized methods** (22 h). Krylov theory, pseudospectra, multigrid theory, randomized range finders and sketching, mixed precision.
5. **R-NA-03 Conservation laws and structure-preserving integration** (22 h). Finite volume and entropy-stable schemes, discontinuous Galerkin, symplectic integrators and backward error analysis.
6. **R-NA-04 High-dimensional approximation and learning-based solvers** (22 h). Widths and the curse of dimensionality, tensor and neural approximation, deep BSDE and multilevel Picard, operator learning.
7. **R-NA-05 Inverse problems and uncertainty quantification** (20 h). Regularization theory, Bayesian inverse problems on function spaces, multilevel Monte Carlo.
8. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: **S23 Nonlinear elliptic and parabolic equations** (22 h) for readers heading to nonlinear PDE solvers; the regularity sections matter for R-NA-01. Not required.

Total about 210 hours.

## Frontier seed
All identifiers below were opened on the dates the search was made (2026-10 to 2026-12) unless marked `[unverified]`.

### Landmark results
- **Finite element exterior calculus.** Arnold, Falk and Winther showed that stable finite element discretizations of the Hodge Laplacian and related systems follow from finite element spaces forming a subcomplex of the de Rham complex with bounded cochain projections. *Finite element exterior calculus: from Hodge theory to numerical stability*, Bull. AMS 47 (2010) 281-354, arXiv:0906.4325.
- **Randomized low-rank approximation.** Halko, Martinsson and Tropp, arXiv:0909.4061 (SIAM Review 2011), gave the randomized range finder with expected-error bounds in terms of the singular value tail. Martinsson and Tropp's Acta Numerica survey, arXiv:2002.01387 (2020), and Murray et al., *Randomized numerical linear algebra: a perspective on the field with an eye to software*, arXiv:2302.11474 (2023), carry it to the present, including the proposed RandBLAS and RandLAPACK libraries.
- **Randomly pivoted Cholesky.** Chen, Epperly, Tropp and Webber, arXiv:2207.06503 (2022): a randomized partial Cholesky algorithm that approximates a positive semidefinite (kernel) matrix with few entry evaluations and nearly optimal low-rank error.
- **Mixed-precision linear algebra.** Higham and Mary, *Mixed precision algorithms in numerical linear algebra*, Acta Numerica 31 (2022): a survey of iterative refinement and other algorithms in which low-precision arithmetic does most of the work.
- **Deep learning for high-dimensional PDEs.** E, Han and Jentzen, arXiv:1706.04702 (2017): the deep BSDE method for 100-dimensional parabolic PDEs. Hutzenthaler, Jentzen, Kruse, Nguyen and von Wurstemberger, arXiv:1807.01212 (2018): multilevel Picard approximation has cost polynomial in dimension for a class of semilinear heat equations, a theorem for a restricted class, in contrast with most neural methods.
- **Operator learning.** Lu, Jin and Karniadakis (DeepONet), arXiv:1910.03193; Li et al. (Fourier neural operator), arXiv:2010.08895; and Kovachki et al., *Neural operator: learning maps between function spaces*, arXiv:2108.08481, which proves universal approximation of continuous operators and gives benchmarks.
- **Computer-assisted proof of fluid blowup.** Chen and Hou, arXiv:2210.07191 (analysis) and arXiv:2305.05660 (rigorous numerics): finite-time singularity for the 2D Boussinesq and 3D axisymmetric Euler equations with smooth data, with the constants verified by rigorous numerical computation. Both preprints were revised in 2026; read the current version.
- **Machine learning with high-precision optimization finds unstable singularities.** Wang et al., *Discovery of unstable singularities*, arXiv:2509.14185 (2025): new unstable blow-up profiles for the porous media and boundary Euler equations, found with machine learning and a high-precision Gauss-Newton optimizer (the abstract page does not say how the profiles are to be used in proofs).
- **Bayesian inverse problems.** Stuart, *Inverse problems: a Bayesian perspective*, Acta Numerica 19 (2010); Dashti and Stuart, arXiv:1302.6989; Cotter, Roberts, Stuart and White, arXiv:1202.0709 (MCMC that does not degrade as the mesh is refined).
- **Recognition at ICM 2026.** The Numerical Analysis and Scientific Computing section included a talk by Nilima Nigam titled "At the Intersection of Numerical Analysis and Spectral Geometry" (Philadelphia, 26 July 2026). Annalisa Buffa, a finite element and isogeometric analysis specialist, was also an invited speaker (section not stated on the page seen).

### Active programs and open problems
- Provable guarantees for learning-based PDE solvers: approximation, generalization and especially optimization error. A method that certifies its own error is rare. `[from memory]`
- Randomized numerical linear algebra moving from papers into standard libraries, and its behavior in low precision. (Murray et al.)
- Structure preservation beyond Hamiltonian ODEs: complexes for elasticity and relativity, and structure-preserving schemes for fluids. `[from memory]`
- Computer-assisted proofs for PDE singularities, and machine learning as a source of candidate profiles (Chen-Hou; Wang et al.).
- Mesh-independent algorithms and solvers for Bayesian inverse problems in high dimension, including operator-learning surrogates. `[from memory]`
- Whether neural networks can beat classical methods in cost, training included, on non-high-dimensional problems. This is an empirical question with mixed evidence. `[from memory]`

### On-ramps
- Trefethen and Bau, *Numerical Linear Algebra*, SIAM 1997; Brenner and Scott, *The Mathematical Theory of Finite Element Methods*, Springer; Hairer, Lubich and Wanner, *Geometric Numerical Integration*, Springer; LeVeque, *Finite Volume Methods for Hyperbolic Problems*, Cambridge.
- Arnold, *Finite Element Exterior Calculus*, SIAM 2018.
- Acta Numerica surveys, the best on-ramp in this field: those named above, and Cohen-DeVore (2015) on high-dimensional parametric PDEs.
- Berner, Grohs, Kutyniok and Petersen, *The Modern Mathematics of Deep Learning*, arXiv:2105.04026.

### Where the field talks
arXiv math.NA and cs.NA cross-lists; Numerische Mathematik, SIAM J. Numer. Anal., Math. Comp., IMA J. Numer. Anal., Found. Comput. Math., Acta Numerica. Meetings: ICIAM and SIAM CSE; the Foundations of Computational Mathematics conference. Dates for 2027 meetings `[unverified]`.

## F1 Frontier map: instructions for this field
Search arXiv math.NA for the last 24 months, plus the proceedings of the latest ICM and ICIAM and the most recent Acta Numerica volumes. Cover at least these threads: finite element exterior calculus and its extensions; randomized and mixed-precision linear algebra; structure-preserving and entropy-stable methods; operator learning and physics-informed methods, separating theorem from benchmark; computer-assisted proofs in PDE; Bayesian inversion in function space. Check that the Chen-Hou and Wang et al. results still stand, and look for independent confirmations. For each thread give the standing theorem, the tool, and whether the ladder prepares the reader for it.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
- Arnold, Falk and Winther, arXiv:0906.4325 (FEEC), sections 1 to 3 and the abstract stability theorem. Reproduce: the proof for the 1D complex and the 2D Hodge Laplacian with the lowest-order elements.
- Halko, Martinsson and Tropp, arXiv:0909.4061, the Gaussian error bound. Reproduce: the expected-error bound for Gaussian test matrices.
- Cotter, Roberts, Stuart and White, arXiv:1202.0709. Reproduce: the pCN acceptance computation and a numerical comparison with random-walk Metropolis.
- Hutzenthaler et al., arXiv:1807.01212, restricted to the Feynman-Kac and multilevel Picard construction.

Starter exercises (all believed to be within reach; none searched for novelty):
1. Implement lowest-order Nedelec elements in 2D and show spurious modes appear for nodal elements on the square Maxwell eigenproblem.
2. Compare randomized SVD with one and two power iterations on matrices with polynomial and exponential singular value decay and tabulate when the error bound is sharp.
3. For a harmonic oscillator and symplectic Euler, compute the modified Hamiltonian to order $h^4$ and check numerically.
4. Compare the cost of a tuned multigrid solver and a trained neural operator for Poisson problems with random coefficients, counting training.
5. Find a smooth, ill-conditioned case where residual-based physics-informed training reaches small loss but large solution error.

## Honest notes
- The ladder does not reach: deep spectral methods and hp-finite elements; boundary element and fast multipole methods; numerical methods for stochastic PDE; compressed sensing and imaging; numerical algebraic geometry; the full theory of high-order DG; verified computing beyond what is touched in F1.
- Design change from the skeleton: the skeleton lists "inverse problems and uncertainty quantification" together with high-dimensional methods; they were separated into two rungs (R-NA-04 and R-NA-05) because their prerequisites differ. S23 was made optional, because only its regularity material is used.
- The hours are a planning estimate. The trunk batch B19 note puts T09.11 and T09.12 at about twice their stated 12 hours; a reader who finished those units quickly should add time here.
- Not verified: the 2026 conference schedule, the claims about open problems marked from memory, and the exact section of the Buffa talk at ICM 2026. The Chen-Hou preprints have newer versions than the ones summarized; their final published status was not checked.

---

---
id: R-NA-01
title: 'Finite element methods II and finite element exterior calculus'
kind: field
hours: 22
requires: [T09.12, T09.07, T08.08]
destinations: [D-NA]
moves_used: [LOCALIZE, OBSTRUCT, TRANSLATE, BOUND, COMPUTE, SPLIT]
cast: [torus, string-drum-rod]
sources: ['Brenner and Scott, The Mathematical Theory of Finite Element Methods, 3rd ed., Springer 2008', 'Boffi, Brezzi and Fortin, Mixed Finite Element Methods and Applications, Springer 2013', 'Arnold, Falk and Winther, Finite element exterior calculus: from Hodge theory to numerical stability, Bull. AMS 47 (2010) 281-354, arXiv:0906.4325', 'Arnold, Finite Element Exterior Calculus, SIAM 2018']
---
# R-NA-01 Finite element methods II and finite element exterior calculus

## Purpose
The trunk proved Cea's lemma and built stiffness matrices. This rung makes the reader fluent in the next layer: sharp error theory, error estimators that drive adaptive meshes, mixed methods and their stability condition, and finite element exterior calculus (FEEC), the framework in which discretizations of grad, curl and div are chosen so that topology is preserved. It opens the FEEC and adaptive-FEM literature.

## Reader arrives knowing
- Galerkin's method, Cea's lemma, $H^1$ and Poincare, the assembled stiffness matrix, interpolation estimates (T09.12, T09.07).
- Lax-Milgram and weak formulations of elliptic problems (T09.07).
- Differential forms, $d$, the Hodge star, and the Hodge decomposition on a compact manifold (T08.08).
- The cast: the torus (harmonic forms count holes) and the drum (T04.12, T09.05).

## Narrative arc
- Hook: a standard finite element code for Maxwell's equations returns eigenvalues that do not exist, and refining the mesh does not remove them.
- Turn: the trouble is not accuracy but structure. Grad, curl and div form a complex ($d\circ d=0$), and a discretization that breaks the complex breaks the physics.
- Payoff: choose element spaces that form a subcomplex with bounded projections, and stability and quasi-optimality follow from one abstract theorem.

## Beats
1. [NEW] Beyond Cea. Duality (Aubin-Nitsche) gives the $L^2$ error one power of $h$ more than the energy error when the problem is $H^2$-regular (L3). Kernel: solve the dual problem with the error as data and use Galerkin orthogonality. Inverse estimates and quasi-uniform meshes (L2).
2. [MOVE:LOCALIZE] A posteriori estimation. The error is the dual norm of the residual; Galerkin orthogonality and Clement interpolation localize it to element and edge residuals. Reliability and efficiency (L2). The loop solve, estimate, mark, refine with Dorfler marking; convergence and optimal rates of adaptive methods (L2, statements). Example: the corner singularity $r^{2/3}\sin(2\theta/3)$ on the L-shaped domain.
3. [NEW] Saddle point problems: mixed Poisson, Stokes. The Babuska-Brezzi theorem: coercivity on the kernel plus the inf-sup condition (L3 for the statement and the continuous proof by closed range). Stability is not inherited by subspaces; the Fortin operator criterion (L3). Equal-order elements failing; Taylor-Hood passing (L2).
4. [MOVE:TRANSLATE] The de Rham complex in three dimensions, $H^1\to H(\mathrm{curl})\to H(\mathrm{div})\to L^2$, is the sequence of differential forms $\Lambda^0\to\Lambda^1\to\Lambda^2\to\Lambda^3$. Dictionary: grad, curl, div all become $d$. Lagrange, Nedelec and Raviart-Thomas elements become the spaces $\mathcal P_r\Lambda^k$ and $\mathcal P_r^-\Lambda^k$ (L2); tangential or normal continuity across faces is continuity of the trace of a form.
5. [MOVE:OBSTRUCT] Hilbert complexes: closed range, Poincare inequality, harmonic forms as cohomology (L2). On the torus there are two independent harmonic 1-forms, and the mixed Hodge Laplacian is singular until they are accounted for. The FEEC theorem: a finite element subcomplex with bounded cochain projections gives a stable, quasi-optimal discretization (L2; proof idea: the projection commutes with $d$ so discrete Hodge decomposition mirrors the continuous one).
6. [NEW] What goes wrong without the complex: spurious Maxwell eigenvalues from nodal elements, and discrete compactness as the repair (L2). Elasticity with weak symmetry and other complexes (L1). Names to recognize: discontinuous Galerkin, hybridization, virtual elements, isogeometric analysis (L1).
7. [MOVE:COMPUTE] Solvers that respect the complex: multigrid convergence by the smoothing and approximation properties (L2); the Hiptmair smoother for $H(\mathrm{curl})$ (L1). Counting cost: optimal complexity means work proportional to the number of unknowns.

## Problems
**P1** [forge · prove · tags: NUM-P-024] @beat-1 — For $-u''=f$ on $(0,1)$ with piecewise linear elements, prove $\|u-u_h\|_{L^2}\le C h\,\|u-u_h\|_{H^1}$ by the duality argument. *Why:* the reader builds the duality step that gains the extra power of $h$.
**P2** [forge · prove · tags: NUM-T-030, LOCALIZE] @beat-2 — In one dimension $u-u_h$ vanishes at the nodes. Use the element-wise Poincare constant $h_K/\pi$ to prove $\|(u-u_h)'\|\le \pi^{-1}\big(\sum_K h_K^2\|f\|_K^2\big)^{1/2}$. *Why:* a fully explicit reliable estimator, the model for all residual estimators.
**P3** [forge · prove · tags: BOUND] @beat-3 — Show that if a bounded operator $\Pi_h\colon V\to V_h$ satisfies $b(v-\Pi_hv,q_h)=0$, then continuous inf-sup implies discrete inf-sup. *Why:* the Fortin criterion is the standard way stability is proved.
**P4** [wield · compute · tags: NUM-T-029] @beat-4 — On a triangle, write the three degrees of freedom of the lowest-order Raviart-Thomas element and prove unisolvence. Do the same for the Nedelec element with edge tangential integrals. *Why:* the dictionary of beat 4 in coordinates.
**P5** [probe · compute · tags: OBSTRUCT] @beat-5 — On the flat torus, list the harmonic 1-forms. Show that the mixed Hodge-Laplace problem for $\Lambda^1$ has a kernel of that dimension, and say what must be added to restore uniqueness. *Why:* cohomology appears as a literal zero eigenspace in a matrix.
**P6** [probe · critique · tags: OBSTRUCT] @beat-6 — A student claims "spurious eigenvalues come from coarse meshes and vanish under refinement". Explain, with the subcomplex property, why they do not. *Why:* separates accuracy from structure.
**P7** [wield · estimate · tags: NUM-T-030, LOCALIZE] @beat-2 — For $u\sim r^{2/3}$ on the L-shaped domain, find the $H^1$ error rate of piecewise linear elements on uniform meshes in terms of the number of unknowns $N$, and the rate adaptive refinement can reach. *Why:* shows why adaptivity is not a luxury.

## Leaves the reader with
- Terms: a priori and a posteriori estimate, reliability, efficiency, Dorfler marking, inf-sup condition, Fortin operator, Hilbert complex, cochain projection, $\mathcal P_r\Lambda^k$, $\mathcal P_r^-\Lambda^k$.
- Results: Aubin-Nitsche (kernel above); Babuska-Brezzi; Fortin criterion; the AFW stability theorem (a subcomplex with bounded cochain projections gives stability and quasi-optimality).

## Removal test
Without this rung, D-NA loses FEEC and adaptive FEM, and D-AM and D-AP lose the language of mixed methods used in computational fluid and electromagnetics.

## Builder notes
Follow Arnold-Falk-Winther for beats 4 to 6 and Boffi-Brezzi-Fortin for beat 3; Brenner-Scott for beat 1. Check that the abstract theorem is stated for Hilbert complexes with bounded cochain projections, not only for polynomial spaces. Do not claim the proof of AFEM optimality; state it and cite. At build time check the current literature on FEEC for nonlinear and evolving geometry, which moves quickly.

---

---
id: R-NA-02
title: 'Numerical linear algebra II and randomized methods'
kind: field
hours: 22
requires: [T09.11, S29]
destinations: [D-NA]
moves_used: [SPLIT, BOUND, RANDOMIZE, EXTREMIZE, COMPUTE]
cast: [matrices-2x2, function-spaces]
sources: ['Greenbaum, Iterative Methods for Solving Linear Systems, SIAM 1997', 'Trefethen and Embree, Spectra and Pseudospectra, Princeton 2005', 'Halko, Martinsson and Tropp, Finding structure with randomness, SIAM Review 53 (2011) 217-288, arXiv:0909.4061', 'Martinsson and Tropp, Randomized numerical linear algebra: foundations and algorithms, Acta Numerica 29 (2020), arXiv:2002.01387', 'Higham and Mary, Mixed precision algorithms in numerical linear algebra, Acta Numerica 31 (2022)']
---
# R-NA-02 Numerical linear algebra II and randomized methods

## Purpose
The trunk taught direct solvers and conjugate gradients as minimization over Krylov spaces. This rung turns that into a theory with teeth: how fast Krylov methods converge and why, what preconditioning is trying to do, why nonnormal matrices behave differently from their eigenvalues, and how randomization and low precision change what is cheap. It opens the randomized numerical linear algebra and mixed-precision literature.

## Reader arrives knowing
- Floating point, conditioning, backward stability, LU, QR, SVD, power iteration, the QR algorithm, Lanczos and CG at the level of T09.11.
- Sub-Gaussian concentration, Gaussian random matrices and the Johnson-Lindenstrauss lemma (S29).
- Orthogonal polynomials and Chebyshev points (T09.11).

## Narrative arc
- Hook: a million-by-million matrix has numerical rank 20. How many looks at it do you need to find its range?
- Turn: multiply it by a random matrix. The random sample captures the range with overwhelming probability, and the error is controlled by the tail of the singular values.
- Payoff: low-rank approximation, least squares and kernel methods at the cost of a few matrix products, with theorems rather than folklore.

## Beats
1. [MOVE:EXTREMIZE] Krylov convergence as polynomial approximation. CG error is bounded by the best polynomial with value 1 at 0 on the spectrum; Chebyshev gives $\big(\tfrac{\sqrt\kappa-1}{\sqrt\kappa+1}\big)^k$ (L3). Clustered spectra and superlinear behavior (L2). Kernel: the error is $p(A)e_0$ for the polynomial minimizing its size on the spectrum.
2. [NEW] Nonnormal matrices. GMRES convergence is not controlled by eigenvalues; pseudospectra and the field of values (L2). Example: a Jordan-like block with eigenvalue 1 and huge transient growth. Preconditioning as spectral clustering; incomplete factorization, multigrid and domain decomposition as families (L1-L2).
3. [MOVE:SPLIT] Fast solvers by splitting scales or subdomains: the two-grid analysis by smoothing and approximation properties (L2). Hierarchical and low-rank structure (hierarchical matrices, fast multipole) as the next idea (L1).
4. [MOVE:RANDOMIZE] The randomized range finder. For a Gaussian test matrix $\Omega$ with $k+p$ columns, $\mathbb E\|A-QQ^*A\|_F\le(1+\tfrac{k}{p-1})^{1/2}(\sum_{j>k}\sigma_j^2)^{1/2}$ (L2; proof idea: Gaussian invariance reduces the error to a pseudoinverse of a small Gaussian block). Power iteration and the effect of slow decay; randomized SVD (L3 as an algorithm).
5. [NEW] Sketching for least squares and linear systems: subspace embeddings, sketch-and-precondition, leverage scores (L2). Nystrom approximation and randomly pivoted Cholesky for positive semidefinite and kernel matrices (L2). Trace estimation (Hutchinson) (L2).
6. [MOVE:COMPUTE] Finite precision revisited. Iterative refinement with a lower-precision factorization; why three precisions are used; GMRES-based refinement; what backward error means when the format has 16 bits (L2). Stochastic rounding (L1).
7. [NEW] The software view: why randomized methods enter libraries slowly, RandBLAS and RandLAPACK as a proposal; what is theory and what is engineering (L1).

## Problems
**P1** [forge · prove · tags: NUM-T-009] @beat-1 — Prove the CG bound with the Chebyshev polynomial and compute the iteration count to reduce the error by $10^{-6}$ when $\kappa=10^4$. *Why:* the standard rate, from its kernel.
**P2** [probe · counterexample · tags: NUM-P-008] @beat-2 — Construct a $2\times2$ nonnormal matrix with both eigenvalues equal to 1 for which GMRES stagnates for several steps while a normal matrix with the same eigenvalues converges at once. *Why:* eigenvalues alone do not govern GMRES.
**P3** [wield · estimate · tags: NUM-T-009, SPLIT] @beat-3 — For the 1D Laplacian, compute the Jacobi smoothing factor on each Fourier mode and explain why damped Jacobi kills high frequencies only. *Why:* the SPLIT that makes multigrid work, in one line of algebra.
**P4** [forge · prove · tags: RANDOMIZE] @beat-4 — For $A$ of exact rank $k$ and Gaussian $\Omega$ with $k$ columns, prove that $\mathrm{range}(A\Omega)=\mathrm{range}(A)$ with probability one. Then show what changes with noise in $A$. *Why:* the zero-error case contains the idea behind the finite-error theorem.
**P5** [wield · algorithm · tags: NUM-P-006] @beat-5 — Design sketch-and-precondition for $\min\|Ax-b\|$ with $A\in\mathbb R^{m\times n}$, $m\gg n$: state the sketch size, the preconditioner from a QR of the sketch, and why LSQR then converges in a number of steps independent of $\kappa(A)$. *Why:* the algorithm that made sketching useful in least squares.
**P6** [probe · explain · tags: NUM-P-003] @beat-6 — A solver computes a residual in single precision and the correction in half precision. Say when the iteration converges and what accuracy it can reach. *Why:* ties conditioning to precision.
**P7** [connect · estimate · tags: RANDOMIZE] @beat-4 — Compare the cost of an exact rank-$k$ SVD of a dense $n\times n$ matrix with randomized SVD with one power iteration and estimate when the error bound makes randomization worthwhile. *Why:* turns the theorem into an engineering decision.

## Leaves the reader with
- Terms: pseudospectrum, field of values, preconditioner, range finder, oversampling, subspace embedding, leverage score, Nystrom approximation, iterative refinement.
- Results: the CG rate by Chebyshev (kernel above); the randomized SVD error bound; sketch-and-precondition; refinement as a contraction in a lower-precision inverse.

## Removal test
Without it, D-NA loses randomized and mixed-precision linear algebra, and D-ML, D-ST and D-CS lose the numerical side of large-scale low-rank methods.

## Builder notes
Beats 4 and 5 follow Halko-Martinsson-Tropp and Martinsson-Tropp; beat 1 and 2 follow Greenbaum and Trefethen-Embree; beat 6 follows Higham-Mary. Check the constants in the expected-error bound against the source before stating them. Do not state theorems for structured sketches without citing the exact hypotheses.

---

---
id: R-NA-03
title: 'Conservation laws and structure-preserving integration'
kind: field
hours: 22
requires: [T09.12, T09.06, T08.09]
destinations: [D-NA]
moves_used: [APPROXIMATE, BOUND, SYMMETRIZE, COMPUTE, TRANSFER]
cast: [oscillator, string-drum-rod]
sources: ['LeVeque, Finite Volume Methods for Hyperbolic Problems, Cambridge 2002', 'Tadmor, Entropy stability theory for difference approximations of nonlinear conservation laws and related time-dependent problems, Acta Numerica 12 (2003) 451-512', 'Hairer, Lubich and Wanner, Geometric Numerical Integration, 2nd ed., Springer 2006', 'Leimkuhler and Reich, Simulating Hamiltonian Dynamics, Cambridge 2004', 'Cockburn and Shu, Runge-Kutta discontinuous Galerkin methods for convection-dominated problems, J. Sci. Comput. 16 (2001) 173-261']
---
# R-NA-03 Conservation laws and structure-preserving integration

## Purpose
Two questions run through this rung. For equations with shocks, which numerical limits are the right solution? For equations with a conserved structure (energy, symplectic form, a Lie group), which schemes keep it over very long times? The rung opens the literatures on high-resolution and entropy-stable schemes, discontinuous Galerkin methods, and geometric numerical integration.

## Reader arrives knowing
- Characteristics, shocks, Rankine-Hugoniot and entropy conditions for scalar laws (T09.06).
- Consistency, stability and convergence, CFL, von Neumann analysis, upwinding, Runge-Kutta and multistep methods, symplectic integrators at L2 (T09.12).
- Hamiltonian systems, Noether's theorem, the symplectic form (T08.09).

## Narrative arc
- Hook: a perfectly consistent, stable-looking scheme for Burgers' equation converges to a function that is not a solution. A symplectic integrator, run for a million orbits, keeps the energy error bounded while a higher-order standard method drifts.
- Turn: in both cases a structure, not the order of accuracy, decides long-run correctness.
- Payoff: the Lax-Wendroff theorem and entropy stability for shocks; backward error analysis with a modified Hamiltonian for orbits.

## Beats
1. [NEW] Finite volume methods in conservation form. Godunov's method, Riemann solvers, the Lax-Wendroff theorem: if a conservative consistent scheme converges boundedly, the limit is a weak solution (L3). Kernel: summation by parts moves the difference onto the test function. The limit need not be the entropy solution.
2. [MOVE:BOUND] Monotone, TVD and entropy-stable schemes. Monotone schemes converge to the entropy solution but only at first order (L2). Godunov's barrier on linear monotone schemes; slope limiters and high-resolution schemes (L2). Entropy stability by Tadmor's entropy conservative flux plus dissipation (L2).
3. [NEW] Discontinuous Galerkin methods for conservation laws: weak form with numerical fluxes, the cell entropy inequality for the square entropy, and the role of the limiter (L2). Systems: Euler equations of gas dynamics (L1).
4. [MOVE:SYMMETRIZE] Hamiltonian flows preserve the symplectic form. A numerical map is symplectic if it preserves it. Symplectic Euler, Stormer-Verlet and Gauss collocation methods; proof that Gauss methods are symplectic (L3 for the quadratic invariant condition on Runge-Kutta coefficients; kernel: a quadratic invariant is preserved exactly if $b_ia_{ij}+b_ja_{ji}=b_ib_j$).
5. [MOVE:APPROXIMATE] Backward error analysis. A numerical method of order $p$ is the exact flow of a modified equation, as an asymptotic series; for symplectic methods the modified equation is Hamiltonian with $\tilde H=H+h^pH_p+\dots$ (L2). Consequence: near-conservation of energy over exponentially long times for analytic problems (L2, statement and idea; the proof is by truncation of the series at an optimal order). Failure for non-symplectic methods and for variable step size (L2).
6. [MOVE:TRANSFER] Beyond Hamiltonian: Lie group methods and Magnus expansions keep the solution on a group (L2); variational integrators derive schemes from a discrete action and give momentum maps by a discrete Noether theorem (L2); the link to finite element exterior calculus as the PDE analog (R-NA-01, L1). Splitting and composition methods as a source of high order (L2).
7. [NEW] Where it stops: stiffness, adaptive time steps and structure preservation do not mix easily; multi-symplectic PDE schemes and long-time behavior of wave equations are active questions (L1).

## Problems
**P1** [probe · counterexample · tags: NUM-P-023] @beat-1 — Show that the non-conservative scheme $u_j^{n+1}=u_j^n-\lambda u_j^n(u_j^n-u_{j-1}^n)$ for Burgers' equation can converge to a shock moving at the wrong speed. Compare with the conservative form. *Why:* the reader sees why conservation form is a theorem hypothesis.
**P2** [forge · prove · tags: NUM-T-027, BOUND] @beat-2 — Prove that a monotone conservative scheme is total-variation diminishing. *Why:* the classical step that links monotonicity to compactness.
**P3** [wield · compute · tags: NUM-T-028] @beat-2 — Derive the modified equation of first-order upwind for $u_t+au_x=0$, identify the numerical viscosity, and say what it does to a shock. *Why:* shows dissipation as the price of monotonicity.
**P4** [forge · prove · tags: NUM-T-022] @beat-4 — Verify that the implicit midpoint rule preserves every quadratic invariant and is symplectic. Show that explicit Euler does neither on $\dot q=p,\ \dot p=-q$. *Why:* the order-one algebraic fact behind the Gauss methods.
**P5** [wield · compute · tags: NUM-P-017] @beat-5 — For the harmonic oscillator, compute the exact modified Hamiltonian of symplectic Euler to order $h^2$ and show how the energy error oscillates rather than drifts. *Why:* backward error analysis in the only case where it can be done by hand.
**P6** [probe · explain · tags: APPROXIMATE] @beat-5 — A simulation of the solar system with a symplectic method and variable step size shows energy drift. Explain, using the modified Hamiltonian, why changing $h$ breaks the argument. *Why:* the standard pitfall.
**P7** [connect · model · tags: SYMMETRIZE] @beat-6 — State the discrete Noether theorem for a discrete Lagrangian invariant under rotation and use it to explain why Stormer-Verlet conserves angular momentum for central forces. *Why:* ties the symmetry move to the scheme.

## Leaves the reader with
- Terms: conservative scheme, numerical flux, TVD, monotone scheme, entropy stability, discontinuous Galerkin, symplectic method, modified equation, Magnus expansion, variational integrator.
- Results: Lax-Wendroff theorem; monotone implies TVD; the quadratic-invariant condition and symplecticity of Gauss methods; backward error analysis and near-conservation of energy.

## Removal test
Without this rung, D-NA loses hyperbolic and geometric integration, and D-AM, D-DS and D-MP lose the numerical analysis for shocks and long-time orbits.

## Builder notes
Follow LeVeque for beats 1 to 3, Tadmor's Acta paper for entropy stability, Hairer-Lubich-Wanner for beats 4 to 6. Do not prove the exponential-time result in full; state it with its hypotheses (analyticity, bounded step size). Check current statements on optimal-order entropy-stable DG schemes at build time; this is a moving area.

---

---
id: R-NA-04
title: 'High-dimensional approximation and learning-based solvers'
kind: field
hours: 22
requires: [T09.12, S29, S30]
destinations: [D-NA, D-ML]
moves_used: [APPROXIMATE, BOUND, DENSIFY, RANDOMIZE, COMPUTE]
cast: [function-spaces, gaussian-bell]
sources: ['DeVore, Nonlinear approximation, Acta Numerica 7 (1998) 51-150', 'Cohen and DeVore, Approximation of high-dimensional parametric PDEs, Acta Numerica 24 (2015) 1-159', 'Berner, Grohs, Kutyniok and Petersen, The Modern Mathematics of Deep Learning, arXiv:2105.04026', 'Kovachki, Li, Liu, Azizzadenesheli, Bhattacharya, Stuart and Anandkumar, Neural operator: learning maps between function spaces, arXiv:2108.08481', 'E, Han and Jentzen, Deep learning-based numerical methods for high-dimensional parabolic PDEs and BSDEs, arXiv:1706.04702', 'Hutzenthaler, Jentzen, Kruse, Nguyen and von Wurstemberger, arXiv:1807.01212']
---
# R-NA-04 High-dimensional approximation and learning-based solvers

## Purpose
Classical grids cost $h^{-d}$ unknowns. This rung teaches what is provably possible in high dimension (sparse, low-rank and nonlinear approximation), and then separates what is proved from what is observed in neural-network solvers for PDEs: physics-informed networks, deep BSDE methods, multilevel Picard, and operator learning. It prepares the reader to read this fast-moving literature without confusing a benchmark with a theorem.

## Reader arrives knowing
- Approximation by polynomials and trigonometric sums; error versus smoothness (T09.11, T04.08).
- Finite differences and finite elements and their cost (T09.12).
- Concentration, Rademacher complexity, uniform laws (S29); stochastic gradient methods and nonconvexity (S30).

## Narrative arc
- Hook: a grid of ten points per axis in 100 dimensions has $10^{100}$ nodes. Yet Monte Carlo integrates in 100 dimensions at error $N^{-1/2}$.
- Turn: the curse is a statement about worst-case classes. Restrict to a smaller class (mixed smoothness, compositional structure, low rank) and the curse can disappear, but the class must be named.
- Payoff: a clear map of which learning-based solvers have theorems (multilevel Picard, certain network approximation rates) and which are heuristics with excellent evidence.

## Beats
1. [MOVE:APPROXIMATE] Widths and the curse. Kolmogorov $n$-widths; for the unit ball of $C^s([0,1]^d)$ the best rate is $n^{-s/d}$ (L2, statement with idea). Linear versus nonlinear (best $N$-term) approximation (L2). Tensor-product and sparse-grid constructions with mixed smoothness (L2).
2. [NEW] Low-rank structure: CP, Tucker and tensor-train formats; why tensor-train is the stable one (L2). Parametric PDEs: reduced bases, greedy selection and decay of the Kolmogorov width of the solution manifold (L2, from Cohen-DeVore).
3. [MOVE:DENSIFY] Neural networks as approximants. Universality by density of ridge functions (L2). Rates for ReLU networks on smooth functions and the Barron class, where the rate does not depend on $d$ (L2). Depth separation and what such theorems do not say about training (L1).
4. [NEW] Learning-based PDE solvers as variational problems: physics-informed networks and the deep Ritz method (residual or energy as a loss); the three-error decomposition: approximation, generalization (S29) and optimization (S30) (L2). Why optimization error is the missing term.
5. [MOVE:RANDOMIZE] Probabilistic solvers for semilinear parabolic equations: the Feynman-Kac representation, the backward SDE formulation and the deep BSDE method (L2); multilevel Picard approximations with cost polynomial in dimension for a class of semilinear heat equations (L1-L2, statement from Hutzenthaler et al.).
6. [NEW] Operator learning: DeepONet, Fourier neural operators and the general neural-operator framework; universal approximation of continuous operators (L2); discretization-invariance and what it does and does not promise (L1).
7. [MOVE:COMPUTE] Reading this literature: benchmark choice, baselines (a tuned classical solver in low dimension usually wins), cost accounting including training, and the question "what error guarantee does the method certify?" Hybrid ideas: neural networks as preconditioners or correctors, and verified numerics (L1).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Show that any method using $N$ point values to approximate every function in the unit ball of $C^1([0,1]^d)$ in sup-norm has worst-case error at least $cN^{-1/d}$. *Why:* the curse of dimensionality as a theorem about a function class.
**P2** [wield · compute · tags: NUM-P-012] @beat-1 — Count the nodes of the full grid and of a Smolyak sparse grid of level 4 in $d=10$ with the standard 1D nested rule. *Why:* makes the gap concrete.
**P3** [forge · prove · tags: RANDOMIZE] @beat-3 — Prove Maurey's empirical argument: a function $f=\int a(w)\sigma(w\cdot x)\,d\mu(w)$ with $\int|a|\le B$ is approximated in $L^2$ by an $m$-term sum with error $O(B/\sqrt m)$. *Why:* the dimension-free rate is a Monte Carlo argument in disguise.
**P4** [probe · critique · tags: BOUND] @beat-4 — A paper reports that a physics-informed network reaches residual loss $10^{-6}$ and claims the solution error is $10^{-6}$. Say what additional hypothesis (stability of the PDE operator) is needed, and why a small residual can hide a large error. *Why:* the PDE analog of backward versus forward error.
**P5** [wield · compute · tags: NUM-T-025] @beat-5 — Write the Feynman-Kac representation for $u_t=\tfrac12\Delta u$, $u(0)=g$ and estimate, by Monte Carlo, the number of samples for accuracy $\varepsilon$ at one point in dimension 100. *Why:* the baseline against which learning solvers must be compared.
**P6** [connect · explain · tags: APPROXIMATE] @beat-6 — Explain why approximating an operator $G\colon C(K_1)\to C(K_2)$ by a DeepONet requires compactness of $K_1$ and what the sensor count means. *Why:* the finite-dimensional reduction that the universality proofs use.
**P7** [probe · estimate · tags: COMPUTE] @beat-7 — Compare the total cost (including training) of a neural solver for a 3D Poisson problem against a multigrid solver at accuracy $10^{-3}$. State the assumptions of your estimate. *Why:* teaches honest accounting.

## Leaves the reader with
- Terms: $n$-width, best $N$-term approximation, sparse grid, tensor train, Barron class, physics-informed network, deep BSDE, multilevel Picard, neural operator.
- Results: curse of dimensionality for $C^s$ (idea above); Maurey's dimension-free rate; the three-error decomposition for learning-based solvers.

## Removal test
Without it, D-NA loses high-dimensional and learning-based numerics; D-ML loses the PDE-solver side of scientific machine learning.

## Builder notes
Beats 1 and 2 follow Cohen-DeVore and DeVore; beat 3 and 4 follow Berner et al.; beat 6 follows Kovachki et al. Everything dated after 2020 must be rechecked at build time; this area moves monthly. Do not present empirical speedups as theorems.

---

---
id: R-NA-05
title: 'Inverse problems and uncertainty quantification'
kind: field
hours: 20
requires: [T09.03, T09.11, S29]
destinations: [D-NA, D-AM, D-ST]
moves_used: [SPLIT, BOUND, RANDOMIZE, COMPUTE, LINEARIZE]
cast: [function-spaces, gaussian-bell]
sources: ['Engl, Hanke and Neubauer, Regularization of Inverse Problems, Kluwer 1996', 'Kirsch, An Introduction to the Mathematical Theory of Inverse Problems, 3rd ed., Springer 2021', 'Stuart, Inverse problems: a Bayesian perspective, Acta Numerica 19 (2010) 451-559', 'Dashti and Stuart, The Bayesian approach to inverse problems, arXiv:1302.6989', 'Cotter, Roberts, Stuart and White, MCMC methods for functions, arXiv:1202.0709', 'Giles, Multilevel Monte Carlo methods, Acta Numerica 24 (2015) 259-328']
---
# R-NA-05 Inverse problems and uncertainty quantification

## Purpose
Forward problems map causes to effects stably. Inverse problems go backward and are usually unstable. This rung teaches the two answers: regularization (choose a stable approximate inverse and prove convergence rates) and the Bayesian view (the answer is a probability measure and the question is when it is well posed in function space). It adds the forward side of uncertainty quantification: Monte Carlo, multilevel methods and polynomial chaos.

## Reader arrives knowing
- Compact operators, singular value expansion, Fredholm theory (T09.03).
- SVD, conditioning, least squares, conjugate gradients (T09.11).
- Gaussian concentration and sub-Gaussian bounds (S29).

## Narrative arc
- Hook: recover the initial temperature of a rod from its temperature today. Each Fourier mode of the data is damped by $e^{-k^2t}$, so noise in high modes is amplified by $e^{k^2t}$.
- Turn: ill-posedness is a statement about singular values decaying to zero. Cut them off wisely and the problem is stable; the cut-off level is a bias-variance trade-off.
- Payoff: either a deterministic rate under a source condition or a posterior measure that depends continuously on the data.

## Beats
1. [MOVE:SPLIT] Compact operator $K$ with singular system $(\sigma_j,u_j,v_j)$; the generalized inverse is unbounded; the Picard condition (L3). Hadamard's three conditions (L2).
2. [NEW] Regularization: Tikhonov as a filter $\sigma/(\sigma^2+\alpha)$, truncated SVD, spectral filters in general (L3). Source conditions $x^\dagger=(K^*K)^{\mu}w$ and the rate $\|x_\alpha-x^\dagger\|=O(\delta^{2\mu/(2\mu+1)})$ (L3 for Tikhonov: kernel: balance the approximation error $\alpha^\mu$ against noise amplification $\delta/\sqrt\alpha$). Saturation (L2). Morozov's discrepancy principle (L2).
3. [MOVE:COMPUTE] Iterative regularization: Landweber and CG applied to the normal equations with early stopping as the parameter (L2); nonlinear inverse problems, linearization, Gauss-Newton and tangential cone conditions (L2, MOVE LINEARIZE).
4. [NEW] Bayesian inverse problems on function spaces: a Gaussian prior as a measure on a Hilbert space (covariance trace class), the posterior density with respect to the prior given by the data misfit, Hellinger well-posedness (L2, statement and idea). Finite-dimensional linear Gaussian case: posterior mean equals Tikhonov solution (L3).
5. [MOVE:RANDOMIZE] Sampling the posterior: Metropolis-Hastings and its dimension collapse; preconditioned Crank-Nicolson, which has a mesh-independent acceptance rate (L2); ensemble Kalman and data assimilation as heuristic approximations (L1).
6. [NEW] Forward UQ. Monte Carlo and its $N^{-1/2}$ rate; multilevel Monte Carlo: telescoping sum over mesh levels with the complexity theorem (L3 as a computation, kernel: the variance of corrections shrinks faster than the cost grows); stochastic collocation and polynomial chaos for smooth parametric dependence (L2).
7. [NEW] Frontier hooks: operator learning for forward maps in inverse problems, optimal experimental design, limits of the Bayesian approach (misspecification, posterior contraction) (L1).

## Problems
**P1** [forge · prove · tags: NUM-T-007, SPLIT] @beat-1 — For $K$ with singular values $\sigma_j=j^{-2}$ and data noise of size $\delta$ in each coefficient, show that the minimum-norm least squares inverse has unbounded error, and compute the optimal truncation level in terms of $\delta$ for a solution with $|\langle x,v_j\rangle|\le j^{-2}$. *Why:* the bias-variance trade-off in its simplest form.
**P2** [forge · prove · tags: BOUND] @beat-2 — Prove the Tikhonov rate $O(\delta^{2/3})$ under the source condition $x^\dagger=K^*Kw$ with $\alpha\sim\delta^{2/3}$. *Why:* the kernel calculation of regularization theory.
**P3** [probe · counterexample · tags: BOUND] @beat-2 — Show that no choice of $\alpha$ gives better than $O(\delta^{2/3})$ for Tikhonov in general, even for very smooth $x^\dagger$ (saturation). *Why:* locates where the theorem stops.
**P4** [wield · compute · tags: NUM-P-006] @beat-4 — For $y=Kx+\eta$ with $x\sim N(0,C_0)$ and $\eta\sim N(0,\Gamma)$, compute the posterior mean and covariance and identify the mean with a Tikhonov minimizer. *Why:* the bridge between the two views.
**P5** [probe · explain · tags: RANDOMIZE] @beat-5 — Explain, by considering the proposal variance, why random-walk Metropolis acceptance rates degrade as the discretization is refined while pCN does not. *Why:* the central lesson of function-space MCMC.
**P6** [wield · estimate · tags: RANDOMIZE] @beat-6 — With bias $O(h^2)$, per-sample cost $O(h^{-3})$ and variance of the correction between levels $O(h^4)$, compare the cost of Monte Carlo and multilevel Monte Carlo for root-mean-square error $\varepsilon$. *Why:* the complexity theorem in a concrete case.
**P7** [probe · critique · tags: NUM-P-003] @beat-3 — A reconstruction improves as the iteration count grows, then deteriorates. Explain this semi-convergence and what the stopping rule uses. *Why:* iteration count as a regularization parameter.

## Leaves the reader with
- Terms: ill-posed, Picard condition, regularization, source condition, discrepancy principle, saturation, semi-convergence, posterior measure, Hellinger distance, pCN, multilevel Monte Carlo, polynomial chaos.
- Results: the Tikhonov rate under a source condition (kernel above); posterior equals Tikhonov in the linear Gaussian case; multilevel Monte Carlo complexity.

## Removal test
Without it, D-NA loses inverse problems and UQ, and D-AM, D-ST and D-ML lose the analysis of ill-posed problems and function-space Bayesian inference.

## Builder notes
Beats 1 to 3 follow Engl-Hanke-Neubauer; beats 4 and 5 follow Stuart and Dashti-Stuart and Cotter et al.; beat 6 follows Giles. State Hellinger well-posedness with its hypotheses on the forward map and do not prove it in full. Note that the two views meet in the linear Gaussian case and diverge in general.

---

---
id: D-OC
title: 'Optimization and control'
arxiv: math.OC
msc: ['49', '90', '93']
ladder: [S30, R-OC-01, R-OC-02, R-OC-03, S27, R-OC-04, F1, F2]
optional: [S34]
hours: 194
as_of: '2026-12'
---
# D-OC Optimization and control

## Scope
Optimization asks for the best element of a set; control asks for the best way to steer a system over time. The field has five main strands: nonlinear and nonconvex optimization with variational analysis; combinatorial and integer optimization with semidefinite and sum-of-squares relaxations; control theory (stabilization, optimal control, robustness); stochastic control and games, including mean-field games; and the control of partial differential equations together with shape optimization. Its neighbors are D-NA (algorithms, discretization), D-ML (training dynamics), D-CS and D-CO (algorithms and polytopes), D-PR (diffusions), D-AP (Hamilton-Jacobi equations, viscosity solutions) and D-MG (optimal transport).

The trunk gives convex optimization, LP duality and, only at the level of recognition, Pontryagin's principle and dynamic programming (T09.13). This ladder rebuilds control from there.

## The ladder
A reader who skipped the trunk needs T09.13 (convexity and duality), T09.09 (stability of flows), T03.05 (characteristic polynomial), T11.06 and T11.07 (algorithms and NP-completeness), and T06.12 (Ito calculus).

1. **S30 Convex optimization and first-order methods** (20 h). Rates, acceleration, lower bounds, proximal methods, a first view of nonconvex landscapes.
2. **R-OC-01 Nonlinear optimization and variational analysis** (22 h). Generalized derivatives, Ekeland's principle, SQP, complexity of finding stationary points, the Kurdyka-Lojasiewicz inequality.
3. **R-OC-02 Combinatorial and integer optimization, semidefinite hierarchies** (22 h). Total unimodularity, cutting planes, integer programming in fixed dimension, rounding of semidefinite programs, sum of squares, extension complexity.
4. **R-OC-03 Control theory** (22 h). Controllability, LQR, the maximum principle, dynamic programming, nonlinear controllability, robustness and learning. Starts from the trunk's L1 account of Pontryagin and HJB and proves them.
5. **S27 Stochastic analysis** (24 h). Needed for diffusions, Girsanov, Feynman-Kac.
6. **R-OC-04 Stochastic control and mean-field games** (24 h). HJB, viscosity solutions, optimal stopping, optimal transport and Schrodinger bridges, mean-field games.
7. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: **S34 Optimal transport and metric measure spaces** (20 h), useful for the transport thread of R-OC-04 and for gradient-flow viewpoints. The reader can do the ladder without it.

Total about 194 hours (214 with S34).

## Frontier seed
Identifiers were opened in 2026-10 to 2026-12 unless marked `[unverified]`.

### Landmark results
- **Almost-linear time maximum flow.** Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva, *Maximum flow and minimum-cost flow in almost-linear time*, arXiv:2203.00671 (2022), using an interior-point method driven by approximate minimum-ratio cycles. A deterministic version: van den Brand et al., arXiv:2309.16629 (2023).
- **LP in matrix-multiplication time.** Cohen, Lee and Song, arXiv:1810.07896 (2018): linear programs solved in time about $n^{\omega}\log(n/\delta)$.
- **Faster integer programming.** Reis and Rothvoss, *The subspace flatness conjecture and faster integer programming*, arXiv:2303.14605 (2023): the covering radius of a convex body is within a factor $O(\log^3 2n)$ of the Kannan-Lovasz volume bound, nearly settling Dadush's conjecture and giving a faster randomized algorithm.
- **The Hirsch conjecture fails.** Santos, arXiv:1006.2814, Ann. Math. 176 (2012): a 43-dimensional polytope with 86 facets whose diameter exceeds the Hirsch bound. The polynomial Hirsch question remains open `[from memory]`.
- **Limits of relaxations.** Rothvoss, arXiv:1311.2369: the matching polytope has exponential extension complexity. Lee, Raghavendra and Steurer, arXiv:1411.6317: super-polynomial lower bounds on SDP relaxation size. Barak, Hopkins, Kelner, Kothari, Moitra and Potechin, arXiv:1604.03084: a nearly tight sum-of-squares lower bound for planted clique, introducing pseudo-calibration.
- **Complexity of nonconvex optimization.** Carmon, Duchi, Hinder and Sidford, arXiv:1710.11606: matching lower bounds for finding stationary points, so gradient descent and cubic regularization are worst-case optimal. Jin, Ge, Netrapalli, Kakade and Jordan, arXiv:1703.00887: perturbed gradient descent escapes saddle points at nearly dimension-free cost.
- **Silver stepsizes.** Altschuler and Parrilo, arXiv:2309.07879 (2023): a nonconstant stepsize schedule for gradient descent that accelerates beyond constant stepsizes without momentum; the exponent about 0.79 in the condition number lies between plain and Nesterov-accelerated rates. Check the exact statement before citing.
- **Mean-field games.** Cardaliaguet, Delarue, Lasry and Lions, *The master equation and the convergence problem in mean field games*, arXiv:1509.02505 (2015): well-posedness of the master equation and convergence of $N$-player Nash equilibria to the mean-field limit.
- **Computational optimal transport.** Cuturi, *Sinkhorn distances*, arXiv:1306.0895 (2013), and Peyre and Cuturi, *Computational Optimal Transport*, arXiv:1803.00567.
- **Learning and control.** Dean, Mania, Matni, Recht and Tu, arXiv:1710.01688: sample complexity of LQR with unknown dynamics. Hazan and Singh, *Introduction to online control*, arXiv:2211.09619 (revised 2026).
- **ICM 2026.** Enrique Zuazua gave a Special Section Lecture on control theory, "Machine Learning and Control: Foundations, Advances, and Perspectives" (Philadelphia, July 2026).

### Active programs and open problems
- The polynomial Hirsch conjecture and whether LP has a strongly polynomial algorithm. `[from memory]`
- Exactly what acceleration without momentum can achieve (the silver-stepsize thread) and lower bounds for it.
- Whether integer programming in $n$ dimensions can be done in time $2^{O(n)}$; the best known bounds are near $(\log n)^{O(n)}$ per Reis-Rothvoss (check the abstract). `[verify]`
- Sum-of-squares as a universal algorithm for average-case problems, and where it fails (Barak et al.).
- Rates for the convergence problem in mean-field games, games with common noise or with finite state, and numerical methods. `[from memory]`
- Control of PDEs under constraints, and learning-based and data-driven control with guarantees (Zuazua; Hazan-Singh).
- Optimal control of systems with unknown or adversarial dynamics: regret and sample complexity.

### On-ramps
- Boyd and Vandenberghe, *Convex Optimization*, Cambridge 2004; Rockafellar and Wets, *Variational Analysis*, Springer; Nocedal and Wright, *Numerical Optimization*, Springer.
- Schrijver, *Combinatorial Optimization*, Springer; Blekherman, Parrilo and Thomas (eds.), *Semidefinite Optimization and Convex Algebraic Geometry*, SIAM.
- Sontag, *Mathematical Control Theory*, Springer; Coron, *Control and Nonlinearity*, AMS 2007 (for PDE); Henrot and Pierre, *Shape Variation and Optimization*, EMS 2018; Fleming and Soner, *Controlled Markov Processes and Viscosity Solutions*, Springer; Carmona and Delarue, *Probabilistic Theory of Mean Field Games*, Springer.

### Where the field talks
arXiv math.OC (with cs.DS, cs.LG and eess.SY cross-lists); SIAM J. Optimization, SIAM J. Control and Optimization, Math. Programming, Math. of Operations Research, ESAIM COCV; meetings: ISMP, IPCO, CDC, COLT and NeurIPS for learning-theoretic optimization. Exact 2027 dates `[unverified]`.

## F1 Frontier map: instructions for this field
Search arXiv math.OC for the last 24 months and the proceedings of the last ISMP, IPCO, FOCS, STOC and ICM. Cover at least: fast flow and LP algorithms and their data structures; integer programming and flatness; sum-of-squares and hierarchy lower bounds; first-order methods (stepsize design, performance estimation, nonconvex complexity); mean-field games and McKean-Vlasov control; learning and control; control of PDE and shape optimization (this thread has no rung in the ladder: treat it as an extension, using Coron and Zuazua as entry points); optimal transport in optimization. For each thread say what part of the ladder is needed and what is not covered.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
- Carmon, Duchi, Hinder and Sidford, arXiv:1710.11606. Reproduce: the lower-bound construction for first-order methods in the smooth case.
- Dean, Mania, Matni, Recht and Tu, arXiv:1710.01688. Reproduce: the certainty-equivalence bound for scalar LQR.
- Altschuler and Parrilo, arXiv:2309.07879. Reproduce: the recursive schedule for 2 and 4 steps on quadratics.
- Cardaliaguet, Delarue, Lasry and Lions, arXiv:1509.02505, the introduction and the linear-quadratic example.

Starter exercises:
1. For the scalar LQR, derive an explicit constant in the suboptimality bound as a function of the estimation error, and test it by simulation.
2. Compute the silver stepsize schedule for $2^k$ steps on quadratics and compare with Chebyshev stepsizes.
3. Solve a linear-quadratic mean-field game in closed form and compare with the $N$-player equilibrium for $N=2,\dots,20$.
4. Compute the extension complexity of a small polytope by exhaustive search over nonnegative factorizations, and compare to its facet and vertex counts.
5. Build a stable gradient flow example where the Kurdyka-Lojasiewicz exponent is $1/2$ versus $3/4$ and compare rates.

## Honest notes
- The ladder does not reach: control of PDE (observability inequalities, Carleman estimates), shape optimization and topology optimization, geometric control on manifolds, large-scale stochastic programming, and continuous-time reinforcement learning. They are covered as F1 extensions only.
- Design change from the skeleton: the skeleton lists five field-rung topics; control of PDE and shape optimization was left without a rung, because a 20-hour rung would need a second semester of PDE theory (Carleman estimates, shape derivatives) that no shared rung supplies. Stochastic control and mean-field games were joined in one rung. S34 was made optional.
- The trunk B19 note stated that Pontryagin and LQR were taught only at L1; R-OC-03 therefore proves them for the first time and takes a full 22 hours.
- Not verified: the exact exponent of the Reis-Rothvoss running time (only the flatness bound was read); the statement of the silver-stepsize theorem beyond the abstract summary; 2027 conference dates; all items marked from memory.

---

---
id: R-OC-01
title: 'Nonlinear optimization and variational analysis'
kind: field
hours: 22
requires: [T09.13, S30]
destinations: [D-OC, D-ML]
moves_used: [EXTREMIZE, LINEARIZE, BOUND, DUALIZE, FIX, COMPACTIFY]
cast: [delta-and-bump, monsters]
sources: ['Rockafellar and Wets, Variational Analysis, Springer 1998', 'Clarke, Optimization and Nonsmooth Analysis, SIAM 1990', 'Nocedal and Wright, Numerical Optimization, 2nd ed., Springer 2006', 'Bertsekas, Nonlinear Programming, 3rd ed., Athena Scientific 2016', 'Carmon, Duchi, Hinder and Sidford, Lower bounds for finding stationary points I, arXiv:1710.11606', 'Jin, Ge, Netrapalli, Kakade and Jordan, How to escape saddle points efficiently, arXiv:1703.00887']
---
# R-OC-01 Nonlinear optimization and variational analysis

## Purpose
Convex theory (S30) is clean because every local minimum is global. Most problems that matter are not convex, and many are not smooth. This rung gives the reader the calculus that survives (generalized derivatives, normal cones, metric regularity), the algorithms that use it (sequential quadratic programming, augmented Lagrangians, trust regions), and a precise sense of what can and cannot be guaranteed without convexity.

## Reader arrives knowing
- KKT conditions and constraint qualifications, Lagrangian duality, Newton and gradient methods with rates (T09.13).
- Subdifferential calculus, Fenchel duality, proximal methods, convergence rates for first-order methods, and a first look at nonconvex landscapes (S30).
- Compactness and the direct method (T09.02).

## Narrative arc
- Hook: $f(x)=|x|$ has no derivative at its minimum, yet 0 is clearly stationary. And $-|x|$ has a kink at a maximum that every convex subgradient rule misses.
- Turn: define derivatives by what they can say about nearby points rather than a formula: subdifferentials as sets, tangent and normal cones as limits.
- Payoff: first-order necessary conditions for general constrained nonsmooth problems, the Ekeland principle for existence without compactness, and the honest rates of algorithms for finding stationary points.

## Beats
1. [NEW] Nonsmooth stationarity: Frechet, limiting (Mordukhovich) and Clarke subdifferentials of locally Lipschitz functions; Clarke's formula by Rademacher's theorem (L2). Tangent and normal cones to nonconvex sets; Fermat's rule $0\in\partial f(\bar x)$ at a local minimum (L3 for the Frechet version).
2. [MOVE:EXTREMIZE] Ekeland's variational principle: an approximate minimizer of a lower semicontinuous function on a complete metric space is an exact minimizer of a perturbed function (L3). Kernel: follow a sequence of nested sets each defined by a descent condition; completeness gives a point in their intersection. Applications to existence, the Caristi fixed point theorem, and the Bishop-Phelps theorem (L2).
3. [MOVE:LINEARIZE] Constraint systems and metric regularity: the Lyusternik-Graves theorem, openness at a linear rate, and Robinson stability of a constraint system under perturbation (L2). Mangasarian-Fromovitz and linear independence qualification; second-order necessary and sufficient conditions on the critical cone (L2).
4. [MOVE:FIX] Algorithms for constrained smooth problems: sequential quadratic programming as Newton on the KKT system and its local quadratic rate (L3 for the equality-constrained case); augmented Lagrangians as a primal-dual fixed point (L2); trust-region and cubic-regularized Newton with global guarantees (L2). Active-set versus interior-point methods in the nonconvex setting (L1).
5. [MOVE:BOUND] Complexity without convexity. Gradient descent finds a point with $\|\nabla f\|\le\varepsilon$ in $O(\varepsilon^{-2})$ iterations (L3). Cubic regularization improves to $O(\varepsilon^{-3/2})$ and the lower bounds of Carmon et al. show that these rates cannot be improved by any method that uses only derivatives of the stated order (L2, statement and idea).
6. [NEW] Saddle points and landscapes: strict saddle property, escape by perturbation, and the poly-log dimension dependence of perturbed gradient descent (L2). Nonconvex problems with benign landscapes (matrix completion, phase retrieval) (L1).
7. [MOVE:COMPACTIFY] Convergence of descent methods for nonsmooth and nonconvex functions via the Kurdyka-Lojasiewicz inequality: bounded sequences converge to critical points for semi-algebraic functions (L2; kernel: the desingularizing function turns function decrease into finite length of the trajectory). Where it fails and what it costs to verify (L1).

## Problems
**P1** [wield · compute · tags: APM-T-007] @beat-1 — Compute the Clarke and the limiting subdifferential of $f(x,y)=|x|-|y|$ at the origin and of $f(x)=-|x|$ at 0, and find which satisfy Fermat's rule at the local maximum. *Why:* shows the difference between the generalized derivatives on the smallest cases.
**P2** [forge · prove · tags: APM-T-006, EXTREMIZE] @beat-2 — Prove Ekeland's principle and derive from it that a lower semicontinuous, bounded below function on a complete metric space whose slope is small near its infimum has an infimum that is approximately a stationary point. *Why:* the reader builds the tool that replaces compactness.
**P3** [probe · counterexample · tags: APM-T-008] @beat-3 — Show that $\min x$ subject to $x^2\le0$ has the minimizer $0$ but no KKT multiplier, because MFCQ fails there. Find the Fritz John multipliers $(\mu_0,\mu_1)$ and see that $\mu_0=0$. *Why:* qualification conditions are not decoration.
**P4** [forge · prove · tags: APM-T-011] @beat-4 — Show that SQP for $\min f(x)$ subject to $c(x)=0$ is Newton's method on the KKT system, and prove local quadratic convergence under LICQ and second-order sufficiency. *Why:* the standard algorithm as a Newton fixed-point.
**P5** [forge · prove · tags: APM-T-010] @beat-5 — For $L$-smooth $f$ bounded below, prove that gradient descent with step $1/L$ satisfies $\min_{j\le k}\|\nabla f(x_j)\|^2\le 2L(f(x_0)-f_*)/(k+1)$, hence $O(\varepsilon^{-2})$ iterations. Then explain why a lower bound for all gradient-based methods needs a hard function and cannot come from this proof. *Why:* the upper bound the lower-bound theorem is measured against.
**P6** [wield · explain · tags: APM-P-006] @beat-6 — For $f(x,y)=x^2-y^2$ find the set of initial points from which gradient descent converges to the saddle, and show that it has measure zero. *Why:* the stable manifold argument behind saddle avoidance.
**P7** [connect · prove · tags: COMPACTIFY] @beat-7 — Verify the Kurdyka-Lojasiewicz inequality at 0 for $f(x)=x^4$ with desingularizer $\varphi(s)=s^{1/4}$, then use it to show finite length of gradient descent iterates. *Why:* the concrete form of the abstract theorem.

## Leaves the reader with
- Terms: Frechet, limiting and Clarke subdifferential, normal cone, metric regularity, MFCQ, critical cone, SQP, augmented Lagrangian, strict saddle, KL inequality.
- Results: Fermat's rule for the Frechet subdifferential; Ekeland's principle (kernel above); local quadratic convergence of SQP; the $\varepsilon^{-2}$ and $\varepsilon^{-3/2}$ complexity rates and the lower-bound statement.

## Removal test
Without it, D-OC loses nonsmooth and nonconvex theory, and D-ML loses the rigorous account of training dynamics and landscapes.

## Builder notes
Beats 1 to 3 follow Rockafellar-Wets and Clarke; 4 follows Nocedal-Wright; 5 and 6 follow the cited papers. Re-check the state of the art on complexity lower bounds; the area has moved since 2017.

---

---
id: R-OC-02
title: 'Combinatorial and integer optimization, semidefinite hierarchies'
kind: field
hours: 22
requires: [T09.13, T11.06, T11.07, S30]
destinations: [D-OC, D-CS, D-CO]
moves_used: [DUALIZE, RANDOMIZE, COMPUTE, BOUND, EXTREMIZE, LINEARIZE]
cast: [graphs]
sources: ['Schrijver, Combinatorial Optimization: Polyhedra and Efficiency, Springer 2003', 'Conforti, Cornuejols and Zambelli, Integer Programming, Springer GTM 271, 2014', 'Gartner and Matousek, Approximation Algorithms and Semidefinite Programming, Springer 2012', 'Blekherman, Parrilo and Thomas (eds.), Semidefinite Optimization and Convex Algebraic Geometry, SIAM 2013', 'Reis and Rothvoss, The subspace flatness conjecture and faster integer programming, arXiv:2303.14605', 'Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva, Maximum flow and minimum-cost flow in almost-linear time, arXiv:2203.00671', 'Santos, A counterexample to the Hirsch conjecture, Annals of Math. 176 (2012) 383-412, arXiv:1006.2814']
---
# R-OC-02 Combinatorial and integer optimization, semidefinite hierarchies

## Purpose
Linear programs are easy; integer programs are not. This rung teaches which discrete problems are secretly linear (total unimodularity, matching and flow polytopes), how to attack the rest (cutting planes, lattice methods in fixed dimension, semidefinite and sum-of-squares relaxations), and what is known about the limits of relaxation (extension complexity, hierarchy lower bounds). It opens the current literature on fast flow algorithms, integer programming in fixed dimension and sum-of-squares.

## Reader arrives knowing
- Polyhedra, LP duality, complementary slackness, Farkas' lemma, the simplex idea, SDP at L1 (T09.13).
- Interior-point methods and convergence rates (S30).
- Polynomial time, reductions and NP-completeness (T11.06, T11.07).
- The cast: graphs (matchings, cuts, colorings).

## Narrative arc
- Hook: the assignment problem is an integer program, yet its LP relaxation always returns a 0-1 solution. Why does the same trick fail for the traveling salesman problem?
- Turn: integrality is a property of a polytope, not of an algorithm: the vertices must be integral, and a duality theorem often certifies it.
- Payoff: a tour from exact methods (TU, matching), through approximation by randomized rounding of a semidefinite program (max-cut), to a map of lower bounds telling how large any LP or SDP formulation must be.

## Beats
1. [NEW] Total unimodularity. A matrix is TU if all minors are $0,\pm1$; then $\{x:Ax\le b\}$ has integral vertices for integral $b$ (L3; kernel: a vertex solves a square nonsingular system, and Cramer's rule gives integers). Bipartite incidence matrices, interval matrices, network matrices (L2). Matching and matroid polytopes (L2).
2. [MOVE:DUALIZE] Min-max theorems as integral LP duality: max-flow min-cut, Konig, Menger (L3 from TU). Cutting planes: Chvatal-Gomory closure and Chvatal rank (L2). The integrality gap as the measure of a relaxation (L3).
3. [MOVE:COMPUTE] Polynomial-time LP: the ellipsoid method and the equivalence of separation and optimization (L2). Interior-point methods and the time to solve LPs in matrix-multiplication time (L1). Almost-linear time maximum flow by interior-point methods plus dynamic data structures (L1). The simplex method: Klee-Minty, and the Hirsch conjecture disproved by Santos (L1).
4. [NEW] Integer programming in fixed dimension. Lattices, LLL reduction (L2), Lenstra's algorithm and the flatness theorem (L2). Kannan-Lovasz and the subspace flatness conjecture; the nearly optimal bound of Reis and Rothvoss and the resulting faster algorithm (L1).
5. [MOVE:RANDOMIZE] Semidefinite relaxations. The Lovasz theta function as an SDP sandwiched between stability number and chromatic number (L3 for the sandwich; L2 for SDP duality). Goemans-Williamson max-cut by random hyperplane rounding with ratio $\min_\theta \tfrac{2\theta}{\pi(1-\cos\theta)}\approx0.878$ (L3).
6. [MOVE:BOUND] Sum-of-squares and the Lasserre hierarchy. Nonnegative polynomials versus sums of squares, Motzkin's polynomial (L3); Putinar's theorem and the moment-SOS hierarchy for polynomial optimization (L2). Degrees of relaxation as proofs of bounded degree; lower bounds by pseudo-calibration for planted clique (L1).
7. [NEW] The size of formulations. Extended formulations and Yannakakis' theorem: extension complexity equals the nonnegative rank of the slack matrix (L2). Exponential lower bounds for the matching polytope (Rothvoss) and for SDP relaxations (Lee-Raghavendra-Steurer) (L1). What these lower bounds do and do not say about heuristics.

## Problems
**P1** [forge · prove · tags: APM-P-002, DUALIZE] @beat-1 — Prove that the vertex-edge incidence matrix of a bipartite graph is TU, and deduce Konig's theorem (maximum matching equals minimum vertex cover). *Why:* the cleanest instance of integrality plus duality.
**P2** [wield · compute · tags: APM-T-003] @beat-2 — For the triangle, show the LP relaxation of the matching polytope has fractional vertex $(\tfrac12,\tfrac12,\tfrac12)$, and find the Chvatal-Gomory cut that removes it. *Why:* the smallest case of a cutting plane and of the odd-set inequalities.
**P3** [probe · explain · tags: COMPUTE] @beat-3 — Reduce the maximum independent set problem to integer programming and explain why this shows the fixed-dimension algorithm must be exponential in $n$ unless P equals NP. *Why:* places the dimension-dependence in context.
**P4** [forge · prove · tags: RANDOMIZE] @beat-5 — Show that random hyperplane rounding cuts an edge with unit vectors at angle $\theta$ with probability $\theta/\pi$, and prove $\theta/\pi\ge0.878\cdot\tfrac{1-\cos\theta}{2}$. *Why:* the whole approximation guarantee is one angle computation.
**P5** [wield · compute · tags: APM-T-009] @beat-5 — Use symmetry to reduce the SDP defining $\vartheta(C_5)$ to a small LP and obtain $\vartheta(C_5)=\sqrt5$. *Why:* symmetry as a tool for solving SDPs by hand.
**P6** [probe · prove · tags: BOUND] @beat-6 — Prove that the Motzkin polynomial $x^4y^2+x^2y^4-3x^2y^2+1$ is nonnegative by AM-GM, and that it is not a sum of squares by a Newton polytope argument. *Why:* nonnegativity and sum-of-squares differ, so hierarchies have levels.
**P7** [connect · construct · tags: COMPUTE] @beat-7 — Show the cross-polytope in $\mathbb R^n$ has $2^n$ facets but extension complexity at most $2n$. *Why:* an extended formulation beating the facet count in the smallest case.

## Leaves the reader with
- Terms: total unimodularity, integrality gap, Chvatal-Gomory cut, separation oracle, lattice width, flatness, theta function, hyperplane rounding, sum of squares, moment matrix, extension complexity, slack matrix.
- Results: integrality of TU polyhedra (kernel above); max-flow min-cut as LP duality; the Goemans-Williamson guarantee; Yannakakis' theorem as a statement.

## Removal test
Without it, D-OC loses its discrete half, D-CS loses relaxations and hierarchies, and D-CO loses polyhedral combinatorics.

## Builder notes
Beats 1 and 2 follow Schrijver and Conforti-Cornuejols-Zambelli; 5 follows Gartner-Matousek; 6 follows Blekherman-Parrilo-Thomas; beats 3, 4 and 7 are survey-level and must be rechecked against the cited arXiv papers at build time. Do not state the exact running time of Reis-Rothvoss without reading the abstract.

---

---
id: R-OC-03
title: 'Control theory: from Pontryagin to robust and learning-based control'
kind: field
hours: 22
requires: [T09.13, T09.09, T03.05]
destinations: [D-OC, D-DS, D-AM]
moves_used: [LINEARIZE, SPLIT, EXTREMIZE, DUALIZE, FIX, BOUND]
cast: [oscillator, matrices-2x2]
sources: ['Sontag, Mathematical Control Theory, 2nd ed., Springer 1998', 'Liberzon, Calculus of Variations and Optimal Control Theory: A Concise Introduction, Princeton 2012', 'Bressan and Piccoli, Introduction to the Mathematical Theory of Control, AIMS 2007', 'Zhou, Doyle and Glover, Robust and Optimal Control, Prentice Hall 1996', 'Dean, Mania, Matni, Recht and Tu, On the sample complexity of the linear quadratic regulator, arXiv:1710.01688', 'Hazan and Singh, Introduction to online control, arXiv:2211.09619']
---
# R-OC-03 Control theory: from Pontryagin to robust and learning-based control

## Purpose
The trunk (T09.13) states Pontryagin's principle and dynamic programming at the level of recognition. This rung rebuilds both with proofs for linear systems, brings the nonlinear theory to a working level, and adds stabilization, robustness and the recent link with learning. After it the reader can read a paper on control, and knows where the optimization and the analysis of ODEs meet.

## Reader arrives knowing
- Pontryagin's principle and the Hamilton-Jacobi-Bellman equation as statements, at L1 (T09.13).
- Stability, Lyapunov functions, linearization at equilibria (T09.09); the matrix exponential and characteristic polynomial (T03.05).
- Convex duality, KKT conditions and quadratic programs (T09.13).

## Narrative arc
- Hook: an inverted pendulum balanced on a cart. The linearization says it can be stabilized; how much control energy does that cost, and what if the model is wrong by ten percent?
- Turn: controllability is a rank condition, optimal control is an extremum in function space, and both have a dual (observability, the costate).
- Payoff: LQR derived from dynamic programming, the maximum principle proved by needle variations, and the first robustness and learning results.

## Beats
1. [NEW] The control system $\dot x=f(x,u)$, admissible controls, reachable sets. For linear systems $\dot x=Ax+Bu$: the controllability Gramian and the Kalman rank condition (L3; kernel: a direction orthogonal to all reachable states is annihilated by $e^{tA}B$, differentiate at 0 and use Cayley-Hamilton). The Hautus test (L2). Observability as the dual statement (DUALIZE) and the Kalman decomposition (L2).
2. [MOVE:SPLIT] Feedback: pole placement for controllable systems (L3 for single input); observers and the separation principle (L2); stabilizability and detectability as the weakest hypotheses needed.
3. [MOVE:EXTREMIZE] The linear-quadratic regulator. Guess $V(x)=x^{\mathsf T}Px$ in the dynamic programming equation to derive the Riccati equation and the feedback $u=-R^{-1}B^{\mathsf T}Px$ (L3). The algebraic Riccati equation, existence of a stabilizing solution under stabilizability and detectability (L2). The Kalman filter as the dual problem and LQG (L2).
4. [MOVE:LINEARIZE] Pontryagin's maximum principle for $\dot x=f(x,u)$, $u\in U$: statement with Hamiltonian, adjoint equation, transversality, maximum condition (L3). Proof idea by needle variations: perturb the control on a tiny interval, the cone of attainable variations of the endpoint is convex, and separation gives the costate (L2). Bang-bang control and the time-optimal double integrator with its switching curve (L3). Filippov existence (L2), singular arcs and abnormal extremals (L1).
5. [NEW] Dynamic programming for nonlinear deterministic control. Value function, dynamic programming principle, HJB equation, verification theorem (L3). The value function is rarely smooth; viscosity solutions defined by test functions (L2, definition only; the full theory is in R-OC-04). Where the value function is smooth, the costate is its gradient (L2).
6. [MOVE:BOUND] Nonlinear controllability and stabilization. Lie brackets, the Chow-Rashevskii theorem and bracket-generating systems (L2); the nonholonomic integrator and Brockett's necessary condition showing that smooth static feedback can fail even when the system is controllable (L2); control Lyapunov functions and Artstein-Sontag (L2); feedback linearization (L1).
7. [NEW] Robustness and learning. Small-gain theorem and the idea of $H_\infty$ control (L2 for the theorem, L1 for the Riccati solution). Learning for control: LQR with unknown dynamics, where estimation error $\varepsilon$ costs $O(\varepsilon^2)$ in suboptimality (L2, statement from Dean et al.); online nonstochastic control with regret bounds (L1). Control and machine learning as a current direction (L1).

## Problems
**P1** [forge · prove · tags: DUALIZE] @beat-1 — Prove the Kalman rank condition via the Gramian, then show observability of $(C,A)$ is controllability of $(A^{\mathsf T},C^{\mathsf T})$. *Why:* the basic theorem, with its duality.
**P2** [wield · compute · tags: APM-P-027] @beat-2 — For the double integrator $\ddot x=u$, find $K$ so that $u=-Kx$ places both closed-loop poles at $-1$, and show that $\dot x_1=x_1,\ \dot x_2=2x_2+u$ (scalar $u$) fails the rank condition and that no feedback stabilizes $x_1$. *Why:* one case where pole placement works and one where the rank condition fails.
**P3** [wield · compute · tags: APM-P-011] @beat-3 — For $\dot x=ax+bu$ with cost $\int_0^\infty(qx^2+ru^2)\,dt$, solve the algebraic Riccati equation, select the stabilizing root and give the closed-loop rate. *Why:* the scalar Riccati equation in closed form.
**P4** [wield · compute · tags: APM-T-017] @beat-4 — For $\ddot x=u$, $|u|\le1$, derive the switching curve $x_1=-\tfrac12x_2|x_2|$ and verify that from $(1,0)$ the minimal time to the origin is 2. *Why:* the standard worked example of the maximum principle.
**P5** [connect · prove · tags: LINEARIZE] @beat-5 — For the minimum-time problem $\dot x=u$, $|u|\le1$, show the value function is $|x|$ and compare the costate given by the maximum principle with $V'$ away from $0$. *Why:* the link between the two approaches.
**P6** [probe · counterexample · tags: APM-P-027] @beat-6 — For $\dot x_1=u_1,\ \dot x_2=u_2,\ \dot x_3=x_1u_2-x_2u_1$, verify controllability by Lie brackets, and use Brockett's condition to show no continuous static feedback makes the origin asymptotically stable. *Why:* controllable does not mean smoothly stabilizable.
**P7** [probe · explain · tags: BOUND] @beat-7 — Explain why certainty-equivalent LQR with estimate $(\hat A,\hat B)$ has suboptimality quadratic in the estimation error, and what changes when the estimate is not stabilizing. *Why:* the quantitative core of learning-based control.

## Leaves the reader with
- Terms: reachable set, controllability Gramian, observer, separation principle, Riccati equation, adjoint (costate), switching curve, value function, bracket-generating, control Lyapunov function, small gain, regret.
- Results: Kalman rank condition (kernel above); LQR by Riccati; the maximum principle with its proof idea; Brockett's condition; the quadratic-in-error suboptimality of certainty equivalence.

## Removal test
Without it, D-OC loses control theory, D-DS loses controlled dynamics, and R-OC-04 and the control-of-PDE part of F1 have no starting point.

## Builder notes
Beats 1 to 3 follow Sontag, 4 and 5 follow Liberzon and Bressan-Piccoli, 6 follows Sontag, 7 follows Zhou-Doyle-Glover and the cited papers. Do not prove the maximum principle in full for a general $U$; give the needle-variation proof for the unconstrained endpoint case. Learning and control moves fast; recheck the results of 2022 to 2026 at build time.

---

---
id: R-OC-04
title: 'Stochastic control and mean-field games'
kind: field
hours: 24
requires: [R-OC-03, S27, T06.12]
destinations: [D-OC, D-PR, D-AM]
moves_used: [FIX, DUALIZE, RANDOMIZE, EXTREMIZE, BOUND, LOCALIZE]
cast: [random-walk, gaussian-bell]
sources: ['Fleming and Soner, Controlled Markov Processes and Viscosity Solutions, 2nd ed., Springer 2006', 'Pham, Continuous-time Stochastic Control and Optimization with Financial Applications, Springer 2009', 'Crandall, Ishii and Lions, User’s guide to viscosity solutions of second order partial differential equations, Bull. AMS 27 (1992) 1-67', 'Carmona and Delarue, Probabilistic Theory of Mean Field Games with Applications I and II, Springer 2018', 'Cardaliaguet, Delarue, Lasry and Lions, The master equation and the convergence problem in mean field games, arXiv:1509.02505', 'Peyre and Cuturi, Computational Optimal Transport, arXiv:1803.00567']
---
# R-OC-04 Stochastic control and mean-field games

## Purpose
Add noise to a control problem and the HJB equation becomes second order; add many interacting players and the equation couples to the law of the crowd. This rung teaches controlled diffusions, viscosity solutions as the right notion of solution, optimal stopping, the link with optimal transport (S34), and mean-field games, ending at the master equation and the convergence problem.

## Reader arrives knowing
- Deterministic optimal control, HJB and the viscosity-solution definition (R-OC-03).
- Ito calculus, SDEs, martingales, generators, Feynman-Kac (S27, T06.12).
- Optimal transport at the level of Kantorovich duality (T09.13; S34 helps but is not required).

## Narrative arc
- Hook: an investor chooses what fraction of wealth to hold in a risky asset. The answer is a constant, found by guessing $V(x)=x^{1-\gamma}/(1-\gamma)$ in a nonlinear PDE.
- Turn: when the value function is not smooth, what does the HJB equation mean? Test functions touch the graph from one side and pass the derivatives to a smooth substitute.
- Payoff: with many players, each optimizes against the average of the others; the limit is a forward-backward system coupling a HJB equation to a Fokker-Planck equation.

## Beats
1. [NEW] Controlled diffusions $dX=b(X,\alpha)dt+\sigma(X,\alpha)dW$; strong and weak formulations; the dynamic programming principle (L2, statement and idea: condition on the state at an intermediate time); the HJB equation and the verification theorem by Ito's formula (L3).
2. [MOVE:EXTREMIZE] Solvable cases. Linear-quadratic control with Riccati equation (L3, from R-OC-03 with noise). The Merton problem with power utility: the optimal risky fraction $(\mu-r)/(\gamma\sigma^2)$ (L3).
3. [MOVE:LOCALIZE] Viscosity solutions: definition by test functions at local extrema, consistency with classical solutions, stability under uniform limits (L3); comparison principle and uniqueness (L2; proof idea: double the variables and use the Crandall-Ishii lemma). The value function is the unique viscosity solution (L2).
4. [NEW] Optimal stopping as a free boundary problem: the variational inequality, smooth fit (L2), the perpetual American put in closed form (L3). Backward SDEs and the stochastic maximum principle (L1).
5. [MOVE:DUALIZE] Control and transport. The Benamou-Brenier dynamic formulation of $W_2$; entropic regularization, the Schrodinger bridge and Sinkhorn's algorithm (L2). Transport as a control problem with a terminal law constraint (L2).
6. [MOVE:FIX] Mean-field games. The $N$-player Nash equilibrium; the limit system (HJB backward, Fokker-Planck forward, coupled through $F(x,m)$) (L2). Existence by a fixed-point theorem (L2); uniqueness under Lasry-Lions monotonicity (L3, kernel: integrate the difference of the two solutions against the difference of the measures and use convexity of the Hamiltonian).
7. [NEW] The master equation on the Wasserstein space, the convergence problem (does the $N$-player equilibrium converge to the mean-field one, with what rate?), and propagation of chaos (L1, from Cardaliaguet-Delarue-Lasry-Lions). Mean-field control versus mean-field games (L1-L2). Computational mean-field games and learning (L1).

## Problems
**P1** [forge · prove · tags: EXTREMIZE] @beat-1 — Let $V\in C^{1,2}$ solve the HJB equation with terminal condition $g$. Prove by Ito's formula that $V\le J(\alpha)$ for every admissible control, and that equality holds for a maximizer of the Hamiltonian. *Why:* the verification theorem is the template for all HJB arguments.
**P2** [wield · compute · tags: APM-P-011] @beat-2 — Solve the Merton problem with CRRA utility and derive the constant fraction $\pi^*=(\mu-r)/(\gamma\sigma^2)$ by the ansatz $V=f(t)x^{1-\gamma}/(1-\gamma)$. *Why:* the classic closed form and the ansatz method.
**P3** [forge · prove · tags: LOCALIZE] @beat-3 — Show $u(x)=1-|x|$ is a viscosity solution of $|u'|-1=0$ on $(-1,1)$ with $u(\pm1)=0$ and that $|x|-1$ is not. *Why:* the definition used at the one point where it matters.
**P4** [wield · compute · tags: EXTREMIZE] @beat-4 — For the perpetual American put with strike $K$, rate $r$ and volatility $\sigma$, with $\beta=2r/\sigma^2$, derive the exercise boundary $x^*=\beta K/(1+\beta)$ by smooth fit. *Why:* a free boundary problem solved by hand.
**P5** [wield · algorithm · tags: FIX] @beat-5 — Derive the Sinkhorn iteration as alternating scaling $P=\mathrm{diag}(a)K\mathrm{diag}(b)$ with $K=e^{-C/\varepsilon}$, and show the fixed point has the prescribed marginals. *Why:* a fixed-point algorithm for entropic transport.
**P6** [forge · prove · tags: FIX] @beat-6 — Assume $H$ is strictly convex and $F$ satisfies $\int(F(x,m_1)-F(x,m_2))\,d(m_1-m_2)\ge0$ with equality only if $m_1=m_2$. Prove that the mean-field game system has at most one solution. *Why:* the Lasry-Lions uniqueness argument.
**P7** [probe · explain · tags: DUALIZE] @beat-7 — Explain when the mean-field game equilibrium minimizes a social planner's cost, using the case where $F$ is the derivative of a potential, and give an example where the two differ. *Why:* separates equilibrium from optimum in the large-population limit.

## Leaves the reader with
- Terms: controlled diffusion, dynamic programming principle, viscosity solution, comparison principle, smooth fit, Schrodinger bridge, Nash equilibrium, mean-field game system, monotonicity condition, master equation, propagation of chaos.
- Results: the verification theorem; the Merton solution; uniqueness of viscosity solutions (idea); Lasry-Lions uniqueness (kernel above).

## Removal test
Without it, D-OC loses stochastic control and games, D-PR loses the control-theoretic side of diffusion theory, and D-AM loses the mathematics of finance and crowd models.

## Builder notes
Beats 1 to 4 follow Fleming-Soner, Pham and Crandall-Ishii-Lions; beats 6 and 7 follow Carmona-Delarue and the CDLL paper; beat 5 follows Peyre-Cuturi. State, do not prove, the comparison theorem and the master equation results. Check at build time the state of the art on rates of convergence in the convergence problem and on numerical methods for mean-field games.
