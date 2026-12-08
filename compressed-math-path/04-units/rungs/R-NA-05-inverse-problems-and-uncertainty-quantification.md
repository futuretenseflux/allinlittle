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
