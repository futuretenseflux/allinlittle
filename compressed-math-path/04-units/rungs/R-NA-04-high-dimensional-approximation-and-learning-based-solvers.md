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
