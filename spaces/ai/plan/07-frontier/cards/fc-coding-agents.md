---
id: fc-coding-agents
title: Coding and computer-use agents
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U40
feeds_ascents:
- A02
source: evidence/research/frontier_agents.md
---

# Coding and computer-use agents

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
**Coding agents.** Production coding agents (Claude Code, Codex CLI, Cursor, Devin) work through a shell and an editor inside a sandbox, run tests, and iterate. Terminal-Bench 2.1 tops out near 87% (Codex CLI with GPT-6 Astra, Sep 2026; [Snorkel/TB](https://snorkel.ai/leaderboard/terminal-bench-2-1/)). SWE-bench Verified has been retired by OpenAI over flawed tests and contamination, with SWE-bench Pro recommended in its place ([OpenAI, Feb 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)). Open models are trained with RL in large numbers of synthesised, verifiable repository environments ([SWE-smith](https://www.alphaxiv.org/abs/2504.21798); [SWE-Universe](https://www.alphaxiv.org/abs/2602.02361); [Self-play SWE-RL, ICML 2026](https://www.alphaxiv.org/abs/2512.18552)).

**Computer-use agents.** These act from screenshots through mouse and keyboard, sometimes mixed with API calls. They passed the roughly 72% human baseline on OSWorld-Verified (Agent S3 at 72.6% in Dec 2025; about 85% by mid-2026; [Crypto Briefing](https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/)). On long workflows they still fail most of the time: about 20.6% on OSWorld 2.0.

**Open debate:** whether pure screenshot-driven agents or hybrid GUI-plus-code agents generalise better ([UltraCUA](https://www.alphaxiv.org/abs/2510.17790); [Qwen-CUA](https://www.alphaxiv.org/abs/2608.02352)).

## Durable vs moving
Durable:
- The agent–computer interface matters as much as the model. Concise tool outputs, edit commands with linting, and paging all change results (SWE-agent).
- Execution feedback (tests, compilers, interpreters) is the best available verifier.
- Simple pipelines such as localise, repair, validate (Agentless) are strong baselines.
- Grounding, meaning mapping intent to the right screen element, is the core computer-use difficulty.

Moving:
- **Benchmarks:** the field moved from SWE-bench Verified to SWE-bench Pro and Terminal-Bench 2.x. TB 2.1 repaired 28 of 89 tasks, so its scores are not comparable with 2.0 ([Snorkel](https://snorkel.ai/leaderboard/terminal-bench-2-1/)).
- **Training:** RL environments synthesised at scale (SWE-Universe, daVinci-Env, CodeMidas) and self-play bug injection and repair ([SSR](https://www.alphaxiv.org/abs/2512.18552)).
- **Autonomy:** multi-week, multi-agent coding projects, such as 16 parallel Claude agents building a C compiler of about 100k lines for about $20k ([InfoQ, Feb 2026](https://www.infoq.com/news/2026/02/claude-built-c-compiler)).
- **Computer use:**
  - Native agents trained with online RL replaced modular planner-plus-grounder stacks at the frontier. Qwen-CUA uses a 397B-A17B backbone ([2608.02352](https://www.alphaxiv.org/abs/2608.02352)).
  - Best-of-N rollouts with a behaviour judge proved a strong recipe ([Agent S3 / BJudge](https://www.alphaxiv.org/abs/2510.02250)).

## Paper ladder
1. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? — Jimenez et al., 2023, ICLR 2024, arXiv:2310.06770, https://arxiv.org/abs/2310.06770. The defining coding-agent task format.
2. OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments — Xie et al., 2024, NeurIPS 2024, arXiv:2404.07972, https://arxiv.org/abs/2404.07972. The defining computer-use environment.
3. SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering — Yang et al., 2024, NeurIPS 2024, arXiv:2405.15793, https://arxiv.org/abs/2405.15793. Introduces interface design for agents (the ACI).
4. Agentless: Demystifying LLM-based Software Engineering Agents — Xia et al., 2024, arXiv:2407.01489, https://arxiv.org/abs/2407.01489. A simple pipeline baseline that keeps agent complexity honest.
5. UI-TARS: Pioneering Automated GUI Interaction with Native Agents — Qin et al., Jan 2025, arXiv:2501.12326, https://www.alphaxiv.org/abs/2501.12326. An end-to-end screenshot-to-action model.
6. SWE-smith: Scaling Data for Software Engineering Agents — Yang et al., Apr 2025, arXiv:2504.21798, https://www.alphaxiv.org/abs/2504.21798. Synthesises executable task environments at scale for open SWE models.
7. Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces — Merrill et al., Jan 2026, ICLR 2026, arXiv:2601.11868, https://huggingface.co/papers/2601.11868. The current hard terminal-agent benchmark (TB 2.0, 89 tasks).
8. SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks? — Deng et al., 2025, ICML 2026, https://openreview.net/forum?id=uEVTdoAbnK. 1,865 problems from 41 repositories, designed to resist contamination.
9. Toward Training Superintelligent Software Agents through Self-Play SWE-RL — Wei et al., Dec 2025, ICML 2026, arXiv:2512.18552, https://www.alphaxiv.org/abs/2512.18552. Self-play bug injection and repair with minimal human data.
10. (Computer-use capstone) OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks — Yuan et al., Jun 2026, arXiv:2606.29537, https://www.alphaxiv.org/abs/2606.29537. 108 workflows with a human median of about 1.6 hours each, which exposes the long-horizon gap.

## Open problems
- How can you tell whether an agent's patch is right when the tests are weak or overly strict? OpenAI found 59.4% of audited hard Verified tasks had flawed tests or specs ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- Can a small open model (4B–9B) be trained to be a useful repository agent? FrogNano is an example ([2609.07925](https://www.alphaxiv.org/abs/2609.07925)).
- Why do computer-use agents need 1.4–2.7 times as many steps as humans, and can efficiency be trained directly ([OSWorld-Human](https://arxiv.org/html/2506.16042v1))?
- When should a computer-use agent switch from GUI actions to code or API calls?
- How can parallel coding agents avoid overwriting each other's fixes? This happened in the C-compiler project ([InfoQ](https://www.infoq.com/news/2026/02/claude-built-c-compiler)).

## Laptop-scale reproductions
See Section 1, heading 5 for models. Qwen3.6-35B-A3B or Qwen4-35B-A3B on a 32 GB machine is the strongest local option. Qwen3.5-9B is the practical minimum for repository tasks, which is my judgement and has not been benchmarked here.
1. **A bash-only agent on 5–10 SWE-bench tasks** inside Docker, in the style of mini-SWE-agent [unverified as to current repo name and state]. Use a local model or a free API tier, log trajectories, and check results against the hidden tests. *Lesson:* a minimal loop can resolve real issues, and resolution rate is sensitive to the scaffold.
2. **An agent–computer interface ablation.** Run the same model on 10 tasks twice: once with raw `sed`/`cat`, and once with a windowed file viewer plus an edit command that runs a linter. *Lesson:* SWE-agent's finding that interface design changes success rate, reproduced at small scale.
3. **A small web computer-use task.** Give a local static web app (a form plus a table) to an agent through Playwright. Compare an accessibility-tree observation driven by a text model against screenshots driven by a small vision model such as Gemma 4 E4B (multimodal). *Lesson:* grounding is the bottleneck, and structured observations beat pixels when they are available.

## Benchmarks and numbers
- **SWE-bench Verified** (bash-only, official, Feb 2026): Claude 4.5 Opus 76.8%, Gemini 3 Flash 75.8%, MiniMax M2.5 75.8% ([Simon Willison, 19 Feb 2026](https://simonwillison.net/2026/feb/19/swe-bench)). OpenAI stopped reporting it on 23 Feb 2026 ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- **SWE-bench Pro** (public set, Scale; accessed Dec 2026; no update date on page): Muse Spark 1.1 61.5±3.1, GPT-5.4 (xHigh) 59.1, Muse Spark 55.0, Claude Opus 4.6 51.9 ([Scale Labs](https://labs.scale.com/leaderboard/swe_bench_pro_public)).
- **Terminal-Bench 2.1:** Codex CLI with GPT-6 Astra 87.4% (2026-09-03); Claude Code with Fable 5 83.8% (2026-06-09) ([Snorkel](https://snorkel.ai/leaderboard/terminal-bench-2-1/)).
- **OSWorld-Verified:** human about 72%. Agent S3 reached 72.6% (Dec 2025). By June 2026 the top entries were Claude Mythos Preview 85.4%, Fable 5 85.0% and Opus 4.8 83.4% ([Crypto Briefing](https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/)).
- **OSWorld 2.0:** best agents about 20.6% task completion ([same source](https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/); [Epoch](https://epoch.ai/benchmarks/osworld-2)).
- **Open models (self-reported):** Qwen3.6-35B-A3B scores 73.4 on SWE-bench Verified and 51.5 on TB 2.0 ([Alibaba](https://www.alibabacloud.com/blog/qwen3-6-35b-a3b-thinking-open-weights-uncompromised-agentic-coding_603043)).

## Watch list
- Leaderboards: SWE-bench (swebench.com), Scale SWE-bench Pro, tbench.ai and the Snorkel Terminal-Bench board, OSWorld-Verified (xlang.ai/blog/osworld-verified), OSWorld 2.0 (osworld-v2.xlang.ai), Epoch AI benchmark hub.
- Vendor engineering blogs: Anthropic, OpenAI, Cognition, Cursor.
- Open training reports: Qwen, SWE-Gym, R2E-Gym, SWE-rebench.

## Tripwires
- SWE-bench Pro and Terminal-Bench saturate, above about 90%, with clean held-out confirmation. The "can agents do software engineering" framing would then move to week-long project benchmarks.
- A widely adopted interface makes GUI computer use obsolete, because apps expose agent APIs everywhere. Or the reverse: pure-pixel agents beat API agents on API-capable tasks.
- A small open model under 10B reaches frontier-level SWE-bench Pro scores, which would change who can build coding agents.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "coding agent benchmark {year}"
- "SWE-bench successor {year}"
- "computer use agent OSWorld {year}"
- "software engineering agent study {year}"
