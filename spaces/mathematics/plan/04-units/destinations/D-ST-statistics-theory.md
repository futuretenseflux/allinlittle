---
id: D-ST
title: 'Statistics theory'
arxiv: math.ST
msc: ['62']
ladder: [R-ST-01, S29, S30, R-ST-02, R-ST-03, R-ST-04, R-ST-05, F1, F2]
optional: [S27, S34]
hours: 228
as_of: '2026-12'
---
# D-ST Statistics theory

## Scope
Statistics theory asks what can be learned from data and at what cost. It proves that an estimator or test has a stated error, and that no procedure can do better. Its classical core is estimation, testing and decision theory in parametric models. Its modern core has four threads: nonparametric and minimax theory (rates of convergence, adaptation); high-dimensional statistics, where the number of parameters is comparable to the sample size; the gap between what is statistically possible and what is computable in polynomial time; and valid inference under minimal assumptions (conformal prediction, e-values, selective and causal inference).

Neighbors: probability (D-PR, which supplies limit theorems and concentration), the mathematics of machine learning (D-ML), optimization (D-OC), information theory (D-IT), and theoretical computer science (D-CS) for hardness.

## The ladder
Trunk prerequisites: T06.13 and T06.14 (statistics), T06.10 (martingales), T06.09 (limit laws), T09.13 (optimization). A reader who skipped the probability trunk needs T06.01 to T06.12 first.
1. R-ST-01 Classical statistical theory completed (30 h). It closes the gap the trunk left (UMPU and invariance, decision theory at L3, shrinkage, asymptotic efficiency, $M$-estimators, rank tests, generalized linear models). It comes first because everything else assumes it.
2. S29 High-dimensional probability and learning theory (22 h). Concentration, chaining, uniform laws and minimax lower bounds, the toolkit of every later rung.
3. S30 Convex optimization and first-order methods (20 h). Needed for the lasso and for computational arguments.
4. R-ST-02 Asymptotic statistics and empirical processes (26 h). Local asymptotic normality, efficiency, Donsker classes, the bootstrap, Bernstein-von Mises.
5. R-ST-03 Nonparametric estimation and minimax theory (22 h). Pinsker, rates, adaptation, posterior contraction.
6. R-ST-04 High-dimensional statistics and computational limits (24 h). Lasso, spiked models, proportional asymptotics, low-degree hardness, robust estimation.
7. R-ST-05 Valid inference without models (24 h). Multiple testing, conformal prediction, e-values, selective and causal inference, debiased machine learning.
8. F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).

Optional: S27 (stochastic analysis, light) for sequential and diffusion-based statistics; S34 for Wasserstein methods.

## Frontier seed
Dated December 2026. Every identifier below was opened except where marked.

### Landmark results
- **Interpolation can be harmless.** Belkin, Hsu, Ma and Mandal described the double-descent risk curve ([arXiv:1812.11118](https://arxiv.org/abs/1812.11118), 2018). Bartlett, Long, Lugosi and Tsigler characterized exactly when minimum-norm interpolation in linear regression is consistent, in terms of the covariance spectrum ([arXiv:1906.11300](https://arxiv.org/abs/1906.11300), 2019). Hastie, Montanari, Rosset and Tibshirani computed the risk of ridgeless regression in the proportional regime ([arXiv:1903.08560](https://arxiv.org/abs/1903.08560), 2019).
- **Sharp thresholds for logistic regression.** Candes and Sur found the phase transition at which the maximum likelihood estimate exists in high dimensions ([arXiv:1804.09753](https://arxiv.org/abs/1804.09753), 2018); the approximate message passing machinery behind such results is Bayati-Montanari ([arXiv:1001.3448](https://arxiv.org/abs/1001.3448), IEEE Trans. Inform. Theory 2011).
- **Debiased machine learning.** Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey and Robins gave orthogonal scores and cross-fitting, so flexible nuisance estimates still give root-$n$ intervals ([arXiv:1608.00060](https://arxiv.org/abs/1608.00060), 2016). Kennedy's review covers the semiparametric theory ([arXiv:2203.06469](https://arxiv.org/abs/2203.06469)); heterogeneous effects: Kennedy ([arXiv:2004.14497](https://arxiv.org/abs/2004.14497)).
- **Distribution-free prediction.** Lei, G'Sell, Rinaldo, Tibshirani and Wasserman ([arXiv:1604.04173](https://arxiv.org/abs/1604.04173)); jackknife+ by Barber, Candes, Ramdas and Tibshirani ([arXiv:1905.02928](https://arxiv.org/abs/1905.02928)); conformal prediction beyond exchangeability ([arXiv:2202.13415](https://arxiv.org/abs/2202.13415)); the limits of conditional coverage ([arXiv:1903.04684](https://arxiv.org/abs/1903.04684)). The book Theoretical Foundations of Conformal Prediction (Angelopoulos, Barber, Bates; [arXiv:2411.11824](https://arxiv.org/abs/2411.11824), version of March 2026) collects the proof techniques.
- **Anytime-valid inference.** Ramdas, Grunwald, Vovk and Shafer, game-theoretic statistics ([arXiv:2210.01948](https://arxiv.org/abs/2210.01948)); Grunwald, de Heide and Koolen, safe testing ([arXiv:1906.07801](https://arxiv.org/abs/1906.07801)); Waudby-Smith and Ramdas, betting confidence sequences ([arXiv:2010.09686](https://arxiv.org/abs/2010.09686)); Wang and Ramdas, e-BH for false discovery rate control under arbitrary dependence ([arXiv:2009.02824](https://arxiv.org/abs/2009.02824)); the monograph by Ramdas and Wang ([arXiv:2410.23614](https://arxiv.org/abs/2410.23614), 2024, last revised September 2025).
- **Prediction-powered inference.** Angelopoulos, Bates, Fannjiang, Jordan and Zrnic combine a small labeled set with machine-learned labels for valid intervals ([arXiv:2301.09633](https://arxiv.org/abs/2301.09633), 2023).
- **Selective inference and knockoffs.** Lee, Sun, Sun and Taylor, exact post-selection inference for the lasso ([arXiv:1311.6238](https://arxiv.org/abs/1311.6238), Annals of Statistics 2016); Barber and Candes, knockoffs ([arXiv:1404.5609](https://arxiv.org/abs/1404.5609), Annals 2015); model-X knockoffs ([arXiv:1610.02351](https://arxiv.org/abs/1610.02351)).
- **Robust and heavy-tailed estimation in high dimension.** Diakonikolas, Kamath, Kane, Li, Moitra and Stewart ([arXiv:1604.06443](https://arxiv.org/abs/1604.06443)) and Lai, Rao and Vempala ([arXiv:1604.06968](https://arxiv.org/abs/1604.06968)) gave the first polynomial-time estimators with dimension-independent error; Hopkins gave sub-Gaussian mean estimation in polynomial time ([arXiv:1809.07425](https://arxiv.org/abs/1809.07425)); Lugosi and Mendelson's survey ([arXiv:1906.04280](https://arxiv.org/abs/1906.04280)); the book by Diakonikolas and Kane (Cambridge, 2023).
- **Statistical-computational gaps.** Berthet and Rigollet, sparse PCA from planted clique ([arXiv:1304.0828](https://arxiv.org/abs/1304.0828)); Hopkins and Steurer ([arXiv:1710.00264](https://arxiv.org/abs/1710.00264)); Kunisky, Wein and Bandeira, the low-degree method ([arXiv:1907.11636](https://arxiv.org/abs/1907.11636)); Schramm and Wein, low-degree barriers for estimation ([arXiv:2008.02269](https://arxiv.org/abs/2008.02269), Annals 2022); statistical query lower bounds for robust estimation ([arXiv:1611.03473](https://arxiv.org/abs/1611.03473)).
- **The low-degree conjecture falls in part.** Buhai, Hsieh, Jain and Kothari showed the quasi-polynomial low-degree conjecture is false ([arXiv:2505.17360](https://arxiv.org/abs/2505.17360), May 2025). Hsieh, Kane, Kothari, Li, Mohanty and Tiegel developed rigorous consequences of low-degree bounds ([arXiv:2601.05850](https://arxiv.org/abs/2601.05850), January 2026). A single-author preprint claims the polynomial-time version is also false ([arXiv:2607.20318](https://arxiv.org/abs/2607.20318), July 2026, revised October 2026); I read only the abstract and it has not been checked by me or, as far as I know, by referees.

### Active programs and open problems
- What is the correct general form of the low-degree conjecture, and how do the low-degree, statistical query and sum-of-squares predictions relate?
- Conditional coverage in conformal prediction: which relaxations (group-conditional, local) are optimal, and how to calibrate under distribution shift.
- Optimal e-processes and admissibility of procedures built from e-values; combining e-values with side information.
- Beyond Gaussian designs: universality of proportional-regime limits for empirical risk minimization, and benign overfitting beyond linear and kernel models.
- Efficient robust estimation under adaptive contamination, and robust regression and mixtures with optimal sample complexity.
- Inference after non-polyhedral selection; data fission and splitting variants.
- Nonparametric Bernstein-von Mises and adaptation for Bayesian methods with deep-learning priors.
- Semiparametric efficiency with machine-learned nuisances when rates are slower than $n^{-1/4}$.

### On-ramps
- Lehmann and Romano, Testing Statistical Hypotheses, 4th ed., Springer 2022; Lehmann and Casella, Theory of Point Estimation, 2nd ed., Springer 1998.
- van der Vaart, Asymptotic Statistics, Cambridge 1998; van der Vaart and Wellner, Weak Convergence and Empirical Processes, 2nd ed., Springer 2023.
- Tsybakov, Introduction to Nonparametric Estimation, Springer 2009; Ghosal and van der Vaart, Fundamentals of Nonparametric Bayesian Inference, Cambridge 2017.
- Wainwright, High-Dimensional Statistics, Cambridge 2019; Vershynin, High-Dimensional Probability, Cambridge 2018.
- Angelopoulos and Bates, A gentle introduction to conformal prediction ([arXiv:2107.07511](https://arxiv.org/abs/2107.07511)); Bartlett, Montanari and Rakhlin, Deep learning: a statistical viewpoint ([arXiv:2103.09177](https://arxiv.org/abs/2103.09177)).

### Where the field talks
arXiv math.ST, stat.ME and stat.ML. Annals of Statistics, Journal of the Royal Statistical Society B, Journal of the American Statistical Association, Bernoulli, Biometrika, IEEE Transactions on Information Theory. COLT, NeurIPS and ICML for the learning-flavored side; IMS and Bernoulli Society meetings, Joint Statistical Meetings and Oberwolfach workshops.

## F1 Frontier map: instructions for this field
Search arXiv math.ST and stat.ME for the last 24 months; read the Annals and JRSSB tables of contents for the same period. Check each seed item: in particular whether the polynomial-time low-degree conjecture preprint has been confirmed, retracted or refuted; whether conformal prediction and e-value books exist in print; whether new impossibility results on conditional coverage have appeared. Select six to ten threads from: interpolation and proportional asymptotics; conformal prediction and calibration; e-values and sequential inference; selective inference and data fission; debiased and causal machine learning; prediction-powered inference; robust and heavy-tailed estimation; statistical-computational gaps; nonparametric Bayes. For each thread tie the technique to R-ST-01 to R-ST-05. Problems: reconstruct a theorem from its abstract, find the simplest case of an open problem.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers, each readable from this ladder:
1. Barber, Candes, Ramdas and Tibshirani, Predictive inference with the jackknife+ (arXiv:1905.02928). Reproduce the coverage proof and its $1-2\alpha$ guarantee, and find where exchangeability is used.
2. Wang and Ramdas, False discovery rate control with e-values (arXiv:2009.02824). Reproduce the e-BH proof.
3. Schramm and Wein, Computational barriers to estimation from low-degree polynomials (arXiv:2008.02269). Reproduce the low-degree lower bound for one model.
4. Bartlett, Long, Lugosi and Tsigler, Benign overfitting in linear regression (arXiv:1906.11300). Reproduce the variance bound in one covariance model.
5. Chernozhukov et al., Double/debiased machine learning (arXiv:1608.00060). Reproduce the orthogonality argument for the partially linear model.

Starter exercises:
- Compute the exact finite-sample coverage law of jackknife+ for a simple model (probably known in special cases; search before claiming).
- Find the optimal e-BH variant when the e-values are known to be positively correlated (partly known; check Ramdas-Wang).
- For the spiked Wigner model, compare the low-degree prediction with the known information threshold (known; the exercise is to reproduce it).
- Extend the benign-overfitting variance bound from isotropic noise to a heteroscedastic model (may be open in generality).
- Study conformal prediction for time series with a specified mixing rate (partly known; a literature search is part of the task).

## Honest notes
- The ladder does not reach Bayesian computation (MCMC and variational theory), time series and survival analysis, spatial statistics, graphical-model structure learning, causal discovery, or the Bayesian nonparametric theory beyond posterior contraction. Each is a valid on-ramp of its own.
- The first rung is large (30 hours) because it carries material the trunk left out (see `07-working-notes/notes/trunk_B11.md`). A reader with a theory qualifying-exam background can skip parts by the gate.
- The skeleton listed "Bayesian nonparametrics and computation" as one field rung; I made contraction rates a beat of R-ST-03 and dropped computation. The skeleton's causal and selective inference rung was merged with conformal and e-values, since they share the validity viewpoint. Asymptotic theory was given its own rung, because it is a prerequisite for the later ones.
- Unverified: the journal and year of several papers cited by arXiv number only (journal references were not checked unless stated); the Science 2023 appearance of prediction-powered inference; the ICM 2026 statistics speaker list (not found); the publication date and contents of the Diakonikolas-Kane book beyond the publisher's page. The 2026 low-degree preprint should be treated as a lead.
