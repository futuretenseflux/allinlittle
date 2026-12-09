---
id: R-DS-01
title: 'Hyperbolic dynamics and thermodynamic formalism'
kind: field
hours: 22
requires: [T09.10, S31]
destinations: [D-DS]
moves_used: [FIX, ENCODE, SPLIT, LINEARIZE, BOUND, COMPACTIFY]
cast: [maps-of-circle, cantor-set, torus, matrices-2x2]
sources: ['Katok and Hasselblatt, Introduction to the Modern Theory of Dynamical Systems, Cambridge University Press, 1995, chs. 6, 18-20', 'Bowen, Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms, Lecture Notes in Mathematics 470, 2nd revised edition, Springer, 2008', 'Parry and Pollicott, Zeta functions and the periodic orbit structure of hyperbolic dynamics, Asterisque 187-188, 1990', 'Baladi, Positive Transfer Operators and Decay of Correlations, World Scientific, 2000', 'Tsujii and Zhang, Smooth mixing Anosov flows in dimension three are exponentially mixing, arXiv:2006.04293']
---
# R-DS-01 Hyperbolic dynamics and thermodynamic formalism

## Purpose
Hyperbolic systems are those in which every orbit has directions of exponential expansion and contraction. They are the chaotic systems that can be understood completely. The rung teaches the geometry (stable and unstable manifolds, shadowing), the coding (Markov partitions and subshifts), and the statistics (equilibrium states, transfer operators, decay of correlations). Afterwards the reader can read Bowen-Ruelle theory and the recent mixing theorems for Anosov flows.

## Reader arrives knowing
- Symbolic dynamics, the shift, the cat map, topological entropy and mixing (T09.10).
- Measure-preserving systems, entropy and the variational idea, spectral theory of dynamical systems (S31).
- Linear maps, eigen-directions, the contraction mapping theorem (T03.05, T04.03).
- Flows, linearization and Hartman-Grobman (T09.09).

## Narrative arc
- Hook: The cat map on the torus is a linear map with eigenvalues $\frac{3\pm\sqrt5}2$. Every question about its orbits (counting periodic points, equidistribution, how fast correlations decay) can be answered, and by methods that work for every perturbation.
- Turn: Why do the answers survive perturbation? Because hyperbolicity is an open condition and a fixed-point argument rebuilds the invariant objects.
- Payoff: pressure, equilibrium states and SRB measures, a transfer-operator proof that correlations decay exponentially, and what is known for flows.

## Beats
1. [MOVE:LINEARIZE] Hyperbolic sets and Anosov diffeomorphisms: an invariant splitting $T M=E^s\oplus E^u$ with uniform contraction and expansion. Stable manifold theorem for hyperbolic sets, absolute continuity of the foliations (statement). Structural stability. Kernel (stable manifold): the stable manifold is the unique fixed point of a graph transform, a contraction on Lipschitz graphs. (L2.)
2. [MOVE:FIX] The shadowing lemma and expansivity: every sufficiently good pseudo-orbit is $\varepsilon$-shadowed by a unique true orbit; consequences: density of periodic points, specification, the growth $\#\mathrm{Fix}(f^n)\sim e^{nh}/n$. Kernel: correct the pseudo-orbit coordinate by coordinate with a contraction on bi-infinite sequences of small vectors. (L3.)
3. [MOVE:ENCODE] Markov partitions and subshifts of finite type: construction for the cat map by hand, existence for Axiom A systems (Sinai, Bowen; statement), the coding map is finite-to-one and one-to-one off a small set. Consequence: ergodic theory of the system is that of a shift. (L2.)
4. [NEW] Thermodynamic formalism. Pressure $P(\phi)=\sup_\mu\big(h_\mu+\int\phi\,d\mu\big)$ and the variational principle; equilibrium states. Ruelle-Perron-Frobenius theorem: for Holder $\phi$ on a mixing subshift of finite type the transfer operator $\mathcal L_\phi g(x)=\sum_{Ty=x}e^{\phi(y)}g(y)$ has a simple maximal eigenvalue $e^{P(\phi)}$ with a spectral gap, giving a unique Gibbs equilibrium state. Kernel: $\mathcal L_\phi$ contracts a Birkhoff cone of positive log-Holder functions in the Hilbert projective metric. (L3.)
5. [NEW] SRB measures and statistics. For Anosov maps the potential $-\log|\det Df|_{E^u}|$ gives the SRB measure, the unique measure with absolutely continuous conditionals on unstable leaves and the physical measure for Lebesgue-almost every initial point. Pesin's entropy formula; the central limit theorem and large deviations for Holder observables as consequences of the spectral gap; the measure of maximal entropy as the case $\phi=0$. (L2.)
6. [MOVE:SPLIT] Flows. Suspension and special flows; Ruelle zeta function and its meromorphic continuation (L1); Dolgopyat's estimates give exponential mixing for contact Anosov flows and for geodesic flows of negatively curved surfaces. Tsujii-Zhang: every smooth mixing Anosov flow in dimension three is exponentially mixing. The two-sided picture: transfer operators on anisotropic Banach spaces (Baladi-Tsujii, Gouezel-Liverani) as the modern tool. (L1.)

## Problems
**P1** [forge · prove · tags: FIX] @beat-2 — Prove the shadowing lemma for the cat map $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ acting on $\mathbb T^2$ by solving for the correction along the eigendirections. *Why:* the linear case shows the fixed-point mechanism in full.
**P2** [wield · compute · tags: ENCODE] @beat-3 — Find a Markov partition of the cat map into three rectangles and write its transition matrix; compute the number of periodic points of period $n$ from it and compare with $|\operatorname{tr}A^n-2|$. *Why:* coding and counting agree.
**P3** [wield · compute · tags: COMPUTE] @beat-4 — For the full shift on two symbols and $\phi$ depending on the first coordinate, compute $P(\phi)$ and the equilibrium state. Repeat with $\phi$ depending on two coordinates. *Why:* equilibrium states of Markov type; pressure as a log of a spectral radius.
**P4** [forge · prove · tags: FIX] @beat-4 — Show that a positive matrix is a contraction of the Hilbert projective metric on the positive cone and deduce the Perron-Frobenius theorem. *Why:* the finite-dimensional model of the cone argument.
**P5** [connect · prove · tags: BOUND] @beat-5 — Use a spectral gap for $\mathcal L_\phi$ to prove exponential decay of correlations for Holder observables on a subshift of finite type. *Why:* the standard application, joining spectral theory with Birkhoff averages.
**P6** [probe · counterexample · tags: COMPACTIFY] @beat-1 — Give a hyperbolic set that is not a manifold (the horseshoe) and an Axiom A system with infinitely many basic sets, and say which statements of beat 1 hold. *Why:* hyperbolic sets versus Anosov systems.
**P7** [discover · conjecture · tags: ENCODE] @beat-6 — Compute numerically the correlation $\int f\circ T^n\,g\,d\mu-\int f\int g$ for the doubling map and for a one-dimensional intermittent map $x\mapsto x+x^{1+\alpha}$ (mod 1); compare the rates. *Why:* what failure of uniform hyperbolicity costs.

## Leaves the reader with
- Terms: hyperbolic set, Anosov system, stable and unstable manifold, shadowing, Markov partition, pressure, equilibrium state, Gibbs state, transfer operator, SRB measure, Ruelle zeta function.
- Results: shadowing (kernel: contraction on sequences); Ruelle-Perron-Frobenius (kernel: cone contraction in Hilbert's metric); exponential decay of correlations on subshifts of finite type; exponential mixing for three-dimensional Anosov flows (statement).

## Removal test
Without it, D-DS loses uniformly hyperbolic theory and the thermodynamic formalism; D-NTB and D-GR lose their geodesic-flow and coding input; D-MP loses the periodic-orbit and transfer operator methods behind quantum chaos.

## Builder notes
Follow Katok-Hasselblatt for beats 1-3 and Bowen for beats 3-5; Baladi for the transfer operator proof. Beat 6 should state Dolgopyat and Tsujii-Zhang with their context only. Check at build time for new extensions of exponential mixing.
