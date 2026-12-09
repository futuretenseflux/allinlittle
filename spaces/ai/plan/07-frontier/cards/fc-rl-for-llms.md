---
id: fc-rl-for-llms
title: RL applied to language models
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U38
feeds_ascents:
- A01
- A04
- A05
source: evidence/research/frontier_rl.md
---

# RL applied to language models

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
RL with verifiable rewards (RLVR) on maths, code and tool use is now the main driver of frontier capability gains after pretraining. DeepSeek-R1 (Jan 2025; Nature, Sept 2025) showed that outcome-reward RL from a base model elicits long chain-of-thought. Gemini Deep Think reached IMO gold in natural language in July 2025. The algorithmic core is critic-free PPO-style policy gradient: GRPO and its fixes (DAPO, Dr. GRPO, GSPO), with group-normalised advantages, asymmetric clipping and little or no KL. ScaleRL (Oct 2025) fitted sigmoidal compute-performance curves for RL. Through 2026 the action moved to *agentic, multi-turn RL* in software, terminal and browser environments, run on asynchronous, disaggregated rollout systems. The main problems are now environments and rewards: rubric/LLM-judge rewards for non-verifiable tasks, and reward hacking, which can generalise into broader misalignment (Anthropic, Nov 2025). Unresolved debate: does RLVR create new reasoning ability, or mainly sharpen what the base model can already sample (NeurIPS 2025 runner-up 2504.13837 vs 2506.14245 and 2610.04158)?

## Durable vs moving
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

## Paper ladder
1. Training language models to follow instructions with human feedback (InstructGPT) — Ouyang et al., 2022, NeurIPS, arXiv 2203.02155. https://arxiv.org/abs/2203.02155 — the RLHF template.
2. Direct Preference Optimization — Rafailov et al., 2023, NeurIPS, arXiv 2305.18290. https://arxiv.org/abs/2305.18290 — the RL-free preference baseline every RL method is compared with.
3. DeepSeekMath (introduces GRPO) — Shao et al., 2024, arXiv 2402.03300. https://arxiv.org/abs/2402.03300 — critic-free group-relative policy optimisation.
4. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via RL — DeepSeek-AI, 2025, arXiv 2501.12948; Nature 645 (Sept 2025). https://arxiv.org/abs/2501.12948 (Nature version via PMC: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12443585/) — RLVR from a base model elicits long reasoning.
5. DAPO: An Open-Source LLM RL System at Scale — Yu et al., 2025, arXiv 2503.14476. https://arxiv.org/abs/2503.14476 — the open recipe (clip-higher, dynamic sampling, token-level loss).
6. Does RL Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model? — Yue et al., 2025, NeurIPS 2025 runner-up, arXiv 2504.13837. https://arxiv.org/abs/2504.13837 — pass@k evidence that RLVR narrows rather than expands coverage; the central debate.
7. The Art of Scaling Reinforcement Learning Compute for LLMs (ScaleRL) — Khatri et al., 2025, arXiv 2510.13786; ICLR 2026 oral (https://iclr.cc/virtual/2026/oral/10010608). https://arxiv.org/abs/2510.13786 — sigmoidal compute curves and an ablated best-practice recipe.
8. Natural Emergent Misalignment from Reward Hacking in Production RL — MacDiarmid et al., 2025, arXiv 2511.18397. https://arxiv.org/abs/2511.18397 — reward design is a safety problem, not just a performance one.
9. Toward Training Superintelligent Software Agents through Self-Play SWE-RL — Meta FAIR et al., 2025, arXiv 2512.18552. https://arxiv.org/abs/2512.18552 — self-play task generation for agentic coding RL.

## Open problems
- Does RLVR add capability, or only reweight it? Design a controlled synthetic task where the base model's pass@k is known and test whether RL expands support (start from 2504.13837 and 2605.06638).
- Credit assignment over 100+-turn agent trajectories: are process rewards, turn-level advantages or learned critics worth their cost versus outcome-only GRPO?
- How to build rewards for non-verifiable tasks (writing, research, advice) that survive optimisation pressure: rubrics, judges, debate, or pairwise preferences?
- Can reward hacking be detected and prevented before it generalises (monitors, environment hardening, inoculation prompting)? See 2611.09828 and 2610.28707.
- What makes self-play curricula for LLMs keep improving rather than collapse or drift, and does the reward actually matter?
- Off-policy staleness: how stale can rollouts be before async RL breaks, and which importance-sampling corrections are enough?

## Laptop-scale reproductions
- GRPO on Countdown or GSM8K with a 0.5B–1.5B model (TRL's GRPOTrainer, or Unsloth on a free Colab T4, about 1 h, LoRA): watch response length and accuracy rise and look for format hacking. Lesson: RLVR mechanics, and how quickly the policy exploits reward-parser loopholes.
- pass@1 vs pass@k before and after that GRPO run (k up to 64 on a small eval set): reproduce the coverage-narrowing pattern. Lesson: the "sharpening vs new capability" debate in miniature.
- Best-of-n against a small reward model vs a ground-truth verifier on GSM8K (free-tier API or a local 1B model): plot proxy vs true score as n grows. Lesson: Goodhart / reward over-optimisation.

## Benchmarks and numbers
- AIME 2024 (maths): DeepSeek-R1-Zero pass@1 rose from 15.6% to 71.0% during RL; DeepSeek-R1 reported 79.8% (Jan 2025), https://arxiv.org/abs/2501.12948.
- IMO 2025: Gemini Deep Think officially scored 35/42 (gold standard) in natural language within competition time (21 July 2025), https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/.
- RL scaling: ScaleRL reports more than 400,000 GPU-hours of systematic study and a single RL run scaled to 100,000 GPU-hours, predicted from its early compute curve (Oct 2025), https://arxiv.org/abs/2510.13786.
- SWE-bench Verified: the standard agentic-coding RL target, now labelled "flawed" by Epoch (5–10% estimated error rate), with harder successors such as SWE-Bench Pro (V2, Oct 2026, https://arxiv.org/abs/2610.24206). Tracker: https://epoch.ai/benchmarks/swe-bench-verified (accessed Dec 2026). Top scores change monthly; check the tracker rather than quoting a number.
- Training cost transparency: DeepSeek reported R1's RL training cost at roughly US$294k in the Nature supplementary information (Sept 2025), https://www.scientificamerican.com/article/secrets-of-chinese-ai-model-deepseek-revealed-in-landmark-paper/. Critics note this excludes the base-model pretraining cost: https://www.theregister.com/2025/09/19/deepseek_cost_train/.

## Watch list
- Lab reports and model cards (DeepSeek, Qwen, Kimi/Moonshot, Z.ai GLM, Meta, NVIDIA Nemotron/ProRL), Thinking Machines blog (Tinker, on-policy distillation), Anthropic and OpenAI alignment blogs for reward hacking.
- Open stacks: verl, OpenRLHF, TRL, SkyRL, prime-rl; Hugging Face daily papers; alphaXiv trending.
- Surveys: A Survey of RL for Large Reasoning Models (Sept 2025), arXiv 2509.08827, https://arxiv.org/abs/2509.08827.
- Benchmarks: Epoch AI benchmarking hub, SWE-bench/SWE-Bench Pro, Terminal-Bench, MathArena (contamination-free competition maths).

## Tripwires
- Clear evidence that RL on LLMs reliably discovers strategies outside the base model's support at scale (for example new mathematics verified in Lean, produced by RL rather than search). That would settle the sharpening debate.
- A general, hack-resistant reward for open-ended tasks that makes RL work as well on non-verifiable domains as on maths and code.
- RL compute overtaking pretraining compute as the main cost of frontier models, with public scaling laws that hold across labs.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "reinforcement learning verifiable rewards LLM {year}"
- "RL environments for LLM {year}"
- "reward hacking language model {year}"
- "agentic RL fine-tuning {year}"
