---
id: R-ST-01
title: 'Classical statistical theory completed'
kind: field
hours: 30
requires: [T06.14]
destinations: [D-ST]
moves_used: [EXTREMIZE, SYMMETRIZE, BOUND, DUALIZE, LINEARIZE, RANDOMIZE, TRANSLATE]
cast: [gaussian-bell, random-walk]
sources: ['Lehmann and Romano, Testing Statistical Hypotheses, 4th ed., Springer 2022', 'Lehmann and Casella, Theory of Point Estimation, 2nd ed., Springer 1998', 'van der Vaart, Asymptotic Statistics, Cambridge 1998, ch. 5, 8, 13, 14', 'Huber and Ronchetti, Robust Statistics, 2nd ed., Wiley 2009', 'McCullagh and Nelder, Generalized Linear Models, 2nd ed., Chapman and Hall 1989', 'Hajek, Sidak and Sen, Theory of Rank Tests, 2nd ed., Academic Press 1999', 'Stein, Estimation of the mean of a multivariate normal distribution, Annals of Statistics 9 (1981), 1135-1151']
---
# R-ST-01 Classical statistical theory completed

## Purpose
The trunk units T06.13 and T06.14 reach the Casella-Berger core of a qualifying exam. This rung supplies what they left out (see `07-working-notes/notes/trunk_B11.md`): unbiased and invariant tests, decision theory with admissibility, shrinkage, asymptotic efficiency, M-estimators, rank tests and generalized linear models. Afterwards the reader can sit a theory qualifying exam at a research university, and can read Lehmann-Romano and the first chapters of van der Vaart without gaps. The rest of the ladder assumes this vocabulary.

## Reader arrives knowing
- Sufficiency, completeness, exponential families, Rao-Blackwell, Cramer-Rao and maximum likelihood asymptotics (T06.13).
- Neyman-Pearson, uniformly most powerful tests, likelihood ratio tests and Wilks, the linear model as projection (T06.14).
- Risk, Bayes rules, and that a constant-risk Bayes rule is minimax (T06.14, at L2).
- Conditional expectation (T06.10) and characteristic functions and the delta method (T06.09, T06.13).

## Narrative arc
- Hook: for three or more normal means, the sample mean, unbiased, maximum likelihood and minimax, is beaten everywhere by a rule that shrinks it toward zero.
- Turn: decision theory is a game against nature, and DUALIZE (Bayes against minimax) explains both the shrinkage and the tests: unbiasedness and invariance are the two ways to cut a test problem down until a best test exists.
- Payoff: one framework in which the t test, Wilcoxon test, Huber estimator, logistic regression and the James-Stein estimator are all instances of the same few moves.

## Beats
1. [NEW] Decision theory at L3: loss, risk function, randomized rules, Bayes rules, minimax, admissibility, complete classes (L2). Admissibility by Blyth's method (a sequence of priors whose Bayes-risk gaps vanish relative to the prior mass of balls) and by uniqueness of Bayes rules. Bayes factors and Jeffreys priors (L2). Kernel: a rule that is Bayes for a sequence of priors with vanishing excess risk cannot be dominated.
2. [NEW] Shrinkage. Stein's lemma $\mathbb E[(X_i-\theta_i)g(X)]=\mathbb E[\partial_i g(X)]$ for $X\sim N(\theta,I_d)$, by integration by parts. Stein's unbiased risk estimate. The James-Stein estimator has risk $d-(d-2)^2\,\mathbb E[|X|^{-2}]<d$ for $d\ge3$, so the maximum likelihood estimate is inadmissible; positive-part version; empirical Bayes reading. Admissibility for $d=1,2$ (L2). Kernel: BOUND the risk by writing the squared error as an identity plus a divergence term.
3. [NEW] Unbiased tests. Similar tests and the Neyman structure; completeness of the conditioning statistic makes every similar test conditionally of fixed size. Uniformly most powerful unbiased tests for one parameter of an exponential family with nuisance parameters, by conditioning on the sufficient statistic of the nuisance part. Examples: ratio of two Poisson means (reduces to a binomial test), Fisher's exact test, the two-sided $t$ test. Locally most powerful tests (L2).
4. [MOVE:SYMMETRIZE] Invariance. A group acting on sample and parameter space; maximal invariants; uniformly most powerful invariant tests ($t$, $F$, tests of the correlation); equivariant estimation and the Pitman estimator of location; the Hunt-Stein theorem (amenable groups give minimax invariant tests, stated, L2). Delta: the group now acts on the data, not on a polygon.
5. [NEW] Rank and permutation tests. Ranks are the maximal invariant under monotone transformations; null distribution of rank statistics is free of the underlying law; Wilcoxon-Mann-Whitney and signed-rank tests; normality by Hajek's projection; Pitman asymptotic relative efficiency, with the surprising lower bound $0.864$ for Wilcoxon against the $t$ test. Kolmogorov-Smirnov test (L2). Sequential probability ratio test (L2).
6. [NEW] Asymptotic efficiency at classical level. Fisher efficiency and Hodges' superefficient example, which is why the theory needs local uniformity (the full convolution theorem is in R-ST-02). One-step estimators from a root-$n$ consistent start. Wald, score and likelihood ratio tests agree to first order; local alternatives $\theta_0+h/\sqrt n$ give a noncentral chi-square limit.
7. [MOVE:LINEARIZE] $M$-estimators and robustness. Estimating equations $\sum\psi(X_i,\theta)=0$; consistency by the argmax argument; Taylor expansion of the equation gives the sandwich variance $A^{-1}BA^{-1}$; behavior under misspecification (the limit is the Kullback-Leibler projection). Influence function, gross-error sensitivity, breakdown point; Huber's estimator as a minimax answer for contamination.
8. [NEW] Generalized linear models. Exponential dispersion families, link functions, canonical link; score and Fisher information $X^{\mathsf T}WX$; Fisher scoring is iteratively reweighted least squares; deviance; asymptotics; logistic regression and the existence of the maximum likelihood estimate (it fails under separation). Quasi-likelihood, estimability and generalized least squares (L2).

## Problems
**P1** [discover · compute · tags: STA-T-024, STA-P-024] @beat-2 — Simulate the squared-error risk of $X$ and of the James-Stein estimator for $N(\theta,I_d)$, $d=1,\dots,6$, for several $\theta$, and state what you see. Then prove the risk formula using Stein's lemma. *Why:* the reader meets inadmissibility as data before proving it.
**P2** [wield · prove · tags: STA-T-009, EXTREMIZE] @beat-1 — Show that $X$ is admissible for $\theta$ in $N(\theta,1)$ under squared error, by Blyth's method with priors $N(0,n)$. *Why:* the one case where the maximum likelihood estimate survives, and the first use of Blyth's argument.
**P3** [wield · construct · tags: STA-T-011, STA-P-009, STA-T-028] @beat-3 — For independent Poisson counts with means $\lambda_1,\lambda_2$, construct the UMPU test of $\lambda_1=\lambda_2$ and relate it to Fisher's exact test. *Why:* conditioning on the sufficient statistic of the nuisance parameter in full.
**P4** [forge · prove · tags: STA-T-031, SYMMETRIZE] @beat-4 — Under scale and shift, show $t=\sqrt n\bar X/S$ is a maximal invariant for the one-sample normal problem up to sign and derive the UMP invariant test. *Why:* the reader performs the reduction by invariance.
**P5** [wield · compute · tags: STA-P-028] @beat-5 — Compute the exact null law of the Wilcoxon rank-sum statistic for sample sizes 3 and 4, and the Pitman efficiency against the $t$ test for normal, uniform and Laplace shifts ($3/\pi$, $1$, $3/2$). *Why:* distribution-free and efficiency in one calculation.
**P6** [probe · counterexample · tags: STA-P-021] @beat-6 — Let $T_n=\bar X$ if $|\bar X|>n^{-1/4}$ and $0$ otherwise. Show it beats the Cramer-Rao bound at $\theta=0$, and that $n\sup_{|\theta|\le n^{-1/4}}\mathbb E(T_n-\theta)^2\to\infty$. *Why:* shows where pointwise asymptotic efficiency stops being true.
**P7** [wield · compute · tags: STA-T-015, STA-T-018] @beat-7 — Derive the sandwich variance for a general $\psi$; show the sample median has asymptotic variance $\pi/2$ under $N(0,1)$, and compare with Huber's estimator. *Why:* the standard exam calculation for $M$-estimators.
**P8** [connect · prove · tags: STA-T-026, STA-P-019] @beat-8 — Show that Fisher scoring for logistic regression is iteratively reweighted least squares, and give data with complete separation for which the likelihood has no maximizer. *Why:* joins exponential families to the numerical method and to its failure.

## Leaves the reader with
- Terms: risk set, admissible, complete class, Blyth sequence, SURE, shrinkage, similar test, Neyman structure, unbiased test, maximal invariant, equivariant, rank statistic, Pitman efficiency, superefficiency, one-step estimator, $M$-estimator, influence function, breakdown point, link function, deviance.
- Results: James-Stein inadmissibility (kernel: Stein's lemma turns the cross term into a divergence); UMPU tests by conditioning (kernel: completeness makes similar tests conditionally of size $\alpha$); sandwich variance (kernel: Taylor expansion of the estimating equation); Wilcoxon efficiency is at least $0.864$.

## Removal test
Without this rung, D-ST has no decision-theoretic or invariance vocabulary, and R-ST-02 to R-ST-05 lose their baseline: Stein's estimator feeds R-ST-03, $M$-estimators feed R-ST-02 and R-ST-04, rank tests feed R-ST-05. D-ML loses nothing directly, but readers of S29 meet the same estimators.

## Builder notes
Follow Lehmann-Romano chapters 3-6 and 8 for beats 3-5, Lehmann-Casella chapters 4-5 for beats 1-2, van der Vaart chapters 5, 8, 13 for beats 6-7. The skeleton places this at 30 hours, the top of the usual range, because it carries a missing trunk unit; if a reader's school covers decision theory, skip beat 1 by the gate. Pitfall: the sign and normalization of the Pitman ARE; check the three values in P5 by computation. The Hunt-Stein theorem is stated, not proved. Check the logistic existence theorem (Albert and Anderson, Biometrika 71 (1984)) against the source.
