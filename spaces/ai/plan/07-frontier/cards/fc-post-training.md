---
id: fc-post-training
title: Post-training of language models
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U38
feeds_ascents:
- A01
source: evidence/research/frontier_llm_core.md
---

# Post-training of language models

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
The standard open recipe is a multi-stage pipeline (https://arxiv.org/abs/2512.13961):
- supervised fine-tuning on curated and largely synthetic data, including long reasoning traces;
- then preference optimisation, usually DPO or a variant;
- then reinforcement learning with verifiable rewards (RLVR), which uses programmatic checkers for maths, code and instructions.

GRPO, which needs no critic, and its fixes dominate RL for LLMs. Examples are DAPO (https://arxiv.org/abs/2503.14476) and GSPO, which uses sequence-level ratios to stabilise MoE training (https://arxiv.org/abs/2507.18071).

Distillation from stronger models is the cheapest lever. On-policy distillation, where the teacher scores the student's own samples token by token, is reported to match RL at a small fraction of the compute (https://www.thinkingmachines.ai/blog/on-policy-distillation/).

RLHF with learned reward models persists for chat style and safety. Agentic RL in tool and coding environments is the growth area (https://arxiv.org/abs/2509.02547).

The field disagrees on what RL adds. Some argue RL mainly reweights strategies the base model already has, and shrinks pass@k at large k (https://arxiv.org/abs/2504.13837, https://arxiv.org/abs/2610.04158). Others show RL compute scaling predictably with sigmoid-shaped curves (https://arxiv.org/abs/2510.13786).

## Durable vs moving
Durable:
- The SFT, then preference, then RL staging (InstructGPT lineage).
- Data quality and diversity in SFT matter more than quantity.
- KL-regularised policy optimisation against a reference model.
- Preference learning from pairwise comparisons (Bradley-Terry). DPO's closed-form reparameterisation.
- Reward hacking and over-optimisation as the central failure mode.
- Distillation as the way capabilities reach small models.

Moving (last 18 months):
- RLVR at scale, with GRPO as default (https://arxiv.org/abs/2501.12948).
- Many GRPO fixes: clip-higher, dynamic sampling and token-level loss in DAPO; sequence-level importance ratios in GSPO.
- Predictive RL-compute scaling curves (https://arxiv.org/abs/2510.13786).
- On-policy distillation as a cheap alternative to RL (https://www.thinkingmachines.ai/blog/on-policy-distillation/).
- RL beyond maths to code, chat and instruction following (Olmo 3, https://arxiv.org/abs/2512.13961).
- Agentic and multi-turn RL environments (https://arxiv.org/abs/2509.02547).
- A unifying framing of post-training as off-policy vs on-policy learning (https://arxiv.org/abs/2604.07941).

## Paper ladder
1. "Training language models to follow instructions with human feedback" (InstructGPT), Ouyang et al., 2022, NeurIPS, https://arxiv.org/abs/2203.02155. The canonical RLHF pipeline.
2. "Direct Preference Optimization: Your Language Model is Secretly a Reward Model", Rafailov et al., 2023, NeurIPS, https://arxiv.org/abs/2305.18290. Removes the explicit reward model and RL loop; still a default stage.
3. "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models", Shao et al., 2024, arXiv 2402.03300, https://arxiv.org/abs/2402.03300. Introduces GRPO.
4. "Tulu 3: Pushing Frontiers in Open Language Model Post-Training", Lambert et al., 2024, arXiv 2411.15124, https://arxiv.org/abs/2411.15124. A fully open recipe that coined RLVR.
5. "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning", DeepSeek-AI (Guo et al.), 2025, arXiv 2501.12948; published in Nature 2025 (https://www.nature.com/articles/s41586-025-09422-z), https://arxiv.org/abs/2501.12948. Pure-RL reasoning (R1-Zero) plus distillation into small models.
6. "DAPO: An Open-Source LLM Reinforcement Learning System at Scale", Yu et al., 2025, NeurIPS 2025, https://arxiv.org/abs/2503.14476. The practical fixes that make GRPO-style training stable.
7. "Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?", Yue et al., 2025, NeurIPS 2025 oral, https://arxiv.org/abs/2504.13837. The pass@k critique; essential counterweight.
8. "The Art of Scaling Reinforcement Learning Compute for LLMs" (ScaleRL), Khatri et al., Oct 2025, ICLR 2026 oral (https://iclr.cc/virtual/2026/oral/10010608), https://arxiv.org/abs/2510.13786. Fits sigmoid RL-compute curves and a recipe that extrapolates.
9. "On-Policy Distillation", Lu et al. (Thinking Machines blog), Oct 2025, https://www.thinkingmachines.ai/blog/on-policy-distillation/. Dense per-token teacher signal on student rollouts, about 10x cheaper than RL in their tests.

Further reading: "Olmo 3", Olmo Team (Ettinger et al.), 2025/26, arXiv 2512.13961, https://arxiv.org/abs/2512.13961, a fully open SFT, DPO and RLVR pipeline. "Large Language Model Post-Training: A Unified View of Off-Policy and On-Policy Learning", Zhao et al., Apr 2026, https://arxiv.org/abs/2604.07941, a survey.

## Open problems
- When does RL truly expand what a model can solve, rather than sharpening pass@1? Can you measure this cleanly with pass@k on a small model? (https://arxiv.org/abs/2504.13837)
- Which verifiable reward designs (unit tests, rubrics, LLM judges) resist reward hacking in non-maths domains?
- How should RL compute be split against on-policy distillation compute when a strong teacher exists?
- Why does RL on maths transfer out of domain for some base models and hurt others? (https://arxiv.org/abs/2610.04158)
- How can credit be assigned in long multi-turn agentic episodes without dense rewards?
- Does preference optimisation (DPO) still add anything after RLVR, and for which behaviours?

## Laptop-scale reproductions
1. **GRPO on GSM8K with a small model** using Unsloth's free Colab notebooks (Gemma 3 1B, Qwen3 4B, Gemma 4 E2B; https://unsloth.ai/docs/get-started/unsloth-notebooks) or TRL's GRPOTrainer (https://huggingface.co/learn/llm-course/en/chapter12/6). About an hour on a T4. Lesson: a verifiable reward alone raises accuracy and changes output format and length. You can watch reward hacking happen, e.g. format gaming.
2. **DPO vs SFT on a tiny model.** Train a 0.5–1B model with TRL's DPOTrainer on a small preference set, such as a few thousand UltraFeedback pairs, with LoRA on Colab, then compare win rates under a judge. Lesson: preference learning shifts style and refusal behaviour with very little data, and beta controls drift from the reference model.
3. **Pass@k vs pass@1 before and after RL.** Sample 64 answers per problem from a base model and its GRPO-tuned version on 100 GSM8K or MATH-500 items. Lesson: this reproduces in miniature the Yue et al. finding that RL improves pass@1 while large-k coverage may not grow (https://arxiv.org/abs/2504.13837).

## Benchmarks and numbers
Post-training is judged on downstream benchmarks: AIME, MATH-500, GPQA, LiveCodeBench, IFEval or IFBench, Arena and AlpacaEval (see section 5).

Concrete reference points:
- Qwen3 used on-policy distillation to reach a higher AIME'24 score than RL in about 1,800 GPU hours against 17,920 (as cited by Thinking Machines, Oct 2025, https://www.thinkingmachines.ai/blog/on-policy-distillation/).
- Olmo 3.1 Think 32B came from extending RL by about 21 days on 224 GPUs (https://arxiv.org/abs/2512.13961).

## Watch list
- Ai2 (Tulu and Olmo reports, https://allenai.org/blog/olmo3).
- Thinking Machines "Connectionism" blog.
- Qwen and DeepSeek technical reports.
- Nathan Lambert's Interconnects newsletter and RLHF book (https://rlhfbook.com).
- Releases of the TRL, verl, OpenRLHF and Unsloth libraries.
- NeurIPS, ICLR and ICML. arXiv cs.LG and cs.CL.

## Tripwires
- Clear evidence that RL at scale creates abilities absent from the base model at any k. That would resolve the "sharpening vs discovery" debate.
- Reward models or verifiers that generalise without hacking in open-ended domains, making RLVR-style training work for writing, research or negotiation.
- Post-training compute routinely exceeds pretraining compute for frontier models, making "post-training" the main training phase.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "LLM post-training reinforcement learning {year}"
- "preference optimization DPO successor {year}"
- "synthetic data fine-tuning LLM {year}"
- "on-policy distillation LLM {year}"
