---
id: A10
title: "Probabilistic machine learning and uncertainty"
leaves_after: [U28]
hours: 100
frontier_cards: [fc-probabilistic]
as_of: 2026-12-09
---

## Scope
Probabilistic machine learning treats a model's answer as a distribution, and asks how to compute it, how to trust it and what to do with it. This Ascent covers sampling and variational inference at working scale, Gaussian processes and Bayesian optimisation, uncertainty for deep networks, distribution-free guarantees (conformal prediction) and amortised inference for simulators. Generative modelling as an end in itself belongs to A06; causal effects to A15; calibration under attack and shift to A14.

## What the trunk already gave you
- **U07** (K-DICE): sampling estimates and their one-over-root-*N* error. Every sampler here is judged by that yardstick.
- **U08** (K-SURPRISE): likelihood, KL divergence. The ELBO and every scoring rule below are surprise.
- **U09** (K-BET, K-TEST): prior as penalty, held-out evaluation, standard errors.
- **U14** (K-HIDDEN named): Bayesian networks, variable elimination, likelihood weighting and Gibbs sampling.
- **U17**: EM as raising a lower bound. Variational inference is that bound again.
- **U18**: posterior over knobs, conjugacy, Bayesian linear regression (b), Metropolis–Hastings (b), VI (d), model evidence (d). GPs, Laplace and calibration only at *use*; bridge units deepen these.
- **U28**: the VAE and the reparameterisation and score-function gradients. Stochastic VI needs no new teaching.
- **U29–U30**: flows, the score, diffusion and flow matching. Diffusion posteriors in simulation-based inference reuse these as they stand.
- **U31**: Thompson sampling and optimism. Bayesian optimisation's acquisition rules are recognitions of these.

## Bridge units

### B1 · Sampling that scales (9 h)
Must teach:
1. Hamiltonian Monte Carlo: momentum, energy, leapfrog steps, the accept step that corrects their error (d, b).
2. Tuning: step size, path length, and the idea behind the no-U-turn rule (u).
3. Diagnostics: several chains, R-hat, effective sample size, divergences (u).
4. A probabilistic programming language (NumPyro or PyMC): write a model, let the library sample it (u).
5. Tempering and sequential Monte Carlo for many-peaked targets (m).

Exercises:
- Build leapfrog HMC in the Bench and sample a banana-shaped density on the Scatter; compare effective samples per gradient with U18's Metropolis–Hastings. Atoms I2, I5, X1, X4. `cpu-laptop`. Done when HMC gives at least five times more effective samples per gradient, over five seeds.
- Plant a step-size bug in a provided sampler; find it from R-hat and divergence counts alone. Atoms G1, X5. `cpu-laptop`. Done when the bug is named and the fixed sampler gives R-hat below 1.01.
- Fit a hierarchical model of digit-class accuracy across ten writers in NumPyro; compare with no pooling and full pooling. Atoms I6, R4. `cpu-laptop`. Done when the three estimates are plotted with intervals and the shrinkage is explained in two sentences.

Cards: HMC, NUTS (meet), SMC (meet).

### B2 · Gaussian processes and Bayesian optimisation (8 h)
Must teach:
1. GP regression derived from the multivariate Gaussian: posterior mean and variance (d, b).
2. Kernel hyperparameters fitted by maximising the marginal likelihood, recognised as U18's model evidence (d, b).
3. The cubic cost in the number of points and the inducing-point idea (d for the cost, m for the fix).
4. Bayesian optimisation: expected improvement and an upper-confidence rule, recognised from U31 (b).

Exercises:
- Build GP regression in the Bench with a Cholesky solve; check against a library. Atoms I2, G2, D5. `cpu-laptop`. Done when means and variances agree to six digits.
- Tune the learning rate and weight decay of the U21 Digits network by Bayesian optimisation versus random search, ten repeats each. Atoms X1, X4, C2. `cpu-laptop`. Done when best-so-far curves with error bars are plotted and the comparison is stated with its uncertainty.

Cards: GP regression, Bayesian optimisation.

### B3 · Uncertainty you can check (9 h)
Must teach:
1. Proper scoring rules: log score and Brier score; why a scoring rule must reward honesty (d).
2. Split conformal prediction and the proof of its marginal coverage from exchangeability (d, b); what "marginal" leaves out (d).
3. Deep ensembles and post-hoc Laplace for networks as cheap approximate posteriors (u).
4. Amortised inference: neural posterior estimation for a simulator, and simulation-based calibration as its test (b).
5. Prior-data fitted networks: Bayesian prediction learned as in-context learning on samples from a prior (m), recognised from U26 (K-CACHE).

Exercises:
- Prove split conformal coverage for three calibration points, then build it in the Bench around the U16 forest. Atoms D4, I1. `cpu-laptop`. Done when empirical coverage over 200 resplits lies within its binomial interval at three levels.
- Train a small NPE on a two-parameter simulator that throws points on the Scatter; run SBC. Atoms I3, X7, V1. `cpu-laptop`. Done when the rank histograms are flat, and a planted posterior bias makes them visibly not flat.
- Compare MAP, a five-member ensemble and Laplace on the Digits net under rotated digits. Atoms X1, G4, S3. `cpu-laptop`. Done when NLL, Brier and accuracy are tabulated with seeds.

Cards: conformal prediction, deep ensemble, Laplace for networks, NPE, PFN (meet).

## The ladder (seed, dated)

1. **The No-U-Turn Sampler** — Hoffman & Gelman, 2014, JMLR, arXiv:1111.4246, https://arxiv.org/abs/1111.4246. Moved (from hand-tuned HMC): Finder, the trajectory length is chosen automatically at use. Questions: What does a U-turn mean geometrically? Why must the stopping rule keep the target distribution unchanged? What does NUTS cost per sample compared with fixed-length HMC?
2. **Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles** — Lakshminarayanan et al., 2017, NeurIPS, arXiv:1612.01474, https://arxiv.org/abs/1612.01474. Moved (from Bayesian neural networks by VI): Finder, a posterior is replaced by independent training runs; Evidence becomes held-out NLL and shift tests, not a derivation. Questions: Which part of an ensemble's diversity comes from initialisation? Is an ensemble Bayesian? What is the cost at use?
3. **The frontier of simulation-based inference** — Cranmer et al., 2019, PNAS 2020, arXiv:1911.01429, https://arxiv.org/abs/1911.01429. Moved (from likelihood-based inference): Given, a simulator that can be run but whose likelihood cannot be written. Questions: Name three ways to use a simulator for inference. What is amortised? Where does misspecification enter?
4. **Bayesian Deep Learning and a Probabilistic Perspective of Generalization** — Wilson & Izmailov, 2020, NeurIPS, arXiv:2002.08791, https://arxiv.org/abs/2002.08791. Moved (from rung 2): Evidence, ensembles reread as approximate marginalisation, with an argument about priors over functions. Questions: What is the paper's claim about the prior? Which experiment supports it most? Which would you rerun?
5. **Benchmarking Simulation-Based Inference** — Lueckmann et al., 2021, AISTATS, arXiv:2101.04653, https://arxiv.org/abs/2101.04653. Moved (from rung 3): Evidence, a shared testbed with a classifier-based score against reference posteriors. Questions: What does the classifier two-sample score measure? Why do simulation budgets matter? Which task would you add?
6. **A Gentle Introduction to Conformal Prediction** — Angelopoulos & Bates, 2021, arXiv:2107.07511, https://arxiv.org/abs/2107.07511. Moved (from Bayesian error bars): Evidence, a finite-sample coverage guarantee that assumes only exchangeability. Questions: What does conformal not guarantee? How does the score function change set size? Where does exchangeability fail in practice?
7. **Laplace Redux** — Daxberger et al., 2021, NeurIPS, arXiv:2106.14806, https://arxiv.org/abs/2106.14806. Moved (from rung 2): Finder, one trained network plus a curvature estimate after training, instead of many runs. Questions: Which layers get the Gaussian, and why? How is the prior precision chosen? Where does it fail?
8. **Position: Bayesian Deep Learning is Needed in the Age of Large-Scale AI** — Papamarkou et al., 2024, ICML, arXiv:2402.00809, https://proceedings.mlr.press/v235/papamarkou24b.html. Moved: Evidence, the field's own case and its admitted gaps. Questions: Which claim is weakest? What would decide it? What does the paper concede?
9. **Conformal Prediction as Bayesian Quadrature** — Snell & Griffiths, 2025, ICML, arXiv:2502.13228, https://proceedings.mlr.press/v267/snell25a.html. Moved (from rung 6): Shape, the guarantee is restated as a distribution over possible risks. Questions: What does the Bayesian reading add? What prior is implied? Does it change any decision?
10. **Diffusion Models in Simulation-Based Inference: A Tutorial Review** — Arruda et al., 2025, TMLR, arXiv:2512.20685, https://arxiv.org/abs/2512.20685. Moved (from flow-based NPE): Shape, the posterior is a diffusion or flow-matching model, recognised from U30. Questions: What does the score network condition on? How is calibration checked? What does sampling cost?

## Reproductions
1. **Split conformal coverage** (rung 6). Wrap any scikit-learn regressor and classifier on the Digits and a tabular set; check coverage over resplits. `cpu-laptop`. Survives: finite-sample marginal coverage with no model assumptions. Does not survive: behaviour under real shift and for open-ended text.
2. **NPE on two moons** (rungs 3, 5). The `sbi` package on the sbibm two-moons or SIR task, about ten minutes, with SBC. `cpu-laptop`. Survives: inference is instant once trained, and SBC catches a wrong posterior. Does not survive: high-dimensional data and misspecified simulators.
3. **Laplace on a small MLP** (rung 7). laplace-torch on an MNIST MLP against MAP, tested on rotated digits. `colab-free`. Survives: post-hoc Bayes reduces out-of-distribution overconfidence cheaply. Does not survive: the choice of Hessian approximation at large scale.

## Extensions
- On reproduction 1: make the test set drift (rotate digits by growing angles). Predict where coverage breaks, run, report.
- On reproduction 2: misspecify the simulator by adding noise absent in training. Predict what SBC shows, run, report.
- On reproduction 3: apply Laplace only to the last layer versus all layers. Predict which calibrates better under shift, run, report.

## First projects
- **Misspecified amortised posteriors.** Open because NPE trusts its simulator ([generalised-Bayes NPE 2026](https://arxiv.org/abs/2601.22367)). First experiment: SIR with an unmodelled reporting delay; measure coverage of NPE versus a tempered variant. Result: a coverage-versus-misspecification curve.
- **Neural samplers against tuned MCMC.** Open because comparisons rarely count every density evaluation. First experiment: a 2-D and a 10-D mixture; NUTS with tempering versus one diffusion sampler at equal evaluations. Result: an equal-cost table, possibly negative.
- **Conformal sets for language-model answers.** Open beyond filtering claims ([Mohri & Hashimoto 2024](https://arxiv.org/abs/2402.10978)). First experiment: conformal claim filtering with a small open model on arithmetic questions from the Sum, where truth is checkable. Result: coverage and retained-claim rate.
- **Laplace on LoRA.** Open: does it improve decisions, not just NLL? First experiment: a small model fine-tuned with LoRA on a classification task; a selective-prediction decision at fixed cost. Result: risk–coverage curves against MAP and an ensemble of adapters.
- **PFN calibration off-prior.** Open: are in-context posteriors calibrated outside their synthetic prior? First experiment: a small PFN trained on GP draws, tested on functions from a different kernel. Result: calibration curves as the test drifts from the prior.

## Watch list
UAI; AISTATS; the ProbML/AABI symposium; NeurIPS workshops on simulation-based inference and probabilistic inference [unverified for 2026]; the BayesFlow and `sbi` repositories; Stan and NumPyro forums. Current benchmark standing is in `fc-probabilistic`.

## Regeneration notes
Re-research: the newest SBI tooling (BayesFlow 2 and successors), neural samplers (rung 10 may be overtaken by a sampler paper), PFNs for causal and semi-parametric targets, and conformal methods for LLM outputs. Tripwires that would change the bridge units: neural samplers consistently beating tuned MCMC on molecular targets at equal compute (B1 would teach them at *build*); a scalable Bayesian method shown to improve frontier-model decisions in production (B3 would add it); conformal guarantees that hold under deployment shift (B3's "what marginal leaves out" would change).
