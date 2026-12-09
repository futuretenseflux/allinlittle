---
id: fc-automated-math
title: Automated mathematics and formal reasoning
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units: []
feeds_ascents:
- A11
source: evidence/research/frontier_science_reasoning_classical_systems.md
---

# Automated mathematics and formal reasoning

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
In late 2026 there are two routes that are starting to merge. Informal reasoning LLMs reached IMO gold in natural language in July 2025 ([DeepMind](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/?asuniq=a0372b9e)). Formal provers in Lean (AlphaProof in [Nature](https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/), [Seed-Prover](https://www.arxiv.org/abs/2507.23726), [Aristotle](https://arxiv.org/abs/2510.01346), DeepSeek-Prover-V2) now solve most of PutnamBench ([leaderboard snapshot](https://benchmarklist.com/benchmarks/putnambench/)). The frontier has moved to research problems: agents have settled several open Erdős problems ([TechCrunch](https://www.techcrunch.com/2026/01/14/ai-models-are-starting-to-crack-high-level-math-problems/), [Feng et al.](https://arxiv.org/abs/2601.22401), [Tsoukalas et al.](https://arxiv.org/abs/2605.22763)). One camp holds that Lean verification is essential for trust. Others see informal models plus human checking as enough. Feng et al. warn that many "solutions" turned out to be rediscoveries of existing literature.

## Durable vs moving
- Durable: interactive theorem provers (Lean 4 plus Mathlib, Isabelle, Coq/Rocq) as ground truth; proof search over tactic states; expert iteration / RL from the verifier's signal; subgoal decomposition.
- Durable: benchmarks built from formalised competition problems (miniF2F, PutnamBench).
- Moving: competition maths is essentially saturated (IMO gold in 2025, both informal and formal) ([DeepMind](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/?asuniq=a0372b9e)).
- Moving: agentic autoformalisation of whole research results (Gauss formalised the strong Prime Number Theorem, [Math Inc](https://math-inc.github.io/strongpnt)).
- Moving: AI contributions to open problems, with careful accounting of novelty versus literature retrieval ([Feng et al.](https://arxiv.org/abs/2601.22401)).
- Moving: benchmark hygiene. FrontierMath v2 corrected errors affecting 42% of problems (Jun 2026, [Epoch](https://epoch.ai/benchmarks/frontiermath-tier-4/)).

## Paper ladder
1. Generative language modeling for automated theorem proving (GPT-f) — Polu & Sutskever, 2020, arXiv 2009.03393 — https://arxiv.org/abs/2009.03393 — first LLM-driven prover contributing to a formal library.
2. LeanDojo: theorem proving with retrieval-augmented language models — Yang et al., 2023, arXiv 2306.15626 — https://arxiv.org/abs/2306.15626 — open Lean tooling and premise retrieval; the standard starting kit.
3. DeepSeek-Prover-V2: formal reasoning via RL for subgoal decomposition — Ren et al., 2025, arXiv 2504.21801 — https://arxiv.org/abs/2504.21801 — open-weights recipe joining informal plans to formal proofs.
4. Seed-Prover: deep and broad reasoning for automated theorem proving — ByteDance Seed, 2025, arXiv 2507.23726 — https://www.arxiv.org/abs/2507.23726 — lemma-centric whole-proof refinement at IMO level.
5. Aristotle: IMO-level automated theorem proving — Harmonic, 2025, arXiv 2510.01346 — https://arxiv.org/abs/2510.01346 — formal IMO gold-level system, later used to formalise Erdős solutions.
6. Olympiad-level formal mathematical reasoning with reinforcement learning (AlphaProof) — Hubert et al., 2025, Nature — https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/ — AlphaZero-style RL in Lean with test-time RL.
7. Semi-autonomous mathematics discovery with Gemini: a case study on the Erdős problems — Feng et al., 2026, arXiv 2601.22401 — https://arxiv.org/abs/2601.22401 — honest accounting: 4 novel solutions out of about 700 open problems screened.
8. Advancing mathematics research with AI-driven formal proof search — Tsoukalas et al., 2026, arXiv 2605.22763 — https://arxiv.org/abs/2605.22763 — Lean agents settle 9 open Erdős problems and 44 OEIS conjectures at a few hundred dollars per problem.

## Open problems
- How can autoformalisation be checked to be faithful (that the Lean statement means what the informal one says) without a human reading every statement?
- Can provers build reusable libraries (new definitions and lemmas) rather than one-off proofs?
- How should the novelty of an AI-found proof be measured against existing literature ("subconscious plagiarism")?
- Can small open provers (7B or less) close the gap to frontier systems on PutnamBench with better search or verifier-guided RL?
- What benchmarks measure research-level maths without contamination once the problems are public?

## Laptop-scale reproductions
- Install Lean 4 plus Mathlib, then use an open prover (e.g. a DeepSeek-Prover-V2 7B checkpoint in Colab) on 20 miniF2F problems. Lesson: pass@k and the verifier as a perfect reward.
- Best-first tactic search with a small model or a free-tier API via LeanDojo, compared with whole-proof sampling. Lesson: search versus sampling trade-offs.
- Autoformalise 10 textbook statements with a free LLM tier and hand-audit faithfulness. Lesson: proofs that type-check can still prove the wrong theorem.

## Benchmarks and numbers
- IMO 2025: Gemini Deep Think gold-medal standard in natural language, certified by graders (Jul 2025): https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/?asuniq=a0372b9e
- PutnamBench (Lean, about 670 problems): Aleph Prover 668 solved; Leanstral 1.5 587/672; Seed-Prover 1.5 581 (snapshot May–Jul 2026, aggregator): https://benchmarklist.com/benchmarks/putnambench/ (check the official PutnamBench leaderboard).
- Erdős problems: 15 moved from open to solved over about three weeks around new year 2025/26, 11 crediting AI (Jan 2026): https://www.techcrunch.com/2026/01/14/ai-models-are-starting-to-crack-high-level-math-problems/
- FrontierMath v2 released 12 Jun 2026 (338 problems, 43 in Tier 4): https://epoch.ai/benchmarks/frontiermath-tier-4/. No current top score confirmed in this pass.

## Watch list
Lean Zulip "Machine Learning for Theorem Proving" stream; erdosproblems.com and Terence Tao's blog; PutnamBench and miniF2F leaderboards; Epoch AI FrontierMath; AITP, ITP, CICM and NeurIPS MATH-AI workshops; Harmonic, Math Inc, ByteDance Seed, DeepMind blogs; arXiv cs.LO, cs.AI, math.HO.

## Tripwires
- A major open conjecture (not an Erdős-style problem) is proved by an AI system with a Lean-checked proof that experts accept.
- Autoformalisation becomes reliable enough that journals require or routinely accept machine-checked proofs.
- Informal-only models become so reliable that formal verification stops mattering in practice.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "Lean theorem proving LLM {year}"
- "autoformalization {year}"
- "AI open problem mathematics {year}"
- "PutnamBench {year}"
