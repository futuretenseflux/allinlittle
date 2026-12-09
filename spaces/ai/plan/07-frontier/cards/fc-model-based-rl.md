---
id: fc-model-based-rl
title: Model-based RL and planning with learned models
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units: []
feeds_ascents:
- A05
source: evidence/research/frontier_rl.md
---

# Model-based RL and planning with learned models

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Two lines lead. (a) *Latent imagination*: the Dreamer family learns a recurrent latent world model and trains an actor-critic inside it. DreamerV3 was published in Nature in 2025 with fixed hyperparameters across more than 150 tasks. Dreamer 4 (Sept 2025) swaps the RSSM for a scalable transformer/diffusion-style video world model and gets diamonds in Minecraft from offline data alone. (b) *Search with learned models*: MuZero, EfficientZero and TD-MPC2 plan with value-equivalent latent models. MCTS plus learned models also powers AlphaProof (Nature, Nov 2025). Alongside these, large action-conditioned video "world simulators" grew fast: Genie 3 (Aug 2025) and Genie 4 (Oct 2026), Cosmos, and V-JEPA 2, which plans in a learned embedding space rather than pixels. Disagreement: generative pixel/video models (Genie, Dreamer 4) versus non-generative joint-embedding predictive models (JEPA) as the right substrate for planning; and whether large video models are useful for control or mainly for content.

## Durable vs moving
Durable:
- Dyna idea: use a learned model to generate extra experience; value-equivalence (model only needs what matters for value/policy).
- MCTS with learned policy/value priors (AlphaZero/MuZero); MPC with CEM/MPPI over a latent model (PlaNet, TD-MPC).
- Compounding model error as the core failure mode; ensembles/uncertainty for model exploitation (PETS, MBPO).
- Symlog/twohot-style robust losses and return normalisation (DreamerV3) as practical defaults.

Moving:
- Scale of world models: from small RSSMs to video-pretrained transformer world models trained on large offline datasets (Dreamer 4, 2509.24527).
- Interactive generative environments (Genie 3 → Genie 4, two-minute consistency, audio, prompt steering; Oct 2026) used for agent and robotics testing.
- JEPA-style latent planning from video plus small robot data (V-JEPA 2, 2506.09985; follow-up analysis 2512.24497).
- Learned-model search applied to formal mathematics (AlphaProof, Nature 2025).

## Paper ladder
1. Dyna, an integrated architecture for learning, planning, and reacting — Sutton, 1991, SIGART Bulletin. https://dl.acm.org/doi/10.1145/122344.122377 — the original "learn a model, plan with it" loop.
2. World Models — Ha & Schmidhuber, 2018, arXiv 1803.10122. https://arxiv.org/abs/1803.10122 — VAE+RNN model, policy trained "in the dream".
3. Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model (MuZero) — Schrittwieser et al., 2020, Nature, arXiv 1911.08265. https://arxiv.org/abs/1911.08265 — value-equivalent latent models plus MCTS.
4. Dream to Control (Dreamer) — Hafner et al., 2020, ICLR, arXiv 1912.01603. https://arxiv.org/abs/1912.01603 — actor-critic learned purely in latent imagination.
5. TD-MPC2: Scalable, Robust World Models for Continuous Control — Hansen et al., 2024, ICLR, arXiv 2310.16828. https://arxiv.org/abs/2310.16828 — decoder-free latent MPC scaling to a 317M-parameter multitask agent.
6. Mastering diverse control tasks through world models (DreamerV3) — Hafner et al., 2025, Nature 640. https://www.nature.com/articles/s41586-025-08744-2 (arXiv 2301.04104) — one configuration across domains; first diamonds in Minecraft from scratch.
7. V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning — Assran et al., 2025, arXiv 2506.09985. https://arxiv.org/abs/2506.09985 — action-conditioned latent world model from internet video plus under 62 h of robot data, zero-shot pick-and-place planning.
8. Training Agents Inside of Scalable World Models (Dreamer 4) — Hafner et al., 2025, arXiv 2509.24527. https://arxiv.org/abs/2509.24527 — scalable video world model; Minecraft diamonds from offline data only.
9. Olympiad-level formal mathematical reasoning with reinforcement learning (AlphaProof) — Hubert et al., 2025, Nature. https://www.nature.com/articles/s41586-025-09833-y — AlphaZero-style RL plus search in Lean at IMO level (author/venue: https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/).

Also: Genie 3 (blog, 5 Aug 2025, https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/); Genie 4 research preview, 27 Oct 2026 (https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/).

## Open problems
- When does a policy trained inside a generative video world model transfer to the real environment, and how should the "sim-to-real gap" of a learned simulator be measured?
- Pixel-generative versus joint-embedding world models: on a fixed control benchmark (for example DMC or a manipulation suite), which plans better per unit compute? 2512.24497 starts this comparison.
- How to calibrate epistemic uncertainty in large world models so planners do not exploit model errors (see 2611.34830, 2611.11780)?
- Can MuZero-style search with learned models be made cheap enough for continuous, high-dimensional action spaces outside games?
- How much action-labelled data does a video-pretrained world model really need? Can latent actions from unlabelled video replace it?

## Laptop-scale reproductions
- DreamerV3 (official JAX repo, small config) on DMC cartpole-swingup or a Crafter subset, on a Colab GPU for about an hour: imagined rollouts versus reality show where the model drifts. Lesson: compounding model error is visible and bounded by the imagination horizon.
- Tabular Dyna-Q vs Q-learning on a gridworld (CPU, minutes): planning steps per real step trade compute for samples. Lesson: the core MBRL bargain.
- MuZero-style MCTS on TicTacToe or Connect-4 with a tiny network (for example the open-source muzero-general on CPU): learned dynamics plus search. Lesson: value-equivalent models don't need to reconstruct observations.

## Benchmarks and numbers
- Atari 100k: EfficientZero V2 reported state-of-the-art mean human-normalised scores in the low-data regime (ICML 2024), https://openreview.net/forum?id=LHGMXcr6zx.
- Minecraft diamonds: DreamerV3 from scratch with online interaction (Nature, Apr 2025), https://www.nature.com/articles/s41586-025-08744-2; Dreamer 4 from offline data only (Sept 2025), https://arxiv.org/abs/2509.24527.
- DMC / MetaWorld / ManiSkill multitask: TD-MPC2 single 317M agent over 80 tasks (2024), https://arxiv.org/abs/2310.16828.
- Crafter and Craftax (JAX): standard open-ended benchmarks for MBRL exploration (ICML 2024), https://openreview.net/forum?id=hg4wXlrQCV; multi-agent version Nov 2025, https://arxiv.org/abs/2511.04904.
- Robot planning: V-JEPA 2-AC zero-shot pick-and-place on Franka arms in new labs (June 2025), https://arxiv.org/abs/2506.09985.
- Formal maths: AlphaProof table of results on formal benchmarks (Nature, Nov 2025), https://www.nature.com/articles/s41586-025-09833-y/tables/1.

## Watch list
- danijar.com (Hafner), Nicklas Hansen's TD-MPC pages, DeepMind blog (Genie, SIMA), Meta FAIR (JEPA line), NVIDIA Cosmos.
- ICLR/NeurIPS world-model workshops; RLC; CoRL for robot world models.
- Survey: World Models: A Comprehensive Survey (2026), arXiv 2606.00133, https://arxiv.org/abs/2606.00133.

## Tripwires
- A policy trained *only* inside a learned video world model deployed on a real robot or real game, matching policies trained on the real system.
- Evidence that one large pretrained world model gives free sample-efficiency gains across many unrelated RL tasks (a "GPT moment" for world models).
- Model-free methods matching MuZero/AlphaProof-level search results without any planning. That would weaken the case for learned models.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "Dreamer world model agent {year}"
- "model-based reinforcement learning {year}"
- "planning learned model {year}"
