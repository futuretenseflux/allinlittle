# Trunk batch B11 report: T06.10 to T06.14

Specs written (all pass `tools/validate.py` with 0 errors, 0 warnings):
- `04-units/trunk/T06.10-conditional-expectation-and-martingales.md`
- `04-units/trunk/T06.11-markov-chains-and-random-walks.md`
- `04-units/trunk/T06.12-brownian-motion-and-stochastic-calculus.md`
- `04-units/trunk/T06.13-statistics-i-likelihood-and-estimation.md`
- `04-units/trunk/T06.14-statistics-ii-testing-bayes-and-linear-models.md`

Numerical answers stated in problems (ruin probability, chi-square power and p-values, permutation p-value, regression t statistic, drifted-BM exit probability) were checked by computation.

## (a) Map items in my areas not claimed

### PRB (my subareas: CEX, MTG, MKC, POI, BRM, SIC)
Below the map's level only because the skeleton sets a lower one:
- PRB-C-119 continuous-time Markov chains (map L3; skeleton L2 in T06.11). P-021 (L2) is claimed.
- PRB-C-125 Poisson process, equivalent definitions (map L3, freq 5; skeleton L2).
- PRB-C-126 thinning, superposition, conditioning (map L3; skeleton L2).
- PRB-P-020 Poisson process computations (map L3, freq 4). The content and problem T06.11-P11 are there, but at L2 by the skeleton.
- PRB-C-133 Kolmogorov continuity theorem (map L3): taught at L2 in T06.12. PRB-T-026 (L2) is claimed.
- PRB-C-153 Girsanov (map L2; skeleton L1). PRB-T-028 and PRB-P-026 (change of measure, L2) are unclaimed for the same reason.

Left out for lack of room:
- PRB-C-101 martingale proof of Radon-Nikodym (L2).
- PRB-C-105 Doob-Meyer (L1), C-146 continuous-time martingale regularity (L2), C-147 local martingales and semimartingales (L2), C-149 Ito integral for local martingales (L2). Localization is mentioned only at L1.
- PRB-C-152 Levy characterization (L2), C-154 martingale representation (L2), C-155 Dambis-Dubins-Schwarz (L1), PRB-T-029 time change (L1). These belong to ladder PR.
- PRB-C-141 Brownian bridge (L2), C-144 local time and Levy's theorem (L1).
- PRB-C-120 birth-death and queues (L2): M/M/1 is covered, but M/M/c and Little's law are not, so the item is not claimed.
- PRB-C-122 general state spaces (L1), C-124 and C-061 renewal theory (L2), C-127 compound Poisson (L2), C-128 non-homogeneous Poisson (L2), C-129 Poisson random measures (L2), C-130 Levy processes (L1), C-131 marked Poisson processes (L2). These go to ladder PR. Renewal theory is a real gap at some schools.
- PRB-C-042 Hewitt-Savage (L2) and C-014 de Finetti (L1). Both could be a backward-martingale application in T06.10 if hours grow.
- PRB-C-174 concentration (L2): Hoeffding and McDiarmid come via Azuma in T06.10, but Bernstein does not. Leave the item to T11.04.
- PRB-C-048 (L^p convergence iff in probability plus UI) is taught in T06.10 beat 8, but it is a CNV item that is probably claimed in T06.02. Not claimed here, to avoid a double claim. PRB-C-037 (UI) is claimed here because the skeleton places UI in T06.10.

### STA
Probability-review items that earlier units teach (claim them there, not here): STA-C-001, 003, 007 (multivariate normal; the Wishart/Hotelling part is taught nowhere), 012, 013, 018, 019, 020, 021 (concentration, T11.04).

**Items that cannot be reached at their stated level in 26 hours.** I am being plain about this, as asked. The two units cover the Casella-Berger core of a qualifying exam (sufficiency, UMVUE, Cramer-Rao, MLE asymptotics, Neyman-Pearson/UMP, LRT and Wilks, intervals, normal linear model) at L3. They do not reach the Lehmann-Casella / Lehmann-Romano / Wisconsin level:
- Decision theory at L3: STA-C-063, 064, 065, 066 (L3, freq 4-6), STA-T-008 (L3), STA-T-009. The skeleton puts decision theory at L2. T06.14 proves constant-risk Bayes is minimax (P9), but admissibility proofs (Blyth, complete class) are absent.
- James-Stein, Stein's lemma, SURE and empirical Bayes: STA-C-068 (L3, freq 4), 069, 070, STA-T-024, STA-P-024. One L1 sentence only.
- UMPU, similar tests and Neyman structure, invariance, locally most powerful tests: STA-C-099 (L3, freq 7), 103, 104, 105, 168, STA-T-011 (UMPU half), STA-T-028, STA-T-031, STA-P-009 (the UMPU half is missing, so not claimed). This is the most serious gap for theory qualifying exams.
- Asymptotic efficiency, LAN, Hajek-Le Cam, ARE, one-step estimators, M-estimators: STA-C-045, 083, 084, 085, 086, 089. Also STA-C-087 (local alternatives part) and STA-P-022.
- Bayes testing, Bayes factors, Jeffreys priors, BvM at L2: STA-C-074, 075, 076, 110. Also STA-C-034, the likelihood principle (L1 only).
- Sequential tests and SPRT, union-intersection tests: STA-C-108, 109.
- Rank tests and goodness-of-fit beyond chi-square (KS, Wilcoxon, Mann-Whitney), Fisher's exact test: STA-C-114, 115, 161, 172. The permutation test alone is claimed (P-028, L2).
- Intervals: STA-C-124 DKW bands, 125 bootstrap CIs, 126 simultaneous intervals (only Bonferroni is taught), 127.
- Linear models beyond the core: STA-C-132 estimability, 133 and 140 GLS, 135 multiple comparisons in ANOVA, 136 diagnostics, 137 model selection, 139 mixed models, 141 prediction, 143, 144 and 041 GLMs/logistic regression, STA-T-029, STA-T-032, STA-P-029.
- Estimation extras: STA-C-052, 053 U-statistics, 054 equivariance, 056, 057, 058 EM, 059, 060 KDE, 061, 062, 090 quantile asymptotics; STA-C-023 uniform LLN/VC, 024, 025 divergences; STA-C-011 is claimed but only at L2, matching the map.
- STA-C-035, 042, 071, 077, 078, 094, 095, 113, 116, 117, 145 to 165 (high-dimensional, nonparametric rates, robust), 169 to 171. These are ladder ST material (most have freq at most 2). STA-C-152 shrinkage (L2) is only partly met, through ridge.

## (b) Where the skeleton seems wrong or the hours unrealistic
1. **T06.14 at 12 hours is unrealistic.** It holds a full term of testing, Bayes, decision theory, linear models and resampling. Proposed fix: raise it to 16 hours, or move nonparametrics/bootstrap and regularization to ladder ST (they are L2 anyway) and add UMPU tests via conditioning in exponential families (STA-C-099, freq 7).
2. **Statistics as a whole (26 h)** reaches the core qualifying-exam level but not research-university theory qualifying exams. Proposed fix: a third unit (T06.15, about 12 h: UMPU and invariance, decision theory at L3 with admissibility and James-Stein, asymptotic efficiency and M-estimators), or make these the first rungs of ladder ST and say so in the trunk's promise.
3. **The Poisson process and continuous-time chains are L2 in T06.11, but L3 in the map** (freq 5 and 4; exam staples). Proposed fix: raise the Poisson process to L3 (+1 to 2 h in T06.11); it is short and computational. I followed the skeleton.
4. **T06.12 at 14 h is dense** for Brownian motion plus stochastic calculus at qualifying-exam level. Proposed: 16 h, or demote SDE existence and Feynman-Kac to one paragraph (already L2).
5. **T06.10 at 14 h** is full but feasible.
6. **Moves beyond the skeleton's lists**, all introduced earlier, used by name and reported here:
   - TRANSFER in T06.10 (R4 row "Radon-Nikodym / conditional expectation"); R4 is added to T06.10's rosetta list although rosetta.md does not list T06.10.
   - LINEARIZE in T06.13 (the delta method).
   - R3 and R11 rosetta tags in T06.12 (rosetta.md lists T06.12 under R11 only; R3 is used for the walk-to-BM martingale dictionary).
   Suggest adding T06.10 to R4 and T06.12 to R3 in rosetta.md.
7. **The skeleton's T06.14 phrase "... t and F tests, analysis of variance (L2)"** is ambiguous. I read the (L2) as applying to ANOVA only. Least squares, Gauss-Markov and the t and F tests are treated at L3. Please confirm.
8. **Order statistics, gamma/chi-square/t/F relations and Slutsky** are not placed anywhere in the skeleton before T06.13. I put them in T06.13 (claims STA-C-002, STA-C-010, PRB-C-012, PRB-C-051, PRB-C-052). If T06.09's writer also teaches Slutsky and the continuous mapping theorem, one claim should be dropped.

## (c) Mathematical points where I was unsure
- T06.12 beat 2 kernel: the bound "level-n correction at most $\sqrt n\,2^{-n/2}$ eventually" depends on the normalization of the Schauder functions. With heights $2^{-(n+1)/2}$ and $\max_k|\xi_{n,k}|\le c\sqrt n$ eventually a.s. it holds up to a constant. The builder should fix one normalization.
- T06.11 P4: passing $s\uparrow1$ needs monotone convergence where $\varphi\ge0$ and domination by 1 where $\varphi<0$. This is stated in the problem and correct as stated.
- T06.11 beat 5: the coupling proof for countable chains needs the product chain to be recurrent, which follows from positive recurrence via the invariant law $\pi\otimes\pi$ and irreducibility (from aperiodicity). Fine for finite chains; in the countable case the builder must not skip the irreducibility-of-product step.
- T06.13 beat 3: completeness of $T$ in a full-rank exponential family is claimed at L2 in general (Laplace-transform uniqueness on an open set). Proofs are given only for Poisson and Bernoulli.
- T06.14 beat 3: Wilks is claimed at L3 for a simple null in $d$ dimensions under standard regularity. The nested composite case is L2. STA-C-088 is claimed on that basis.
- T06.14 P8: the 95% equal-tailed Beta(9,5) interval is left for numerical computation, so no value is stated.
