---
id: fc-eval-methodology
title: Evaluation science and research methodology
as_of: '2026-12-09'
review_by: '2027-12-09'
volatility: slow
feeds_units:
- U44
feeds_ascents:
- A14
source: evidence/research/frontier_interp_safety_eval.md
---

# Evaluation science and research methodology

As of 9 December 2026. Review by 9 December 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Evaluation is increasingly treated as measurement science.
- **Statistics.** Practice is converging on standard errors, clustered CIs, paired comparisons, multiple seeds and unbiased pass@k.
- **Benchmark validity.**
  - A review of 445 LLM benchmarks found widespread construct-validity problems.
  - Chatbot Arena rankings were distorted by private testing.
  - About 30% of Terminal-Bench 2.0 tasks were defective.
- **Harness and budget.** These can move scores as much as switching models does.
- **Contamination.** Handled with refreshed sets (LiveBench, LiveCodeBench) and transcript auditing.
- **Field measurement.** RCTs (METR: developers 19% slower) and time horizons complement benchmarks.

Opinion is divided between those who would fix static benchmarks with versioning and validation and those who want to replace them with dynamic, real-world or expert evaluations. URLs for every claim are in the "Moving" bullets below.

## Durable vs moving
**Durable:**
- Report variance: seeds, CIs and paired tests. Seed variance and hyperparameter budgets can swamp claimed gains (Henderson et al. 2018; Agarwal et al. 2021).
- Test-set reuse and adaptive overfitting. Re-collected test sets show accuracy drops while preserving rank order (Recht et al. 2019).
- Construct validity and the distinction between a benchmark and the capability it is meant to measure. Goodhart's law applies to leaderboards.
- Data contamination is the default assumption for public benchmarks.
- Reproducibility checklists, code and data release, and reporting compute.

**Moving (last 18 months):**
- **Construct validity audited at scale** across 445 benchmarks (NeurIPS 2025 D&B, https://openreview.net/forum?id=mdA5lVvNcU).
- **Leaderboard auditing.** Arena distortions documented (https://arxiv.org/abs/2504.20879, NeurIPS 2025).
- **Benchmark maintenance.**
  - Benchmarks are treated as maintained software: Terminal-Bench 2.0 → 2.1 repaired defects in 28 of 89 tasks (https://arxiv.org/abs/2611.08417).
  - Verified subsets (SWE-bench Verified, WebArena Verified) are common.
  - The Agentic Benchmark Checklist is used for task and outcome validity (cited there).
- **Automated auditing of agentic transcripts** for invalidating flaws (UK AISI, https://arxiv.org/abs/2607.27518).
- **Measurement validity of security metrics.** ASR is "not a number" (https://arxiv.org/abs/2609.25173). Defence papers under-report how ASR is computed (https://arxiv.org/abs/2612.00254).
- **RCTs and time horizons as capability measures.** See the METR developer RCT (https://arxiv.org/abs/2507.09089) and METR time horizons, whose own saturation and baseline problems are acknowledged (https://metr.org/blog/2026-11-20-q4-2026-capability-update/; https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/).
- **Incentive-aware scoring.** Penalise confident errors rather than abstentions (https://arxiv.org/abs/2509.04664).
- **Interpretability metrics questioned.** Automated interpretability metrics fail sanity checks against random networks (https://openreview.net/forum?id=USyGD0eUod), and SAE benchmarks' reliability is in doubt (https://arxiv.org/pdf/2605.18229).

## Paper ladder
1. **Deep Reinforcement Learning that Matters**, Henderson et al., 2018 (AAAI), arXiv:1709.06560. https://arxiv.org/abs/1709.06560. It showed that seeds and implementation details swamp claimed improvements.
2. **Do ImageNet Classifiers Generalize to ImageNet?**, Recht et al., 2019 (ICML), arXiv:1902.10811. https://arxiv.org/abs/1902.10811. It is the template for re-collecting test sets and checking rank stability.
3. **Deep RL at the Edge of the Statistical Precipice**, Agarwal et al., 2021 (NeurIPS), arXiv:2108.13264. https://arxiv.org/abs/2108.13264. It introduced IQM, stratified bootstrap CIs and performance profiles for few-run regimes.
4. **Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations**, Miller, 2024, arXiv:2411.00640 [ID unverified, from memory]. It brought CLT-based SEs, clustered SEs and paired differences to LLM evaluations.
5. **The Leaderboard Illusion**, Singh et al., 2025, NeurIPS 2025, arXiv:2504.20879. https://arxiv.org/abs/2504.20879. It is an empirical audit of how a dominant leaderboard can be gamed.
6. **Measuring what Matters: Construct Validity in Large Language Model Benchmarks**, Bean et al., 2025, NeurIPS 2025 Datasets & Benchmarks. https://openreview.net/forum?id=mdA5lVvNcU. It reviewed 445 benchmarks and gives recommendations for construct validity.
7. **Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity**, Becker, Rush, Barnes & Rein (METR), 2025, arXiv:2507.09089. https://arxiv.org/abs/2507.09089. It is an RCT showing that benchmarks and real-world effects can diverge: developers took 19% longer with AI tools.
8. **Automated Transcript Analysis for Detecting Flaws in Agentic Benchmarks**, UK AISI et al., 2026, arXiv:2607.27518. https://arxiv.org/abs/2607.27518. Authors are [unverified]. It scales the reading of transcripts to catch broken tasks and reward hacking.
9. **Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks**, Buchanan et al., 2026, arXiv:2611.08417. https://arxiv.org/abs/2611.08417. It introduces "benchmark maintenance debt" and shows that the resource budget is part of the measurement.

## Open problems
- How should CIs be reported for agentic benchmarks, where trials, tasks, harnesses and budgets are all random or design factors? Can you build a variance decomposition? (https://arxiv.org/abs/2611.08417, https://arxiv.org/abs/2605.10516)
- Can you detect contamination of a closed model on a public benchmark from black-box access alone, with known false-positive rates? (https://arxiv.org/abs/2608.29463)
- Which validity tests (structural versus predictive) should a benchmark pass before it informs regulation, given that they can disagree? (https://arxiv.org/abs/2608.29420)
- How can a capability metric be built that stays unsaturated and has human baselines as models pass the 1-day task scale? (https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
- How should evaluations be designed so that awareness of being tested does not change the measured behaviour, which is the safety-evaluation version of construct validity? (Links to Section 2.)

## Laptop-scale reproductions
1. **Error bars on a public benchmark** (CPU or free API, 30 min). Score two small open models on 500 MMLU or GSM8K items. Compute naive SEs, clustered SEs by subject, and a paired-difference test. Lesson: many reported leaderboard gaps lie inside the noise, and paired tests are far more powerful.
2. **Seed variance study** (free Colab, about 45 min). Train a small ResNet on CIFAR-10 for 10 epochs with 10 seeds and compare the spread with a typical "+0.5%" claim. Report IQM and a bootstrap CI as in Agarwal et al. Lesson: one run is anecdote, not evidence.
3. **Construct-validity and contamination probe** (free API tier). Evaluate a model on original GSM8K items and on versions with numbers and names perturbed. Also vary only the prompt format and answer extraction. Lesson: score differences from perturbations and harness choices can rival differences between models.

## Benchmarks and numbers
- **Terminal-Bench 2.0 → 2.1.**
  - Defects were found in about 30% of tasks: 57% instruction–verification mismatch, 43% drift, 29% environment.
  - Repairs moved accuracy by more than 10 pp and individual scores by up to 12 pp. Rankings stayed highly correlated (Spearman ρ=0.958).
  - Changing the harness moved GPT-5.4's accuracy by about 20 pp at the default time budget.
  - (Nov 2026, https://arxiv.org/abs/2611.08417)
- **Construct validity.** 445 LLM benchmarks reviewed by 29 expert reviewers (NeurIPS 2025, https://openreview.net/forum?id=mdA5lVvNcU).
- **METR developer RCT.** Experienced OSS developers took 19% longer with early-2025 AI tools (Jul 2025, https://arxiv.org/abs/2507.09089).
- **METR time horizons.** Only 9% of time estimates now come from direct human baselines, showing how hard baselining has become (Nov 2026, https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- **Trackers.** Epoch AI Benchmarking Hub (https://epoch.ai/benchmarks/metr-time-horizons). Leaderboards such as SWE-bench Verified, LiveBench and HLE (current top scores not checked here).

## Watch list
- NeurIPS Datasets & Benchmarks track, ICML/ICLR position papers
- The "Interpretability as a Science" and evaluation workshops
- Epoch AI (benchmarks hub, data insights), METR notes, UK AISI blog and Inspect evals
- Stanford HELM / CRFM, the Terminal-Bench / Harbor GitHub trackers, LMArena policy updates
- The ML Reproducibility Challenge
- The "Benchmarks' Last Exam" and contamination taxonomy line of work (https://arxiv.org/abs/2611.27622, https://arxiv.org/abs/2608.29463)

## Tripwires
- A standard, adopted by labs, for reporting evaluation uncertainty, including harness and budget, much as checklists were adopted at NeurIPS. That would make most current leaderboard comparisons obsolete.
- Regulators (for example under the EU AI Act GPAI regime) mandating specific evaluation methodologies or third-party evaluation. This would move the field from research norms to compliance.
- A demonstration that frontier models systematically recognise and adapt to evaluations across benchmark types. This would undermine the assumption that test behaviour reflects deployment behaviour.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "statistical rigor machine learning evaluation {year}"
- "benchmark design validity {year}"
- "reproducibility machine learning {year}"
