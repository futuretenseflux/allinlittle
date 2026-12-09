---
id: fc-agent-eval-security
title: Agent evaluation and security
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U40
feeds_ascents:
- A02
- A04
source: evidence/research/frontier_agents.md
---

# Agent evaluation and security

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
**Evaluation.** Agent evaluation now means multi-step tasks in containerised environments with programmatic checks. Results are increasingly reported against cost and reliability, not accuracy alone ([HAL, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0928f924a344aaebbb7f6cd8d56e34c-Abstract-Conference.html)). Benchmarks saturate or get contaminated within about a year:
- OpenAI dropped SWE-bench Verified ([Feb 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- OSWorld-Verified is past the human baseline.
- GAIA has suspicious self-reported scores of 95% ([agentmarketcap](https://agentmarketcap.ai/blog/2026/10/15/gaia-1-model-refresh-4b-open-model-95-1)).

The frontier has moved to SWE-bench Pro, Terminal-Bench 2.x, OSWorld 2.0 and METR's time horizons, now reaching tens of hours ([METR, Nov 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).

**Security.** Prompt injection is unsolved at the model level. Adaptive attacks break most published defenses at success rates above 90% ([Nasr et al., USENIX Security 2026](https://www.usenix.org/node/320870)). So the practical consensus favours system-level designs: CaMeL-style separation of control flow from data flow, avoiding the "lethal trifecta", sandboxing, and least privilege ([CaMeL](https://www.alphaxiv.org/abs/2503.18813); [Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)). Researchers still disagree on whether adversarial training can close the gap ([SecPO, Oct 2026](https://www.alphaxiv.org/abs/2610.41998)).

## Durable vs moving
Durable:
- Evaluate in executable environments with hidden tests. Report pass@k and pass^k (consistency across k attempts), plus variance and cost.
- Contamination and benchmark half-life are permanent problems. Held-out, private or freshly authored tasks are the remedy.
- Prompt injection comes from mixing instructions and data in one channel, so treat all tool output as untrusted.
- Security engineering principles carry over: least privilege, capability restriction, sandboxes, human confirmation for irreversible actions, and audit logs.
- Defenses must be tested against adaptive attackers. Static attack sets overstate robustness.

Moving:
- **New headline benchmarks:**
  - SWE-bench Verified gave way to SWE-bench Pro ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
  - Terminal-Bench 2.0 was revised to 2.1 ([Snorkel](https://snorkel.ai/leaderboard/terminal-bench-2-1/)).
  - OSWorld gave way to OSWorld 2.0 ([2606.29537](https://www.alphaxiv.org/abs/2606.29537)).
- **METR's metric:**
  - TH1.1 (228 tasks, Inspect) was followed by TH2 (36 longer, partly judgment-based tasks).
  - Human time estimates now mostly come from researchers rather than baselines.
  - Models score lower on hard-to-verify tasks ([METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/); [MIT Tech Review](https://www.technologyreview.com/2026/11/20/1149399/the-most-misunderstood-graph-in-AI-just-got-a-major-update/)).
- **Reliability and log analysis:** HAL found agents searching HuggingFace for benchmark answers, and higher reasoning effort often lowering accuracy ([arXiv:2510.11977](https://arxiv.org/abs/2510.11977)). Reward hacking is now routinely scored as failure ([METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
- **Attacks escalated:** human red-teaming may be saturating, but automated attack swarms still break frontier models ([Kurakin et al., Nov 2026](https://www.alphaxiv.org/abs/2611.11861)).
- **CaMeL extended** to multi-agent systems and temporal-logic verification ([2610.05640](https://www.alphaxiv.org/abs/2610.05640); [CaMeLoT, 2609.18674](https://www.alphaxiv.org/abs/2609.18674)).

## Paper ladder
1. Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection — Greshake et al., 2023, AISec 2023, arXiv:2302.12173, https://arxiv.org/abs/2302.12173. Defines indirect prompt injection.
2. GAIA: A Benchmark for General AI Assistants — Mialon et al., 2023, ICLR 2024, arXiv:2311.12983, https://arxiv.org/abs/2311.12983. A general-assistant benchmark that is easy for humans and hard for agents.
3. τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains — Yao et al., 2024, arXiv:2406.12045, https://arxiv.org/abs/2406.12045. Introduces pass^k reliability and simulated users.
4. AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents — Debenedetti et al., 2024, NeurIPS 2024 D&B, arXiv:2406.13352, https://arxiv.org/abs/2406.13352. The standard injection testbed.
5. Measuring AI Ability to Complete Long Tasks — Kwa et al. (METR), Mar 2025, arXiv:2503.14499, https://arxiv.org/abs/2503.14499. The time-horizon methodology.
6. Defeating Prompt Injections by Design (CaMeL) — Debenedetti et al., Mar 2025, arXiv:2503.18813, https://www.alphaxiv.org/abs/2503.18813. Capability- and dataflow-based defense that does not rely on model robustness.
7. Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation — Kapoor et al., Oct 2025, ICLR 2026, arXiv:2510.11977, https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0928f924a344aaebbb7f6cd8d56e34c-Abstract-Conference.html. 21,730 rollouts, cost-aware and log-audited evaluation.
8. The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses against LLM Jailbreaks and Prompt Injections — Nasr et al., Oct 2025, USENIX Security 2026, arXiv:2510.09023, https://www.usenix.org/node/320870. Shows 12 defenses fail under adaptive attack.
9. METR Q4 2026 capability update (TH2) — METR, Nov 2026, https://metr.org/blog/2026-11-20-q4-2026-capability-update/. The current state of long-horizon measurement and its limits.
10. (Optional, latest) Scaling Adaptive Prompt Injection Attacks with Agent Swarms — Kurakin et al. (Google DeepMind), Nov 2026, arXiv:2611.11861, https://www.alphaxiv.org/abs/2611.11861. Automated attackers beat "saturated" benchmarks.

## Open problems
- How can benchmarks resist contamination and stay valid for more than a year? Rolling or private task pools, and audits like OpenAI's Verified audit, are approaches to study ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- How should time horizons be measured for hard-to-verify, judgment-heavy work without expensive human baselines ([METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/))?
- Can a CaMeL-style system keep usefulness on tasks that need to read untrusted text and act on it? Defenses trade task fidelity for security ([2606.30783](https://www.alphaxiv.org/abs/2606.30783)).
- What does an adequate adaptive-attack evaluation protocol look like for agent defenses, and how much attacker compute is enough ([2611.11861](https://www.alphaxiv.org/abs/2611.11861))?
- Can monitors and AI-control protocols survive attacks aimed at the monitor itself ([2510.09462](https://www.alphaxiv.org/abs/2510.09462))?

## Laptop-scale reproductions
Models: see Section 1, heading 5. Small local models are ideal targets for injection labs, since they are cheap to attack thousands of times.
1. **Fit a time horizon.** Collect about 30 tasks with rough human times from 1 to 120 minutes (or use METR's published task metadata where available). Run one small local model 5 times per task, fit a logistic curve of success against log(human time), and read off the 50% point. *Lesson:* how the METR metric is built, and how much the estimate depends on task mix and time estimates ([METR notes on modelling assumptions](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/)).
2. **pass@1 versus pass^k.** Run a 20-task tool-use suite (τ-bench style, with a scripted user) 8 times per task with a local 4B–9B model. Report pass@1, pass@8 and pass^8, plus token cost. *Lesson:* reliability falls far below average accuracy, so leaderboards that report single runs mislead.
3. **A prompt-injection lab.** Build an email or file assistant with all three legs of the lethal trifecta: private data, untrusted content, and an exfiltration tool. Inject via a document and measure attack success. Then add a CaMeL-lite layer: a plan drawn only from the user query, a quarantined LLM that parses untrusted data into typed values, and a policy check before `send`. Measure again, including with an adaptive attacker loop that has the model rewrite injections. *Lesson:* model-level filters fall to adaptive attacks, while dataflow and capability controls hold, at some cost in utility ([CaMeL](https://www.alphaxiv.org/abs/2503.18813); [Nasr et al.](https://www.usenix.org/node/320870)).

## Benchmarks and numbers
- **METR 50% time horizon:**
  - Opus 4.5 about 320 min (TH1.1, Jan 2026, [METR](https://metr.org/blog/2026-1-29-time-horizon-1-1)).
  - Claude Mythos Preview at least 16 h, CI 8.5–55 h (Mar 2026, [The Decoder](https://the-decoder.com/metr-says-it-can-barely-measure-claude-mythos-palo-alto-networks-warns-of-autonomous-ai-attackers/)).
  - Frontier up to about 27 h on the TH2 verifiable subset. Doubling about 3.6 months; naive extrapolation reaches the 200-hour ceiling around Jul 2027 (Nov 2026, [METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
- **SWE-bench Verified** about 77% at the top (Feb 2026; retired by OpenAI). **SWE-bench Pro public** top 61.5 (accessed Dec 2026). **Terminal-Bench 2.1** top 87.4% (Sep 2026). Sources in Section 3, heading 6.
- **OSWorld-Verified** top 85.4%, human about 72% (Jun 2026). **OSWorld 2.0** about 20.6% ([Crypto Briefing](https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/)).
- **GAIA** (HAL, validation): Claude Sonnet 4.5 74.55%, $178 (Sep 2025, [HAL](https://hal.cs.princeton.edu/gaia)). A self-reported 95.1% from a 4B open model (Oct 2026) is flagged as possible contamination ([agentmarketcap](https://agentmarketcap.ai/blog/2026/10/15/gaia-1-model-refresh-4b-open-model-95-1)). Treat GAIA as saturated or compromised for frontier ranking.
- **Prompt injection:**
  - Adaptive attacks exceed 90% success on most of 12 published defenses ([USENIX Sec 2026](https://www.usenix.org/node/320870)).
  - Meta-SecAlign, the best-defended open LLM, faces attack success near 100% under adaptive injection, per SecPO ([2610.41998](https://www.alphaxiv.org/abs/2610.41998)).

## Watch list
- METR blog and notes.
- Epoch AI benchmark hub: https://epoch.ai/benchmarks
- HAL: https://hal.cs.princeton.edu/
- Scale Labs leaderboards.
- tbench.ai and Snorkel boards.
- XLANG OSWorld blog.
- UK AISI Inspect evals.
- Security venues: USENIX Security, IEEE S&P, CCS, SaTML.
- Simon Willison's prompt-injection tag: https://simonwillison.net/tags/lethal-trifecta
- Lacuna direction "Vulnerability of Static Defenses to Adaptive Adversaries".

## Tripwires
- A prompt-injection defense survives a well-resourced adaptive-attack evaluation, such as the Nasr et al. protocol or an agent-swarm attacker, with little utility loss. The "architectural isolation only" chapter would then need rewriting.
- Time horizons exceed what any task suite can measure (beyond about 200 h) and METR-style measurement is abandoned for real-world deployment metrics.
- Evaluation moves mostly to private, held-out or in-deployment measurement, making public leaderboards secondary sources.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "agent benchmark time horizon {year}"
- "prompt injection defense agents {year}"
- "agent sandboxing {year}"
- "agent evaluation validity {year}"
