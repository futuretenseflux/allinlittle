---
id: R-ST-03
title: 'Nonparametric estimation and minimax theory'
kind: field
hours: 22
requires: [S29, R-ST-01]
destinations: [D-ST]
moves_used: [BOUND, APPROXIMATE, EXTREMIZE, SPLIT, LOCALIZE, TRANSLATE]
cast: [gaussian-bell, function-spaces]
sources: ['Tsybakov, Introduction to Nonparametric Estimation, Springer 2009', 'Johnstone, Gaussian Estimation: Sequence and Wavelet Models, draft book, Stanford', 'Gine and Nickl, Mathematical Foundations of Infinite-Dimensional Statistical Models, Cambridge 2016', 'Ghosal and van der Vaart, Fundamentals of Nonparametric Bayesian Inference, Cambridge 2017']
---
# R-ST-03 Nonparametric estimation and minimax theory

## Purpose
The reader learns what a rate of convergence is, how to prove an upper bound by bias-variance and a lower bound by reduction to testing, and how adaptation and Bayesian priors on function spaces fit in. This is the minimax half of D-ST and is the language in which approximation by neural networks (D-ML, R-ML-03) is judged statistically.

## Reader arrives knowing
- Minimax lower bounds by Le Cam, Fano and Assouad, and Rademacher/chaining bounds (S29).
- James-Stein, SURE and Stein's lemma (R-ST-01).
- Fourier series and Sobolev spaces (T06.06, T09.07); the Gaussian shift.

## Narrative arc
- Hook: to estimate a smooth function from noisy samples you must choose a smoothing level. The right one depends on the smoothness you do not know.
- Turn: the problem has an exactly solvable core, the Gaussian sequence model, where Pinsker's theorem gives the sharp constant. Everything else reduces to it.
- Payoff: adaptation: a procedure that does not know the smoothness yet attains the optimal rate, by Stein's risk estimate or by thresholding.

## Beats
1. [NEW] The Gaussian white noise model and its sequence form; equivalence to regression (L1, Brown-Low); ellipsoids as Sobolev balls via Fourier coefficients; linear estimators and their bias-variance risk. Kernel: orthonormal expansion turns function estimation into estimating many means.
2. [MOVE:EXTREMIZE] Pinsker's theorem: exact minimax risk over a Sobolev ellipsoid among linear estimators, and the fact that no nonlinear estimator does better asymptotically (statement; proof of the linear part). The least favorable prior is Gaussian.
3. [NEW] Classical rates. Holder and Sobolev classes; kernel density and regression estimators; the rate $n^{-2s/(2s+d)}$; projection estimators. Upper bounds by bias-variance, lower bounds by the multiple-hypothesis methods of S29, applied here to produce the matching rate. Curse of dimensionality.
4. [MOVE:LOCALIZE] Adaptation. Stein's unbiased risk estimate for choosing the cutoff (oracle inequality); Lepski's method for bandwidth selection; wavelet thresholding and Besov spaces (L2): thresholds at $\sqrt{2\log n}$ and why the log factor is the price of spatial adaptation (L2).
5. [NEW] Nonparametric testing. Minimax separation rates for goodness-of-fit and two-sample problems; chi-square type statistics and the $n^{-2s/(4s+d)}$ rate (L2); the role of the second-moment method.
6. [NEW] Shape constraints (L2). Monotone density and regression: the Grenander estimator, isotonic regression and the cube-root rate; log-concave densities (L1).
7. [NEW] Bayesian posterior contraction. The Ghosal-Ghosh-van der Vaart theorem: prior mass near the truth, sieve entropy and tests give a contraction rate; Gaussian process priors and rescaled priors (L2); Dirichlet process mixtures (L1); nonparametric Bernstein-von Mises, with the Castillo-Nickl theorem as the model example (L1).
8. [RETURN:function-spaces] Statistical rates of neural networks: Schmidt-Hieber's theorem that deep ReLU networks attain minimax rates over compositional classes (statement and the use of the approximation result from R-ML-03; L1). Which function classes the Sobolev and Besov balls miss.

## Problems
**P1** [discover · compute · tags: STA-P-005, BOUND] @beat-1 — For $f$ with Fourier coefficients decaying like $k^{-s}$, simulate a projection estimator with cutoff $m$ and plot the risk against $m$. Find the best $m$. *Why:* the reader finds the rate before proving it.
**P2** [forge · prove · tags: EXTREMIZE, STA-T-008] @beat-2 — In the sequence model with $\theta_k$ in an ellipsoid, find the best diagonal linear estimator by Lagrange multipliers, and match it with a Bayes risk to show Pinsker's constant. *Why:* a minimax answer by the Bayes-minimax duality of R-ST-01.
**P3** [forge · prove · tags: STA-T-022, STA-P-026] @beat-3 — Prove the lower bound $n^{-2s/(2s+1)}$ for Holder functions on $[0,1]$ by Assouad's lemma with bump functions. *Why:* the lower-bound technique from S29 applied to produce a rate.
**P4** [wield · prove · tags: STA-T-024, STA-P-024] @beat-4 — State and prove an oracle inequality for the SURE-chosen cutoff in the sequence model. *Why:* adaptation as an exact inequality.
**P5** [probe · counterexample · tags: STA-P-021] @beat-6 — Show the Grenander estimator has $n^{-1/3}$ rate at a point with positive derivative and a faster rate at a flat piece. *Why:* where the usual rate theory fails.
**P6** [wield · estimate · tags: STA-P-026] @beat-5 — Find the separation rate for testing uniformity against a Sobolev alternative in $L^2$ distance and show why it is faster than the estimation rate. *Why:* testing is easier than estimation, with a computation to show it.
**P7** [connect · explain · tags: STA-T-034, STA-P-006] @beat-7 — Explain how the Gaussian process prior with the smoothness of the truth gives the minimax rate, and what goes wrong with mismatched smoothness. *Why:* the Bayesian version of the adaptation question.

## Leaves the reader with
- Terms: white noise model, ellipsoid, Pinsker constant, oracle inequality, adaptation, Besov space, separation rate, posterior contraction rate, sieve.
- Results: Pinsker's theorem (kernel: the least favorable Gaussian prior makes the linear estimator Bayes and minimax); rate $n^{-2s/(2s+d)}$ with matching lower bound; posterior contraction theorem.

## Removal test
Without this rung D-ST has no minimax or adaptation theory, and D-ML loses the statistical benchmark against which approximation and generalization results are compared.

## Builder notes
Tsybakov chapters 1-2 and 3 for beats 3-4; Johnstone chapters 2-9 for beats 1, 2, 4; Ghosal-van der Vaart chapters 6-8 for beat 7. The wavelet material may be shortened to a statement. Pitfall: the exponent $-2s/(4s+d)$ for testing uses an $L^2$ separation; check normalizations. The Brown-Low equivalence is a pointer only.
