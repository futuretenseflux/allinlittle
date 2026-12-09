---
id: fc-probabilistic
title: Probabilistic ML and Bayesian methods
as_of: '2026-12-09'
review_by: '2027-12-09'
volatility: slow
feeds_units: []
feeds_ascents:
- A10
source: evidence/research/frontier_theory_prob_structured.md
---

# Probabilistic ML and Bayesian methods

As of 9 December 2026. Review by 9 December 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Amortisation is the main shift. Simulation-based inference (SBI) now uses neural posterior estimation with flow-matching or diffusion posteriors ([Arruda 2025 review](https://arxiv.org/abs/2512.20685), [Dax 2026 intro](https://arxiv.org/abs/2607.21702)). Prior-data fitted networks (PFNs) treat Bayesian prediction itself as in-context learning. Diffusion-based "neural samplers" compete with MCMC for unnormalised densities, but tuned classical MCMC with tempering is still a strong baseline ([Diffusion-based annealed Boltzmann generators, 2026](https://arxiv.org/abs/2601.21026)). Conformal prediction is the default distribution-free wrapper, including for LLM outputs. Bayesian deep learning is used mainly through cheap post-hoc approximations (Laplace, ensembles). Researchers disagree on whether full Bayesian treatment is worth its cost at scale ([Papamarkou 2024 position](https://arxiv.org/abs/2402.00809)). Gaussian processes remain the tool for small data and Bayesian optimisation.

## Durable vs moving
- Durable: ELBO and stochastic VI; HMC/NUTS (Stan, NumPyro, PyMC) as the gold standard for moderate dimensions; GP regression and Bayesian optimisation; exchangeability-based conformal guarantees; deep ensembles as a strong uncertainty baseline.
- Moving (last 18 months):
  - Diffusion and flow-matching posteriors have become standard in SBI ([Arruda 2025](https://arxiv.org/abs/2512.20685)).
  - Amortised-inference software has matured ([BayesFlow 2, 2026](https://arxiv.org/abs/2602.07098)).
  - Neural samplers (adjoint, bridge-matching and one-step drifting samplers) arrived in 2025–26 ([Adjoint Schrödinger Bridge Sampler 2025](https://arxiv.org/abs/2506.22565)).
  - Conformal prediction has been reinterpreted in Bayesian terms ([Snell & Griffiths, ICML 2025](https://arxiv.org/abs/2502.13228)).
  - PFNs are now used for semi-parametric and causal targets ([Debiased PFNs 2026](https://www.alphaxiv.org/abs/2610.28314)).

## Paper ladder
1. Bayesian Deep Learning and a Probabilistic Perspective of Generalization — Wilson & Izmailov, 2020, NeurIPS, arXiv:2002.08791, https://arxiv.org/abs/2002.08791. The case for marginalisation in deep networks.
2. The frontier of simulation-based inference — Cranmer et al., 2019, PNAS 2020, arXiv:1911.01429, https://arxiv.org/abs/1911.01429. The SBI manifesto.
3. Benchmarking Simulation-Based Inference — Lueckmann et al., 2021, AISTATS, arXiv:2101.04653, https://arxiv.org/abs/2101.04653. sbibm, the standard testbed.
4. A Gentle Introduction to Conformal Prediction — Angelopoulos & Bates, 2021, arXiv:2107.07511, https://arxiv.org/abs/2107.07511. The working entry point.
5. Laplace Redux — Daxberger et al., 2021, NeurIPS, arXiv:2106.14806, https://arxiv.org/abs/2106.14806. Practical post-hoc Bayesian deep learning.
6. Position: Bayesian Deep Learning is Needed in the Age of Large-Scale AI — Papamarkou et al., 2024, ICML, arXiv:2402.00809, https://proceedings.mlr.press/v235/papamarkou24b.html. The field's self-assessment.
7. Conformal Prediction as Bayesian Quadrature — Snell & Griffiths, 2025, ICML, arXiv:2502.13228, https://proceedings.mlr.press/v267/snell25a.html. Bridges the frequentist and Bayesian views of uncertainty.
8. Diffusion Models in Simulation-Based Inference: A Tutorial Review — Arruda et al., 2025, TMLR, arXiv:2512.20685, https://arxiv.org/abs/2512.20685. The current SBI toolkit.

## Open problems
- How do amortised posteriors detect and correct for simulator misspecification on real data ([generalised-Bayes NPE 2026](https://arxiv.org/abs/2601.22367))?
- When do diffusion neural samplers actually beat well-tuned parallel tempering or SMC once all density evaluations are counted?
- Can conformal guarantees be made meaningful for open-ended LLM generation, beyond filtering claims ([Mohri & Hashimoto 2024](https://arxiv.org/abs/2402.10978))?
- Is there a cheap Bayesian treatment of LLM fine-tuning (for example Laplace on LoRA) that improves calibration and decisions, not just NLL?
- Are PFN/ICL posteriors calibrated outside the support of their synthetic prior?

## Laptop-scale reproductions
- Split conformal on any sklearn regressor or classifier, checking coverage empirically. Lesson: finite-sample marginal coverage holds without model assumptions.
- NPE with the `sbi` package on the two-moons or SIR task from sbibm, in about 10 minutes on CPU. Lesson: amortisation makes inference instant after training; check with simulation-based calibration.
- Laplace approximation (laplace-torch) on a small MNIST MLP compared with MAP. Lesson: post-hoc Bayes fixes overconfidence out of distribution at little cost.

## Benchmarks and numbers
- sbibm (C2ST across 10 tasks) remains the reference SBI benchmark: https://arxiv.org/abs/2101.04653. No single 2026 leader was confirmed by search.
- MCMC/sampler benchmarks are fragmented. A 2026 gradient-free MCMC benchmark: https://www.alphaxiv.org/abs/2605.30412.
- For conformal methods, the metrics are coverage and set size. There is no central leaderboard.

## Watch list
UAI; AISTATS; the ProbML/AABI symposium; the BayesFlow and `sbi` repos; NeurIPS workshops on SBI and Frontiers of Probabilistic Inference [unverified for 2026]; the Stan and NumPyro forums.

## Tripwires
- Neural samplers consistently beating tuned MCMC on standard molecular Boltzmann targets at equal compute.
- A scalable Bayesian method shown to improve frontier-LLM decision quality, not just calibration, and adopted in production.
- Conformal-style guarantees that remain valid under the distribution shift typical of agentic or LLM deployment.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "variational inference {year}"
- "simulation-based inference {year}"
- "conformal prediction {year}"
- "Bayesian deep learning {year}"
- "Gaussian process scalable {year}"
