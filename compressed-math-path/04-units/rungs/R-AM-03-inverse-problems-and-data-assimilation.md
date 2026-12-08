---
id: R-AM-03
title: 'Inverse problems, imaging and data assimilation'
kind: field
hours: 22
requires: [S27, S30, T09.03, T09.11]
destinations: [D-AM]
moves_used: [APPROXIMATE, RANDOMIZE, EXTREMIZE, DUALIZE, OBSTRUCT]
cast: [function-spaces, matrices-2x2, gaussian-bell]
sources: ['Engl, Hanke and Neubauer, Regularization of Inverse Problems, Kluwer, 1996', 'Stuart, Inverse problems: a Bayesian perspective, Acta Numerica 19 (2010), doi:10.1017/S0962492910000061', 'Law, Stuart and Zygalakis, Data Assimilation: A Mathematical Introduction, Springer, 2015', 'Foucart and Rauhut, A Mathematical Introduction to Compressive Sensing, Birkhauser, 2013', 'Arridge, Maass, Oktem and Schonlieb, Solving inverse problems using data-driven models, Acta Numerica 28 (2019), doi:10.1017/S0962492919000059', 'Singer, Mathematics for cryo-electron microscopy, arXiv:1803.06714']
---
# R-AM-03 Inverse problems, imaging and data assimilation

## Purpose
The reader understands why recovering a cause from its effect is unstable, can regularize an inverse problem and quantify the uncertainty of the answer, and can read current papers on tomography, compressed sensing, data assimilation and learned priors for imaging. The rung opens the inverse-problems side of applied mathematics and the mathematics of cryo-electron microscopy.

## Reader arrives knowing
- Compact operators, singular value decomposition and the Fredholm alternative (T09.03).
- Conditioning, least squares, iterative solvers (T09.11).
- Stochastic differential equations, Gaussian measures and Markov processes (S27).
- Convex duality and subdifferentials, proximal methods (S30).

## Narrative arc
- Hook: Running the heat equation backward from a measurement of today's temperature to the temperature an hour ago amplifies noise without limit. Most useful measurements, from medical imaging to weather, are of this kind.
- Stakes: Without stabilization, the answer is noise. With the wrong stabilization, it is the prior in disguise.
- Turn: Regularization is a prior. Tikhonov's penalty is the log of a Gaussian density, and the Bayesian posterior supplies the answer together with its uncertainty.
- Payoff: The Kalman filter and ensemble methods as sequential Bayesian inference, compressed sensing as a theorem about exact recovery by convex optimization, and learned priors (diffusion models) as the current frontier.
- Cliffhanger: In cryo-electron microscopy the unknown is a molecule seen from unknown angles through huge noise. Only invariants of the group action can be estimated, and their sample complexity depends on the algebra.

## Beats
1. [RETURN:heat] Ill-posedness: Hadamard's conditions; a compact forward operator $A$ has singular values $\sigma_n\to0$, so $A^{-1}$ is unbounded; Picard's criterion for solvability; backward heat equation and deconvolution (L3).
2. [MOVE:APPROXIMATE] Regularization: truncated SVD, Tikhonov $x_\alpha=(A^*A+\alpha)^{-1}A^*y$, filter functions, the discrepancy principle; convergence rates under source conditions: error $O(\delta^{2/3})$ for $x^\dagger\in\operatorname{im}A^*A$ (L3 for Tikhonov).
3. [MOVE:RANDOMIZE] Bayesian inversion: prior and likelihood on a function space; linear Gaussian case, where the posterior mean is the Tikhonov solution and the posterior covariance is $(A^*\Gamma^{-1}A+C^{-1})^{-1}$ (L3); well-posedness of the posterior in the Hellinger distance (L2); MAP versus posterior mean; sampling by MCMC (L1).
4. [NEW] Tomography: the Radon transform, Fourier slice theorem, filtered back-projection, ill-posedness of order $1/2$, limited-angle data; Calderon's problem and the uniqueness theorem of Sylvester and Uhlmann in dimension $\ge3$ (statement; L2).
5. [MOVE:EXTREMIZE] Sparsity: basis pursuit, null space property, restricted isometry property; random matrices obey it with high probability (statement from S29 for those who have it); stable recovery (L2; null space property L3).
6. [NEW] Data assimilation: Kalman filter as Bayes for linear Gaussian dynamics (L3), extended and ensemble Kalman filters, variational methods 3DVar and 4DVar, particle filters and degeneracy in high dimension, Lorenz models as test beds (L2).
7. [MOVE:DUALIZE] Learned priors: plug-and-play, score-based generative models as reverse-time SDEs and posterior sampling for inverse problems; orbit recovery in cryo-EM and recovery from invariants (L1).

## Problems
**P1** [forge · prove · tags: ANA-P-037] @beat-1 — For compact self-adjoint $K$ with eigenpairs $(\lambda_n,\phi_n)$, $\lambda_n\to0$, show $Kx=y$ is solvable iff $\sum|\langle y,\phi_n\rangle|^2/\lambda_n^2<\infty$ (restricted to the closure of the range) and $K^{-1}$ is unbounded. *Why:* the structure of ill-posedness in one line.
**P2** [wield · estimate · tags: APM-T-028] @beat-1 — On $[0,\pi]$ with Dirichlet conditions, solve the heat equation backward from time $T$ for data with noise of size $\delta$ in each Fourier mode. Find the truncation level $N$ that minimizes the error and the resulting rate in $\delta$. *Why:* a worked case of regularization by truncation, with exponential ill-posedness.
**P3** [forge · prove · tags: APM-T-006, BOUND] @beat-2 — Show $x_\alpha-x^\dagger=-\alpha(A^*A+\alpha)^{-1}x^\dagger+(A^*A+\alpha)^{-1}A^*(y^\delta-y)$ and bound the two terms by $\alpha\|w\|$ and $\delta/(2\sqrt\alpha)$ when $x^\dagger=A^*Aw$. Optimize $\alpha$. *Why:* bias-variance trade-off with the correct exponent.
**P4** [forge · prove · tags: RANDOMIZE] @beat-3 — If $x\sim N(0,C)$ and $y=Ax+\eta$, $\eta\sim N(0,\Gamma)$, prove the posterior is Gaussian with mean the minimizer of $\tfrac12|\Gamma^{-1/2}(y-Ax)|^2+\tfrac12|C^{-1/2}x|^2$ and covariance $(A^*\Gamma^{-1}A+C^{-1})^{-1}$. *Why:* the bridge between the two ways of stabilizing.
**P5** [forge · prove · tags: ANA-P-038] @beat-4 — In the plane prove the Fourier slice theorem: the one-dimensional Fourier transform of $Rf(\theta,\cdot)$ equals $\hat f$ on the line $\{\sigma\theta\}$. Deduce why inversion multiplies frequency content by $|\sigma|$. *Why:* tomography reduces to Fourier analysis, and the factor $|\sigma|$ measures instability.
**P6** [forge · prove · tags: EXTREMIZE, DUALIZE] @beat-5 — Show that if every nonzero $v\in\ker A$ satisfies $\|v_S\|_1<\|v_{S^c}\|_1$ for every $|S|\le s$, then each $s$-sparse $x$ is the unique solution of $\min\|z\|_1$ subject to $Az=Ax$. *Why:* the null space property: exact recovery by a convex program.
**P7** [wield · compute · tags: COMPUTE] @beat-6 — For $x_{k+1}=ax_k+\xi_k$, $y_k=x_k+\eta_k$ with variances $q$ and $r$ write the Kalman prediction and update, and solve for the steady-state error variance. *Why:* Bayesian filtering in the one case solvable by hand.
**P8** [probe · counterexample · tags: OBSTRUCT] @beat-7 — For signals in $\mathbb R^p$ observed up to cyclic shift, show the power spectrum $|\hat x|^2$ does not determine the orbit: find $x,x'$ with equal power spectra that are not shifts of each other. *Why:* why second moments are not enough in orbit recovery.

## Leaves the reader with
- Terms: ill-posed, singular values, Tikhonov regularization, source condition, discrepancy principle, posterior, MAP, Radon transform, null space property, restricted isometry, Kalman filter, ensemble Kalman filter, 4DVar, orbit recovery.
- Results: Picard's criterion. Tikhonov rates. Gaussian posterior formulas. Fourier slice theorem. Null space property implies recovery. Kalman filter.

## Removal test
Without this rung, D-AM cannot read imaging, assimilation or learned-prior papers, and D-NA, D-ST and D-OC lose their inverse-problems on-ramp.

## Builder notes
Follow Engl-Hanke-Neubauer for beats 1 and 2, Stuart for 3, Foucart-Rauhut for 5, Law-Stuart-Zygalakis for 6. For beat 7 follow the recent surveys named in the destination file and verify each one. The sample-complexity theory of orbit recovery is L1 here: cite Bandeira et al. (arXiv:1712.10163) and Singer's survey. Do not state sample-complexity exponents without checking the paper.
