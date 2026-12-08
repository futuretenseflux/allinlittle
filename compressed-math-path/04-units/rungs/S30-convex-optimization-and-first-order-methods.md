---
id: S30
title: 'Convex optimization and first-order methods'
kind: shared
hours: 20
requires: [T09.13]
destinations: [D-OC, D-ML, D-ST, D-NA, D-IT, D-CS, D-AM]
moves_used: [DUALIZE, BOUND, FIX, RANDOMIZE, COMPUTE, LINEARIZE]
cast: [matrices-2x2, function-spaces, geometric-series]
sources: ['Y. Nesterov, Lectures on Convex Optimization, 2nd ed., Springer Optimization and Its Applications 137, Springer, 2018', 'A. Beck, First-Order Methods in Optimization, MOS-SIAM Series on Optimization 25, SIAM, 2017', 'S. Bubeck, Convex Optimization: Algorithms and Complexity, Foundations and Trends in Machine Learning 8 (2015), 231-357, arXiv:1405.4980', 'S. Boyd and L. Vandenberghe, Convex Optimization, Cambridge University Press, 2004', 'R. T. Rockafellar, Convex Analysis, Princeton University Press, 1970', 'E. Hazan, Introduction to Online Convex Optimization, Foundations and Trends in Optimization 2 (2016), 157-325']
---
# S30 Convex optimization and first-order methods

## Purpose
The reader can choose and analyze an algorithm for a convex problem: derive its dual, prove its convergence rate, know the matching lower bound, and handle nonsmooth, stochastic and online settings. Afterwards they can read papers in optimization theory, learning algorithms and signal processing.

## Reader arrives knowing
- Convex sets and functions, separation, Lagrange and KKT conditions, strong duality under Slater, conjugates and the biconjugate theorem, subdifferentials, gradient descent rates by the descent lemma, the barrier method and central path (T09.13).
- Fenchel duality and weak-* compactness (T09.02).
- Conditioning and conjugate gradient (T09.11).

## Narrative arc
- Hook: gradient descent on a smooth convex function gets within $\varepsilon$ in $O(1/\varepsilon)$ steps. Is that the best any method using gradients can do?
- Turn: no. A hard quadratic shows $\Omega(1/\sqrt\varepsilon)$ is necessary, and Nesterov's momentum attains it. Rates and lower bounds become a single subject: oracle complexity.
- Payoff: proximal splitting for nonsmooth structure, stochastic and mirror methods for data and for games, interior-point methods for high accuracy, each with a proved rate.

## Beats
1. [MOVE:DUALIZE] Subdifferential calculus (sum and linear-composition rules under qualification); conjugates of norms, indicators, log-sum-exp and negative entropy; Fenchel-Rockafellar duality proved; Moreau envelope, proximal map and Moreau's decomposition.
2. [MOVE:BOUND] Rates: gradient descent $O(LR^2/k)$ for $L$-smooth convex, linear rate $(1-\mu/L)^k$ for strongly convex; condition number; Polyak-Łojasiewicz (L2); subgradient method $O(1/\sqrt k)$ for Lipschitz nonsmooth functions.
3. [NEW] Lower bounds and acceleration: the black-box oracle model; Nesterov's tridiagonal quadratic gives $\Omega(LR^2/k^2)$ for $k<n/2$; accelerated gradient attains $O(LR^2/k^2)$, proved by a Lyapunov function; link to conjugate gradient and Chebyshev polynomials (L2).
4. [MOVE:FIX] Proximal gradient (ISTA, FISTA) for $f+g$; Douglas-Rachford splitting and ADMM as Douglas-Rachford on the dual (L2); monotone operators and averaged iterations (Krasnosel'skii-Mann, L2). Kernel: minimizers are fixed points of a firmly nonexpansive map.
5. [MOVE:RANDOMIZE] Stochastic gradient methods: $O(1/\sqrt k)$ for convex and $O(1/k)$ for strongly convex with decreasing steps; minibatches; variance reduction (L1).
6. [NEW] Mirror descent and online learning (L2): Bregman divergences; entropic mirror descent is multiplicative weights; regret $O(\sqrt{T\log n})$ on the simplex and $O(\sqrt T)$ for online gradient descent; online-to-batch conversion; zero-sum games by no-regret dynamics.
7. [MOVE:COMPUTE] Interior-point theory: self-concordant functions and barriers; affine invariance and the quadratic convergence region of Newton's method; path following in $O(\sqrt\nu\log(1/\varepsilon))$ Newton steps (proof outline); linear and semidefinite programs as instances.
8. [NEW] Nonconvex landscapes (L1): strict saddles; gradient descent from random initialization avoids strict saddles almost surely; benign landscapes for principal components and low-rank recovery.

## Problems
**P1** [wield · compute · tags: DUALIZE] @beat-1 — Compute the conjugates of $\frac12\|x\|^2$, $\|x\|_1$ and $\log\sum e^{x_i}$, and the prox of $\lambda\|\cdot\|_1$ (soft thresholding). *Why:* the dictionary every later beat uses.
**P2** [forge · prove · tags: BOUND] @beat-2 — For $L$-smooth convex $f$ and step $1/L$, prove $f(x_k)-f^*\le L\|x_0-x^*\|^2/(2k)$. *Why:* the basic rate, from descent lemma plus convexity.
**P3** [wield · compute · tags: LINEARIZE] @beat-2 — For $f=\frac12x^{\mathsf T}Ax$ with spectrum in $[\mu,L]$, show step $2/(L+\mu)$ contracts by $(\kappa-1)/(\kappa+1)$, $\kappa=L/\mu$, and no fixed step does better. *Why:* conditioning as the governing constant.
**P4** [forge · construct · tags: BOUND] @beat-3 — For Nesterov's tridiagonal quadratic, show any method with iterates in $x_0+\operatorname{span}$ of past gradients has $x_k$ supported on the first $k$ coordinates, and derive the $\Omega(1/k^2)$ bound. *Why:* the lower bound that makes acceleration optimal.
**P5** [forge · prove · tags: FIX] @beat-4 — Prove the prox map is firmly nonexpansive and that the fixed points of $x\mapsto\operatorname{prox}_{tg}(x-t\nabla f(x))$ are the minimizers of $f+g$. *Why:* splitting methods as fixed-point iterations.
**P6** [wield · prove · tags: RANDOMIZE] @beat-6 — For losses in $[0,1]$ prove Hedge has regret at most $\frac{\ln n}\eta+\frac{\eta T}8$, and optimize $\eta$. *Why:* the regret bound that drives online learning and game solving.
**P7** [wield · compute · tags: COMPUTE] @beat-7 — Show $-\log x$ is self-concordant and that $-\sum_{i\le m}\log(b_i-a_i^{\mathsf T}x)$ is a barrier with parameter $m$. *Why:* the constant in the interior-point count.
**P8** [probe · counterexample · tags: RANDOMIZE] @beat-8 — For $f(x,y)=\frac12x^2+\frac14y^4-\frac12y^2$, find the critical points and show gradient descent with small step converges to the saddle only from a set of measure zero. *Why:* why saddles are rarely a problem in practice.

## Leaves the reader with
- Terms: oracle complexity; $L$-smooth, $\mu$-strongly convex, condition number; Polyak-Łojasiewicz condition; acceleration; Moreau envelope, proximal map, firmly nonexpansive; splitting, ADMM; stochastic gradient; Bregman divergence, mirror descent, regret; self-concordant barrier, Newton decrement; strict saddle.
- Notation: $\operatorname{prox}_{tg}$, $D_\psi(x,y)$, $\kappa$, $\nu$, $\lambda(x)$, $\mathrm{Regret}_T$.
- Results: Fenchel-Rockafellar duality. Gradient rates (descent lemma telescopes). Lower bound $\Omega(1/k^2)$ (Krylov support). Accelerated rate (Lyapunov). Proximal fixed points. SGD rates (expected one-step inequality). Hedge regret (potential $\log\sum w_i$). Path following (Newton in the quadratic region) (L2). Saddle avoidance (L1).

## Removal test
D-OC loses the core of continuous optimization. D-ML loses the analysis of training algorithms and online learning. D-ST loses convex estimators and their computation; D-NA, D-IT, D-CS and D-AM lose the standard solvers and their guarantees.

## Builder notes
Nesterov's Lectures chapters 2 to 5 for beats 2, 3 and 7; Beck for beats 1 and 4; Bubeck's monograph for beats 3, 5 and 6 in compact form; Hazan for beat 6; Boyd-Vandenberghe for examples. For beat 8 cite Lee, Simchowitz, Jordan and Recht (COLT 2016) after checking the reference at build time.
