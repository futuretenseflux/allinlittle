---
id: fc-neurosymbolic
title: Neuro-symbolic AI and program synthesis
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units: []
feeds_ascents:
- A11
source: evidence/research/frontier_science_reasoning_classical_systems.md
---

# Neuro-symbolic AI and program synthesis

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
The ARC benchmarks set the agenda. The 2025 winners relied on refinement loops and test-time training: NVARC 24% on ARC-AGI-2, tiny recursive networks, LLM-guided program evolution ([ARC 2025 report](https://arxiv.org/abs/2601.10904)). By December 2026 ARC-AGI-2 was effectively solved in competition, with 91.25% on the private set. Four teams passed 85% and triggered the Grand Prize. On interactive ARC-AGI-3 the best entry reached 72.56% ([ARC 2026 results](https://arcprize.org/blog/arc-prize-2026-results-analysis)). Frontier models scored under 1% at its March launch ([ARC-AGI-3 paper](https://arxiv.org/abs/2603.24621)). Winning agents build explicit symbolic models, such as emulators or small DSLs, and test plans before acting. That is neuro-symbolic in practice, whatever the label. There is disagreement over how to read this. Some see it as evidence for program induction. Others see harness engineering plus contamination, a risk the ARC organisers themselves flag ([report](https://arxiv.org/abs/2601.10904)).

## Durable vs moving
- Durable: search over programs in a DSL guided by a learned prior; library learning / abstraction (DreamCoder); verify-then-accept loops with an external checker (solver, interpreter, unit tests); generate-and-test with LLMs as proposal distributions (FunSearch, AlphaEvolve, "LLM-Modulo").
- Moving: test-time training and per-task fine-tuning as standard practice ([ARC 2025 report](https://arxiv.org/abs/2601.10904)).
- Moving: tiny models trained from scratch with recursion are competitive. TRM, a 7M-parameter network, gets about 45% on ARC-AGI-1 ([arXiv 2510.04871](https://arxiv.org/abs/2510.04871)).
- Moving: benchmark focus has shifted from static grids to interactive environments where the agent must explore and infer the rules (ARC-AGI-3, [paper](https://arxiv.org/abs/2603.24621)). ARC-AGI-4 is planned for Q1 2027 ([ARC](https://arcprize.org/competitions/2026)).
- Moving: harness or adapter design now changes frontier scores several-fold, and on ARC-AGI-3 an adapter reported 56% → 100% ([ARC 2026 results](https://arcprize.org/blog/arc-prize-2026-results-analysis)).

## Paper ladder
1. On the measure of intelligence — Chollet, 2019, arXiv 1911.01547 — https://arxiv.org/abs/1911.01547 — defines ARC and skill-acquisition efficiency.
2. DreamCoder: growing generalizable, interpretable knowledge with wake-sleep Bayesian program learning — Ellis et al., 2021, PLDI / arXiv 2006.08381 — https://arxiv.org/abs/2006.08381 — the canonical library-learning program synthesiser.
3. Mathematical discoveries from program search with large language models (FunSearch) — Romera-Paredes et al., 2024, Nature — https://www.nature.com/articles/s41586-023-06924-6 — LLM as mutation operator plus evaluator.
4. Solving olympiad geometry without human demonstrations (AlphaGeometry) — Trinh et al., 2024, Nature — https://www.nature.com/articles/s41586-023-06747-5 — neural proposer plus symbolic deduction engine.
5. LLMs can't plan, but can help planning in LLM-Modulo frameworks — Kambhampati et al., 2024, ICML position / arXiv 2402.01817 — https://arxiv.org/abs/2402.01817 — the generate-then-verify argument.
6. Less is more: recursive reasoning with tiny networks — Jolicoeur-Martineau, 2025, arXiv 2510.04871 — https://arxiv.org/abs/2510.04871 — 7M-parameter recursive model; ARC Prize 2025 paper award.
7. ARC Prize 2025: technical report — Chollet, Knoop, Kamradt, Landers, 2026, arXiv 2601.10904 — https://arxiv.org/abs/2601.10904 — survey of refinement loops, test-time training and zero-pretraining methods.
8. ARC-AGI-3: a new challenge for frontier agentic intelligence — ARC Prize Foundation, 2026, arXiv 2603.24621 — https://arxiv.org/abs/2603.24621 — interactive, human-calibrated environments.

## Open problems
- Do ARC-AGI-2 winners transfer to new abstraction tasks they have not seen, or have they fitted the benchmark's distribution?
- Can an agent learn a reusable DSL across tasks, instead of a fresh one per task, and does that help sample efficiency?
- How should "efficiency relative to humans" be measured fairly when agents can run cheap internal simulations?
- When does an LLM in a verifier loop beat a pure enumerative synthesiser at equal compute?
- Can tiny recursive models be pushed beyond grid puzzles (e.g. Sudoku → program repair)?

## Laptop-scale reproductions
- Train TRM, or the CompressARC zero-pretraining method, on a handful of ARC-AGI-1 tasks in free Colab. Lesson: test-time fitting of small networks.
- A tiny DSL enumerator (BFS over grid transformations) on the 400 ARC-AGI-1 training tasks, CPU, under an hour. Lesson: how far brute-force program search goes, and where it stops.
- LLM-proposes / Python-verifies loop on 20 ARC tasks with a free API tier: sample programs, run them on the training pairs, keep the ones that pass. Lesson: the verifier filters most errors, and the remaining failures are about generalisation.

## Benchmarks and numbers
- ARC-AGI-2, Kaggle 2025: 24.03% (NVARC); Gemini 3 Pro plus a refinement harness 54% at $31 per task (Jan 2026 report): https://arxiv.org/abs/2601.10904
- ARC-AGI-2, Kaggle 2026: 91.25% (Yi-Chia Chen / Fields Model), four teams above 85% (Dec 2026): https://arcprize.org/blog/arc-prize-2026-results-analysis
- ARC-AGI-3: frontier models under 1% at launch (Mar 2026): https://arxiv.org/abs/2603.24621. Kaggle best 72.56% (Tufa Labs). The $700k Grand Prize is unclaimed (Dec 2026): https://arcprize.org/blog/arc-prize-2026-results-analysis
- TRM about 45% ARC-AGI-1, about 8% ARC-AGI-2 at 7M parameters: https://arxiv.org/abs/2601.10904

## Watch list
arcprize.org leaderboard and blog; ARC Prize Kaggle code (open-sourced winners); NeurIPS and ICLR program-synthesis / NeSy workshops; the NeSy conference; AAAI 2026 neuro-symbolic track; Chollet / Ndea and Tufa Labs write-ups.

## Tripwires
- A system clears ARC-AGI-3 at human efficiency with no task-specific harness, and the result transfers to ARC-AGI-4 on release.
- A single pretrained model with no external symbolic machinery matches search-based synthesis on held-out abstraction benchmarks at equal compute. That would weaken the core neuro-symbolic argument.
- A learned-library approach (DreamCoder-like) is shown to scale to large real-world codebases.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "ARC-AGI {year}"
- "program synthesis LLM {year}"
- "neuro-symbolic {year}"
