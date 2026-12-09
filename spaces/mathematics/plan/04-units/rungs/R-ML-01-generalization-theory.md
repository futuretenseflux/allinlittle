---
id: R-ML-01
title: 'Generalization: from uniform bounds to interpolation'
kind: field
hours: 24
requires: [S29]
destinations: [D-ML]
moves_used: [BOUND, RANDOMIZE, SYMMETRIZE, APPROXIMATE, LINEARIZE]
cast: [gaussian-bell, random-walk]
sources: ['Shalev-Shwartz and Ben-David, Understanding Machine Learning, Cambridge 2014', 'Alquier, User-friendly introduction to PAC-Bayes bounds, Foundations and Trends in Machine Learning 17 (2024), arXiv:2110.11216', 'Bartlett, Long, Lugosi and Tsigler, Benign overfitting in linear regression, PNAS 117 (2020), arXiv:1906.11300', 'Bartlett, Montanari and Rakhlin, Deep learning: a statistical viewpoint, Acta Numerica 2021, arXiv:2103.09177', 'Belkin, Hsu, Ma and Mandal, Reconciling modern machine learning practice and the bias-variance trade-off, arXiv:1812.11118']
---
# R-ML-01 Generalization: from uniform bounds to interpolation

## Purpose
The reader meets the central puzzle of modern learning theory: networks with more parameters than data fit random labels exactly and still predict well. Afterwards the reader can prove the classical bounds (uniform, PAC-Bayes, stability, margin), say exactly where they fail for interpolators, and compute the two simplest models in which interpolation is harmless: ridgeless linear regression and random features.

## Reader arrives knowing
- Rademacher complexity, VC dimension, uniform laws, chaining (S29).
- Concentration for sums and Lipschitz functions (S29, T06.10).
- Least squares as projection, ridge regression, bias against variance (T06.14).
- Gaussian and Wishart-type matrix bounds in operator norm (S29).

## Narrative arc
- Hook: a network that fits pure noise perfectly (Zhang et al. 2016) still generalizes on real labels. A uniform bound over the class cannot explain both.
- Turn: control the algorithm instead of the class, via stability or a prior-posterior pair (PAC-Bayes); or analyze the interpolator in an exactly solvable model.
- Payoff: a theorem with a proof: minimum-norm interpolation can be statistically optimal when the covariance has a long tail of small eigenvalues, so the extra directions absorb the noise.

## Beats
1. [NEW] The uniform-convergence program and its failure. Excess risk by Rademacher complexity (S29 recalled); the random-label experiment; Nagarajan-Kolter: uniform convergence of the learned class can be vacuous (L1). Kernel: a bound that holds for every function in the class cannot see that the algorithm picks a benign one.
2. [NEW] PAC-Bayes. Prior $P$, posterior $Q$, the change-of-measure inequality $\mathbb E_Q f\le \mathrm{KL}(Q\|P)+\log\mathbb E_P e^{f}$; McAllester-type bound with $\sqrt{(\mathrm{KL}+\log(n/\delta))/n}$; Catoni form; the use of data-dependent priors (L2); information-theoretic bounds in terms of mutual information (L1).
3. [MOVE:SYMMETRIZE] Algorithmic stability. Uniform stability implies expected generalization gap at most $\beta$ (swap one sample); stability of regularized empirical risk minimization; stability of stochastic gradient descent for convex smooth losses with step $\alpha_t$: $\epsilon\le 2L^2\sum_t\alpha_t/n$ (Hardt-Recht-Singer). Delta: the symmetry is swapping a single training point, not a group action.
4. [NEW] Margins and norms. Margin bounds via Rademacher complexity of the margin loss; spectral-norm and path-norm bounds for networks (Bartlett-Foster-Telgarsky, L2); why such bounds are still often vacuous (L1).
5. [NEW] Double descent. Risk of minimum-norm least squares against $p/n$; the peak at $p=n$; the second descent; examples beyond linear models (Belkin et al.). Computing the isotropic case in the proportional regime (Hastie et al.).
6. [NEW] Benign overfitting. Statement of the Bartlett-Long-Lugosi-Tsigler theorem: the minimum-norm interpolator is consistent iff effective ranks $r_0(\Sigma)=o(n)$, and $r_{k^*}\gg n$ with $k^*=o(n)$; proof of the upper bound: bias and variance of the interpolator, with the variance sum of the tail eigenvalues. Examples: isotropic (fails), polynomially decaying spectrum with log factor (works).
7. [NEW] Random features and kernel regression. Random-features regression in the proportional regime: the generalization error and its double descent curve (Mei-Montanari, statement); kernel ridge regression and its eigenvalue-based risk; connection to the neural tangent kernel (R-ML-02).

## Problems
**P1** [discover · compute · tags: STA-P-005, RANDOMIZE] @beat-5 — Fit minimum-norm least squares with $n=40$ and $p=1,\dots,200$ features chosen from a larger covariate set; plot test error against $p$ and describe the peak. *Why:* the reader meets double descent as data.
**P2** [forge · prove · tags: BOUND] @beat-2 — Prove the change-of-measure inequality (Donsker-Varadhan) and deduce a finite-class PAC-Bayes bound. *Why:* the single inequality behind all PAC-Bayes bounds.
**P3** [forge · prove · tags: SYMMETRIZE] @beat-3 — Show uniform $\beta$-stability implies expected generalization gap at most $\beta$, then show ridge regression with parameter $\lambda$ is stable with $\beta=O(1/(\lambda n))$ for bounded data. *Why:* the swap argument in its cleanest form.
**P4** [wield · compute · tags: STA-T-032, STA-P-024] @beat-5 — Derive the isotropic ridgeless risk for $\gamma=p/n$ in both regimes and show the variance term $\sigma^2\gamma/(1-\gamma)$ below the threshold. *Why:* the explicit double-descent curve.
**P5** [probe · counterexample · tags: STA-P-030] @beat-6 — Show the minimum-norm interpolator is inconsistent for the isotropic covariance with $p=\Theta(n)$, and consistent for an infinite-dimensional spectrum $\lambda_k=k^{-1}\log^{-2}(k+1)$. *Why:* the dividing line between benign and harmful.
**P6** [probe · critique · tags: STA-P-029] @beat-4 — A paper reports a norm-based bound of order $10^{3}$ for a network with 0.1 test error. List the places the bound can be loose and what a nonvacuous bound needs. *Why:* trains reading of bound claims.
**P7** [connect · prove · tags: BOUND, STA-T-021] @beat-7 — Prove that kernel ridge regression with a fixed kernel is stable and relate its bound to the bound for $m$ random features as $m\to\infty$. *Why:* ties stability to the kernel limit.

## Leaves the reader with
- Terms: interpolator, PAC-Bayes bound, KL complexity, uniform stability, margin, effective rank, double descent, benign overfitting, random features.
- Results: PAC-Bayes bound (kernel: change of measure, then concentration for a fixed prior); stability implies generalization; benign overfitting criterion; isotropic double-descent curve.

## Removal test
Without this rung D-ML has no generalization theory beyond the classical, and cannot read the interpolation papers that dominate its frontier.

## Builder notes
Follow Shalev-Shwartz and Ben-David for classical beats, Alquier for beat 2, Bartlett-Montanari-Rakhlin for the program, the original paper for beat 6. The statement of the benign-overfitting condition uses effective ranks: copy it from the paper, and check P5's spectrum against its examples before use. Pitfall: PAC-Bayes constants differ between papers.
