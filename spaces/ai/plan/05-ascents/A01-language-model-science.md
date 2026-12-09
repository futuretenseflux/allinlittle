---
id: A01
title: "Language-model science: pretraining, post-training, reasoning"
leaves_after: [U39]
hours: 110
frontier_cards: [fc-llm-architecture, fc-post-training, fc-reasoning, fc-llm-eval, fc-rl-for-llms]
as_of: 2026-12-09
---

## Scope
How large language models are designed, pretrained, post-trained, made to reason at use time, and measured. The reader leaves able to read a current technical report, rerun its central idea on a model under two billion parameters, and judge whether its evaluation supports its claim. Serving speed, kernels and quantisation belong to A13; agent loops and tool environments to A02; reading a model's internals to A03; reward hacking as a safety problem to A04.

## What the trunk already gave you
- **U24–U25**: a transformer, BPE tokenisation, sampling and the KV cache, all built.
- **U26** (*Hide and predict*): next-token pretraining, low-rank adapters, distillation.
- **U34** (*Act and see*): policy gradients, baselines, advantage, clipping. GRPO is a recognition of this.
- **U36**: learning a reward from pairwise comparisons (Bradley–Terry), built.
- **U37** (*Count the cost*): FLOP counting, loss against compute, splitting a budget between size and data.
- **U38**: the pipeline in miniature: instruction tuning (b), preference shaping by policy gradient and DPO (d, b small), verifiable rewards (u), mixtures of experts (m).
- **U39** (*Look ahead*, *Say it exactly*): chain of thought, voting, generate-then-check.
- **U18, U44** (*Measure it*): bootstrap intervals, the critique checklist.

Missing: the parts of a current decoder, policy optimisation as practised on language, and measurement that survives contamination and judges.

## Bridge units

### B1 · Inside a current decoder · 8 h
1. RMSNorm, pre-norm placement and SwiGLU blocks, swapped into the U24 model one at a time (b).
2. Rotary position encoding: derive that the query–key score depends only on relative offset (d); build it (b).
3. Grouped-query attention; KV-cache bytes per token for multi-head, grouped-query and a 3:1 hybrid, counted by hand and checked by script (d, b).
4. Mixture of experts: top-*k* routing, the load-balancing loss, active versus total parameters (d, b).
5. Gated linear attention: a fixed-size state in place of a growing cache, and the exact recall it loses (d, b); hybrids with a few full-attention layers (m).

Exercises
- **E1.** Ablate RoPE against learned absolute positions on the Page, then test on contexts twice the training length. Atoms R4, X2, X4. `cpu-laptop`. Done when: three seeds per arm, a plot of loss by position, and a one-paragraph explanation of the gap.
- **E2.** Replace the MLP with a four-expert top-2 MoE at equal active parameters; log per-expert load with and without the balancing loss. Atoms I2, I5, V1. `colab-free`. Done when: an expert-load histogram shows collapse without the loss and balance with it.

Cards added: RoPE, grouped-query attention, top-*k* mixture of experts, gated linear attention.

### B2 · Optimising a policy over tokens · 9 h
1. Recognition (U34): a language model is a policy whose actions are tokens; a whole answer is one episode with one reward.
2. Group-relative advantage: sample several answers per prompt, subtract the group mean, optionally divide by its spread; derive it as a baseline (d, b).
3. The KL penalty to a reference model, and why it is the same quantity in RLHF, DPO and GRPO (d).
4. Importance ratios at token and at sequence level; asymmetric clipping; how loss is averaged over tokens of unequal-length answers, and the length bias each choice creates (d).
5. Reward over-optimisation: a proxy score rising while the true score falls (u).
6. Distillation on the student's own samples as a dense, per-token alternative to a sparse reward (u).

Exercises
- **E1.** Implement GRPO in about 150 lines on the U25 model for the Sum, rewarding exact answers; compare against REINFORCE with a learned baseline. Atoms I1, I5, X1. `colab-free`. Done when: accuracy and mean answer length are plotted against steps for both, three seeds each.
- **E2.** Derive the length bias of per-sequence loss averaging and confirm it by planting a reward that ignores length. Atoms D3, G4. `cpu-laptop`. Done when: the predicted direction of drift matches the run.

Cards added: GRPO, KL-regularised policy optimisation, on-policy distillation.

### B3 · Measuring language models · 7 h
1. The unbiased pass@*k* estimator from *n* samples (d, b), and why pass@1 and pass@64 can disagree about a training method.
2. Contamination: membership probes by continuation, and freshly written controls (b).
3. Judges: position swap, flip rate, Cohen's kappa against raw agreement (d, b).
4. Harness sensitivity: prompt format, answer parsing, few-shot count (u).
5. Comparing test-time methods at equal tokens, not equal samples (d).

Exercises
- **E1.** Measure one small open model on 200 items under four prompt formats with bootstrap intervals. Atoms G4, X4, I6. `colab-free`. Done when: a table shows format effects beside the interval widths.
- **E2.** Swap A/B order for a local judge on 100 answer pairs and report flip rate and kappa. Atoms C2, R2. `colab-free`. Done when: both numbers are reported with a sentence on what raw agreement would have hidden.

Cards added: pass@*k*, LLM-as-judge.

## The ladder (seed, dated)

1. **Attention Is All You Need**, Vaswani, 2017, NeurIPS, arXiv 1706.03762, https://arxiv.org/abs/1706.03762. *Moved* (from recurrent sequence models): Shape, recurrence → attention over all positions; Finder, sequential → parallel training. Questions: What does the decoder-only descendant drop? Where does cost grow with length? Which choices did later rungs change?
2. **Training Compute-Optimal Large Language Models**, Hoffmann, 2022, NeurIPS, arXiv 2203.15556, https://arxiv.org/abs/2203.15556. *Moved*: Evidence, single runs → fitted loss laws that plan a budget; Given, more tokens per parameter. Questions: What are the three fitting methods and do they agree? What does the law assume about data quality? What breaks when data runs short?
3. **Training language models to follow instructions with human feedback**, Ouyang, 2022, NeurIPS, arXiv 2203.02155, https://arxiv.org/abs/2203.02155. *Moved*: Goal, next-token surprise → a learned reward from human comparisons, held near the pretrained model by KL; Given, demonstrations and rankings. Questions: What does each of the three stages fix? What is the KL term protecting? Which evaluation is human?
4. **Direct Preference Optimization**, Rafailov, 2023, NeurIPS, arXiv 2305.18290, https://arxiv.org/abs/2305.18290. *Moved*: Finder, reward model plus RL → one supervised loss on preference pairs; Goal unchanged. Questions: Which step of the derivation removes the reward model? What does β control? What does DPO lose by being off-policy?
5. **DeepSeekMath**, Shao, 2024, arXiv 2402.03300, https://arxiv.org/abs/2402.03300. *Moved*: Finder, PPO with a value network → group-relative advantages with no critic. Questions: What replaces the value network? What is the memory saving? Where does the KL term sit?
6. **Scaling LLM Test-Time Compute Optimally**, Snell, 2024, arXiv 2408.03314, https://arxiv.org/abs/2408.03314. *Moved*: Finder, work before use → work at use (K-CACHE run the other way); Evidence, compute-matched comparison against a larger model. Questions: When does search beat a bigger model? How is prompt difficulty estimated? What verifier is assumed?
7. **DeepSeek-R1**, DeepSeek-AI (Guo), 2025, arXiv 2501.12948; Nature 2025, https://arxiv.org/abs/2501.12948. *Moved*: Given, human reasoning traces → only an exact checker's verdict on final answers; Finder, long reasoning learned by RL from a base model. Questions: What does R1-Zero do without supervised data, and what goes wrong? Why distil into small models rather than run RL on them? What is the reward?
8. **Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?**, Yue, 2025, NeurIPS 2025, arXiv 2504.13837, https://arxiv.org/abs/2504.13837. *Moved*: Evidence, pass@1 → pass@*k* at large *k*, asking whether RL adds coverage or reweights it. Questions: Where do the base and RL curves cross? What would count as new capability? Which counter-papers (2506.14245, 2610.04158) dispute it, and on what grounds?
9. **The Art of Scaling Reinforcement Learning Compute for LLMs** (ScaleRL), Khatri, 2025, ICLR 2026, arXiv 2510.13786, https://arxiv.org/abs/2510.13786. *Moved*: Evidence, single RL runs → sigmoid compute curves fitted early and extrapolated. Questions: Why a sigmoid and not a power law? Which recipe choices change the ceiling and which only the speed? How far does the extrapolation reach?
10. **DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence**, DeepSeek-AI, 2026, arXiv 2606.19348, https://arxiv.org/abs/2606.19348. *Moved* (from DeepSeek-V3, 2412.19437): Shape, full or compressed attention → compressed sparse attention with a constrained residual stream (mHC). Questions: What is selected, and by what? What does the cache hold? Which claims rest on the authors' own evaluation?

Side rungs: Kimi Linear (2510.26692); s1 (Muennighoff, 2501.19393); DAPO (Yu, 2503.14476); "Reliability without Validity" (Norman, 2606.19544); "The Leaderboard Illusion" (Singh, 2504.20879). Rungs 7–10 are provisional.

## Reproductions
1. **Mini scaling sweep (rung 2).** Train six GPTs of 0.1M–10M parameters on the Page at three token budgets; fit loss against parameters and tokens. `colab-free`. Survives: power-law shape and an interior compute-optimal size. Does not survive: the exponents, too noisy to extrapolate.
2. **GRPO with pass@*k* (rungs 5, 7, 8).** GRPO with LoRA on a 0.5–1.5B instruct model on Countdown or GSM8K (TRL GRPOTrainer or Unsloth), 200 steps; then sample 64 answers per item on 100 held-out items before and after. `colab-free`. Survives: pass@1 rises, answer length and format shift, format gaming appears, and large-*k* coverage may not grow. Does not survive: emergent long reasoning, which needs a stronger base and far more steps.
3. **Self-consistency and budget forcing (rungs 6, 7).** With a 0.5–2B model, sample *N* = 1…32 on 100 GSM8K items; with a small thinking model, cap or extend the trace by appending "Wait" (https://github.com/simplescaling/s1). `colab-free`. Survives: log-linear gains, the pass@*N*–vote gap as the value of a perfect verifier, diminishing and sometimes negative returns to length. Does not survive: the absolute accuracies.

## Extensions
- On reproduction 1, replace the Page with half as much text repeated twice. Predict where the optimal size moves; run; report.
- On reproduction 2, remove the KL term and then the group standard-deviation division, one at a time. Predict which changes length; run; report.
- On reproduction 3, give equal token budgets to voting and to one long chain. Predict which wins at 1B; run; report.

## First projects
- **Sharpening or discovery on a controlled task.** Open because base-model coverage on benchmarks is unknown. Build a synthetic task (the Sum with a hidden carry rule) whose base pass@*k* is known, run GRPO, test whether support expands. Result: curves that do or do not cross, with seeds.
- **Length bias in GRPO variants.** A 2026 analysis (2607.00152) argues the main variants differ in one normalisation term. Run three variants on one small model and task and isolate that term. Result: an ablation table and a length plot.
- **Hybrid attention's recall limit.** Open: where a 3:1 linear-to-full hybrid stops matching full attention on multi-hop recall. Train both at 10–30M parameters on synthetic key–value recall with rising distractor count. Result: the length at which they part, or evidence that they do not at this scale.
- **Harness share of a score.** Open (https://arcprize.org/blog/astra). Measure how much a small model's score moves with format and parsing on three benchmarks. Result: a variance decomposition.
- **Repairing a judge.** Open (2606.19544). Test whether order-averaging and calibration bring a local judge's kappa to human-agreement level on one dataset. Result: kappa before and after, or a clean negative.

## Watch list
Technical reports from DeepSeek, Qwen, Kimi, GLM, Gemma and Olmo; Raschka's architecture gallery; Ai2 and Thinking Machines blogs; Interconnects; TRL, verl and Unsloth releases; Epoch AI, METR, MathArena; arXiv cs.CL and cs.LG; NeurIPS, ICML, ICLR, COLM.

## Regeneration notes
Re-research: rungs 7–10 and side rungs; small open models for the reproductions (LFM3 licence [unverified]); whether GRPO remains the default; the sharpening debate. Tripwires that change bridge units: a non-transformer or majority-linear backbone, or tokenizer-free byte models, becoming the pretraining default (rewrite B1); clear evidence that RL creates abilities outside base-model support (B2 item 5 and project 1); a hack-resistant reward for open-ended tasks (B2); frontier labs moving to latent, unreadable reasoning (rung 6 onward); a durable contamination-proof evaluation paradigm (B3).
