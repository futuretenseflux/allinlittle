---
id: S29
title: 'High-dimensional probability and learning theory'
kind: shared
hours: 22
requires: [T06.14, T06.10]
destinations: [D-ST, D-ML, D-PR, D-IT, D-CS, D-NA, D-FA]
moves_used: [BOUND, RANDOMIZE, COMPACTIFY, APPROXIMATE, INDUCT, DUALIZE]
cast: [gaussian-bell, sphere, random-walk]
sources: ['R. Vershynin, High-Dimensional Probability: An Introduction with Applications in Data Science, Cambridge University Press, 2018', 'M. J. Wainwright, High-Dimensional Statistics: A Non-Asymptotic Viewpoint, Cambridge University Press, 2019', 'S. Boucheron, G. Lugosi and P. Massart, Concentration Inequalities: A Nonasymptotic Theory of Independence, Oxford University Press, 2013', 'S. Shalev-Shwartz and S. Ben-David, Understanding Machine Learning: From Theory to Algorithms, Cambridge University Press, 2014', 'A. B. Tsybakov, Introduction to Nonparametric Estimation, Springer, 2009', 'S. Foucart and H. Rauhut, A Mathematical Introduction to Compressive Sensing, Birkhauser, 2013']
---
# S29 High-dimensional probability and learning theory

## Purpose
The reader can prove non-asymptotic bounds: tail bounds for sums and Lipschitz functions, norms of random matrices, suprema of random processes, generalization bounds and minimax lower bounds. Afterwards they can read papers in high-dimensional statistics, learning theory, compressed sensing and randomized algorithms.

## Reader arrives knowing
- Hoeffding and Azuma-Hoeffding, martingale methods (T06.10); Chernoff bounds, characteristic functions (T06.09).
- Estimation, risk, minimax and Bayes rules, Glivenko-Cantelli (L2) (T06.14).
- Probabilistic method and union bounds (T11.04).
- Singular values and operator norms (T03.07, T09.11).

## Narrative arc
- Hook: in $\mathbb{R}^n$ with $n$ large, almost all of a Gaussian's mass lies in a thin shell of radius $\sqrt n$, and two random vectors are almost orthogonal. Classical limit theorems say nothing about a fixed large $n$.
- Turn: concentration of measure gives explicit tails, nets turn infinitely many directions into finitely many, and chaining refines nets scale by scale.
- Payoff: a theory that predicts how many samples a learning algorithm needs, and matching lower bounds that say no algorithm can do better.

## Beats
1. [MOVE:BOUND] Sub-Gaussian and sub-exponential variables: equivalent definitions, $\psi_2$ and $\psi_1$ norms; Hoeffding and Bernstein; the maximum of $N$ sub-Gaussians is of order $\sqrt{\log N}$.
2. [RETURN:isoperimetric] Concentration of Lipschitz functions: Gaussian concentration (proof by Gaussian interpolation, L3; via log-Sobolev and Herbst, L2); Lévy on the sphere and its source in spherical isoperimetry (L2); bounded differences (McDiarmid) from Azuma.
3. [MOVE:COMPACTIFY] Nets: covering numbers of the sphere by volume; operator norm of an $m\times n$ sub-Gaussian matrix is at most $C(\sqrt m+\sqrt n)$ with high probability; covariance estimation; the Johnson-Lindenstrauss lemma.
4. [MOVE:APPROXIMATE] Chaining: Dudley's entropy integral proved; Sudakov minoration (L2); generic chaining and Talagrand's majorizing-measure theorem stated (L1). Kernel: approximate each point by a chain of nets at scales $2^{-k}$ and union-bound each link.
5. [MOVE:INDUCT] Uniform laws: VC dimension and the Sauer-Shelah lemma; symmetrization and Rademacher complexity; uniform law of large numbers; generalization bounds for empirical risk minimization; Glivenko-Cantelli with rate (DKW, L1).
6. [MOVE:DUALIZE] Minimax lower bounds: Le Cam's two-point method, Fano's inequality with KL divergence, Assouad (L1). Example: estimating a Gaussian mean in $\mathbb{R}^d$ from $n$ samples has minimax risk of order $d/n$.
7. [NEW] Sparse recovery: $\ell^1$ minimization; null space and restricted isometry properties; Gaussian matrices satisfy RIP with $m\gtrsim s\log(n/s)$ rows (nets plus union bound); the Lasso rate stated (L2).

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Show $\mathbb E\max_{i\le N}g_i\le\sqrt{2\log N}$ for standard Gaussians (not necessarily independent), by Jensen on $e^{\lambda\max g_i}$. *Why:* the first maximal inequality, used in every later beat.
**P2** [wield · prove · tags: BOUND] @beat-2 — For $g$ standard Gaussian in $\mathbb{R}^n$, use Lipschitz concentration to show $|\,\|g\|-\sqrt n\,|$ is sub-Gaussian with constant independent of $n$. *Why:* the thin-shell phenomenon proved.
**P3** [forge · prove · tags: RANDOMIZE] @beat-3 — Prove Johnson-Lindenstrauss: a scaled Gaussian map to $k\ge C\varepsilon^{-2}\log N$ dimensions preserves all pairwise distances among $N$ points within factor $1\pm\varepsilon$, with high probability. *Why:* dimension reduction from concentration plus a union bound.
**P4** [wield · prove · tags: COMPACTIFY] @beat-3 — Show the unit sphere in $\mathbb{R}^n$ has an $\varepsilon$-net of size at most $(1+2/\varepsilon)^n$, and $\|A\|\le2\max_{x\in\mathcal N}\|Ax\|$ for a $\frac12$-net $\mathcal N$. *Why:* the net argument in two lines.
**P5** [forge · prove · tags: INDUCT] @beat-5 — Prove Sauer-Shelah: a class of VC dimension $d$ cuts at most $\sum_{i\le d}\binom ni$ subsets from $n$ points. *Why:* the combinatorial heart of uniform laws.
**P6** [wield · compute · tags: RANDOMIZE] @beat-5 — Find the VC dimension of intervals in $\mathbb{R}$, half-planes in $\mathbb{R}^2$, and axis-parallel rectangles in $\mathbb{R}^2$. *Why:* calibrates the definition.
**P7** [wield · prove · tags: DUALIZE] @beat-6 — By Le Cam's two-point method, show any estimator of the mean of $N(\theta,1)$ from $n$ samples has worst-case expected error at least $c/\sqrt n$. *Why:* the simplest lower bound, matching the sample mean.
**P8** [forge · prove · tags: EXTREMIZE] @beat-7 — Prove that $\ell^1$ minimization recovers every $s$-sparse $x$ from $Ax$ exactly when $A$ has the null space property of order $s$. *Why:* the exact condition behind compressed sensing.

## Leaves the reader with
- Terms: sub-Gaussian, sub-exponential, $\psi_2$ norm; concentration of measure; $\varepsilon$-net, covering number; Gaussian width; chaining, entropy integral; VC dimension, shattering, growth function; Rademacher complexity; generalization gap; minimax lower bound, KL divergence, Fano method; restricted isometry and null space properties.
- Notation: $\|X\|_{\psi_2}$, $N(T,d,\varepsilon)$, $\mathcal R_n(\mathcal F)$, $\operatorname{VC}(\mathcal F)$, $D(P\|Q)$, $\delta_s$.
- Results: Hoeffding and Bernstein (moment generating function). Gaussian concentration (interpolation). Random matrix norm (net plus union bound). Johnson-Lindenstrauss. Dudley (chaining). Sauer-Shelah (induction on a point). Symmetrization bound. Le Cam and Fano (testing is easier than estimating). Null space property. Talagrand's theorem (L1).

## Removal test
D-ST and D-ML lose the non-asymptotic language their papers are written in. D-PR loses concentration of measure; D-IT loses Fano and KL methods; D-CS loses random projections and sampling bounds; D-NA loses randomized linear algebra; D-FA loses the probabilistic side of Banach-space geometry.

## Builder notes
Vershynin chapters 2 to 5 and 8 are the backbone; Wainwright chapter 15 for lower bounds, Tsybakov chapter 2 for Le Cam and Fano; Shalev-Shwartz and Ben-David chapters 6 and 26 for VC and Rademacher; Foucart-Rauhut chapters 4 and 9 for sparse recovery. T06.10 is added to `requires` for Azuma and martingale differences.
