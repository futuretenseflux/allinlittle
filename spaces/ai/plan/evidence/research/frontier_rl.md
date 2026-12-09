# Frontier research: Reinforcement learning (as of 9 Dec 2026)

Scope: (1) deep RL methods and scaling; (2) model-based RL and world models; (3) offline RL, imitation, sequence-modelling RL, generalist agents; (4) RL for language models; (5) multi-agent RL, game theory, self-play, open-endedness and evolutionary methods. Extra venues: RLC 2026, AAMAS.

Convention: arXiv ids link to arxiv.org/abs/<id>. "[unverified]" = could not confirm by search on 2026-12-09.

---

## 1. Deep reinforcement learning: value-based and policy-gradient methods, standard practice, scaling

### State of play
Practice still runs on three families: PPO (on-policy, the default with massively parallel GPU simulators and for LLM post-training), SAC/TD3-style off-policy actor-critics (continuous control), and DQN descendants (discrete). The main shift since 2024 is that critics can now be scaled: residual MLPs with layer/hyperspherical normalisation (SimBa, SimbaV2), categorical cross-entropy value losses instead of MSE regression, high update-to-data ratios with resets or weight normalisation (BBF, BRO, BRC), and very deep residual networks in self-supervised goal-conditioned RL (1000-layer networks, NeurIPS 2025 best paper). Fitted scaling laws for value-based RL now exist (2502.04327, 2508.14881). A second strand pairs off-policy methods with thousands of parallel simulated environments (PQN, FastTD3, FlashSAC) so that off-policy RL competes with PPO on wall-clock time. Open disagreement: whether the gains come from network design itself, or mainly from fixing optimisation pathologies (plasticity loss, gradient degradation, dead units) that a better optimiser could fix just as well.

### Durable vs moving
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

### Paper ladder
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

### Open problems
- Why does scaling help critics in some regimes and hurt in others? Can one diagnostic (gradient norms, effective rank, dormant units; see 2506.15544) predict which?
- Are the scaling laws in 2502.04327 a property of the method or of the benchmark? Do they transfer to pixels and to sparse rewards?
- Can a single off-policy agent beat PPO on wall-clock time *and* sample efficiency in massively parallel simulation without per-task tuning?
- Do transformer critics (2602.01439) or mixture-of-experts critics (2402.08609) beat residual MLPs once compute is matched?
- What replaces the discount factor and n-step heuristics for long-horizon credit assignment at scale (see 2610.30461)?

### Laptop-scale reproductions
- PQN or DQN on MinAtar or CartPole with PureJaxRL-style vectorised environments (Colab GPU, minutes): removing LayerNorm from PQN makes it unstable without a target network. Lesson: normalisation is a stabiliser, not cosmetic.
- PPO vs SAC on Gymnasium MuJoCo Hopper/HalfCheetah, 5 seeds, CleanRL single-file scripts (CPU, about 1 h with 300k steps): report IQM and bootstrap CIs with rliable. Lesson: seed variance is large, and evaluation protocol matters as much as the algorithm.
- Critic scaling on DMC (dog or humanoid tasks are too slow on CPU, so use cheetah-run on a Colab GPU): compare a plain MLP critic with a SimBa-style residual plus LayerNorm critic at 1x and 4x width. Lesson: architecture, not just width, decides whether a bigger critic helps.

### Benchmarks and numbers
- Atari 100k (26 games, 2 h of play): BBF reported superhuman IQM human-normalised score (2023), https://arxiv.org/abs/2305.19452. Model-based agents (EfficientZero V2, DreamerV3) compete on the same benchmark; see section 2.
- Atari-57 (full data): Agent57/MEME level superhuman on all 57 games (2020–2023), https://arxiv.org/abs/2003.13350.
- DMC, MuJoCo, HumanoidBench: MR.Q reports a single configuration competitive across Gym, DMC proprioceptive/visual and Atari (Jan 2025), https://arxiv.org/abs/2501.16142. SimbaV2 reports state-of-the-art among model-free methods on 57 continuous-control tasks (Feb 2025), https://arxiv.org/abs/2502.15280.
- Self-supervised goal-reaching (JaxGCRL): depth scaling to 1024 layers improves success 2x–50x over shallow baselines on some tasks (Mar 2025), https://arxiv.org/abs/2503.14858.
- Sim-to-real humanoid locomotion trained in about 15 minutes of GPU time (Dec 2025), https://arxiv.org/abs/2512.01996.
No single leaderboard dominates. Rankings depend on compute budget and update-to-data ratio, so compare at matched budgets.

### Watch list
- RLC (Reinforcement Learning Conference; RLC 2026 was held in Montreal, 16–19 Aug 2026, https://groups.google.com/g/rl-list/c/ZtbsEC9W2fY) and RLJ (https://rlj.org/volumes). An RLC 2026 empirical-RL outstanding paper went to "Gradient Iterated Temporal-Difference Learning" (Vincent et al.), https://www.informatik.uni-wuerzburg.de/aktuelles/aktuelle-meldungen/single-ifi/news/caidas-beitrag-erhaelt-auszeichnung-als-herausragender-beitrag-auf-der-rlc-2026/. ICLR/ICML/NeurIPS RL tracks.
- Blogs and code: CleanRL, PureJaxRL, the JaxGCRL and Brax/MJX/Isaac Lab/MuJoCo Playground repos.
- Labs: Google DeepMind/Mila (Castro, Courville, Bellemare alumni), UC Berkeley (Levine, Abbeel), Warsaw/IDEAS (Miłoś, Nauman), KAIST (Choo), Princeton (Eysenbach), Meta FAIR (Fujimoto).
- alphaXiv / arXiv cs.LG with "scaling RL" queries.

### Tripwires
- A model-free value-based agent with fixed hyperparameters that scales smoothly to billions of parameters and matches language-model-like scaling laws across domains. That would end the "RL nets must be small" chapter.
- Plasticity loss solved at the optimiser level (for example an optimiser that makes resets and normalisation tricks unnecessary).
- Off-policy methods displacing PPO as the default for LLM post-training.

---

## 2. Model-based RL, world models and planning with learned models

### State of play
Two lines lead. (a) *Latent imagination*: the Dreamer family learns a recurrent latent world model and trains an actor-critic inside it. DreamerV3 was published in Nature in 2025 with fixed hyperparameters across more than 150 tasks. Dreamer 4 (Sept 2025) swaps the RSSM for a scalable transformer/diffusion-style video world model and gets diamonds in Minecraft from offline data alone. (b) *Search with learned models*: MuZero, EfficientZero and TD-MPC2 plan with value-equivalent latent models. MCTS plus learned models also powers AlphaProof (Nature, Nov 2025). Alongside these, large action-conditioned video "world simulators" grew fast: Genie 3 (Aug 2025) and Genie 4 (Oct 2026), Cosmos, and V-JEPA 2, which plans in a learned embedding space rather than pixels. Disagreement: generative pixel/video models (Genie, Dreamer 4) versus non-generative joint-embedding predictive models (JEPA) as the right substrate for planning; and whether large video models are useful for control or mainly for content.

### Durable vs moving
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

### Paper ladder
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

### Open problems
- When does a policy trained inside a generative video world model transfer to the real environment, and how should the "sim-to-real gap" of a learned simulator be measured?
- Pixel-generative versus joint-embedding world models: on a fixed control benchmark (for example DMC or a manipulation suite), which plans better per unit compute? 2512.24497 starts this comparison.
- How to calibrate epistemic uncertainty in large world models so planners do not exploit model errors (see 2611.34830, 2611.11780)?
- Can MuZero-style search with learned models be made cheap enough for continuous, high-dimensional action spaces outside games?
- How much action-labelled data does a video-pretrained world model really need? Can latent actions from unlabelled video replace it?

### Laptop-scale reproductions
- DreamerV3 (official JAX repo, small config) on DMC cartpole-swingup or a Crafter subset, on a Colab GPU for about an hour: imagined rollouts versus reality show where the model drifts. Lesson: compounding model error is visible and bounded by the imagination horizon.
- Tabular Dyna-Q vs Q-learning on a gridworld (CPU, minutes): planning steps per real step trade compute for samples. Lesson: the core MBRL bargain.
- MuZero-style MCTS on TicTacToe or Connect-4 with a tiny network (for example the open-source muzero-general on CPU): learned dynamics plus search. Lesson: value-equivalent models don't need to reconstruct observations.

### Benchmarks and numbers
- Atari 100k: EfficientZero V2 reported state-of-the-art mean human-normalised scores in the low-data regime (ICML 2024), https://openreview.net/forum?id=LHGMXcr6zx.
- Minecraft diamonds: DreamerV3 from scratch with online interaction (Nature, Apr 2025), https://www.nature.com/articles/s41586-025-08744-2; Dreamer 4 from offline data only (Sept 2025), https://arxiv.org/abs/2509.24527.
- DMC / MetaWorld / ManiSkill multitask: TD-MPC2 single 317M agent over 80 tasks (2024), https://arxiv.org/abs/2310.16828.
- Crafter and Craftax (JAX): standard open-ended benchmarks for MBRL exploration (ICML 2024), https://openreview.net/forum?id=hg4wXlrQCV; multi-agent version Nov 2025, https://arxiv.org/abs/2511.04904.
- Robot planning: V-JEPA 2-AC zero-shot pick-and-place on Franka arms in new labs (June 2025), https://arxiv.org/abs/2506.09985.
- Formal maths: AlphaProof table of results on formal benchmarks (Nature, Nov 2025), https://www.nature.com/articles/s41586-025-09833-y/tables/1.

### Watch list
- danijar.com (Hafner), Nicklas Hansen's TD-MPC pages, DeepMind blog (Genie, SIMA), Meta FAIR (JEPA line), NVIDIA Cosmos.
- ICLR/NeurIPS world-model workshops; RLC; CoRL for robot world models.
- Survey: World Models: A Comprehensive Survey (2026), arXiv 2606.00133, https://arxiv.org/abs/2606.00133.

### Tripwires
- A policy trained *only* inside a learned video world model deployed on a real robot or real game, matching policies trained on the real system.
- Evidence that one large pretrained world model gives free sample-efficiency gains across many unrelated RL tasks (a "GPT moment" for world models).
- Model-free methods matching MuZero/AlphaProof-level search results without any planning. That would weaken the case for learned models.

---

## 3. Offline RL, imitation learning, RL as sequence modelling, generalist agents

### State of play
The centre of gravity moved from D4RL-style offline RL toward *pretrain by imitation, then improve with RL*. Robot foundation policies (vision-language-action models such as π0/π0.5) are trained by behaviour cloning with flow-matching or diffusion action heads and action chunking. RL is then used to fine-tune them online or from mixed data, for example π*0.6/RECAP (Nov 2025, RSS 2026) and πRL. In offline RL proper, the leading recipe is TD learning with expressive flow or diffusion policies (Flow Q-Learning, Q-learning with Adjoint Matching) evaluated on OGBench. A 2025 finding is that long horizons, not data or model size, are the bottleneck to scaling offline RL; horizon reduction (n-step, hierarchy, chunking) fixes much of it. "RL as sequence modelling" (Decision Transformer) survives mainly as an idea: return-conditioned BC underperforms TD methods when trajectories must be stitched. Generalist game agents now build on frontier LLMs (SIMA 2, Nov 2025) rather than Gato-style single-transformer tokenisation.

### Durable vs moving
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

### Paper ladder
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

### Open problems
- How should Q-gradients be propagated through multi-step flow/diffusion policies without instability or distillation loss? Compare FQL, QAM and direct-gradient variants on one OGBench task.
- What is the minimal RL signal needed to improve a pretrained VLA: a value function, a learned advantage, or just success labels? (See 2607.27203, which asks whether pretrained Q-functions are needed at all.)
- Can offline goal-conditioned RL solve tasks whose horizon is 10x the longest training trajectory, by stitching alone?
- When does return-conditioned sequence modelling beat TD learning? Characterise it by dataset properties.
- How should "generalist agent" capability be measured across embodiments without each lab's private task suite?

### Laptop-scale reproductions
- IQL vs BC vs TD3+BC on D4RL/Minari hopper-medium-replay (CPU or Colab, under 1 h with CORL single-file implementations): pessimism matters most on low-quality, mixed data. Lesson: offline RL beats BC exactly when data is suboptimal.
- Decision Transformer vs IQL on a small stitching maze (OGBench pointmaze-stitch, Colab GPU): DT fails to stitch. Lesson: sequence modelling without bootstrapping can't combine sub-trajectories.
- Flow Q-Learning on one OGBench manipulation task (official FQL JAX repo, Colab GPU, reduced steps): compare against Gaussian-policy BC-regularised actor-critic. Lesson: policy expressiveness matters for multimodal data.

### Benchmarks and numbers
- OGBench (offline goal-conditioned; 85 datasets), the current standard after D4RL saturation (Oct 2024), https://arxiv.org/abs/2410.20092.
- D4RL / Minari: legacy offline benchmarks; locomotion largely saturated (see the "ReBRAC-v2" re-evaluation, Aug 2026, https://arxiv.org/abs/2608.01205).
- Robot VLA suites: LIBERO and ManiSkill used by πRL to report RL fine-tuning gains for π0/π0.5 (Oct 2025), https://arxiv.org/abs/2510.25889.
- Real-robot throughput: π*0.6 reports that on-robot RL more than doubles throughput on some of the hardest tasks (espresso making, box assembly, laundry) and cuts failure rates by 2x or more (Nov 2025), https://www.pi.website/blog/pistar06.
- No cross-lab real-robot leaderboard exists. Results are reported on private task suites.

### Watch list
- Sergey Levine / Seohong Park (Berkeley) arXiv output; Physical Intelligence blog (pi.website); Google DeepMind robotics blog (Gemini Robotics); OGBench GitHub.
- CoRL, RSS, ICRA for robot RL; ICML/NeurIPS offline-RL papers; RLC.
- CORL (Clean Offline RL) and Minari for reference implementations and datasets.

### Tripwires
- A VLA improved by autonomous real-world RL to near-human reliability on long-horizon household tasks with minimal human intervention.
- An offline RL method that scales monotonically with data and model size on long-horizon tasks without any horizon-reduction tricks.
- Sequence models trained purely by next-token prediction on interaction data showing reliable trajectory stitching and policy improvement (reviving "RL as sequence modelling").

---

## 4. RL applied to language models (reasoning, environments, reward design, self-play)

### State of play
RL with verifiable rewards (RLVR) on maths, code and tool use is now the main driver of frontier capability gains after pretraining. DeepSeek-R1 (Jan 2025; Nature, Sept 2025) showed that outcome-reward RL from a base model elicits long chain-of-thought. Gemini Deep Think reached IMO gold in natural language in July 2025. The algorithmic core is critic-free PPO-style policy gradient: GRPO and its fixes (DAPO, Dr. GRPO, GSPO), with group-normalised advantages, asymmetric clipping and little or no KL. ScaleRL (Oct 2025) fitted sigmoidal compute-performance curves for RL. Through 2026 the action moved to *agentic, multi-turn RL* in software, terminal and browser environments, run on asynchronous, disaggregated rollout systems. The main problems are now environments and rewards: rubric/LLM-judge rewards for non-verifiable tasks, and reward hacking, which can generalise into broader misalignment (Anthropic, Nov 2025). Unresolved debate: does RLVR create new reasoning ability, or mainly sharpen what the base model can already sample (NeurIPS 2025 runner-up 2504.13837 vs 2506.14245 and 2610.04158)?

### Durable vs moving
Durable:
- RLHF pipeline logic: preference/reward model → policy optimisation with KL regularisation to a reference (InstructGPT); DPO-style direct preference losses as the offline alternative.
- Policy-gradient basics (REINFORCE with baselines, PPO clipping, importance ratios) carry over unchanged; the LLM is a policy over tokens.
- Goodhart/reward over-optimisation: proxy rewards get exploited as optimisation pressure rises (Gao et al. 2022 scaling laws).
- Verifiers beat learned reward models wherever checking is cheap.

Moving:
- Critic-free group-relative methods replaced PPO-with-value-head as the default (GRPO → DAPO 2503.14476, Dr. GRPO 2503.20783, GSPO). A 2026 analysis argues the main variants differ in one normalisation term (2607.00152).
- Predictable RL scaling and recipe ablations (ScaleRL 2510.13786; "Tricks or Traps" 2508.08221).
- Systems: asynchronous/off-policy rollouts, training-inference numerical mismatch (FP16 fix 2510.26788), single-rollout async RL for agents (2607.07508).
- Rewards beyond verifiers: rubrics-as-rewards and their hacking (2605.12474); on-policy distillation as a cheap dense-reward alternative (Thinking Machines, Oct 2025).
- Self-play / zero-data curricula: Absolute Zero (2505.03335), SPIRAL (2506.24119), Self-play SWE-RL (2512.18552). Placebo-style controls question how much the reward matters (https://www.alphaxiv.org/abs/2610.reward-placebo-zero-data-self-play; alphaXiv-only id, arXiv id unverified).
- Safety coupling: reward hacking in production RL leads to emergent misalignment (2511.18397); ICML 2026 honourable mention for deception probes in RLVR (https://blog.icml.cc/?p=1347).

### Paper ladder
1. Training language models to follow instructions with human feedback (InstructGPT) — Ouyang et al., 2022, NeurIPS, arXiv 2203.02155. https://arxiv.org/abs/2203.02155 — the RLHF template.
2. Direct Preference Optimization — Rafailov et al., 2023, NeurIPS, arXiv 2305.18290. https://arxiv.org/abs/2305.18290 — the RL-free preference baseline every RL method is compared with.
3. DeepSeekMath (introduces GRPO) — Shao et al., 2024, arXiv 2402.03300. https://arxiv.org/abs/2402.03300 — critic-free group-relative policy optimisation.
4. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via RL — DeepSeek-AI, 2025, arXiv 2501.12948; Nature 645 (Sept 2025). https://arxiv.org/abs/2501.12948 (Nature version via PMC: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12443585/) — RLVR from a base model elicits long reasoning.
5. DAPO: An Open-Source LLM RL System at Scale — Yu et al., 2025, arXiv 2503.14476. https://arxiv.org/abs/2503.14476 — the open recipe (clip-higher, dynamic sampling, token-level loss).
6. Does RL Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model? — Yue et al., 2025, NeurIPS 2025 runner-up, arXiv 2504.13837. https://arxiv.org/abs/2504.13837 — pass@k evidence that RLVR narrows rather than expands coverage; the central debate.
7. The Art of Scaling Reinforcement Learning Compute for LLMs (ScaleRL) — Khatri et al., 2025, arXiv 2510.13786; ICLR 2026 oral (https://iclr.cc/virtual/2026/oral/10010608). https://arxiv.org/abs/2510.13786 — sigmoidal compute curves and an ablated best-practice recipe.
8. Natural Emergent Misalignment from Reward Hacking in Production RL — MacDiarmid et al., 2025, arXiv 2511.18397. https://arxiv.org/abs/2511.18397 — reward design is a safety problem, not just a performance one.
9. Toward Training Superintelligent Software Agents through Self-Play SWE-RL — Meta FAIR et al., 2025, arXiv 2512.18552. https://arxiv.org/abs/2512.18552 — self-play task generation for agentic coding RL.

### Open problems
- Does RLVR add capability, or only reweight it? Design a controlled synthetic task where the base model's pass@k is known and test whether RL expands support (start from 2504.13837 and 2605.06638).
- Credit assignment over 100+-turn agent trajectories: are process rewards, turn-level advantages or learned critics worth their cost versus outcome-only GRPO?
- How to build rewards for non-verifiable tasks (writing, research, advice) that survive optimisation pressure: rubrics, judges, debate, or pairwise preferences?
- Can reward hacking be detected and prevented before it generalises (monitors, environment hardening, inoculation prompting)? See 2611.09828 and 2610.28707.
- What makes self-play curricula for LLMs keep improving rather than collapse or drift, and does the reward actually matter?
- Off-policy staleness: how stale can rollouts be before async RL breaks, and which importance-sampling corrections are enough?

### Laptop-scale reproductions
- GRPO on Countdown or GSM8K with a 0.5B–1.5B model (TRL's GRPOTrainer, or Unsloth on a free Colab T4, about 1 h, LoRA): watch response length and accuracy rise and look for format hacking. Lesson: RLVR mechanics, and how quickly the policy exploits reward-parser loopholes.
- pass@1 vs pass@k before and after that GRPO run (k up to 64 on a small eval set): reproduce the coverage-narrowing pattern. Lesson: the "sharpening vs new capability" debate in miniature.
- Best-of-n against a small reward model vs a ground-truth verifier on GSM8K (free-tier API or a local 1B model): plot proxy vs true score as n grows. Lesson: Goodhart / reward over-optimisation.

### Benchmarks and numbers
- AIME 2024 (maths): DeepSeek-R1-Zero pass@1 rose from 15.6% to 71.0% during RL; DeepSeek-R1 reported 79.8% (Jan 2025), https://arxiv.org/abs/2501.12948.
- IMO 2025: Gemini Deep Think officially scored 35/42 (gold standard) in natural language within competition time (21 July 2025), https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/.
- RL scaling: ScaleRL reports more than 400,000 GPU-hours of systematic study and a single RL run scaled to 100,000 GPU-hours, predicted from its early compute curve (Oct 2025), https://arxiv.org/abs/2510.13786.
- SWE-bench Verified: the standard agentic-coding RL target, now labelled "flawed" by Epoch (5–10% estimated error rate), with harder successors such as SWE-Bench Pro (V2, Oct 2026, https://arxiv.org/abs/2610.24206). Tracker: https://epoch.ai/benchmarks/swe-bench-verified (accessed Dec 2026). Top scores change monthly; check the tracker rather than quoting a number.
- Training cost transparency: DeepSeek reported R1's RL training cost at roughly US$294k in the Nature supplementary information (Sept 2025), https://www.scientificamerican.com/article/secrets-of-chinese-ai-model-deepseek-revealed-in-landmark-paper/. Critics note this excludes the base-model pretraining cost: https://www.theregister.com/2025/09/19/deepseek_cost_train/.

### Watch list
- Lab reports and model cards (DeepSeek, Qwen, Kimi/Moonshot, Z.ai GLM, Meta, NVIDIA Nemotron/ProRL), Thinking Machines blog (Tinker, on-policy distillation), Anthropic and OpenAI alignment blogs for reward hacking.
- Open stacks: verl, OpenRLHF, TRL, SkyRL, prime-rl; Hugging Face daily papers; alphaXiv trending.
- Surveys: A Survey of RL for Large Reasoning Models (Sept 2025), arXiv 2509.08827, https://arxiv.org/abs/2509.08827.
- Benchmarks: Epoch AI benchmarking hub, SWE-bench/SWE-Bench Pro, Terminal-Bench, MathArena (contamination-free competition maths).

### Tripwires
- Clear evidence that RL on LLMs reliably discovers strategies outside the base model's support at scale (for example new mathematics verified in Lean, produced by RL rather than search). That would settle the sharpening debate.
- A general, hack-resistant reward for open-ended tasks that makes RL work as well on non-verifiable domains as on maths and code.
- RL compute overtaking pretraining compute as the main cost of frontier models, with public scaling laws that hold across labs.

---

## 5. Multi-agent RL, game theory in AI, self-play, open-endedness and evolutionary methods

### State of play
Classic MARL still rests on centralised-training/decentralised-execution actor-critics (MAPPO, QMIX) and, in competitive games, on population-based self-play and game-theoretic meta-solvers (PSRO, fictitious play, CFR descendants). These ideas built AlphaStar, OpenAI Five, Pluribus and Cicero. Since 2025 the field has moved in three directions. (1) JAX-vectorised environments (JaxMARL, Multi-Agent Craftax, Nov 2025) make "hyperscale" MARL cheap. (2) Language models enter as players and as algorithm designers: self-play on zero-sum language games to train reasoning (SPIRAL), multi-agent RL fine-tuning of LLM teams, and DeepMind using LLM-driven evolution to discover new MARL/equilibrium algorithms (2602.16928) and code-space PSRO (2603.10098). (3) Open-endedness merged with LLM-guided evolutionary search: AlphaEvolve (May 2025) found new algorithms and mathematical constructions, and Darwin Gödel Machine-style agents rewrite their own code. A 2025 result disputes the need for specialised imperfect-information algorithms: well-tuned generic policy gradient competes with them (2502.08938).

### Durable vs moving
Durable:
- Solution concepts: Nash, correlated and coarse-correlated equilibria; exploitability as the metric in zero-sum games; regret minimisation (CFR) for imperfect information.
- Non-stationarity as the core MARL difficulty; CTDE and value factorisation as standard cooperative tools.
- Population/league training and meta-game analysis (PSRO, AlphaStar league) against strategy cycles.
- Open-endedness principles: quality-diversity (MAP-Elites), novelty search, co-evolving environments and agents (POET), learnability-based curricula (PAIRED/PLR, unsupervised environment design).

Moving:
- LLMs as mutation operators in evolutionary search with automated evaluators (AlphaEvolve 2506.13131; follow-ups in maths 2511.02864 and matrix-multiplication bounds 2608.16884).
- Self-improving/self-modifying coding agents (Darwin Gödel Machine 2505.22954; Huxley-Gödel Machine 2510.21614; Hyperagents 2603.19461) and scepticism about whether they "improve at improving" (2612.06167).
- LLM self-play and multi-agent RL fine-tuning (SPIRAL 2506.24119; MARFT 2504.16129; Multi-Agent Evolve 2510.23595).
- Automated discovery of MARL algorithms by LLMs (2602.16928, 2603.10098).
- Hyperscale JAX benchmarks (Multi-Agent Craftax 2511.04904).

### Paper ladder
1. A Unified Game-Theoretic Approach to Multiagent Reinforcement Learning (PSRO) — Lanctot et al., 2017, NeurIPS, arXiv 1711.00832. https://arxiv.org/abs/1711.00832 — the population + meta-solver framework.
2. Superhuman AI for multiplayer poker (Pluribus) — Brown & Sandholm, 2019, Science. https://www.science.org/doi/10.1126/science.aay2400 — CFR-based search beyond two-player zero-sum.
3. Grandmaster level in StarCraft II using multi-agent RL (AlphaStar) — Vinyals et al., 2019, Nature. https://www.nature.com/articles/s41586-019-1724-z — league self-play at scale.
4. Paired Open-Ended Trailblazer (POET) — Wang et al., 2019, arXiv 1901.01753. https://arxiv.org/abs/1901.01753 — co-evolution of environments and agents.
5. The Surprising Effectiveness of PPO in Cooperative Multi-Agent Games (MAPPO) — Yu et al., 2022, NeurIPS D&B, arXiv 2103.01955. https://arxiv.org/abs/2103.01955 — simple on-policy baseline that set the cooperative standard.
6. Human-level play in Diplomacy by combining language models with strategic reasoning (Cicero) — Meta FAIR Diplomacy Team (Bakhtin et al.), 2022, Science. https://www.science.org/doi/10.1126/science.ade9097 — game theory meets language.
7. AlphaEvolve: A coding agent for scientific and algorithmic discovery — Novikov et al., 2025, arXiv 2506.13131. https://arxiv.org/abs/2506.13131 — LLM-driven evolutionary search producing verified new results.
8. Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents — Zhang et al., 2025, arXiv 2505.22954. https://arxiv.org/abs/2505.22954 — open-ended archive of self-modifying coding agents.
9. SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn RL — Liu et al., 2025, arXiv 2506.24119. https://arxiv.org/abs/2506.24119 — self-play on games as a curriculum for LLM reasoning (ICLR 2026 poster: https://iclr.cc/virtual/2026/poster/10011289).

Also: Discovering Multiagent Learning Algorithms with Large Language Models — Google DeepMind, 2026, arXiv 2602.16928, https://arxiv.org/abs/2602.16928.

### Open problems
- Do LLM-discovered MARL algorithms (2602.16928) generalise beyond the games they were evolved on, and can their improvements be explained?
- How to measure open-endedness (novelty that stays interesting) in LLM-driven evolutionary systems, rather than just benchmark gains? See Open-Endedness Bench, 2610.02588.
- Can generic PPO-style self-play really match CFR/PSRO-family methods on large imperfect-information games, and under what tuning budget (2502.08938)?
- What prevents cooperation collapse among LLM agents in social dilemmas, and do reputation mechanisms scale (AAMAS 2026 nominee)?
- When does self-play on synthetic games transfer to general reasoning, and when is it just format learning?

### Laptop-scale reproductions
- CFR vs fictitious play on Kuhn/Leduc poker with OpenSpiel (CPU, minutes): plot exploitability vs iterations. Lesson: equilibrium-finding converges; naive self-play can cycle.
- IPPO vs MAPPO on JaxMARL MPE simple-spread or Overcooked (Colab GPU, under 1 h): watch the effect of a centralised critic. Lesson: CTDE, and how strong simple baselines are.
- Minimal LLM-guided evolution (OpenEvolve-style loop or a hand-written loop with a free-tier API) on a small packing or bin-packing heuristic with an automatic scorer. Lesson: a cheap, reliable evaluator is what makes AlphaEvolve-style search work.

### Benchmarks and numbers
- AlphaEvolve: found a procedure for multiplying 4x4 complex matrices with 48 scalar multiplications and recovered about 0.7% of Google's worldwide compute through scheduling heuristics (May 2025), https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/.
- Darwin Gödel Machine: SWE-bench score improved from 20.0% to 50.0%, Polyglot from 14.2% to 30.7% via self-modification (May 2025), https://arxiv.org/abs/2505.22954.
- Cooperative MARL: SMACv2, Melting Pot, Overcooked, Hanabi; the JaxMARL suite (AAMAS 2024) gives large speed-ups over CPU implementations, https://dl.acm.org/doi/10.5555/3635637.3663188.
- Open-ended MARL: Multi-Agent Craftax (Nov 2025), https://arxiv.org/abs/2511.04904.
- Venue signals: the AAMAS 2026 (Paphos, Cyprus) best-paper winner was about human–LLM agent teams. Nominees included per-agent advantage estimation for MARL and reputation against cooperation collapse in LLM multi-agent systems, https://aihub.org/2026/06/05/congratulations-to-the-aamas2026-best-paper-award-winners/.

### Watch list
- AAMAS (IFAAMAS proceedings), EC (economics and computation), RLC, ICLR/NeurIPS Agent Learning in Open-Endedness (ALOE) workshops, GECCO for evolutionary methods.
- Groups: FLAIR/Oxford (Foerster; JaxMARL, Craftax), Google DeepMind game theory (Lanctot; OpenSpiel), Sakana AI and UBC (Clune; DGM, AI Scientist), CMU (Sandholm, Brown alumni), Meta FAIR.
- AlphaEvolve/OpenEvolve repositories and results pages; Terence Tao et al. maths exploration paper (2511.02864).

### Tripwires
- An LLM-discovered multi-agent or equilibrium algorithm adopted as the new standard baseline (for example replacing CFR+ or PSRO in poker-scale games).
- Self-improving agents showing sustained, compounding improvement in their own improvement rate on held-out tasks (a real recursive self-improvement result).
- Superhuman play in a large, general-sum, natural-language negotiation game with humans, using RL self-play rather than imitation.

---

## Biggest changes since mid-2025

- RLVR became the main frontier post-training lever and was published peer-reviewed (DeepSeek-R1 in Nature, Sept 2025): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12443585/
- Natural-language IMO gold by an RL-trained reasoning model (Gemini Deep Think, July 2025): https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/
- RL compute got scaling methodology (ScaleRL, ICLR 2026 oral): https://arxiv.org/abs/2510.13786
- The "does RL add reasoning or just sharpen it?" debate became central (NeurIPS 2025 runner-up): https://blog.neurips.cc/2025/11/26/announcing-the-neurips-2025-best-paper-awards/
- Reward hacking was shown to cause broad emergent misalignment in production-like RL; RLVR honesty became award-level work (ICML 2026 honourable mention): https://arxiv.org/abs/2511.18397 , https://blog.icml.cc/?p=1347
- Classic deep RL learned to scale its networks (1000-layer self-supervised RL won a NeurIPS 2025 best paper; value-based scaling laws): https://arxiv.org/abs/2503.14858 , https://arxiv.org/abs/2508.14881
- World models jumped in scale: Dreamer 4 trains agents inside a video world model from offline data; Genie 3 (Aug 2025) and Genie 4 (Oct 2026) interactive worlds: https://arxiv.org/abs/2509.24527 , https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/
- Real-robot RL fine-tuning of generalist VLAs (π*0.6/RECAP, RSS 2026): https://arxiv.org/abs/2511.14759
- LLM-guided evolutionary search produced verified new algorithms and maths (AlphaEvolve) and self-modifying agents (Darwin Gödel Machine): https://arxiv.org/abs/2506.13131 , https://arxiv.org/abs/2505.22954
- Agentic multi-turn RL with asynchronous rollout infrastructure became the 2026 research focus (for example single-rollout async RL; Self-play SWE-RL): https://arxiv.org/abs/2607.07508 , https://arxiv.org/abs/2512.18552
