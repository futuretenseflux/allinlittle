---
id: fc-causality
title: Causality and causal representation learning
as_of: '2026-12-09'
review_by: '2027-12-09'
volatility: slow
feeds_units: []
feeds_ascents:
- A15
source: evidence/research/frontier_theory_prob_structured.md
---

# Causality and causal representation learning

As of 9 December 2026. Review by 9 December 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Effect estimation (double ML, meta-learners, causal forests) is mature, and practitioners use it routinely. Causal representation learning (CRL) has a substantial identifiability theory: latents become identifiable given multiple environments, interventions or sparsity. The current push is towards finite-sample guarantees and few environments ([Lee 2026](https://arxiv.org/abs/2603.25796)). Real-world successes remain rare. The newest trend is amortised causality: PFN-style transformers pretrained on synthetic structural causal models (SCMs) to estimate effects in context ([Do-PFN](https://arxiv.org/abs/2506.06039), [CausalPFN](https://arxiv.org/abs/2506.07918), both NeurIPS 2025), and "foundation models" for causal discovery ([CDFM 2026](https://arxiv.org/abs/2607.11508)). LLMs are used as priors or experts for building graphs. Whether LLMs reason causally or recite causal facts is still disputed.

## Durable vs moving
- Durable: SCMs and do-calculus; potential outcomes; ignorability and positivity; Markov equivalence and its limits; double/debiased ML; nonlinear ICA non-identifiability without auxiliary information; invariance as a causal signal.
- Moving (last 18 months):
  - PFN-style in-context causal effect estimators ([Robertson 2025](https://arxiv.org/abs/2506.06039), [Balazadeh 2025](https://arxiv.org/abs/2506.07918)).
  - Pretrained causal-discovery models ([CDFM](https://arxiv.org/abs/2607.11508), [TabCausal](https://www.alphaxiv.org/abs/2605.31156)).
  - Finite-sample CRL ([Lee 2026](https://arxiv.org/abs/2603.25796)).
  - Causal abstraction linking interpretability and SCMs ([Unsupervised causal abstractions, 2026](https://www.alphaxiv.org/abs/2606.19594)).
  - LLM-assisted causal discovery ([Imperial 2026](https://www.alphaxiv.org/abs/2602.16481)).

## Paper ladder
1. DAGs with NO TEARS — Zheng et al., 2018, NeurIPS, arXiv:1803.01422, https://arxiv.org/abs/1803.01422. Continuous-optimisation causal discovery, and the cautionary tale that followed it.
2. Challenging Common Assumptions in Unsupervised Disentanglement — Locatello et al., 2018, ICML 2019, arXiv:1811.12359, https://arxiv.org/abs/1811.12359. Shows that unsupervised disentanglement is impossible without inductive bias.
3. Invariant Risk Minimization — Arjovsky et al., 2019, arXiv:1907.02893, https://arxiv.org/abs/1907.02893. Invariance across environments as a route to causation.
4. Variational Autoencoders and Nonlinear ICA: A Unifying Framework (iVAE) — Khemakhem et al., 2019, AISTATS 2020, arXiv:1907.04809, https://arxiv.org/abs/1907.04809. Identifiability from auxiliary variables.
5. Towards Causal Representation Learning — Schölkopf et al., 2021, Proc. IEEE, arXiv:2102.11107, https://arxiv.org/abs/2102.11107. The research agenda.
6. Do-PFN: In-Context Learning for Causal Effect Estimation — Robertson et al., 2025, NeurIPS, arXiv:2506.06039, https://arxiv.org/abs/2506.06039. Amortised effect estimation from synthetic SCMs.
7. CausalPFN — Balazadeh et al., 2025, NeurIPS, arXiv:2506.07918, https://arxiv.org/abs/2506.07918. Turns the in-context approach into a practical effect estimator.
8. Beyond identifiability: Learning causal representations with few environments and finite samples — Lee et al., 2026, arXiv:2603.25796, https://arxiv.org/abs/2603.25796. Moves CRL from asymptotics to sample complexity.

## Open problems
- Do synthetic-SCM-pretrained estimators (Do-PFN, CausalPFN) remain unbiased when the real data violates their prior, for example through hidden confounding?
- Can any CRL method recover known latent causes on a real scientific dataset such as a physics video or cell imaging?
- How should causal-discovery foundation models be evaluated without circular synthetic benchmarks?
- When does an LLM's causal "knowledge" help or hurt a data-driven discovery algorithm?
- Can causal abstraction give testable criteria for when a network's internal variables are causal?

## Laptop-scale reproductions
- PC versus NOTEARS on synthetic linear-Gaussian data with varying variance scaling (causal-learn, gCastle). Lesson: "varsortability" lets continuous methods exploit scale artefacts, so standardise and watch them fail.
- Double ML (DoubleML/EconML) on a semi-synthetic benchmark such as IHDP versus naive regression. Lesson: orthogonalisation removes regularisation bias.
- An iVAE on a toy nonlinear mixture with versus without an auxiliary variable. Lesson: identifiability needs side information.

## Benchmarks and numbers
- CausalBench (single-cell perturbation network inference): https://arxiv.org/abs/2210.17283. A 2026 diagnostic study of where gene regulatory network inference breaks: https://arxiv.org/abs/2605.04930.
- Effect estimation: IHDP, ACIC and RealCause-style semi-synthetic benchmarks. No unified leaderboard was found.

## Watch list
CLeaR; UAI; the causality tracks at NeurIPS and ICML; the Causal Representation Learning workshop [unverified for 2026]; the Tübingen and Amsterdam groups; PyWhy (DoWhy/EconML).

## Tripwires
- A CRL method delivering a verified scientific discovery that others replicate.
- Amortised causal estimators matched or beaten by well-specified double ML in a large real-data audit, or the reverse, a decisive win.
- A formal result showing that LLM training data yields an identifiable causal model.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "causal representation learning {year}"
- "causal discovery foundation model {year}"
- "in-context causal inference {year}"
