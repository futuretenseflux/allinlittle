---
id: A15
title: "Causality"
leaves_after: [U18, U43]
hours: 100
frontier_cards: [fc-causality]
as_of: 2026-12-09
---

## Scope
Causality asks what would happen if something were changed, not what tends to occur alongside what. This Ascent covers structural causal models, identification of effects, estimation from observational data, discovery of causal structure, and causal representation learning, which tries to find the causal variables themselves. It ends at the current work on amortised, in-context causal estimators. Fairness criteria and evaluation claims use causal tools but are A14's; causal readings of network internals connect to A03.

## What the trunk already gave you
- **U14**: Bayesian networks, conditional independence, and seeing versus doing (d): confounding, intervention, and why data alone cannot tell them apart. B1 makes this exact.
- **U09, U18** (K-TEST): held-out evaluation, the bootstrap, hypothesis tests. Effect estimates need intervals.
- **U16**: forests and gradient boosting. These are the nuisance models in double ML.
- **U17**: mixtures, PCA and latent variables. Independent component analysis is a short step from here.
- **U26, U28**: pretraining and the VAE. Identifiable VAEs and PFN-style estimators reuse them.
- **U36**: learning from logged data and its caution; off-policy estimation is the same problem.
- **U42**: intervening on activations to test a causal claim (b).
- **U43**: causal reasoning applied to evaluation claims (u).

## Bridge units

### B1 · Graphs that say what causes what (8 h)
Must teach:
1. Structural causal models: each variable a function of its parents and noise; intervention as cutting arrows (d, recognised from U14).
2. d-separation, read off the graph and checked by simulation (d, b).
3. The back-door and front-door adjustments (d); do-calculus stated, with its completeness result named (m).
4. Counterfactuals in three steps: infer the noise, intervene, predict (d).
5. Instrumental variables (m).

Exercises:
- Build an SCM simulator in the Bench; write a d-separation checker and verify each claimed independence by a conditional test on samples. Atoms I1, I5, R4. `cpu-laptop`. Done when the checker agrees with sample tests on ten random graphs, and one disagreement caused by too few samples is explained.
- In a Maze world where a hidden slipperiness affects both the route chosen and the arrival time, compute the effect of the route by back-door adjustment and compare with the observed difference and with a simulated intervention. Atoms D2, X1, G4. `cpu-laptop`. Done when the adjusted estimate matches the intervention within its bootstrap interval and the naive one does not.

Cards: SCM, back-door adjustment.

### B2 · Estimating effects from data (8 h)
Must teach:
1. Potential outcomes; ignorability, positivity and consistency as the assumptions an estimate rests on (d).
2. Regression adjustment, inverse propensity weighting and the doubly robust estimator (d, b).
3. Double/debiased machine learning: orthogonal scores and cross-fitting, and why they remove regularisation bias (d, b).
4. Heterogeneous effects: meta-learners and causal forests (u).
5. Sensitivity analysis for hidden confounding (m).

Exercises:
- Derive the doubly robust estimator and show it is unbiased if either model is right; build all three estimators in the Bench. Atoms D2, D4, I2. `cpu-laptop`. Done when, on simulated data with one model deliberately wrong, only the doubly robust estimate covers the truth across 200 repeats.
- Use DoubleML or EconML on IHDP against naive regression with a tuned forest. Atoms I6, X1, X4. `cpu-laptop`. Done when bias and interval coverage for both are tabulated over the IHDP replications.

Cards: IPW, doubly robust estimator, double ML.

### B3 · Discovering structure and latent causes (9 h)
Must teach:
1. Markov equivalence: which graphs data cannot tell apart (d).
2. The PC algorithm from conditional independence tests (b).
3. Continuous-optimisation discovery (NOTEARS) and its sensitivity to variable scale (u).
4. Invariance across environments as a causal signal (u).
5. Nonlinear ICA is not identifiable without side information; auxiliary variables or multiple environments restore it (d in outline, u).
6. In-context causal estimators trained on synthetic SCMs, recognised from U26 (K-CACHE) (m).

Exercises:
- Build PC in the Bench with a partial-correlation test; recover equivalence classes on random linear-Gaussian graphs. Atoms I1, X3, D5. `cpu-laptop`. Done when structural Hamming distance against sample size is plotted for three graph densities.
- On the Scatter, mix two independent sources nonlinearly and try to unmix them with and without an environment label. Atoms X2, V1. `cpu-laptop`. Done when recovered-versus-true source correlation is reported for both, with seeds.

Cards: PC algorithm, NOTEARS, IRM, identifiable VAE.

## The ladder (seed, dated)

1. **Double/Debiased Machine Learning for Treatment and Causal Parameters** — Chernozhukov et al., 2016, arXiv:1608.00060, https://arxiv.org/abs/1608.00060. Moved (from plug-in regression): Finder, orthogonal scores with cross-fitting; Evidence, root-*N* intervals despite flexible nuisance models. Questions: What does orthogonality protect against? Why cross-fit? What assumption remains untestable?
2. **DAGs with NO TEARS** — Zheng et al., 2018, NeurIPS, arXiv:1803.01422, https://arxiv.org/abs/1803.01422. Moved (from combinatorial search over graphs): Shape, a weighted adjacency matrix with a smooth acyclicity constraint; Finder, gradient descent. Questions: What is the acyclicity function? What does the method gain? What did later work show it exploits?
3. **Challenging Common Assumptions in Unsupervised Disentanglement** — Locatello et al., 2019, ICML, arXiv:1811.12359, https://arxiv.org/abs/1811.12359. Moved: Evidence, an impossibility result plus a large study showing that unsupervised disentanglement depends on bias and seeds. Questions: State the theorem. What did the experiments vary? What did the paper ask the field to do?
4. **Invariant Risk Minimization** — Arjovsky et al., 2019, arXiv:1907.02893, https://arxiv.org/abs/1907.02893. Moved (from pooled empirical risk): Given, several environments; Goal, a predictor optimal in all of them. Questions: Why does invariance point to causes? What does the practical penalty approximate? When does it fail?
5. **Variational Autoencoders and Nonlinear ICA (iVAE)** — Khemakhem et al., 2020, AISTATS, arXiv:1907.04809, https://arxiv.org/abs/1907.04809. Moved (from rung 3): Given, an auxiliary variable; Evidence, an identifiability theorem. Questions: What must the auxiliary variable change? What is identified, and up to what? How does this relate to U28?
6. **Towards Causal Representation Learning** — Schölkopf et al., 2021, Proc. IEEE, arXiv:2102.11107, https://arxiv.org/abs/2102.11107. Moved: Shape, causal variables learned from raw data rather than given. Questions: Which open problems does it list? Which have moved since? Which assumption is hardest to meet?
7. **Do-PFN** — Robertson et al., 2025, NeurIPS, arXiv:2506.06039, https://arxiv.org/abs/2506.06039. Moved (from rung 1): Finder, a transformer trained on synthetic SCMs predicts effects in context; Evidence, synthetic and semi-synthetic tests. Questions: What prior over SCMs was used? What happens under hidden confounding? What is the cost at use?
8. **CausalPFN** — Balazadeh et al., 2025, NeurIPS, arXiv:2506.07918, https://arxiv.org/abs/2506.07918. Moved (from rung 7): Evidence, the in-context approach turned into a practical estimator tested against standard ones. Questions: Does it report uncertainty, and how? Which benchmarks? Where does it lose?
9. **Beyond identifiability: Learning causal representations with few environments and finite samples** — Lee et al., 2026, arXiv:2603.25796, https://arxiv.org/abs/2603.25796. Moved (from rung 5): Evidence, sample-complexity bounds replacing asymptotic identifiability. Questions: How many environments suffice? How do the bounds scale? Can you test one on toy data?

## Reproductions
1. **PC against NOTEARS and varsortability** (rung 2). causal-learn or gCastle on synthetic linear-Gaussian data, raw and standardised. `cpu-laptop`. Survives: continuous methods can exploit variance artefacts, and standardising exposes it. Does not survive: nonlinear, real data.
2. **Double ML on IHDP** (rung 1). DoubleML or EconML against naive regression. `cpu-laptop`. Survives: orthogonalisation removes regularisation bias. Does not survive: semi-synthetic outcomes as a stand-in for real ones.
3. **iVAE on a toy mixture** (rungs 3, 5). Two Scatter sources, nonlinear mixing, with and without an auxiliary label. `cpu-laptop`. Survives: identifiability needs side information. Does not survive: high-dimensional images.

## Extensions
- On reproduction 1: add one hidden confounder. Predict which method degrades more, run, report.
- On reproduction 2: drop the propensity model's best covariate. Predict bias and coverage, run, report.
- On reproduction 3: make the auxiliary variable change only one source's variance. Predict which source is recovered, run, report.

## First projects
- **Amortised estimators under hidden confounding.** Open for Do-PFN and CausalPFN. First experiment: simulate data with a hidden confounder of rising strength; compare an open PFN-style estimator with double ML plus sensitivity bounds. Result: bias curves for both.
- **Evaluating discovery models without circular benchmarks.** Open because synthetic graphs share artefacts. First experiment: a benchmark of standardised, scale-randomised graphs; test whether a pretrained discovery model's ranking against PC changes. Result: rankings with and without the artefact.
- **Does a language model's prior help discovery?** Open. First experiment: on a small public dataset with a known graph, add model-suggested edges as soft priors to PC; compare with random priors of equal number. Result: structural Hamming distance across priors.
- **Testable causal abstraction.** Open: when are a network's internal variables causal? First experiment: train the U25 model on the Sum, propose a carry variable, test it by interchange interventions (U42). Result: an accuracy-of-abstraction score, possibly a clean negative.
- **CRL on a real but simple system.** Open: few real successes. First experiment: videos of a simulated two-pendulum with known latents, several intervention environments, iVAE-style training. Result: recovery of known latents against number of environments.

## Watch list
CLeaR; UAI; causality tracks at NeurIPS and ICML; the Causal Representation Learning workshop [unverified for 2026]; the Tübingen and Amsterdam groups; PyWhy (DoWhy, EconML). Current benchmarks are in `fc-causality`.

## Regeneration notes
Re-research: pretrained causal-discovery models (CDFM, TabCausal), finite-sample CRL, causal abstraction for interpretability, and LLM-assisted discovery. Tripwires: a CRL method delivering a replicated scientific discovery (B3 item 5 moves to *build*); a large real-data audit decisively ranking amortised estimators against double ML (B3 item 6 moves to *use* or is cut); a formal result that language-model training yields an identifiable causal model (a new bridge item).
