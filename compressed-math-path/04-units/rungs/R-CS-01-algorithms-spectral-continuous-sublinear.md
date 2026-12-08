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
