---
id: fc-reasoning
title: Reasoning models and test-time compute
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U39
feeds_ascents:
- A01
- A11
source: evidence/research/frontier_llm_core.md
---

# Reasoning models and test-time compute

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Every frontier lab now ships "thinking" models. These are trained with RL to produce long chains of thought before answering, and users can often set the effort level. The approach descends from o1 and DeepSeek-R1 (https://arxiv.org/abs/2501.12948).

Test-time compute is spent in three ways (survey: https://aclanthology.org/2026.cl-3.10/):
- sequentially, with longer chains and self-correction;
- in parallel, by sampling many answers and aggregating them, with modes such as Gemini Deep Think. Models trained to think in parallel natively are newer (https://arxiv.org/abs/2509.04475, https://arxiv.org/abs/2512.07461);
- by verification, using learned verifiers, unit tests or formal checkers.

In July 2025 an advanced Gemini Deep Think reached officially graded IMO gold-medal level in natural language. OpenAI reported a similar result (https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/). An open model with self-verification followed (https://arxiv.org/abs/2511.22570).

The field disagrees on two points:
- whether visible CoT is faithful and worth preserving for oversight (https://arxiv.org/abs/2507.11473), or should give way to latent reasoning for efficiency;
- how much of "reasoning" is new search rather than retrieval of patterns already in the base model.

## Durable vs moving
Durable:
- Intermediate reasoning tokens improve multi-step accuracy (CoT).
- Majority voting and self-consistency are strong, cheap baselines.
- Verification is easier than generation, and best-of-N with a good verifier scales.
- Process supervision vs outcome supervision as a design axis.
- Compute-optimal allocation: for hard prompts, spending test-time compute can beat spending on a larger model (Snell et al. 2024).
- Accuracy rises roughly log-linearly with thinking tokens.

Moving (last 18 months):
- RL-trained long CoT is the default rather than prompted CoT (https://arxiv.org/abs/2501.12948).
- Very cheap reasoning distillation and budget forcing (s1: 1k examples; https://arxiv.org/abs/2501.19393).
- Natural-language proofs at IMO gold level, with self-verification (https://arxiv.org/abs/2511.22570).
- Native parallel thinking (https://arxiv.org/abs/2509.04475, https://arxiv.org/abs/2512.07461).
- Adaptive effort controls and work on "overthinking".
- CoT monitorability as a safety property (https://arxiv.org/abs/2507.11473, https://arxiv.org/abs/2503.11926).
- Looped or latent-depth models that reason without tokens (https://arxiv.org/abs/2610.02741).

## Paper ladder
1. "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models", Wei et al., 2022, NeurIPS, https://arxiv.org/abs/2201.11903. The founding observation.
2. "Self-Consistency Improves Chain of Thought Reasoning in Language Models", Wang et al., 2022/ICLR 2023, https://arxiv.org/abs/2203.11171. Parallel sampling plus voting; still the baseline to beat.
3. "Let's Verify Step by Step", Lightman et al., 2023, arXiv 2305.20050, https://arxiv.org/abs/2305.20050. Process reward models and PRM800K; verifier-guided best-of-N.
4. "Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters", Snell et al., 2024, arXiv 2408.03314, https://arxiv.org/abs/2408.03314. The framing for trading inference compute against parameters.
5. "Learning to Reason with LLMs" (o1), OpenAI blog, Sep 2024, https://openai.com/index/learning-to-reason-with-llms/. The first public train-time and test-time compute scaling curves for an RL-trained reasoner.
6. "DeepSeek-R1", DeepSeek-AI, Jan 2025, arXiv 2501.12948 / Nature 2025, https://arxiv.org/abs/2501.12948. An open recipe; emergent long CoT from outcome-reward RL.
7. "s1: Simple test-time scaling", Muennighoff et al., Jan 2025, EMNLP 2025 (https://aclanthology.org/2025.emnlp-main.1025), https://arxiv.org/abs/2501.19393. 1k curated traces plus "budget forcing". A minimal, reproducible test-time scaling result.
8. "Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety", Korbak et al., Jul 2025, arXiv 2507.11473, https://arxiv.org/abs/2507.11473. Why the legibility of reasoning traces matters and how training pressure could erode it.
9. "DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning", DeepSeek-AI, Nov 2025, arXiv 2511.22570, https://arxiv.org/abs/2511.22570. Generator–verifier training for natural-language proofs. Gold-level IMO 2025 and 118/120 on Putnam 2024 with scaled test-time compute (https://huggingface.co/deepseek-ai/DeepSeek-Math-V2).

Further reading: "ParaThinker: Native Parallel Thinking as a New Paradigm to Scale LLM Test-time Compute", 2025, https://arxiv.org/abs/2509.04475. "A Survey of Test-time Compute: From Intuitive Inference to Deliberate Reasoning", Ji et al., Computational Linguistics 52(3), 2026, https://aclanthology.org/2026.cl-3.10/.

## Open problems
- How should a model decide how long to think per problem, without overthinking easy items or quitting early on hard ones?
- When does parallel sampling with a verifier beat one long chain at equal token cost, and how does the answer depend on model size?
- How faithful is a reasoning trace to the computation that produced the answer, and can faithfulness be measured on small open models? (https://arxiv.org/abs/2507.11473)
- Can learned verifiers for proofs or code be made robust enough to serve as RL rewards without being gamed? (https://arxiv.org/abs/2511.22570)
- Do latent or looped reasoning methods keep the monitorability of text CoT? (https://arxiv.org/abs/2610.02741)

## Laptop-scale reproductions
1. **Self-consistency curve.** With a 0.5–2B instruct model (e.g. Qwen3 or Qwen3.5 small, Gemma 4 E2B) in Ollama or llama.cpp on a laptop, or vLLM on a Colab T4, sample N = 1…32 answers on 100 GSM8K items. Plot majority-vote and pass@N accuracy against N. Lesson: test-time compute helps log-linearly, and the gap between pass@N and majority vote is the value a perfect verifier could unlock.
2. **Budget forcing à la s1.** Use a small open reasoning model, e.g. a distilled R1 or Qwen3 1.7B in thinking mode. Cap or extend its thinking by truncating the trace or appending "Wait" (https://github.com/simplescaling/s1), then measure accuracy against thinking tokens on MATH-500 subsets. Lesson: thinking length is a controllable knob, with diminishing returns and occasional harm.
3. **Verifier-guided best-of-N for code.** Generate N solutions to HumanEval or MBPP problems with a small model and select by running the unit tests. Compare with random selection. Lesson: verification is cheaper than generation, and an oracle verifier turns sampling into accuracy. It also shows why RLVR works.

## Benchmarks and numbers
Reasoning is evaluated on AIME 2025/2026, HMMT, GPQA-Diamond, Humanity's Last Exam, FrontierMath, ARC-AGI-2, LiveCodeBench and Codeforces ratings. Current numbers are in section 5.6.

Milestones:
- IMO 2025: Gemini Deep Think scored 35/42, gold-medal standard, officially graded (21 Jul 2025, https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/).
- DeepSeekMath-V2 (open weights): gold-level IMO 2025 and 118/120 on Putnam 2024 (Nov 2025, https://huggingface.co/deepseek-ai/DeepSeek-Math-V2).

## Watch list
- OpenAI, Google DeepMind and Anthropic model cards and system cards. These report thinking-effort scaling.
- DeepSeek and Qwen technical reports.
- MathArena (https://matharena.ai) for fresh competitions without contamination.
- Epoch AI Benchmarking Hub (https://epoch.ai/benchmarks).
- ARC Prize (https://arcprize.org).
- NeurIPS, ICLR and ICML; the MATH-AI and reasoning workshops.
- Alignment Forum and AISI publications on CoT monitoring.

## Tripwires
- Frontier labs move to latent, non-text reasoning, so that CoT is no longer readable. That would change both the method and the safety chapters.
- Test-time compute returns flatten, with no gains past some budget across tasks, or a cheap method makes long CoT unnecessary.
- AI systems routinely produce verified, novel research-level proofs, e.g. solving open problems with formal checks. Reasoning would then move from benchmarks to discovery.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "reasoning model test-time compute scaling {year}"
- "chain of thought faithfulness {year}"
- "LLM verification self-checking {year}"
- "IMO AI result {year}"
