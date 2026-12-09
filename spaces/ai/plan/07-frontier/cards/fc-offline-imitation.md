---
id: fc-offline-imitation
title: Offline RL, imitation and generalist agents
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units: []
feeds_ascents:
- A05
- A08
source: evidence/research/frontier_rl.md
---

# Offline RL, imitation and generalist agents

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
The centre of gravity moved from D4RL-style offline RL toward *pretrain by imitation, then improve with RL*. Robot foundation policies (vision-language-action models such as π0/π0.5) are trained by behaviour cloning with flow-matching or diffusion action heads and action chunking. RL is then used to fine-tune them online or from mixed data, for example π*0.6/RECAP (Nov 2025, RSS 2026) and πRL. In offline RL proper, the leading recipe is TD learning with expressive flow or diffusion policies (Flow Q-Learning, Q-learning with Adjoint Matching) evaluated on OGBench. A 2025 finding is that long horizons, not data or model size, are the bottleneck to scaling offline RL; horizon reduction (n-step, hierarchy, chunking) fixes much of it. "RL as sequence modelling" (Decision Transformer) survives mainly as an idea: return-conditioned BC underperforms TD methods when trajectories must be stitched. Generalist game agents now build on frontier LLMs (SIMA 2, Nov 2025) rather than Gato-style single-transformer tokenisation.

## Durable vs moving
Durable:
- Distribution shift and out-of-distribution action overestimation as the central offline-RL problem; pessimism/behaviour regularisation (CQL, IQL, TD3+BC) as the answer family.
- Covariate shift and compounding error in imitation (DAgger argument).
- Offline-to-online fine-tuning and reward-free pretraining (goal-conditioned, successor features) as the bridge to online RL.
- Advantage-weighted/filtered BC as the simplest strong baseline.

Moving:
- Expressive generative policies (flow matching, diffusion) plus action chunking now standard; how to backpropagate Q-gradients through them is the active question (FQL 2502.02538, QAM 2601.14234).
- Horizon, not data, as the scaling bottleneck (2506.04168).
- RL fine-tuning of VLAs: on-robot RL with advantage conditioning (π*0.6, 2511.14759), simulator-based PPO/GRPO for flow VLAs (πRL, 2510.25889), and very cheap variants (single-layer updates, 2611.37735).
- Generalist agents rebuilt on LLM/VLM backbones with self-improvement loops (SIMA 2, 2512.04797).

## Paper ladder
1. A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning (DAgger) — Ross et al., 2011, AISTATS, arXiv 1011.0686. https://arxiv.org/abs/1011.0686 — why naive BC compounds errors.
2. Conservative Q-Learning for Offline RL — Kumar et al., 2020, NeurIPS, arXiv 2006.04779. https://arxiv.org/abs/2006.04779 — pessimism as the canonical offline-RL fix.
3. Decision Transformer: RL via Sequence Modeling — Chen et al., 2021, NeurIPS, arXiv 2106.01345. https://arxiv.org/abs/2106.01345 — return-conditioned sequence modelling; the baseline later shown weak at stitching.
4. Offline RL with Implicit Q-Learning — Kostrikov et al., 2022, ICLR, arXiv 2110.06169. https://arxiv.org/abs/2110.06169 — in-sample expectile learning; still a default baseline.
5. A Generalist Agent (Gato) — Reed et al., 2022, TMLR, arXiv 2205.06175. https://arxiv.org/abs/2205.06175 — one tokenised transformer for 600+ tasks by imitation.
6. π0: A Vision-Language-Action Flow Model for General Robot Control — Black et al., 2024, arXiv 2410.24164. https://arxiv.org/abs/2410.24164 — flow-matching VLA; template for robot foundation policies.
7. Flow Q-Learning — Park et al., 2025, ICML 2025, arXiv 2502.02538. https://arxiv.org/abs/2502.02538 — simple way to do TD learning with an expressive flow policy (one-step distillation).
8. Horizon Reduction Makes RL Scalable — Park et al., 2025, arXiv 2506.04168. https://arxiv.org/abs/2506.04168 — scaling study with very large datasets: horizon is the curse, not data.
9. π*0.6: a VLA That Learns From Experience — Physical Intelligence, 2025, arXiv 2511.14759; RSS 2026. https://arxiv.org/abs/2511.14759 (https://www.roboticsproceedings.org/rss22/p087.html) — RL with advantage-conditioned policies on real robots improves a generalist VLA.

Also: SIMA 2: A Generalist Embodied Agent for Virtual Worlds — Google DeepMind SIMA team, 2025, arXiv 2512.04797, https://arxiv.org/abs/2512.04797.

## Open problems
- How should Q-gradients be propagated through multi-step flow/diffusion policies without instability or distillation loss? Compare FQL, QAM and direct-gradient variants on one OGBench task.
- What is the minimal RL signal needed to improve a pretrained VLA: a value function, a learned advantage, or just success labels? (See 2607.27203, which asks whether pretrained Q-functions are needed at all.)
- Can offline goal-conditioned RL solve tasks whose horizon is 10x the longest training trajectory, by stitching alone?
- When does return-conditioned sequence modelling beat TD learning? Characterise it by dataset properties.
- How should "generalist agent" capability be measured across embodiments without each lab's private task suite?

## Laptop-scale reproductions
- IQL vs BC vs TD3+BC on D4RL/Minari hopper-medium-replay (CPU or Colab, under 1 h with CORL single-file implementations): pessimism matters most on low-quality, mixed data. Lesson: offline RL beats BC exactly when data is suboptimal.
- Decision Transformer vs IQL on a small stitching maze (OGBench pointmaze-stitch, Colab GPU): DT fails to stitch. Lesson: sequence modelling without bootstrapping can't combine sub-trajectories.
- Flow Q-Learning on one OGBench manipulation task (official FQL JAX repo, Colab GPU, reduced steps): compare against Gaussian-policy BC-regularised actor-critic. Lesson: policy expressiveness matters for multimodal data.

## Benchmarks and numbers
- OGBench (offline goal-conditioned; 85 datasets), the current standard after D4RL saturation (Oct 2024), https://arxiv.org/abs/2410.20092.
- D4RL / Minari: legacy offline benchmarks; locomotion largely saturated (see the "ReBRAC-v2" re-evaluation, Aug 2026, https://arxiv.org/abs/2608.01205).
- Robot VLA suites: LIBERO and ManiSkill used by πRL to report RL fine-tuning gains for π0/π0.5 (Oct 2025), https://arxiv.org/abs/2510.25889.
- Real-robot throughput: π*0.6 reports that on-robot RL more than doubles throughput on some of the hardest tasks (espresso making, box assembly, laundry) and cuts failure rates by 2x or more (Nov 2025), https://www.pi.website/blog/pistar06.
- No cross-lab real-robot leaderboard exists. Results are reported on private task suites.

## Watch list
- Sergey Levine / Seohong Park (Berkeley) arXiv output; Physical Intelligence blog (pi.website); Google DeepMind robotics blog (Gemini Robotics); OGBench GitHub.
- CoRL, RSS, ICRA for robot RL; ICML/NeurIPS offline-RL papers; RLC.
- CORL (Clean Offline RL) and Minari for reference implementations and datasets.

## Tripwires
- A VLA improved by autonomous real-world RL to near-human reliability on long-horizon household tasks with minimal human intervention.
- An offline RL method that scales monotonically with data and model size on long-horizon tasks without any horizon-reduction tricks.
- Sequence models trained purely by next-token prediction on interaction data showing reliable trajectory stitching and policy improvement (reviving "RL as sequence modelling").

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "offline reinforcement learning {year}"
- "imitation learning at scale {year}"
- "generalist agent {year}"
