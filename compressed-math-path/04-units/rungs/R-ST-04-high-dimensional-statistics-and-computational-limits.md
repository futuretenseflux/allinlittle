---
id: R-ST-04
title: 'High-dimensional statistics and computational limits'
kind: field
hours: 24
requires: [S29, S30, R-ST-01]
destinations: [D-ST]
moves_used: [BOUND, RANDOMIZE, LINEARIZE, DUALIZE, COMPUTE, TRANSLATE]
cast: [gaussian-bell, graphs]
sources: ['Wainwright, High-Dimensional Statistics: A Non-Asymptotic Viewpoint, Cambridge 2019', 'Buhlmann and van de Geer, Statistics for High-Dimensional Data, Springer 2011', 'Kunisky, Wein and Bandeira, Notes on computational hardness of hypothesis testing: predictions using the low-degree likelihood ratio, arXiv:1907.11636', 'Diakonikolas and Kane, Algorithmic High-Dimensional Robust Statistics, Cambridge 2023', 'Hastie, Montanari, Rosset and Tibshirani, Surprises in high-dimensional ridgeless least squares interpolation, arXiv:1903.08560']
---
# R-ST-04 High-dimensional statistics and computational limits

## Purpose
When the number of parameters $p$ is comparable to or larger than the sample size $n$, the classical theory of R-ST-02 fails and new tools take over. After this rung the reader can prove lasso and covariance bounds, compute the proportional-regime limits that give double descent, say what a statistical-computational gap is and how hardness is argued, and read current papers on robust and heavy-tailed estimation. It opens the live frontier threads of D-ST.

## Reader arrives knowing
- Sub-Gaussian and sub-exponential tails, operator-norm bounds for random matrices, Fano's method (S29).
- Convex duality, KKT conditions, proximal algorithms (S30).
- Ridge regression, $M$-estimators and the effect of misspecification (R-ST-01).
- Spectral decomposition and Davis-Kahan-type perturbation ideas (T03.07).

## Narrative arc
- Hook: with $p>n$ least squares interpolates the data exactly, yet the minimum-norm interpolator can generalize, and a sparse signal can be recovered from far fewer equations than unknowns.
- Turn: the information-theoretic limits and the limits of efficient algorithms can differ. For some problems the best polynomial-time procedure needs many more samples than the best procedure at all.
- Payoff: the reader sees statistics and complexity theory meet in one question, and meets the low-degree method, the main tool of that meeting, together with its current limits.

## Beats
1. [NEW] Sparse regression. The lasso; basic inequality; restricted eigenvalue condition; the bound $\sigma\sqrt{s\log p/n}$ in prediction and estimation; matching lower bound by Fano (S29); support recovery and the irrepresentable condition (L2); debiasing the lasso for confidence intervals (L2). Kernel: optimality of the minimizer gives an inequality, and the cone condition makes the design restricted-strongly-convex on the error.
2. [NEW] Covariance and principal components. Sample covariance in operator norm (S29); the spiked model; the Baik-Ben Arous-Peche transition at $\ell=\sqrt{p/n}$, with the limit $(1+\ell)(1+\gamma/\ell)$ of the top sample eigenvalue above the threshold and the Marchenko-Pastur edge below it (statement, L2); eigenvector overlap; sparse PCA rates.
3. [NEW] Proportional asymptotics. Gordon's Gaussian comparison and the convex Gaussian minimax theorem for lasso and ridge risk (L2); approximate message passing and state evolution (L2); ridgeless regression, the double-descent curve and benign overfitting (link to R-ML-01); the existence threshold for the logistic regression maximum likelihood estimate (Candes-Sur, L2).
4. [MOVE:RANDOMIZE] Detection and the second moment method. Testing a null against a mixture of alternatives; bounding total variation by the chi-square divergence; sparse signal detection and the higher criticism (L1); planted structures. Delta: the alternative is itself random, and the lower bound is an average over it.
5. [NEW] Statistical-computational gaps. Planted clique, sparse PCA, tensor PCA, community detection: the information threshold and the algorithmic threshold differ. Evidence of hardness: reductions from planted clique (Berthet-Rigollet), statistical query lower bounds, the low-degree likelihood ratio and the low-degree conjecture of Hopkins, with its recent counterexamples (quasi-polynomial version false, 2025; see Honest notes in D-ST); sum-of-squares and the overlap gap property (L1).
6. [NEW] Robust estimation. Huber contamination; Tukey's median and the optimal error $\Theta(\epsilon)$; why the coordinate median loses a $\sqrt d$ factor; filtering and spectral algorithms with dimension-free error in polynomial time (Diakonikolas et al., Lai-Rao-Vempala); statistical query lower bounds showing which error is the price of efficiency.
7. [NEW] Heavy tails. Median of means, Catoni's estimator, sub-Gaussian mean estimation under a variance assumption; multivariate mean estimation at optimal rate (Lugosi-Mendelson; Hopkins's polynomial-time algorithm).

## Problems
**P1** [discover · compute · tags: STA-P-025] @beat-1 — With $n=200$ and $p=1000$, fit the lasso for $s=5,10,20,40$ and plot exact support recovery against $s\log p/n$. State the phase transition. *Why:* creates the need for the restricted eigenvalue bound.
**P2** [forge · prove · tags: STA-P-025, BOUND] @beat-1 — Prove the lasso bound under the restricted eigenvalue condition with regularization $2\sigma\sqrt{2\log p/n}$. *Why:* the proof the field reuses constantly.
**P3** [wield · compute · tags: STA-T-032, STA-P-012] @beat-2 — For population covariance $I+\ell uu^{\mathsf T}$, $p/n\to\gamma$, compute the limit of the top sample eigenvalue and of the squared overlap with $u$, above and below $\ell=\sqrt\gamma$. *Why:* the first sharp high-dimensional phase transition.
**P4** [forge · prove · tags: STA-T-022, STA-P-026] @beat-4 — One observation $x\in\mathbb R^n$ is $N(0,I)$ or $N(\theta,I)$ with $\theta$ uniform on $\{\pm a\}^n$. Compute the second moment of the likelihood ratio and show testing is impossible when $a\ll n^{-1/4}$. *Why:* a worked second moment method.
**P5** [wield · compute · tags: STA-P-024, STA-P-003] @beat-3 — For isotropic ridgeless regression with $p/n\to\gamma$, derive the risk for $\gamma<1$ and $\gamma>1$ and locate the peak at $\gamma=1$. *Why:* explains double descent by a computation.
**P6** [probe · counterexample · tags: STA-P-030] @beat-6 — In the Huber model with fraction $\epsilon$ of contamination, show no estimator of the mean of $N(\mu,1)$ has worst-case error below order $\epsilon$. *Why:* the lower bound that fixes what "optimal" means in robust statistics.
**P7** [forge · prove · tags: BOUND, STA-T-021] @beat-7 — Show the median of means with $k\approx\log(1/\delta)$ blocks has error $O(\sigma\sqrt{\log(1/\delta)/n})$ with probability $1-\delta$ under finite variance. *Why:* a sub-Gaussian rate without sub-Gaussian data.
**P8** [connect · critique · tags: STA-P-030] @beat-5 — A paper claims low-degree hardness proves no polynomial-time algorithm exists. Using the 2025 counterexample, say what hypothesis the claim needs and why it fails without it. *Why:* trains the reader to read a hardness claim carefully.

## Leaves the reader with
- Terms: restricted eigenvalue, spiked model, proportional regime, state evolution, planted clique, statistical-computational gap, low-degree likelihood ratio, contamination model, filter, median of means.
- Results: lasso rate (kernel: basic inequality plus cone condition); spiked eigenvalue transition; second moment method bounds total variation by chi-square; optimal robust error order $\epsilon$.

## Removal test
Without this rung D-ST cannot reach its main frontier threads, and D-ML loses the double-descent and proportional-regime computations of R-ML-01.

## Builder notes
Follow Wainwright chapters 7-9 and 15 for beats 1 and 2; the Gaussian comparison material is in Thrampoulidis-Oymak-Hassibi and Montanari's notes; take beat 5 from Kunisky-Wein-Bandeira and Schramm-Wein; take beats 6 and 7 from Diakonikolas-Kane and the Lugosi-Mendelson survey (arXiv:1906.04280). Refresh the status of the low-degree conjecture at build time: it is moving.
