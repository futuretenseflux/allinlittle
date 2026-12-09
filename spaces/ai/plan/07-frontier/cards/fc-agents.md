---
id: fc-agents
title: 'LLM agents: loop, planning, memory, context'
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U40
feeds_ascents:
- A02
source: evidence/research/frontier_agents.md
---

# LLM agents: loop, planning, memory, context

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
The standard agent is still a single loop: a model reasons, calls tools, reads the results and repeats until it decides it is done. The ReAct pattern now runs inside products such as Claude Code, Codex CLI and Devin. Most recent gains come from two sources. One is models trained with reinforcement learning on long tool-using trajectories. The other is "context engineering", meaning deciding what goes into the window at each step. The usual techniques are compaction, notes kept outside the window, retrieving information just before it is needed, and subagents that start with clean contexts ([Anthropic, Sep 2025](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Long-running work now relies on harnesses built around progress files, separate planner and evaluator agents, and context resets ([Anthropic, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)). METR estimates that frontier time horizons double about every 3.6 months ([METR, Nov 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)). The field disagrees on memory. One camp favours learned memory managers ([AgeMem](https://www.alphaxiv.org/abs/2601.01885)). The other favours plain files plus curated, evolving contexts ([ACE](https://www.alphaxiv.org/abs/2510.04618)).

## Durable vs moving
Durable (5+ years):
- The loop of observing, thinking, acting and observing again (ReAct), with tool results fed back as text.
- The context window is a scarce working memory. Memory outside it splits into episodic, semantic and procedural kinds.
- Errors compound over long horizons, so success falls with task length. This is the basis of METR's time-horizon metric.
- Self-critique and verification steps help when the verifier is independent of the generator.

Moving (last 18 months):
- The term shifted from "prompt engineering" to "context engineering" and then to "harness engineering". Harnesses are now tuned automatically ([AHE, Apr 2026](https://www.alphaxiv.org/abs/2604.25850)).
- Builders now remove scaffolding as models improve. Anthropic dropped its sprint structure once Opus 4.6 arrived ([Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)).
- Memory is shifting from vector-store recall towards evolving playbooks and RL-trained memory operations ([ACE, ICLR 2026](https://www.alphaxiv.org/abs/2510.04618); [Agentic Memory, Jan 2026](https://www.alphaxiv.org/abs/2601.01885)).
- Procedural memory is now packaged as portable "Agent Skills" folders. Anthropic says more than 70 platforms support them ([Anthropic, Oct 2026](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)).
- Autonomous runs grew from minutes to many hours. METR puts Claude Mythos Preview's 50% horizon at 16 hours or more ([The Decoder, May 2026](https://the-decoder.com/metr-says-it-can-barely-measure-claude-mythos-palo-alto-networks-warns-of-autonomous-ai-attackers/)).

## Paper ladder
1. ReAct: Synergizing Reasoning and Acting in Language Models — Yao et al., 2022, ICLR 2023, arXiv:2210.03629, https://arxiv.org/abs/2210.03629. The canonical reason-then-act loop that every later agent builds on.
2. Reflexion: Language Agents with Verbal Reinforcement Learning — Shinn et al., 2023, NeurIPS 2023, arXiv:2303.11366, https://arxiv.org/abs/2303.11366. Self-reflection stored as memory between attempts.
3. Generative Agents: Interactive Simulacra of Human Behavior — Park et al., 2023, UIST 2023, arXiv:2304.03442, https://arxiv.org/abs/2304.03442. A memory stream with retrieval scored by recency, importance and relevance, plus reflection.
4. MemGPT: Towards LLMs as Operating Systems — Packer et al., 2023, arXiv:2310.08560, https://arxiv.org/abs/2310.08560. Treats the context window as virtual memory that the agent pages in and out.
5. Measuring AI Ability to Complete Long Tasks — Kwa et al. (METR), 2025, arXiv:2503.14499, https://arxiv.org/abs/2503.14499 (living version: https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/). Introduces the 50% time horizon as the standard long-horizon autonomy metric.
6. Effective context engineering for AI agents — Anthropic Engineering, Sep 2025, https://anthropic.com/engineering/effective-context-engineering-for-ai-agents. Practitioner account of context rot, compaction, notes and subagents.
7. Agentic Context Engineering (ACE): Evolving Contexts for Self-Improving Language Models — Zhang et al., 2025, ICLR 2026, arXiv:2510.04618, https://www.alphaxiv.org/abs/2510.04618. Contexts grown as playbooks by small incremental edits, which avoids context collapse and brevity bias.
8. Memory in the Age of AI Agents (survey) — Hu et al., Dec 2025, arXiv:2512.13564, https://www.alphaxiv.org/abs/2512.13564. Organises a fragmented memory literature.
9. Agentic Memory: Learning Unified Long-Term and Short-Term Memory Management for LLM Agents — Alibaba/Wuhan Univ., Jan 2026, arXiv:2601.01885, https://www.alphaxiv.org/abs/2601.01885 [first author unverified]. Memory operations exposed as actions and learned with RL.

## Open problems
- When does a learned memory policy beat a plain notes file plus grep? MemoryArena ([2602.16313](https://www.alphaxiv.org/abs/2602.16313)) and the memory-substrate evaluation ([2608.15008](https://www.alphaxiv.org/abs/2608.15008)) are starting points.
- How to compact a trajectory without losing the one decision-relevant fact? Which summaries preserve what matters ([proactive memory, 2607.08716](https://www.alphaxiv.org/abs/2607.08716))?
- Can an agent judge when it is done? Premature success claims and repeated loops remain common ([VLAA-GUI, 2604.21375](https://www.alphaxiv.org/abs/2604.21375)).
- Why do agents underuse their token budgets on long tasks, and does better elicitation change measured horizons ([METR, Nov 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/))?
- How should agents learn across episodes (procedural skills, playbooks) without accumulating wrong lessons?

## Laptop-scale reproductions
Small open-weight models that can drive a teaching agent loop as of Dec 2026:
- **Laptop CPU, 8–16 GB RAM, via Ollama or llama.cpp:**
  - Qwen3.5 small series: 0.8B, 2B, 4B and 9B, released 2 Mar 2026, Apache 2.0. At Q4 the 2B model peaks at about 1.9 GB of RAM in CPU tests ([tech-insider, Sep 2026](https://tech-insider.org/gemma-4-vs-phi-4-mini-vs-qwen3-5-2026/)).
  - Gemma 4 E2B and E4B: released 2 Apr 2026, Apache 2.0, with native function calling ([KDnuggets, May 2026](https://www.kdnuggets.com/5-small-language-models-for-agentic-tool-calling)).
  - Qwen3-4B-Instruct-2507 and SmolLM3-3B: both Apache 2.0 with tool calling (same source).
  - Use 4B–9B for multi-step demos. Keep 2B and smaller for single-tool demos.
- **32 GB laptop, or a free Colab T4 with partial CPU offload** (fitting on a T4 is my estimate, not a measured figure):
  - Gemma 4 26B MoE with about 3.8B active parameters. It was the best open model in AgentFloor, matching GPT-5 within ±10 points on the simple tool tiers ([arXiv:2605.00334](https://arxiv.org/abs/2605.00334)).
  - gpt-oss-20b, also tested in AgentFloor.
  - Qwen3.6-35B-A3B, released 17 Apr 2026. It self-reports 73.4 on SWE-bench Verified and 51.5 on Terminal-Bench 2.0 ([Alibaba blog](https://www.alibabacloud.com/blog/qwen3-6-35b-a3b-thinking-open-weights-uncompromised-agentic-coding_603043)).
  - The newest option is Qwen4-35B-A3B, released 3 Dec 2026 under Apache 2.0 with about 3B active parameters ([NYU Shanghai RITS](https://rits.shanghai.nyu.edu/ai/qwen4-35b-a3b-open-weights-day-one-support/)).
- **Caveat:** AgentFloor found that no model in its open set of 0.27B–32B handled branching, multi-source or long-horizon tiers reliably without help. A 2B model cleared 70% on simple chaining ([arXiv:2605.00334](https://arxiv.org/abs/2605.00334)). Design teaching tasks to sit inside that envelope.

Reproductions:
1. **A ReAct loop in about 100 lines** with Qwen3.5-4B or Gemma 4 E4B in Ollama, using three tools (calculator, file read, web stub), on 20 small tasks. Log each step and classify failures as malformed call, wrong tool, premature stop or loop. *Lesson:* an agent is a loop plus tool schemas plus a stopping rule, and most failures happen at the interface rather than in reasoning.
2. **Context rot and compaction.** Plant a key fact early in a long synthetic trajectory with distractor tool outputs. Compare three strategies: full history, rolling summary, and a NOTES.md file the agent writes and rereads. Measure recall as the trajectory grows. *Lesson:* treat context as an attention budget, and note that external notes often beat summaries ([Anthropic](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
3. **An ACE-style playbook versus monolithic rewriting** on about 30 small task instances, such as a toy calendar or shopping API. After each failure, either add an itemised lesson to a playbook or have the model rewrite the whole context. *Lesson:* repeated rewriting collapses useful detail, while incremental curation does not ([ACE](https://www.alphaxiv.org/abs/2510.04618)).

## Benchmarks and numbers
- **METR time horizon:**
  - TH1.1 (Jan 2026) re-estimate: Claude Opus 4.5 at about 320 minutes, 95% CI 170–729. Doubling time about 89 days on the trend since 2024 ([METR, 29 Jan 2026](https://metr.org/blog/2026-1-29-time-horizon-1-1)).
  - Claude Mythos Preview (early): at least 16 hours, CI 8.5–55 hours, measured Mar 2026. METR says measurements above 16 hours are unreliable with its suite ([The Decoder, May 2026](https://the-decoder.com/metr-says-it-can-barely-measure-claude-mythos-palo-alto-networks-warns-of-autonomous-ai-attackers/); [METR time-horizons page](https://metr.org/time-horizons/)).
  - Q4 2026 update with the new TH2 suite: frontier models reach up to about 27 hours on the verifiable subset. The combined doubling time is about 3.6 months (95% CI 2.1–4.9) ([METR, 20 Nov 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
- **Memory benchmarks:** MemoryArena, Feb 2026 ([2602.16313](https://www.alphaxiv.org/abs/2602.16313)). No consensus leader.

## Watch list
- METR blog and notes: https://metr.org/
- Anthropic Engineering blog: https://www.anthropic.com/engineering
- Cognition blog: https://cognition.com/blog
- alphaXiv trending feed for cs.AI and cs.CL
- ICLR, ICML and NeurIPS agent workshops
- Memory surveys, re-issued roughly every six months ([2512.13564](https://www.alphaxiv.org/abs/2512.13564), [2602.06052](https://www.alphaxiv.org/abs/2602.06052))

## Tripwires
- Models that keep weight-level memory, learning continually during deployment, so that external memory and context engineering are no longer needed.
- Time-horizon growth stalls for a year or more, or reverses on hard-to-verify tasks. That would refute the exponential framing that much curriculum material now assumes.
- Reliable self-verification on open-ended tasks, removing the need for separate evaluator agents.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "LLM agent long-horizon {year}"
- "context engineering agents {year}"
- "agent memory architecture {year}"
- "agent harness design {year}"
