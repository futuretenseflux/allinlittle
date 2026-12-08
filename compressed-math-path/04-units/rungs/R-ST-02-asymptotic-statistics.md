---
id: R-ST-02
title: 'Asymptotic statistics and empirical processes'
kind: field
hours: 26
requires: [R-ST-01, S29]
destinations: [D-ST]
moves_used: [LINEARIZE, APPROXIMATE, COMPACTIFY, BOUND, SPLIT, TRANSLATE]
cast: [gaussian-bell, monsters]
sources: ['van der Vaart, Asymptotic Statistics, Cambridge 1998', 'van der Vaart and Wellner, Weak Convergence and Empirical Processes, 2nd ed., Springer 2023', 'Kosorok, Introduction to Empirical Processes and Semiparametric Inference, Springer 2008', 'Bickel, Klaassen, Ritov and Wellner, Efficient and Adaptive Estimation for Semiparametric Models, Springer 1998']
---
# R-ST-02 Asymptotic statistics and empirical processes

## Purpose
After this rung the reader can prove that an estimator is asymptotically efficient, derive the limit law of an estimator that is not a smooth function of a mean (medians, isotonic regression, bootstrap statistics), and read the asymptotic parts of any current paper in semiparametric or high-dimensional inference. It supplies the efficient influence function used by causal inference in R-ST-05 and the empirical-process bounds used in R-ST-03.

## Reader arrives knowing
- Fisher efficiency, Hodges' estimator, one-step estimators, $M$-estimators and the sandwich variance (R-ST-01).
- Sub-Gaussian tails, chaining, Vapnik-Chervonenkis classes and Rademacher complexity (S29).
- Convergence in distribution, Prokhorov, Slutsky and the delta method (T06.09, T06.13).

## Narrative arc
- Hook: for a smooth model the maximum likelihood estimate is "optimal", but the Hodges estimator shows a pointwise statement cannot be the right one. What statement is?
- Turn: a model is locally a Gaussian shift. Once the likelihood ratio process is seen to converge to that of one Gaussian observation, every efficiency theorem becomes a theorem about the Gaussian.
- Payoff: a single recipe: find the influence function, project it onto the tangent space, check the empirical process is tight, and the limit is known.

## Beats
1. [NEW] Contiguity and Le Cam's three lemmas. Likelihood ratios under the null converge to a log-normal; mutual contiguity; the third lemma moves a joint limit from null to alternative by adding a covariance shift. Kernel: if the likelihood ratio has mean one in the limit, the alternatives do not escape from the null.
2. [NEW] Local asymptotic normality. A model is LAN if the log likelihood ratio at $\theta+h/\sqrt n$ is quadratic in $h$ plus a normal score term. Differentiable in quadratic mean implies LAN. Hajek's convolution theorem and the local asymptotic minimax theorem (statements, with the idea of the proof by the Gaussian shift). Regular estimators, efficiency as attaining the Gaussian bound.
3. [MOVE:LINEARIZE] Semiparametric efficiency. Tangent sets, pathwise differentiability, the efficient influence function as a gradient of minimal norm (L2). Worked examples: the mean in a nonparametric model, a functional of a distribution function, the Cox model (L1). The delta method reappears as the chain rule for influence functions.
4. [NEW] Empirical processes. Glivenko-Cantelli and Donsker classes; bracketing and uniform entropy integrals; Donsker's theorem in $\ell^\infty(\mathcal F)$ via chaining (the S29 machinery used as a black box); permanence of Donsker classes. Kernel: a finite entropy integral lets chaining sum over scales.
5. [MOVE:COMPACTIFY] $M$- and $Z$-estimators in general. Consistency by uniform convergence; asymptotic normality by asymptotic equicontinuity (no smoothness of $\psi$ needed); the argmax continuous mapping theorem; rates of convergence from modulus bounds. Cube-root asymptotics: the shorth, isotonic regression and Chernoff's distribution (L2).
6. [NEW] Resampling. Consistency of the bootstrap via the functional delta method and Hadamard differentiability; failure of the bootstrap for the maximum and for non-smooth functionals; $m$-out-of-$n$ and subsampling (L2); confidence-interval corrections (Edgeworth, L1).
7. [NEW] $U$-statistics and the Hajek projection. Hoeffding decomposition; degenerate kernels and non-normal limits (weighted chi-square); asymptotics of rank statistics recovered as a corollary of R-ST-01 beat 5.
8. [NEW] Bayesian asymptotics. The Bernstein-von Mises theorem under LAN, with the proof idea (posterior is close to normal centered at an efficient estimator); consequence: credible sets are asymptotic confidence sets in regular models. Failure in infinite dimensions (pointer to R-ST-03). Model selection by BIC and AIC (L2).

## Problems
**P1** [discover · conjecture · tags: STA-P-012, STA-T-015] @beat-1 — For $H_0:N(0,1)$ against $N(h/\sqrt n,1)$, compute the log likelihood ratio, find its limit under both laws, and show the means differ by exactly the variance. Conjecture a general rule. *Why:* creates the third lemma from a calculation.
**P2** [wield · prove · tags: STA-P-012, LINEARIZE] @beat-2 — Show the Poisson family is differentiable in quadratic mean and write the LAN expansion. Show the uniform location family $U(\theta,\theta+1)$ is not, and say which rate replaces $\sqrt n$. *Why:* shows where LAN stops and non-regular problems start.
**P3** [forge · prove · tags: STA-T-016, STA-T-017] @beat-3 — For the functional $\theta(P)=P(X>c)$, compute the efficient influence function and show the empirical estimate attains the bound. *Why:* a nonparametric efficiency bound by hand.
**P4** [forge · prove · tags: STA-T-018, BOUND] @beat-4 — Prove the Glivenko-Cantelli theorem for a class with finite bracketing numbers; deduce it for half-lines. *Why:* the finite-bracket proof is the smallest case of the whole theory.
**P5** [wield · compute · tags: STA-T-018, STA-P-021] @beat-5 — Show the sample median satisfies a central limit theorem with variance $1/(4f(m)^2)$ without differentiating the score, by asymptotic equicontinuity of $x\mapsto\mathbf 1\{X\le x\}$. *Why:* the standard example where smoothness fails and empirical processes work.
**P6** [probe · counterexample · tags: STA-T-027, STA-P-023] @beat-6 — Show the naive bootstrap is inconsistent for the maximum of a uniform sample. *Why:* locates the limit of the bootstrap theorem.
**P7** [wield · compute · tags: STA-T-016, STA-P-012] @beat-7 — Find the limit law of the sample variance's $U$-statistic form and of the degenerate Cramer-von Mises statistic. *Why:* contrasts non-degenerate and degenerate limits.
**P8** [connect · explain · tags: STA-T-034, STA-P-022] @beat-8 — Explain why the Bernstein-von Mises theorem makes Bayesian and frequentist intervals agree to first order, and give a model where it fails. *Why:* ties Bayes (T06.14) to the efficiency theory.

## Leaves the reader with
- Terms: contiguity, LAN, regular estimator, tangent set, efficient influence function, Donsker class, bracketing number, asymptotic equicontinuity, argmax continuous mapping, Hadamard differentiability, $U$-statistic.
- Results: Le Cam's third lemma (kernel: change of measure shifts the mean by the covariance with the log likelihood ratio); Hajek-Le Cam convolution theorem; Donsker theorem for bracketing classes; Bernstein-von Mises.

## Removal test
Without this rung D-ST cannot meet semiparametric efficiency, the bootstrap theory, or the proofs behind debiased machine learning (R-ST-05) and the Gaussian-process limits of R-ST-03. D-ML loses the bridge from S29 to learning-theoretic uniform laws.

## Builder notes
Follow van der Vaart chapters 6-9, 18-19, 23 and 25. Beats 4-5 draw on van der Vaart and Wellner part 2. Pitfalls: measurability in $\ell^\infty$ (state the outer-expectation convention once and move on); the convolution theorem needs regularity, and the minimax theorem does not. Check the P2 rate against the source.
