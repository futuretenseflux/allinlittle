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
