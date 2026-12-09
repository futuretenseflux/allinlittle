---
id: fc-deep-rl
title: Deep reinforcement learning
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units: []
feeds_ascents:
- A05
source: evidence/research/frontier_rl.md
---

# Deep reinforcement learning

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Practice still runs on three families: PPO (on-policy, the default with massively parallel GPU simulators and for LLM post-training), SAC/TD3-style off-policy actor-critics (continuous control), and DQN descendants (discrete). The main shift since 2024 is that critics can now be scaled: residual MLPs with layer/hyperspherical normalisation (SimBa, SimbaV2), categorical cross-entropy value losses instead of MSE regression, high update-to-data ratios with resets or weight normalisation (BBF, BRO, BRC), and very deep residual networks in self-supervised goal-conditioned RL (1000-layer networks, NeurIPS 2025 best paper). Fitted scaling laws for value-based RL now exist (2502.04327, 2508.14881). A second strand pairs off-policy methods with thousands of parallel simulated environments (PQN, FastTD3, FlashSAC) so that off-policy RL competes with PPO on wall-clock time. Open disagreement: whether the gains come from network design itself, or mainly from fixing optimisation pathologies (plasticity loss, gradient degradation, dead units) that a better optimiser could fix just as well.

## Durable vs moving
Durable (5+ years, likely to stay):
- Bellman backups with target networks or equivalent stabilisers; n-step returns; replay buffers for off-policy learning.
- PPO's clipped surrogate objective and GAE as the default on-policy recipe; entropy regularisation (SAC) for continuous control.
- Clipped double-Q / ensembles against overestimation; distributional value heads.
- Evaluation norms: many seeds, IQM with bootstrap confidence intervals (rliable, Agarwal et al. 2021).

Moving (last 18 months):
- Scaling critics: normalised residual architectures (SimbaV2 2502.15280), cross-entropy value losses, multi-task high-capacity critics (BRC 2505.23150), depth to 1000 layers (2503.14858), transformer Q-functions (TQL 2602.01439).
- Predictable scaling: compute-optimal allocation of model size, batch size and update-to-data ratio (2502.04327, 2508.14881).
- Single-hyperparameter-set "general purpose" agents across Atari, DMC, Gym (MR.Q 2501.16142).
- GPU-parallel off-policy RL replacing PPO in sim-to-real humanoid training (FastTD3 2505.22642; FlashSAC 2604.04539; 15-minute sim-to-real humanoid locomotion 2512.01996).
- Recognition of the area's history: A3C received the ICML 2026 Test of Time award (https://blog.icml.cc/?p=1347).

## Paper ladder
1. Human-level control through deep reinforcement learning (DQN) — Mnih et al., 2015, Nature. https://www.nature.com/articles/nature14236 — the deep value-learning template (replay plus target network).
2. Asynchronous Methods for Deep Reinforcement Learning (A3C) — Mnih et al., 2016, ICML; ICML 2026 Test of Time. https://arxiv.org/abs/1602.01783 — parallel actors and actor-critic at scale.
3. Proximal Policy Optimization Algorithms — Schulman et al., 2017, arXiv 1707.06347. https://arxiv.org/abs/1707.06347 — still the default policy-gradient method, including for LLMs.
4. Soft Actor-Critic — Haarnoja et al., 2018, ICML, arXiv 1801.01290. https://arxiv.org/abs/1801.01290 — maximum-entropy off-policy control; base of most continuous-control agents.
5. Bigger, Better, Faster: Human-level Atari with human-level efficiency (BBF) — Schwarzer et al., 2023, ICML, arXiv 2305.19452. https://arxiv.org/abs/2305.19452 — scaling plus resets gives sample-efficient value learning.
6. Simplifying Deep Temporal Difference Learning (PQN) — Gallici et al., 2024, arXiv 2407.04811 (ICLR 2025). https://arxiv.org/abs/2407.04811 — LayerNorm lets Q-learning drop target networks and replay when environments are vectorised.
7. Towards General-Purpose Model-Free Reinforcement Learning (MR.Q) — Fujimoto et al., 2025, arXiv 2501.16142 (ICLR 2025). https://arxiv.org/abs/2501.16142 — one hyperparameter set across benchmark suites via model-based representations.
8. Value-Based Deep RL Scales Predictably — Rybkin et al., 2025, arXiv 2502.04327; follow-up Compute-Optimal Scaling for Value-Based Deep RL, 2025, arXiv 2508.14881. https://arxiv.org/abs/2502.04327 — scaling laws for data, compute and update-to-data ratio.
9. 1000 Layer Networks for Self-Supervised RL: Scaling Depth Can Enable New Goal-Reaching Capabilities — Wang et al., 2025, NeurIPS 2025 Best Paper, arXiv 2503.14858. https://arxiv.org/abs/2503.14858 (award: https://blog.neurips.cc/2025/11/26/announcing-the-neurips-2025-best-paper-awards/) — depth scaling unlocks new behaviours in contrastive goal-conditioned RL.

Supplementary rungs: SimbaV2 (Lee et al., 2025, arXiv 2502.15280, https://arxiv.org/abs/2502.15280); FastTD3 (Seo et al., 2025, arXiv 2505.22642, https://arxiv.org/abs/2505.22642).

## Open problems
- Why does scaling help critics in some regimes and hurt in others? Can one diagnostic (gradient norms, effective rank, dormant units; see 2506.15544) predict which?
- Are the scaling laws in 2502.04327 a property of the method or of the benchmark? Do they transfer to pixels and to sparse rewards?
- Can a single off-policy agent beat PPO on wall-clock time *and* sample efficiency in massively parallel simulation without per-task tuning?
- Do transformer critics (2602.01439) or mixture-of-experts critics (2402.08609) beat residual MLPs once compute is matched?
- What replaces the discount factor and n-step heuristics for long-horizon credit assignment at scale (see 2610.30461)?

## Laptop-scale reproductions
- PQN or DQN on MinAtar or CartPole with PureJaxRL-style vectorised environments (Colab GPU, minutes): removing LayerNorm from PQN makes it unstable without a target network. Lesson: normalisation is a stabiliser, not cosmetic.
- PPO vs SAC on Gymnasium MuJoCo Hopper/HalfCheetah, 5 seeds, CleanRL single-file scripts (CPU, about 1 h with 300k steps): report IQM and bootstrap CIs with rliable. Lesson: seed variance is large, and evaluation protocol matters as much as the algorithm.
- Critic scaling on DMC (dog or humanoid tasks are too slow on CPU, so use cheetah-run on a Colab GPU): compare a plain MLP critic with a SimBa-style residual plus LayerNorm critic at 1x and 4x width. Lesson: architecture, not just width, decides whether a bigger critic helps.

## Benchmarks and numbers
- Atari 100k (26 games, 2 h of play): BBF reported superhuman IQM human-normalised score (2023), https://arxiv.org/abs/2305.19452. Model-based agents (EfficientZero V2, DreamerV3) compete on the same benchmark; see section 2.
- Atari-57 (full data): Agent57/MEME level superhuman on all 57 games (2020–2023), https://arxiv.org/abs/2003.13350.
- DMC, MuJoCo, HumanoidBench: MR.Q reports a single configuration competitive across Gym, DMC proprioceptive/visual and Atari (Jan 2025), https://arxiv.org/abs/2501.16142. SimbaV2 reports state-of-the-art among model-free methods on 57 continuous-control tasks (Feb 2025), https://arxiv.org/abs/2502.15280.
- Self-supervised goal-reaching (JaxGCRL): depth scaling to 1024 layers improves success 2x–50x over shallow baselines on some tasks (Mar 2025), https://arxiv.org/abs/2503.14858.
- Sim-to-real humanoid locomotion trained in about 15 minutes of GPU time (Dec 2025), https://arxiv.org/abs/2512.01996.
No single leaderboard dominates. Rankings depend on compute budget and update-to-data ratio, so compare at matched budgets.

## Watch list
- RLC (Reinforcement Learning Conference; RLC 2026 was held in Montreal, 16–19 Aug 2026, https://groups.google.com/g/rl-list/c/ZtbsEC9W2fY) and RLJ (https://rlj.org/volumes). An RLC 2026 empirical-RL outstanding paper went to "Gradient Iterated Temporal-Difference Learning" (Vincent et al.), https://www.informatik.uni-wuerzburg.de/aktuelles/aktuelle-meldungen/single-ifi/news/caidas-beitrag-erhaelt-auszeichnung-als-herausragender-beitrag-auf-der-rlc-2026/. ICLR/ICML/NeurIPS RL tracks.
- Blogs and code: CleanRL, PureJaxRL, the JaxGCRL and Brax/MJX/Isaac Lab/MuJoCo Playground repos.
- Labs: Google DeepMind/Mila (Castro, Courville, Bellemare alumni), UC Berkeley (Levine, Abbeel), Warsaw/IDEAS (Miłoś, Nauman), KAIST (Choo), Princeton (Eysenbach), Meta FAIR (Fujimoto).
- alphaXiv / arXiv cs.LG with "scaling RL" queries.

## Tripwires
- A model-free value-based agent with fixed hyperparameters that scales smoothly to billions of parameters and matches language-model-like scaling laws across domains. That would end the "RL nets must be small" chapter.
- Plasticity loss solved at the optimiser level (for example an optimiser that makes resets and normalisation tricks unnecessary).
- Off-policy methods displacing PPO as the default for LLM post-training.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "scaling reinforcement learning {year}"
- "deep RL benchmark {year}"
- "RLC best paper {year}"
- "value-based RL scaling {year}"
