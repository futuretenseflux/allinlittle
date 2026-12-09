---
id: A05
title: Reinforcement learning, multi-agent learning and games
leaves_after: [U36]
hours: 110
frontier_cards: [fc-deep-rl, fc-model-based-rl, fc-offline-imitation, fc-multi-agent-rl, fc-rl-for-llms]
as_of: 2026-12-09
---

## Scope
Learning to act from reward: value-based and policy-gradient methods at scale, learning with and from models, learning from fixed logs and demonstrations, reinforcement learning applied to language models, and several learners at once in games, including self-play and open-ended search. Its edges: robot-specific imitation and vision–language–action models belong to A08; video world models as generators to A06; the whole language-model pipeline to A01; reward hacking as a safety problem to A04; tool-using agents to A02.

## What the trunk already gave you
- **U31** (K-LOOP): exploration against exploitation, optimism, sampling from beliefs, regret. Not retaught.
- **U32** (K-FOLD): MDPs, Bellman equations, value and policy iteration, the contraction argument.
- **U33**: TD learning, SARSA, Q-learning, DQN with replay and a slow copy built by hand; the divergence of off-policy bootstrapping met at use.
- **U34**: the policy-gradient theorem derived, REINFORCE, baselines, actor–critic and GAE built; PPO's clipped objective and entropy bonuses used; a misspecified reward on the Maze.
- **U35** (K-CACHE, K-SEARCH): Dyna on the Maze, AlphaZero in miniature on noughts and crosses, self-play failure modes.
- **U36**: behaviour cloning and compounding error, DAgger, Decision Transformer small, reward from comparisons, offline learning and multi-agent equilibrium at use only.
- **U12** (K-RIVAL): minimax, MCTS, rock–paper–scissors equilibrium. **U38**: preference optimisation by policy gradient and by DPO, verifiable rewards at use. **U18**: the bootstrap. **U09** (K-TEST): seeds and error bars.

## Bridge units

### B1 · Off-policy control at scale, measured honestly · 8 h
1. The maximum-entropy objective and the soft Bellman backup (d).
2. Soft actor–critic with clipped double-Q on a continuous task (b).
3. Value targets as classes: a categorical value head trained by cross-entropy, read as K-SURPRISE (b).
4. Why bigger critics fail to help: plasticity loss, dormant units, normalisation and resets (u).
5. Evaluating RL: interquartile mean over runs, stratified bootstrap intervals (U18 recognised), performance profiles (b).

Exercises:
- Build SAC on Gymnasium Pendulum, reusing U34's actor–critic code. Atoms I2, I5, X4. `cpu-laptop`. Done when the pendulum is held upright for the second half of the episode in at least two of three seeds.
- On the slippery Maze, compare U33's DQN with a mean-squared critic and with a categorical critic over ten seeds; report IQM with bootstrap intervals. Atoms X1, X4, G4. `cpu-laptop`. Done when the write-up claims nothing the intervals do not support.

Cards added: SAC; categorical value learning.

### B2 · Learning from logs and from learned models · 9 h
1. Why a fixed log breaks Q-learning: the max picks actions the log never tried and nothing corrects them, shown on a two-state example (d).
2. Pessimism two ways: push down values of unseen actions (CQL), or stay in-sample with expectile regression (IQL) (d, b on the Maze).
3. Advantage-weighted behaviour cloning, the baseline to beat (b).
4. Stitching: joining parts of different trajectories needs bootstrapping, which return-conditioned sequence models lack (u, with U36's Decision Transformer).
5. Learned models: error growth over the imagination horizon, ensemble disagreement as a warning, value-equivalent models that predict only reward and value (d for error growth, u).

Exercises:
- Generate Maze logs from random, mixed and expert policies; train BC, advantage-weighted BC, CQL and IQL on each. Atoms I3, X1, X3. `cpu-laptop`. Done when a table shows which method wins on which log, with seeds.
- Learn a Maze model from logged transitions; plot rollout error against horizon and ensemble disagreement against true error. Atoms I5, V1, X3. `cpu-laptop`. Done when the disagreement–error correlation is reported with its interval.

Cards added: CQL; IQL; advantage-weighted BC; ensemble model-based RL.

### B3 · Games beyond two players and zero sum · 9 h
1. Normal-form games; Nash, correlated and coarse correlated equilibria (d).
2. Regret matching, and why the average play of no-regret learners reaches a coarse correlated equilibrium (d; U31's regret recognised).
3. Counterfactual regret minimisation on Kuhn poker, with exploitability as the score (b).
4. Fictitious play and its cycles; populations with a meta-solver (b small).
5. Cooperative learning with a centralised critic and decentralised actors (u).
6. Open-endedness: a quality–diversity archive (MAP-Elites) and curricula of generated environments (b small).

Exercises:
- CFR and fictitious play on Kuhn poker from scratch; plot exploitability against iterations. Atoms I1, D4, X1. `cpu-laptop`. Done when CFR's exploitability falls below that of fictitious play and the plot shows both.
- MAP-Elites over generated Mazes, binned by path length and branching, with a fixed Q-learner's failure rate as quality. Atoms C1, I5, V1. `cpu-laptop`. Done when the archive fills at least half its bins and the hardest Mazes are shown.

Cards added: CFR; fictitious play; PSRO; MAP-Elites; CTDE actor–critic.

## The ladder (seed, dated)
1. **A Unified Game-Theoretic Approach to Multiagent RL (PSRO)** — Lanctot et al., 2017, NeurIPS, arXiv 1711.00832, https://arxiv.org/abs/1711.00832. Moved (from U35 self-play): Given, the latest copy of oneself → a growing population; Finder gains a meta-solver choosing opponents; Evidence, win rate → exploitability. Ask: Why does plain self-play cycle? What would a uniform meta-solver give? Why is exploitability computable in poker but not in StarCraft?
2. **Proximal Policy Optimization Algorithms** — Schulman et al., 2017, arXiv 1707.06347, https://arxiv.org/abs/1707.06347. Moved (from U34 actor–critic): Goal, return → a clipped surrogate that ignores gains from straying far from the data-collecting policy; Finder, several epochs per batch. Ask: What does the clip remove? What breaks as epochs grow? Which implementation choices does the paper leave unstated?
3. **Soft Actor-Critic** — Haarnoja et al., 2018, ICML, arXiv 1801.01290, https://arxiv.org/abs/1801.01290. Moved (from deterministic off-policy actor–critics): Goal adds entropy; Shape, a stochastic policy; Finder reuses replayed data. Ask: What does the temperature trade? Why two critics? Where does replay make SAC cheaper than PPO in samples but not in wall-clock time?
4. **MuZero** — Schrittwieser et al., 2020, Nature, arXiv 1911.08265, https://arxiv.org/abs/1911.08265. Moved (from U35 AlphaZero): Given, the rules → only observations, actions and rewards; Shape, a latent model predicting reward, value and policy, never observations. Ask: What is value equivalence? What does the search lose without true rules? Why no reconstruction loss?
5. **Conservative Q-Learning** — Kumar et al., 2020, NeurIPS, arXiv 2006.04779, https://arxiv.org/abs/2006.04779. Moved (from Q-learning): Given, a fixed log and no interaction; Goal adds a penalty on values of actions outside the log. Ask: What does the penalty bound? When is it too pessimistic? Which baseline must it beat?
6. **Mastering diverse control tasks through world models (DreamerV3)** — Hafner et al., 2025, Nature 640, https://www.nature.com/articles/s41586-025-08744-2 (arXiv 2301.04104). Moved (from Dreamer): Finder unchanged (actor–critic in imagination); Evidence, one fixed hyperparameter set across domains, made possible by robust losses and return normalisation. Ask: Which tricks carry the robustness? What limits imagination length? What would refute the fixed-set claim?
7. **DeepSeek-R1** — DeepSeek-AI, 2025, arXiv 2501.12948; Nature 645, https://arxiv.org/abs/2501.12948. Moved (from U38 RLHF): Given, a learned reward model → an automatic checker of final answers; Finder, critic-free group-relative advantages (GRPO, from DeepSeekMath, arXiv 2402.03300). Ask: Why can the critic go? What did the format reward guard against? What does rising response length show and not show?
8. **Does RL Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?** — Yue et al., 2025, NeurIPS, arXiv 2504.13837, https://arxiv.org/abs/2504.13837. Moved: Evidence only, pass@1 → pass@k at large k against the base model. Ask: Why can pass@1 rise while pass@k falls? What would count as new capability? Which rebuttal (arXiv 2506.14245) is strongest?
9. **1000 Layer Networks for Self-Supervised RL** — Wang et al., 2025, NeurIPS, arXiv 2503.14858, https://arxiv.org/abs/2503.14858. Moved (from shallow contrastive goal-reaching): Shape, depth scaled with residual paths and normalisation; Goal, reach goals with no reward. Ask: Why does depth matter here and not in most RL? What does "new capability" mean in their plots? Is this architecture or optimisation?
10. **SPIRAL** — Liu et al., 2025, arXiv 2506.24119, https://arxiv.org/abs/2506.24119. Moved (from rung 7): Given, fixed checked problems → zero-sum games against itself, so the curriculum grows with the player. Ask: What replaces the verifier? How is transfer to maths measured? What control would separate reasoning from format learning?

## Reproductions
1. **PPO against SAC, evaluated properly** (rungs 2, 3). Pendulum and Hopper at 50,000 steps, five seeds each, CleanRL single-file scripts or the reader's own; IQM and bootstrap intervals. `colab-free`. Survives: seed variance is large and the protocol changes the ranking. Lost: rankings at millions of steps and under massively parallel simulation.
2. **Pessimism on bad logs** (rung 5). B2's Maze logs, then Minari hopper-medium-replay with CORL implementations; CQL and IQL against BC and Decision Transformer. Maze part `cpu-laptop`, Hopper part `colab-free`. Survives: offline RL beats cloning exactly when the data is suboptimal; sequence models without bootstrapping fail to stitch. Lost: long-horizon effects.
3. **Verifiable-reward RL and its coverage** (rungs 7, 8). GRPO with LoRA on Countdown using a 0.5B model and TRL on a free T4; pass@1 and pass@k up to 64 before and after. `colab-free`. Survives: the mechanics, format exploitation, and whether the pass@k curves cross. Lost: long reasoning that emerges only at scale.

## Extensions
1. In reproduction 1, swap SAC's squared-error critic for B1's categorical critic. Predict the change in IQM, run, report.
2. In reproduction 2, sweep the expert fraction of the log from 0 to 100%. Predict where BC overtakes CQL, run, report.
3. In reproduction 3, loosen the answer parser to accept the answer anywhere in the text. Predict how many steps until hacking dominates, run, report.

## First projects
1. **Does RL widen support, on the Sum?** Open because the debate (rung 8) lacks tasks where base coverage is known. Pretrain U25's adder until pass@1 is moderate, then RL with an exact checker. Result: pass@k curves before and after, at several base-model strengths.
2. **Predicting when a bigger critic helps.** Open: no diagnostic yet predicts it (arXiv 2506.15544 proposes some). On MinAtar, track dormant units and effective rank at 1× and 4× width. Result: does any early diagnostic predict the final gap?
3. **Generic self-play against CFR.** Open: arXiv 2502.08938 claims tuned policy gradient competes. On Leduc poker in OpenSpiel, give both equal tuning budgets. Result: exploitability against compute, honestly bounded.
4. **How stale can rollouts be?** Open for asynchronous RL. Delay PPO's behaviour policy by k updates on CartPole and Countdown, with and without importance correction. Result: the staleness at which learning fails.
5. **Horizon, not data.** Open: arXiv 2506.04168 says horizon limits offline RL. On generated Mazes of rising size, vary log size and n-step length. Result: which axis the success rate tracks.

## Watch list
RLC and RLJ (https://rlj.org/volumes); AAMAS; ICLR, ICML and NeurIPS RL tracks; CoRL. Code: CleanRL, PureJaxRL, JaxMARL, OpenSpiel, CORL, OGBench, TRL, verl. Writing: danijar.com, Thinking Machines blog, DeepMind blog. Surveys: arXiv 2509.08827 (RL for reasoning models), arXiv 2606.00133 (world models).

## Regeneration notes
Re-research rungs 6–10 and the open debates: whether verifiable-reward RL sharpens or extends the base model; off-policy versus PPO at scale; pixel versus embedding world models (Dreamer 4, arXiv 2509.24527; V-JEPA 2, arXiv 2506.09985); LLM-guided evolution (AlphaEvolve, arXiv 2506.13131). Tripwires: plasticity loss solved by an optimiser shrinks B1 item 4; off-policy methods displacing PPO in language-model post-training adds a B1 item; sequence models that stitch reliably rewrite B2 item 4; an LLM-discovered equilibrium algorithm replacing CFR or PSRO as the standard baseline changes B3. The zero-data self-play placebo study is on alphaXiv only and its arXiv id is [unverified]; do not cite it until confirmed.
