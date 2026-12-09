---
id: R-ST-05
title: 'Valid inference without models: testing, conformal, causal'
kind: field
hours: 24
requires: [S29, R-ST-02]
destinations: [D-ST]
moves_used: [RANDOMIZE, SYMMETRIZE, BOUND, DUALIZE, LINEARIZE, TRANSLATE]
cast: [random-walk, gaussian-bell]
sources: ['Angelopoulos, Barber and Bates, Theoretical Foundations of Conformal Prediction, arXiv:2411.11824', 'Ramdas and Wang, Hypothesis Testing with E-values, arXiv:2410.23614', 'Efron, Large-Scale Inference, Cambridge 2010', 'Hernan and Robins, Causal Inference: What If, Chapman and Hall 2020', 'Chernozhukov et al., Double/debiased machine learning for treatment and structural parameters, Econometrics Journal 21 (2018), arXiv:1608.00060', 'Imbens and Rubin, Causal Inference for Statistics, Social, and Biomedical Sciences, Cambridge 2015']
---
# R-ST-05 Valid inference without models: testing, conformal, causal

## Purpose
The reader learns how to state and prove a guarantee that holds under almost no assumptions on the data, and how to combine flexible machine learning with an honest confidence interval. These are the most active practical threads of D-ST: multiple and selective testing, conformal prediction, e-values and anytime-valid inference, causal estimation and debiased machine learning.

## Reader arrives knowing
- Neyman-Pearson, $p$-values, duality of tests and intervals, permutation tests, and the Benjamini-Hochberg idea at L2 (T06.14, R-ST-01).
- Martingales, optional stopping and Ville's maximal inequality (T06.10).
- Efficient influence functions, Donsker classes and cross-fitting-style arguments (R-ST-02).
- Concentration and uniform laws (S29).

## Narrative arc
- Hook: a predictive interval whose coverage is exactly $1-\alpha$ for any data distribution and any black-box model, from nothing but exchangeability.
- Turn: validity comes from symmetry of the data, SYMMETRIZE, or from a game with no loss, a nonnegative supermartingale; both produce guarantees stable under peeking and selection.
- Payoff: a causal estimate whose error is a product of two nuisance errors, so machine learning at slow rates still gives a root-$n$ interval.

## Beats
1. [NEW] Multiple testing. Family-wise error, Bonferroni and Holm; false discovery rate and the Benjamini-Hochberg procedure, with the proof of control at level $\pi_0\alpha$ under independence; positive dependence (L2); knockoffs for controlled variable selection (L2); e-values and the e-BH procedure, valid under arbitrary dependence (L2).
2. [MOVE:SYMMETRIZE] Conformal prediction. Exchangeability makes the rank of a test score uniform; split conformal with finite-sample coverage $\ge1-\alpha$, and the exact Beta law of the coverage; full conformal, jackknife+ (L2); covariate shift and weighting (L2); the impossibility of distribution-free conditional coverage and what replaces it (L2); conformal risk control (L1). Kernel: if the scores are exchangeable, the test score is equally likely to land in any rank position.
3. [NEW] E-values and anytime-valid inference. An e-value is a nonnegative statistic with null mean at most one; test supermartingales and Ville's inequality; e-processes; universal inference by split likelihood ratios; betting confidence sequences for bounded means; Wald's SPRT recovered (L2). Delta: optional stopping now helps instead of hurting.
4. [NEW] Selective inference. The winner's curse; inference conditional on the selection event; the polyhedral lemma and truncated normal pivot for the lasso (L2); data splitting and data fission (L2).
5. [NEW] Causal inference. Potential outcomes, ignorability and positivity, identification; outcome regression, inverse propensity weighting, the doubly robust (AIPW) estimator and its efficient influence function; instrumental variables (L2); graphical models and the do-calculus (L1).
6. [MOVE:LINEARIZE] Debiased machine learning. Neyman orthogonality as first-order insensitivity to nuisance error; cross-fitting removes the Donsker condition; the product-of-rates condition; heterogeneous effects with causal forests and the DR-learner (L1); prediction-powered inference with a small labeled set and a large machine-labeled one (L2).
7. [NEW] Honest limits. No model-free guarantee holds conditionally on a covariate value; no test is valid for all alternatives; what valid inference costs in power. Pointer to the live threads of F1.

## Problems
**P1** [discover · compute · tags: STA-P-023, RANDOMIZE] @beat-2 — Simulate split-conformal coverage for $n=19$, $\alpha=0.1$ over many calibration sets. Plot the histogram of coverage and identify its law. *Why:* shows that the guarantee is marginal over calibration draws and finds the Beta law.
**P2** [forge · prove · tags: STA-P-027, STA-T-030] @beat-1 — Prove that Benjamini-Hochberg controls the false discovery rate at $\pi_0\alpha$ for independent $p$-values. *Why:* the classical proof, which beat 3 will compare with an e-value proof.
**P3** [forge · prove · tags: SYMMETRIZE, STA-T-028] @beat-2 — Prove that split conformal prediction has coverage at least $1-\alpha$ when calibration and test scores are exchangeable, including ties. *Why:* the central theorem in full.
**P4** [wield · prove · tags: STA-P-022, BOUND] @beat-3 — Build the betting wealth process for testing a bounded mean $\le\mu_0$, show it is a nonnegative supermartingale, and derive an anytime-valid confidence sequence. *Why:* Ville's inequality in use.
**P5** [wield · compute · tags: STA-P-027] @beat-4 — Pick the largest of 100 sample means from $N(0,1)$ draws; compare the naive 95% interval's coverage with the interval from the truncated normal given selection. *Why:* measures the winner's curse.
**P6** [wield · prove · tags: STA-T-016, LINEARIZE] @beat-6 — Show the doubly robust score for the average treatment effect is Neyman orthogonal and that the bias is bounded by a product of nuisance errors. *Why:* the algebra behind debiased machine learning.
**P7** [probe · counterexample · tags: STA-P-030] @beat-2 — For discrete covariates, show distribution-free conditional coverage is possible by conformalizing within each value, and explain why the argument fails for continuous covariates. *Why:* finds where the impossibility result bites.
**P8** [connect · critique · tags: STA-P-030] @beat-6 — A claim says cross-fitting is unnecessary because the nuisance estimator is consistent. Find the missing assumption using R-ST-02's empirical-process theory. *Why:* connects the new topic to the asymptotics of the previous rung.

## Leaves the reader with
- Terms: false discovery rate, e-value, e-process, confidence sequence, conformal score, exchangeability, selective inference, propensity score, doubly robust, Neyman orthogonality, cross-fitting.
- Results: Benjamini-Hochberg control; conformal coverage (kernel: ranks of exchangeable scores are uniform); Ville's inequality for anytime-valid tests; product-rate bias of the doubly robust estimator.

## Removal test
Without this rung D-ST cannot reach conformal, anytime-valid, selective or causal threads, which form most of its applied frontier; D-ML loses only the uncertainty-quantification side of F1.

## Builder notes
Follow Angelopoulos-Barber-Bates for beat 2 and Ramdas-Wang for beats 1 and 3. Beat 4 follows Lee-Sun-Sun-Taylor (arXiv:1311.6238) and Fithian-Sun-Taylor (arXiv:1410.2597). Beat 6 follows Chernozhukov et al. and Kennedy's review (arXiv:2203.06469). Pitfall: marginal versus conditional coverage; never write "coverage given $X$" for split conformal. Check the Beta parameters in P1 against Angelopoulos-Bates.
