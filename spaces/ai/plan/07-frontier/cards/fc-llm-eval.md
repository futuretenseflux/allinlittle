---
id: fc-llm-eval
title: Evaluation of language models
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U44
feeds_ascents:
- A01
source: evidence/research/frontier_llm_core.md
---

# Evaluation of language models

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Benchmarks now saturate within months, and the field relies on four kinds of measurement:
- **hard expert sets:** Humanity's Last Exam, FrontierMath, GPQA;
- **agentic task suites with long horizons:** SWE-bench Pro, OSWorld, METR's time-horizon suites;
- **interactive novel-task tests:** ARC-AGI-3;
- **human-preference arenas.**

Aggregate indices are now common: Epoch Capabilities Index (https://epoch.ai/benchmarks), Artificial Analysis Intelligence Index, and METR's time horizon.

Benchmark validity is the central problem:
- Epoch flagged 46% of a sampled set of HLE questions as substantially flawed (https://epoch.ai/benchmarks/hle/review).
- FrontierMath v2 fixed errors affecting 42% of problems (https://epoch.ai/benchmarks/frontiermath-tier-4-v2).
- OpenAI stopped reporting SWE-bench Verified because of contamination and broken tests (https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/).

LLM-as-judge is everywhere but measurably biased (https://arxiv.org/abs/2606.19544). Arena-style rankings face critiques over private testing and sampling (https://arxiv.org/abs/2504.20879).

There are two neutral positions:
- **Aggregate trend lines** such as METR's are the best forecast signal (https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- **Task-specific, held-out, real-world evals** are the only trustworthy measure.

## Durable vs moving
Durable:
- Held-out test sets; train/test contamination as a primary threat.
- Goodhart's law: optimising a benchmark erodes its meaning.
- Report variance and confidence intervals; pass@k vs pass@1.
- Human preference as ground truth for open-ended quality, with its own biases.
- Holistic, multi-metric reporting (HELM).
- Judge biases: position, verbosity, self-preference.

Moving (last 18 months):
- Benchmark lifetimes shrank. TH1.1 was saturated within about a year (https://metr.org/blog/2026-11-20-q4-2026-capability-update/). ARC-AGI-3 went from frontier scores near zero at launch (Mar 2026, https://arxiv.org/abs/2603.24621) to about 99.9% with a provider harness by Sep 2026 (https://arcprize.org/blog/astra).
- Harness and scaffold now materially change scores, so leaderboards label the condition (https://arcprize.org/blog/astra).
- Benchmark-quality audits became routine (https://epoch.ai/benchmarks/hle/review).
- Contamination-resistant replacements: SWE-bench Pro (https://scale.com/blog/swe-bench-pro) and MathArena-style fresh competitions.
- Time horizon emerged as a headline capability metric (https://metr.org/time-horizons/).
- Reward hacking during evaluations is now scored and reported (METR, above).

## Paper ladder
1. "Measuring Massive Multitask Language Understanding" (MMLU), Hendrycks et al., 2020/ICLR 2021, https://arxiv.org/abs/2009.03300. The archetypal knowledge benchmark and the archetypal saturation story.
2. "Holistic Evaluation of Language Models" (HELM), Liang et al., 2022, TMLR, https://arxiv.org/abs/2211.09110. Multi-metric, scenario-based evaluation.
3. "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", Zheng et al., 2023, NeurIPS D&B, https://arxiv.org/abs/2306.05685. Founded LLM-as-judge and Arena; catalogued judge biases.
4. "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?", Jimenez et al., 2023/ICLR 2024, https://arxiv.org/abs/2310.06770. The shift to execution-checked agentic tasks.
5. "Humanity's Last Exam", Phan et al., Jan 2025, arXiv 2501.14249, https://arxiv.org/abs/2501.14249. A frontier expert-question set. Read it alongside Epoch's 2026 audit (https://epoch.ai/benchmarks/hle/review).
6. "Measuring AI Ability to Complete Long Tasks", Kwa et al. (METR), Mar 2025, arXiv 2503.14499, https://arxiv.org/abs/2503.14499. The 50% time-horizon metric and its doubling trend.
7. "The Leaderboard Illusion", Singh et al., Apr 2025, NeurIPS 2025, https://arxiv.org/abs/2504.20879. How private testing and sampling distort Arena rankings.
8. "Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias", Norman et al., Jun 2026, arXiv 2606.19544, https://arxiv.org/abs/2606.19544. Exact-match agreement overstates judge quality by 33–41 points compared with kappa. High test-retest reliability coexists with strong position bias.
9. "Why we no longer evaluate SWE-bench Verified", OpenAI, Feb 2026, https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/. A primary write-up of contamination and flawed tests retiring a flagship benchmark.

Further reading: ARC-AGI-3 technical paper, ARC Prize Foundation, Mar 2026, https://arxiv.org/abs/2603.24621 (author list [unverified]). METR Q4 2026 capability update (https://metr.org/blog/2026-11-20-q4-2026-capability-update/).

## Open problems
- How can a benchmark be built that stays uncontaminated and unsaturated for more than a year? Options include dynamic generation, private holdouts and fresh competitions.
- How much of a reported score comes from harness, prompt and tool settings rather than the model? Can that share be measured on small open models? (https://arcprize.org/blog/astra)
- When can an LLM judge stand in for human raters, and how should position and self-preference bias be corrected? (https://arxiv.org/abs/2606.19544)
- How can label errors in a benchmark be found automatically, and how do they change model rankings? (https://epoch.ai/benchmarks/hle/review)
- Do time-horizon trends hold outside software tasks, and how sensitive are they to the human-baseline method? (https://metr.org/blog/2026-11-20-q4-2026-capability-update/)

## Laptop-scale reproductions
1. **Contamination probe.** Prompt a small open model (Qwen3.5-2B or Olmo 3 7B) with the first half of GSM8K or MMLU test items, and of freshly written items in the same style. Compare exact-continuation rates and accuracy. Olmo's open training data lets you check membership directly. Lesson: memorisation inflates scores, and new items are the control.
2. **LLM-as-judge bias test.** Use a free API tier or a local 4–9B model as judge on 100 answer pairs from MT-Bench. Swap the A/B order and measure flip rate, and compare against human labels with Cohen's kappa rather than raw agreement. Lesson: this reproduces in miniature the position-bias and agreement-inflation findings (https://arxiv.org/abs/2606.19544).
3. **Prompt and harness sensitivity.** Evaluate one small model on a 200-item MMLU-Pro or GSM8K subset with lm-evaluation-harness (https://github.com/EleutherAI/lm-evaluation-harness) under 3–4 prompt formats (zero-shot vs few-shot, CoT vs none, answer parsing). Report bootstrap CIs. Lesson: formatting choices can move scores more than model differences, so always report CIs and settings.

## Benchmarks and numbers
Sources shown were current to early December 2026. Model names are as given by the sources.

- **ARC-AGI-3:**
  - Sep 2026: GPT-6 Astra scored 62.7% with the standard harness ($26K) and 99.9% with the Provider Adapter harness, about $19K (https://arcprize.org/blog/astra).
  - Nov 2026: the leaderboard lists GPT-6.2 at 100.00% (https://arcprize.org/results).
- **ARC-AGI-2:** GPT-6.2 at 95.8% (17 Nov 2026, https://arcprize.org/results).
- **Humanity's Last Exam:** Claude Fable 5.2 (max) at 74.3% on Artificial Analysis (accessed Dec 2026, https://artificialanalysis.ai/evaluations/humanitys-last-exam). Epoch judges HLE "Flawed": 22 of 48 sampled items had substantial errors (Aug 2026, https://epoch.ai/benchmarks/hle/review).
- **Epoch Capabilities Index:** the top score of 173 belongs to Claude Fable 5.2, from pre-launch testing (page updated 8 Dec 2026, https://epoch.ai/benchmarks).
- **FrontierMath:** v2 released 12 Jun 2026 after fixes affecting 42% of problems. 338 problems, 43 of them in Tier 4 (https://epoch.ai/benchmarks/frontiermath-tier-4-v2). Current top scores were not confirmed.
- **METR time horizon (20 Nov 2026):**
  - Frontier models reach up to about 27 hours (50% horizon) on TH2's verifiable subset.
  - The combined trend doubles about every 3.6 months (95% CI 2.1–4.9).
  - The TH1.1 suite was saturated (https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- **SWE-bench:**
  - Verified: the state of the art moved only from 74.9% to 80.9% in six months, and OpenAI retired it (23 Feb 2026, https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/).
  - SWE-bench Pro public: the top listed is Muse Spark 1.1 at 61.5 ± 3.1. The page is undated and may lag newer models (https://labs.scale.com/leaderboard/swe_bench_pro_public).
- **Arena:** per the AI Index 2026, the top closed model scored 1,503 against 1,454 for the top open model (https://hai.stanford.edu/ai-index/2026-ai-index-report/technical-performance).

## Watch list
- Epoch AI Benchmarking Hub and benchmark reviews (https://epoch.ai/benchmarks).
- METR (https://metr.org/time-horizons/).
- ARC Prize (https://arcprize.org/results).
- Artificial Analysis (https://artificialanalysis.ai).
- Scale Labs leaderboards.
- LMArena (https://lmarena.ai).
- MathArena.
- Stanford AI Index (annual).
- UK AISI and US CAISI evaluation reports.
- NeurIPS Datasets & Benchmarks track.
- Model system cards.

## Tripwires
- A durable, contamination-proof evaluation paradigm becomes standard, e.g. continuously generated or private tasks with audited labels. That would replace static benchmark tables.
- Time-horizon trends break, either flattening or jumping by an order of magnitude. That would recast capability forecasting.
- LLM judges are shown valid enough to replace human raters for open-ended quality, or are shown systematically invalid. Either result would reset how post-training and evals are run.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "LLM benchmark saturation contamination {year}"
- "LLM-as-judge validity {year}"
- "capability evaluation benchmark new {year}"
- "METR time horizon {year}"
