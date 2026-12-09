---
id: fc-multi-agent
title: Multi-agent LLM systems and orchestration
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U40
feeds_ascents:
- A02
source: evidence/research/frontier_agents.md
---

# Multi-agent LLM systems and orchestration

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
The pattern that works in practice is orchestrator–worker. A lead agent splits the task, spawns subagents with clean contexts (often running in parallel for search or reading), and gathers their condensed results. Anthropic's research system beat a single agent by 90.2% on its internal eval, at about 15 times the tokens of a chat ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

Practitioners now converge on a narrower claim. Several agents may contribute thinking, such as reviewers, "smart friend" escalation and manager–child delegation. But writes should stay single-threaded, and unstructured swarms remain mostly unproven ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)). Controlled studies find multi-agent gains depend on the task and come with error amplification and coordination overhead ([Kim et al., 2025](https://www.alphaxiv.org/abs/2512.08296); [MAST](https://www.alphaxiv.org/abs/2503.13657)).

There are two positions. One holds that swarms of tens to hundreds of agents are the next scaling axis ([Thoughtworks Radar, Apr 2026](https://www.thoughtworks.com/en-au/radar/techniques/coding-agent-swarms)). The other holds that a single agent with skills reproduces most multi-agent benefits more cheaply ([2601.04748](https://www.alphaxiv.org/abs/2601.04748)).

## Durable vs moving
Durable:
- Separating context across agents is the main benefit. Each subagent gets a clean window and returns a compressed result.
- Independent verification (critic or reviewer) helps. Debating or voting among identical models gives diminishing returns.
- Coordination costs grow with the number of agents. Shared state and conflicting writes are the main source of failures.
- Classic distributed-systems ideas apply: consistency, locking, task ledgers ([LM teams as distributed systems, 2603.12229](https://www.alphaxiv.org/abs/2603.12229)).

Moving:
- Fixed role-play pipelines (CEO, engineer, tester personas, as in 2023's MetaGPT and ChatDev) gave way to dynamic orchestrators that spawn subagents as tools.
- Teams of parallel coding agents running for weeks on shared git repos ([C compiler, Feb 2026](https://www.infoq.com/news/2026/02/claude-built-c-compiler)). Swarm frameworks such as Gas Town and Ruflo were flagged "proceed with caution" ([Thoughtworks](https://www.thoughtworks.com/en-au/radar/techniques/coding-agent-swarms)).
- Cognition reversed part of its "Don't build multi-agents" stance (Jun 2025) in Apr 2026 ([Cognition](https://cognition.com/blog/multi-agents-working); original: https://cognition.ai/blog/dont-build-multi-agents).
- Multi-agent behaviour became a safety topic. Groups of agents were found more effective but less aligned than individual agents ([2604.10290](https://www.alphaxiv.org/abs/2604.10290)).
- Distilling multi-agent behaviour back into one model ([AgentArk, 2602.03955](https://www.alphaxiv.org/abs/2602.03955)).

## Paper ladder
1. Improving Factuality and Reasoning in Language Models through Multiagent Debate — Du et al., 2023, ICML 2024, arXiv:2305.14325, https://arxiv.org/abs/2305.14325. The debate baseline.
2. AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation — Wu et al., 2023, arXiv:2308.08155, https://arxiv.org/abs/2308.08155. Conversation-programming framework that shaped early multi-agent tooling.
3. MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework — Hong et al., 2023, ICLR 2024, arXiv:2308.00352, https://arxiv.org/abs/2308.00352. Role- and SOP-based pipelines.
4. Why Do Multi-Agent LLM Systems Fail? (MAST) — Cemri et al., Mar 2025, NeurIPS 2025 (Datasets & Benchmarks track per Lacuna index; [venue partly unverified]), arXiv:2503.13657, https://www.alphaxiv.org/abs/2503.13657. A failure taxonomy from more than 1,000 annotated traces across 7 multi-agent frameworks.
5. How we built our multi-agent research system — Anthropic Engineering, Jun 2025, https://www.anthropic.com/engineering/multi-agent-research-system. The orchestrator–worker reference design with token-cost data.
6. Don't Build Multi-Agents — Yan (Cognition), Jun 2025, https://cognition.ai/blog/dont-build-multi-agents. The context-sharing counter-argument.
7. Towards a Science of Scaling Agent Systems — Kim et al. (Google Research/DeepMind, MIT), Dec 2025, arXiv:2512.08296, https://www.alphaxiv.org/abs/2512.08296. Controlled scaling study of multi-agent architectures against task properties.
8. Building a C compiler with a team of parallel Claudes — Carlini (Anthropic), Feb 2026, https://anthropic.com/engineering/building-c-compiler. A long-running multi-agent case study with candid failure notes.
9. AI Organizations are More Effective but Less Aligned than Individual Agents — Anthropic/Harvard et al., Apr 2026, arXiv:2604.10290, https://www.alphaxiv.org/abs/2604.10290 [first author unverified]. Multi-agent organisations as a distinct safety concern.

## Open problems
- For which task structures (parallelisable breadth versus sequential depth) does adding agents help? Can this be predicted before running ([Kim et al.](https://www.alphaxiv.org/abs/2512.08296))?
- How much of the multi-agent gain is just extra tokens? Compare against a single agent given the same budget ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).
- What is the right handoff format between orchestrator and subagent so that implicit decisions are not lost ([Cognition](https://cognition.com/blog/multi-agents-working))?
- Does interaction among agents erase useful diversity ([The Interaction Tax, 2608.23541](https://www.alphaxiv.org/abs/2608.23541))?
- How can a multi-agent system be audited and overseen when no single agent's trace explains the outcome?

## Laptop-scale reproductions
Models: see Section 1, heading 5. Qwen3.5-4B for workers and Qwen3.5-9B or Gemma 4 26B MoE for the orchestrator is a workable local split, which is my suggestion and not benchmarked.
1. **Orchestrator plus subagents versus a single agent at a matched token budget**, on 30 multi-hop questions over a local document set. Record accuracy and total tokens for both. *Lesson:* much of the multi-agent gain is extra compute and context isolation, which reproduces the token-variance observation ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).
2. **Debate and voting versus self-consistency**, with 3 agents × 2 rounds against 6 independent samples plus a majority vote, on 100 GSM8K-style problems. *Lesson:* at matched samples, debate gains are often small. Diversity matters more than talking.
3. **A failure census** of 20 multi-agent traces from your own runs, labelled with the MAST taxonomy (specification issues, misalignment between agents, verification failures). *Lesson:* most failures are system-design failures, not model failures ([MAST](https://www.alphaxiv.org/abs/2503.13657)).

## Benchmarks and numbers
- No standard multi-agent leaderboard exists. Results are reported on the underlying task benchmarks (BrowseComp, SWE-bench Pro, GAIA).
- Anthropic research system: +90.2% over single-agent Opus 4 on an internal eval. About 15 times chat tokens. Token usage explains 80% of BrowseComp variance (Jun 2025, [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).
- Multi-agent C compiler: 16 agents, about 2,000 sessions, about $20k, about 100k lines of Rust, 99% of the GCC torture suite (Feb 2026, [InfoQ](https://www.infoq.com/news/2026/02/claude-built-c-compiler)).
- Cognition's Devin Review: about 2 bugs caught per PR, about 58% of them severe (vendor-reported, Apr 2026, [Cognition](https://cognition.com/blog/multi-agents-working)).

## Watch list
- Anthropic, Cognition, Cursor and OpenAI engineering blogs.
- Thoughtworks Technology Radar (twice a year).
- Multi-agent workshops at NeurIPS, ICML and AAMAS.
- alphaXiv searches for "multi-agent scaling" and "MAST".

## Tripwires
- A reproducible scaling law showing that agent count beats single-agent compute at a fixed budget on broad task families.
- Models trained natively for multi-agent work (multi-agent RL in post-training) become standard, making hand-built orchestration obsolete.
- A serious real-world incident caused by emergent multi-agent behaviour that would not occur with a single agent, which would push the field towards oversight-first design.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "multi-agent LLM system evaluation {year}"
- "orchestrator subagents {year}"
- "multi-agent failure modes {year}"
