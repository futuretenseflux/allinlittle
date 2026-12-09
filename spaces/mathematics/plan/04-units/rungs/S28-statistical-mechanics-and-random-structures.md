---
id: S28
title: 'Statistical mechanics and random structures'
kind: shared
hours: 24
requires: [T06.11, T06.12, T11.04]
destinations: [D-PR, D-MP, D-CO, D-ML]
moves_used: [BOUND, RANDOMIZE, DOUBLE-COUNT, COMPACTIFY, TRANSLATE]
cast: [graphs, random-walk, gaussian-bell, fibonacci-catalan]
sources: ['S. Friedli and Y. Velenik, Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction, Cambridge University Press, 2017', 'G. Grimmett, Percolation, 2nd ed., Grundlehren 321, Springer, 1999', 'G. Grimmett, Probability on Graphs, 2nd ed., Cambridge University Press, 2018', 'G. W. Anderson, A. Guionnet and O. Zeitouni, An Introduction to Random Matrices, Cambridge University Press, 2010', 'S. Janson, T. Luczak and A. Rucinski, Random Graphs, Wiley, 2000', 'G. F. Lawler, Conformally Invariant Processes in the Plane, Mathematical Surveys and Monographs 114, AMS, 2005', 'H. Duminil-Copin and V. Tassion, A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model, Comm. Math. Phys. 343 (2016), 725-745']
---
# S28 Statistical mechanics and random structures

## Purpose
The reader can define and analyze the basic models of statistical mechanics and random geometry: Gibbs measures, the Ising model, percolation, random graphs and random matrices, and can say what phase transitions and universality mean. Afterwards they can read papers in probability, mathematical physics and probabilistic combinatorics.

## Reader arrives knowing
- Markov chains, stationary laws, Glauber and Metropolis dynamics, the Ising model named (T06.11).
- Brownian motion and Gaussian processes (T06.12).
- Random graphs $G(n,p)$, thresholds, the giant component (L2), second moment, Azuma (T11.04).
- Branching processes and extinction probability as a fixed point (T06.10).

## Narrative arc
- Hook: magnetize iron, heat it, and above a temperature the magnetism vanishes. A sum of $e^{-\beta H}$ over finitely many configurations is analytic in $\beta$; where can a sharp transition come from?
- Turn: only in infinite volume. Several limiting measures can share the same local rule, and a contour count (Peierls) proves this happens at low temperature.
- Payoff: the same counting runs percolation, the random-cluster model ties the two together, and at criticality appear universal objects: semicircle and Tracy-Widom laws, SLE curves.

## Beats
1. [MOVE:COMPACTIFY] Gibbs measures: finite-volume measures with boundary conditions; the DLR conditions; infinite-volume limits by compactness; phase transition as non-uniqueness. Free energy exists by subadditivity (L2). One-dimensional Ising has no transition (transfer matrix).
2. [MOVE:BOUND] Peierls' argument: in $\mathbb{Z}^2$ at large $\beta$, plus and minus boundary conditions give different limits. Kernel: a minus spin at the origin needs a contour around it; contours of length $n$ cost $e^{-2\beta n}$ and number at most exponentially in $n$.
3. [NEW] Correlation inequalities: FKG (proved via Holley's coupling), GKS (L2); monotonicity in $\beta$, existence of $\beta_c$; uniqueness at high temperature (Dobrushin's condition, L2).
4. [NEW] Percolation on $\mathbb{Z}^d$: $0<p_c<1$; Harris-Kesten $p_c=1/2$ for bond percolation on $\mathbb{Z}^2$ (proof outline, RSW stated); uniqueness of the infinite cluster (Burton-Keane, proved); sharpness of the transition by Duminil-Copin and Tassion (L2).
5. [MOVE:TRANSLATE] The random-cluster representation: Edwards-Sokal coupling of Ising and Potts with FK percolation; spin correlations as connection probabilities.
6. [RETURN:graphs] Random graphs in depth: the phase transition of $G(n,c/n)$ by exploration and branching comparison; giant fraction solving $1-\rho=e^{-c\rho}$; the critical window, components of order $n^{2/3}$ (L2).
7. [MOVE:DOUBLE-COUNT] Random matrices (L2): Wigner's semicircle law by moments, counted by trees; GOE and GUE, the GUE eigenvalue density, determinantal structure (L1); Tracy-Widom law for the top eigenvalue stated; universality named.
8. [NEW] Conformal invariance (L1-L2): Cardy's formula and Smirnov's theorem for critical site percolation on the triangular lattice stated; Loewner evolution and SLE$_\kappa$ defined. KPZ universality (L1): fluctuations of order $t^{1/3}$ with Tracy-Widom limits. Spin glasses (L1): the Sherrington-Kirkpatrick model and the Parisi formula (Talagrand).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-2 — Show there are at most $4n\,3^{n-1}$ dual contours of length $n$ around the origin, and deduce $\mathbb P^+_\beta(\sigma_0=-1)<1/2$ for large $\beta$, uniformly in the box. *Why:* the reader proves a phase transition.
**P2** [wield · compute · tags: SPLIT] @beat-1 — Compute the free energy of the one-dimensional Ising model by its $2\times2$ transfer matrix and show the zero-field magnetization vanishes for every $\beta$. *Why:* dimension one has no transition.
**P3** [wield · prove · tags: BOUND] @beat-4 — For bond percolation on $\mathbb{Z}^2$ prove $1/3\le p_c\le2/3$: count self-avoiding paths for the lower bound and dual circuits for the upper. *Why:* Peierls again, now for percolation.
**P4** [forge · prove · tags: DOUBLE-COUNT] @beat-4 — Prove Burton-Keane: a trifurcation-counting argument in a box rules out infinitely many infinite clusters. *Why:* a celebrated short counting proof.
**P5** [connect · compute · tags: TRANSLATE] @beat-5 — Using Edwards-Sokal show $\langle\sigma_x\sigma_y\rangle_\beta=\phi_{p,2}(x\leftrightarrow y)$ with $p=1-e^{-2\beta}$. *Why:* spins become connections.
**P6** [wield · compute · tags: RANDOMIZE] @beat-6 — Justify $1-\rho=e^{-c\rho}$ by the Poisson branching approximation and solve it numerically for $c=2$ ($\rho\approx0.797$). *Why:* the giant component from extinction probabilities.
**P7** [forge · prove · tags: DOUBLE-COUNT] @beat-7 — Show $\mathbb E\,\frac1n\operatorname{tr}(W/\sqrt n)^{2k}\to C_k$, the Catalan number, for Wigner matrices, by counting closed walks whose shape is a tree. *Why:* the semicircle law by the method of moments.
**P8** [wield · compute · tags: APPROXIMATE] @beat-8 — Solve the Loewner equation $\partial_tg_t=2/(g_t-W_t)$ with $W\equiv0$ and identify the growing hull. *Why:* the simplest Loewner chain, before random driving.

## Leaves the reader with
- Terms: Gibbs measure, DLR condition, boundary condition, phase transition; contour; FKG and GKS inequalities; critical temperature; percolation, $p_c$, infinite cluster; random-cluster model; giant component, critical window; Wigner matrix, GOE, GUE, semicircle law, Tracy-Widom law; Loewner chain, SLE; KPZ class; Parisi formula.
- Notation: $\mu_{\Lambda,\beta}^{\pm}$, $\beta_c$, $p_c$, $\theta(p)$, $\phi_{p,q}$, $x\leftrightarrow y$, $\rho(c)$, $\mathrm{SLE}_\kappa$.
- Results: Peierls (contours cost more than they count). FKG (monotone coupling). Percolation bounds and Burton-Keane (path counting; trifurcations). Edwards-Sokal (joint measure). Semicircle by moments (trees and Catalan numbers). Harris-Kesten, sharpness, critical random graph (L2); Smirnov, Tracy-Widom, Parisi (L1).

## Removal test
D-PR loses its classical models and the route to random matrices, SLE and KPZ. D-MP loses rigorous statistical mechanics. D-CO loses random graphs and percolation methods; D-ML loses the spin-glass and random-matrix ideas used for high-dimensional learning.

## Builder notes
Friedli-Velenik chapters 3 and 4 for beats 1 to 3; Grimmett's Probability on Graphs for 4 and 5, with the Duminil-Copin-Tassion paper for sharpness; Janson-Łuczak-Ruciński chapter 5 for 6; Anderson-Guionnet-Zeitouni chapter 2 for 7; Lawler chapter 4 for SLE. `requires` adds T11.04 for random graphs. At build time check current surveys on KPZ and on the 2D Ising and percolation scaling limits.
