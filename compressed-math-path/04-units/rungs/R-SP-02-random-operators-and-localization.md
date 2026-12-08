---
id: R-SP-02
title: 'Random operators: Anderson localization and universality'
kind: field
hours: 22
requires: [S26, R-SP-01, T09.10]
destinations: [D-SP]
moves_used: [RANDOMIZE, LOCALIZE, BOUND, INDUCT, DOUBLE-COUNT]
cast: [random-walk, graphs]
sources: ['Aizenman and Warzel, Random Operators: Disorder Effects on Quantum Spectra and Dynamics, GSM 168, AMS 2015', 'Kirsch, An Invitation to Random Schrodinger Operators, Panoramas et Syntheses 25 (2008)', 'Carmona and Lacroix, Spectral Theory of Random Schrodinger Operators, Birkhauser 1990', 'Ding and Smart, arXiv:1809.09041 (Invent. Math. 2020)', 'Yau and Yin, arXiv:2501.01718; Drogin, arXiv:2508.05802']
---
# R-SP-02 Random operators: Anderson localization and universality

## Purpose
The reader learns why a random potential traps waves, how that is proved (fractional moments, multiscale analysis), where it is open, and how it meets random matrix universality. This is the entry to the Anderson-localization literature and to the delocalization frontier.

## Reader arrives knowing
- Spectral theory of Schrodinger operators and spectral types (S26, R-SP-01).
- The Birkhoff ergodic theorem (T09.10).
- Random walks and counting paths on graphs (random-walk, graphs).

## Narrative arc
- Hook: put a quantum particle on the lattice $\mathbb Z^d$ with an independent random energy at each site. In one and two dimensions waves do not spread; in three dimensions, they sometimes do.
- Turn: randomness makes the Green function decay exponentially, and decay of the Green function is the object that can be proved.
- Payoff: localization at strong disorder by the fractional moment method, and by multiscale analysis for the whole band edge; the Bernoulli case needs a new idea.
- Cliffhanger: delocalization is still not proved for the Anderson model; the only rigorous delocalization transitions are for random band matrices and tree models.

## Beats
1. [NEW] The Anderson model (L3): $H=\Delta+\lambda V$ with iid $V$; ergodicity, the almost-sure spectrum, the integrated density of states, Pastur's theorem that spectral type is a.s. constant. Lifshitz tails by Dirichlet-Neumann bracketing (L2).
2. [MOVE:BOUND] Two basic estimates (L3): the Combes-Thomas bound, exponential decay of the resolvent at distance from the spectrum; and the Wegner estimate, $\mathbb E\operatorname{tr}\mathbf 1_{[E-\varepsilon,E+\varepsilon]}(H_\Lambda)\le C\varepsilon|\Lambda|$ for bounded density. Kernel of Wegner: spectral averaging of a rank-one perturbation.
3. [MOVE:RANDOMIZE] Fractional moments (L3 at large disorder): $\mathbb E|G(x,y;z)|^s$ for $0<s<1$ is finite uniformly because the resolvent is a Mobius function of one potential value; the resulting exponential decay implies dynamical localization and a.s. pure point spectrum with exponentially decaying eigenfunctions (L2 for the implication).
4. [MOVE:INDUCT] Multiscale analysis (L2): good boxes, the geometric resolvent identity, induction on scales using Wegner and independence to show that bad pairs of boxes are rare. The same idea gives localization near band edges and in one dimension at all energies (L1: Kunz-Souillard, Goldsheid-Molchanov-Pastur).
5. [MOVE:LOCALIZE] The Bernoulli potential (L1-L2): no density, no Wegner estimate; Bourgain-Kenig and unique continuation; the two-dimensional edge result of Ding-Smart; known results in other dimensions are follow-ups to be checked against the literature.
6. [MOVE:DOUBLE-COUNT] Delocalization and universality (L1): the Anderson transition conjecture; Bethe lattice results; random band matrices of width $W$ and size $N$ (localization length about $W^2$; transition near $W\sim\sqrt N$), with the delocalization result of Yau-Yin for $W>N^{1/2+c}$ and the localization result of Drogin; Wigner-Dyson statistics.

## Problems
**P1** [forge · prove · tags: BOUND] @beat-2 — Prove the Combes-Thomas bound for a finite-range self-adjoint operator: $|G(x,y;z)|\le\frac2\delta e^{-c\delta|x-y|}$ when $\operatorname{dist}(z,\sigma(H))\ge\delta$. *Why:* the engine behind every localization proof.
**P2** [forge · prove · tags: BOUND] @beat-2 — Prove the Wegner estimate for the Anderson model on a finite box with potential density bounded by $\|\rho\|_\infty$, using monotonicity of the spectrum in each site's coupling. *Why:* the first of the two inputs of multiscale analysis.
**P3** [probe · counterexample · tags: BOUND] @beat-5 — For $V\in\{0,1\}$ Bernoulli on a single site, show the expected number of eigenvalues in $[-\varepsilon,\varepsilon]$ is not $O(\varepsilon)$. *Why:* the failure of Wegner for Bernoulli potentials.
**P4** [forge · prove · tags: RANDOMIZE] @beat-3 — For $s\in(0,1)$ and a bounded density $\rho$, prove $\sup_{w\in\mathbb C}\int|v-w|^{-s}\rho(v)\,dv<\infty$. *Why:* the fractional-moment lemma.
**P5** [wield · estimate · tags: INDUCT] @beat-1 — Estimate by bracketing the density of states of the Anderson model near the bottom of the spectrum and explain the stretched exponential $e^{-c(E-E_0)^{-d/2}}$. *Why:* the Lifshitz tail, the starting point of band-edge localization.
**P6** [connect · critique · tags: LOCALIZE] @beat-5 — From the abstract of Ding-Smart, say which statement is proved, in which dimension and where in the spectrum, and what would be needed to extend it. *Why:* reading a precise recent statement.
**P7** [probe · estimate · tags: DOUBLE-COUNT] @beat-6 — With localization length $W^2$ for a band matrix of bandwidth $W$, explain why $W\sim\sqrt N$ is the conjectured transition and compare with Yau-Yin and Drogin. *Why:* a scaling argument that frames current work.

## Leaves the reader with
- Terms: Anderson model, integrated density of states, Lifshitz tail, Wegner estimate, Combes-Thomas, fractional moment, multiscale analysis, dynamical localization, random band matrix.
- Results: Pastur; Combes-Thomas and Wegner (L3); localization at strong disorder (L3 by fractional moments); Ding-Smart edge localization (L1); delocalization for wide bands (L1).

## Removal test
Without this rung the reader cannot read the random-operator literature, which is the largest strand of current spectral theory.

## Builder notes
Follow Aizenman-Warzel for beats 1 to 4 and Kirsch's invitation for beats 1 to 2. Statements about the Bernoulli model in dimensions other than two should be checked against the recent literature at build time; the search results showed several follow-ups on arXiv that this spec has not opened.
