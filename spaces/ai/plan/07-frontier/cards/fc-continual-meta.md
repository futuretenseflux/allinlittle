---
id: fc-continual-meta
title: Continual learning, meta-learning, few-shot
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units: []
feeds_ascents:
- A16
source: evidence/research/frontier_theory_prob_structured.md
---

# Continual learning, meta-learning, few-shot

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Few-shot learning is now mostly in-context learning in pretrained models. Classic meta-learning (MAML, prototypical networks) survives as theory and as PFN-style "meta-trained on a prior" models. Continual learning has refocused on LLMs, where it is framed two ways: avoiding forgetting during post-training, and accumulating competence over time. Key 2025 findings:
- On-policy RL forgets less than SFT because it stays KL-close to the base model ([Shenfeld 2025](https://arxiv.org/abs/2509.04259)).
- Sparse memory-layer updates sharply cut forgetting ([Lin 2025](https://arxiv.org/abs/2510.15103)).

Loss of plasticity is established ([Dohare, Nature 2024](https://arxiv.org/abs/2306.13812)), and in LLMs larger models delay it but do not remove it ([Hernandez-Garcia 2026](https://arxiv.org/abs/2606.24752)). Researchers disagree on whether context and memory management is enough or whether weights must change ([Harrington 2026](https://arxiv.org/abs/2607.07847)).

## Durable vs moving
- Durable: the stability-plasticity trade-off; the replay, regularisation (EWC) and parameter-isolation families; task-, domain- and class-incremental settings; the episodic training paradigm; plasticity loss as distinct from forgetting.
- Moving (last 18 months):
  - Continual learning recast for LLM post-training ([RL's Razor](https://arxiv.org/abs/2509.04259)).
  - Self-editing and self-adapting models ([SEAL, Zweiger 2025](https://arxiv.org/abs/2506.10943)).
  - Nested learning and test-time memory architectures ([Google, Nov 2025, NeurIPS 2025](https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning)).
  - Sparse memory finetuning ([Lin 2025](https://arxiv.org/abs/2510.15103)).
  - Benchmarks comparing prompt-based, SFT, RL and context-compression methods sequentially ([Harrington 2026](https://arxiv.org/abs/2607.07847)).

## Paper ladder
1. Overcoming catastrophic forgetting in neural networks (EWC) — Kirkpatrick et al., 2016, PNAS 2017, arXiv:1612.00796, https://arxiv.org/abs/1612.00796. The canonical regularisation approach.
2. Model-Agnostic Meta-Learning — Finn et al., 2017, ICML, arXiv:1703.03400, https://arxiv.org/abs/1703.03400. Learning to adapt.
3. Prototypical Networks for Few-shot Learning — Snell et al., 2017, NeurIPS, arXiv:1703.05175, https://arxiv.org/abs/1703.05175. The metric-based few-shot baseline.
4. General-Purpose In-Context Learning by Meta-Learning Transformers — Kirsch et al., 2022, arXiv:2212.04458, https://arxiv.org/abs/2212.04458. Connects meta-learning to ICL.
5. Loss of Plasticity in Deep Continual Learning — Dohare et al., 2023, Nature 2024, arXiv:2306.13812, https://arxiv.org/abs/2306.13812. The second failure mode, with continual backprop as a fix.
6. RL's Razor: Why Online Reinforcement Learning Forgets Less — Shenfeld et al., 2025, arXiv:2509.04259, https://arxiv.org/abs/2509.04259. KL-to-base predicts forgetting.
7. Continual Learning via Sparse Memory Finetuning — Lin et al., 2025, arXiv:2510.15103, https://arxiv.org/abs/2510.15103. An architectural route to learning without forgetting.
8. When Does Continual Learning Require Learning — Harrington et al., 2026, arXiv:2607.07847, https://arxiv.org/abs/2607.07847. Compares in-context and in-weights methods under drift.

## Open problems
- Can a model write new facts into its weights continually, for months, without degrading old ones ([Baseten 2026](https://www.alphaxiv.org/abs/2607.11020))?
- Does the KL-to-base principle give a practical regulariser for SFT that matches RL's retention?
- What scaling law governs the onset of plasticity loss, and do resets or continual backprop fix it in LLMs?
- When is retrieval or context compression strictly better than a weight update, and how do you decide automatically?
- Can meta-learned priors (PFN-style) be updated continually as the deployment distribution drifts?

## Laptop-scale reproductions
- Permuted or split MNIST with naive SGD, then EWC, then a small replay buffer (Avalanche). Lesson: replay is a hard-to-beat baseline.
- Loss of plasticity: continual training on a sequence of relabelled CIFAR-subset tasks, measuring dead units and effective rank, then continual backprop or resets. Free Colab. Lesson: networks lose the ability to learn, not just old knowledge.
- SFT versus on-policy RL forgetting on a tiny LM (for example Qwen-0.5B with LoRA on a toy task), measuring KL to base and the drop on a held-out benchmark. Free Colab, roughly an hour. Lesson: forgetting tracks distribution shift from the base model.

## Benchmarks and numbers
- Sparse memory finetuning: NaturalQuestions F1 drops 89% after full finetuning, 71% with LoRA and 11% with sparse memory finetuning, at equal new-knowledge acquisition (Oct 2025, https://arxiv.org/abs/2510.15103).
- Plasticity loss was observed from 5M to 314M parameters, with onset growing sublinearly with size (Jun 2026, https://arxiv.org/abs/2606.24752).
- Classic continual-learning benchmarks (Split CIFAR-100, CORe50) and few-shot benchmarks (miniImageNet, Meta-Dataset) are largely saturated or retired in frontier work. LLM sequential-benchmark protocols are emerging (https://arxiv.org/abs/2607.07847).

## Watch list
CoLLAs; the NeurIPS and ICLR continual-learning and test-time-adaptation workshops [unverified for 2026]; the Google Research blog (nested learning, Titans); the MIT Improbable AI lab; ContinualAI and Avalanche.

## Tripwires
- A deployed frontier model that updates its weights continually from use, with published retention evidence.
- A proof or decisive empirical result that in-context memory plus retrieval matches weight updates for long-horizon competence. The "continual learning" chapter would become a "memory systems" chapter.
- A scalable fix for plasticity loss adopted in standard pretraining recipes.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "continual learning LLM {year}"
- "catastrophic forgetting fine-tuning {year}"
- "meta-learning {year}"
