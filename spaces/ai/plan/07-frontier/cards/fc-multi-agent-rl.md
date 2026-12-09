---
id: fc-multi-agent-rl
title: Multi-agent RL, games, open-endedness
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units: []
feeds_ascents:
- A05
source: evidence/research/frontier_rl.md
---

# Multi-agent RL, games, open-endedness

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Classic MARL still rests on centralised-training/decentralised-execution actor-critics (MAPPO, QMIX) and, in competitive games, on population-based self-play and game-theoretic meta-solvers (PSRO, fictitious play, CFR descendants). These ideas built AlphaStar, OpenAI Five, Pluribus and Cicero. Since 2025 the field has moved in three directions. (1) JAX-vectorised environments (JaxMARL, Multi-Agent Craftax, Nov 2025) make "hyperscale" MARL cheap. (2) Language models enter as players and as algorithm designers: self-play on zero-sum language games to train reasoning (SPIRAL), multi-agent RL fine-tuning of LLM teams, and DeepMind using LLM-driven evolution to discover new MARL/equilibrium algorithms (2602.16928) and code-space PSRO (2603.10098). (3) Open-endedness merged with LLM-guided evolutionary search: AlphaEvolve (May 2025) found new algorithms and mathematical constructions, and Darwin Gödel Machine-style agents rewrite their own code. A 2025 result disputes the need for specialised imperfect-information algorithms: well-tuned generic policy gradient competes with them (2502.08938).

## Durable vs moving
Durable:
- Solution concepts: Nash, correlated and coarse-correlated equilibria; exploitability as the metric in zero-sum games; regret minimisation (CFR) for imperfect information.
- Non-stationarity as the core MARL difficulty; CTDE and value factorisation as standard cooperative tools.
- Population/league training and meta-game analysis (PSRO, AlphaStar league) against strategy cycles.
- Open-endedness principles: quality-diversity (MAP-Elites), novelty search, co-evolving environments and agents (POET), learnability-based curricula (PAIRED/PLR, unsupervised environment design).

Moving:
- LLMs as mutation operators in evolutionary search with automated evaluators (AlphaEvolve 2506.13131; follow-ups in maths 2511.02864 and matrix-multiplication bounds 2608.16884).
- Self-improving/self-modifying coding agents (Darwin Gödel Machine 2505.22954; Huxley-Gödel Machine 2510.21614; Hyperagents 2603.19461) and scepticism about whether they "improve at improving" (2612.06167).
- LLM self-play and multi-agent RL fine-tuning (SPIRAL 2506.24119; MARFT 2504.16129; Multi-Agent Evolve 2510.23595).
- Automated discovery of MARL algorithms by LLMs (2602.16928, 2603.10098).
- Hyperscale JAX benchmarks (Multi-Agent Craftax 2511.04904).

## Paper ladder
1. A Unified Game-Theoretic Approach to Multiagent Reinforcement Learning (PSRO) — Lanctot et al., 2017, NeurIPS, arXiv 1711.00832. https://arxiv.org/abs/1711.00832 — the population + meta-solver framework.
2. Superhuman AI for multiplayer poker (Pluribus) — Brown & Sandholm, 2019, Science. https://www.science.org/doi/10.1126/science.aay2400 — CFR-based search beyond two-player zero-sum.
3. Grandmaster level in StarCraft II using multi-agent RL (AlphaStar) — Vinyals et al., 2019, Nature. https://www.nature.com/articles/s41586-019-1724-z — league self-play at scale.
4. Paired Open-Ended Trailblazer (POET) — Wang et al., 2019, arXiv 1901.01753. https://arxiv.org/abs/1901.01753 — co-evolution of environments and agents.
5. The Surprising Effectiveness of PPO in Cooperative Multi-Agent Games (MAPPO) — Yu et al., 2022, NeurIPS D&B, arXiv 2103.01955. https://arxiv.org/abs/2103.01955 — simple on-policy baseline that set the cooperative standard.
6. Human-level play in Diplomacy by combining language models with strategic reasoning (Cicero) — Meta FAIR Diplomacy Team (Bakhtin et al.), 2022, Science. https://www.science.org/doi/10.1126/science.ade9097 — game theory meets language.
7. AlphaEvolve: A coding agent for scientific and algorithmic discovery — Novikov et al., 2025, arXiv 2506.13131. https://arxiv.org/abs/2506.13131 — LLM-driven evolutionary search producing verified new results.
8. Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents — Zhang et al., 2025, arXiv 2505.22954. https://arxiv.org/abs/2505.22954 — open-ended archive of self-modifying coding agents.
9. SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn RL — Liu et al., 2025, arXiv 2506.24119. https://arxiv.org/abs/2506.24119 — self-play on games as a curriculum for LLM reasoning (ICLR 2026 poster: https://iclr.cc/virtual/2026/poster/10011289).

Also: Discovering Multiagent Learning Algorithms with Large Language Models — Google DeepMind, 2026, arXiv 2602.16928, https://arxiv.org/abs/2602.16928.

## Open problems
- Do LLM-discovered MARL algorithms (2602.16928) generalise beyond the games they were evolved on, and can their improvements be explained?
- How to measure open-endedness (novelty that stays interesting) in LLM-driven evolutionary systems, rather than just benchmark gains? See Open-Endedness Bench, 2610.02588.
- Can generic PPO-style self-play really match CFR/PSRO-family methods on large imperfect-information games, and under what tuning budget (2502.08938)?
- What prevents cooperation collapse among LLM agents in social dilemmas, and do reputation mechanisms scale (AAMAS 2026 nominee)?
- When does self-play on synthetic games transfer to general reasoning, and when is it just format learning?

## Laptop-scale reproductions
- CFR vs fictitious play on Kuhn/Leduc poker with OpenSpiel (CPU, minutes): plot exploitability vs iterations. Lesson: equilibrium-finding converges; naive self-play can cycle.
- IPPO vs MAPPO on JaxMARL MPE simple-spread or Overcooked (Colab GPU, under 1 h): watch the effect of a centralised critic. Lesson: CTDE, and how strong simple baselines are.
- Minimal LLM-guided evolution (OpenEvolve-style loop or a hand-written loop with a free-tier API) on a small packing or bin-packing heuristic with an automatic scorer. Lesson: a cheap, reliable evaluator is what makes AlphaEvolve-style search work.

## Benchmarks and numbers
- AlphaEvolve: found a procedure for multiplying 4x4 complex matrices with 48 scalar multiplications and recovered about 0.7% of Google's worldwide compute through scheduling heuristics (May 2025), https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/.
- Darwin Gödel Machine: SWE-bench score improved from 20.0% to 50.0%, Polyglot from 14.2% to 30.7% via self-modification (May 2025), https://arxiv.org/abs/2505.22954.
- Cooperative MARL: SMACv2, Melting Pot, Overcooked, Hanabi; the JaxMARL suite (AAMAS 2024) gives large speed-ups over CPU implementations, https://dl.acm.org/doi/10.5555/3635637.3663188.
- Open-ended MARL: Multi-Agent Craftax (Nov 2025), https://arxiv.org/abs/2511.04904.
- Venue signals: the AAMAS 2026 (Paphos, Cyprus) best-paper winner was about human–LLM agent teams. Nominees included per-agent advantage estimation for MARL and reputation against cooperation collapse in LLM multi-agent systems, https://aihub.org/2026/06/05/congratulations-to-the-aamas2026-best-paper-award-winners/.

## Watch list
- AAMAS (IFAAMAS proceedings), EC (economics and computation), RLC, ICLR/NeurIPS Agent Learning in Open-Endedness (ALOE) workshops, GECCO for evolutionary methods.
- Groups: FLAIR/Oxford (Foerster; JaxMARL, Craftax), Google DeepMind game theory (Lanctot; OpenSpiel), Sakana AI and UBC (Clune; DGM, AI Scientist), CMU (Sandholm, Brown alumni), Meta FAIR.
- AlphaEvolve/OpenEvolve repositories and results pages; Terence Tao et al. maths exploration paper (2511.02864).

## Tripwires
- An LLM-discovered multi-agent or equilibrium algorithm adopted as the new standard baseline (for example replacing CFR+ or PSRO in poker-scale games).
- Self-improving agents showing sustained, compounding improvement in their own improvement rate on held-out tasks (a real recursive self-improvement result).
- Superhuman play in a large, general-sum, natural-language negotiation game with humans, using RL self-play rather than imitation.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "multi-agent reinforcement learning {year}"
- "self-play {year}"
- "open-endedness {year}"
- "LLM-guided evolutionary search {year}"
