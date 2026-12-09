# Frontier research: LLM agents, tools and protocols, coding and computer-use agents, multi-agent systems, agent evaluation and security

Compiled 9 December 2026. The web search budget ran out near the end, so a few items rest on fetched pages or paper-index records rather than a second confirming search. Items marked [unverified] were not confirmed. Model names such as "GPT-6 Astra", "Fable 5" and "Claude Mythos Preview" are written as the cited leaderboards and reports give them.

Shared note on small open-weight models (used in every heading 5 below; the details are in Section 1, heading 5).

---

## 1. LLM agents: the agent loop, planning, memory, context engineering, long-horizon autonomy

### 1. State of play
The standard agent is still a single loop: a model reasons, calls tools, reads the results and repeats until it decides it is done. The ReAct pattern now runs inside products such as Claude Code, Codex CLI and Devin. Most recent gains come from two sources. One is models trained with reinforcement learning on long tool-using trajectories. The other is "context engineering", meaning deciding what goes into the window at each step. The usual techniques are compaction, notes kept outside the window, retrieving information just before it is needed, and subagents that start with clean contexts ([Anthropic, Sep 2025](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Long-running work now relies on harnesses built around progress files, separate planner and evaluator agents, and context resets ([Anthropic, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)). METR estimates that frontier time horizons double about every 3.6 months ([METR, Nov 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)). The field disagrees on memory. One camp favours learned memory managers ([AgeMem](https://www.alphaxiv.org/abs/2601.01885)). The other favours plain files plus curated, evolving contexts ([ACE](https://www.alphaxiv.org/abs/2510.04618)).

### 2. Durable vs moving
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

### 3. Paper ladder
1. ReAct: Synergizing Reasoning and Acting in Language Models — Yao et al., 2022, ICLR 2023, arXiv:2210.03629, https://arxiv.org/abs/2210.03629. The canonical reason-then-act loop that every later agent builds on.
2. Reflexion: Language Agents with Verbal Reinforcement Learning — Shinn et al., 2023, NeurIPS 2023, arXiv:2303.11366, https://arxiv.org/abs/2303.11366. Self-reflection stored as memory between attempts.
3. Generative Agents: Interactive Simulacra of Human Behavior — Park et al., 2023, UIST 2023, arXiv:2304.03442, https://arxiv.org/abs/2304.03442. A memory stream with retrieval scored by recency, importance and relevance, plus reflection.
4. MemGPT: Towards LLMs as Operating Systems — Packer et al., 2023, arXiv:2310.08560, https://arxiv.org/abs/2310.08560. Treats the context window as virtual memory that the agent pages in and out.
5. Measuring AI Ability to Complete Long Tasks — Kwa et al. (METR), 2025, arXiv:2503.14499, https://arxiv.org/abs/2503.14499 (living version: https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/). Introduces the 50% time horizon as the standard long-horizon autonomy metric.
6. Effective context engineering for AI agents — Anthropic Engineering, Sep 2025, https://anthropic.com/engineering/effective-context-engineering-for-ai-agents. Practitioner account of context rot, compaction, notes and subagents.
7. Agentic Context Engineering (ACE): Evolving Contexts for Self-Improving Language Models — Zhang et al., 2025, ICLR 2026, arXiv:2510.04618, https://www.alphaxiv.org/abs/2510.04618. Contexts grown as playbooks by small incremental edits, which avoids context collapse and brevity bias.
8. Memory in the Age of AI Agents (survey) — Hu et al., Dec 2025, arXiv:2512.13564, https://www.alphaxiv.org/abs/2512.13564. Organises a fragmented memory literature.
9. Agentic Memory: Learning Unified Long-Term and Short-Term Memory Management for LLM Agents — Alibaba/Wuhan Univ., Jan 2026, arXiv:2601.01885, https://www.alphaxiv.org/abs/2601.01885 [first author unverified]. Memory operations exposed as actions and learned with RL.

### 4. Open problems
- When does a learned memory policy beat a plain notes file plus grep? MemoryArena ([2602.16313](https://www.alphaxiv.org/abs/2602.16313)) and the memory-substrate evaluation ([2608.15008](https://www.alphaxiv.org/abs/2608.15008)) are starting points.
- How to compact a trajectory without losing the one decision-relevant fact? Which summaries preserve what matters ([proactive memory, 2607.08716](https://www.alphaxiv.org/abs/2607.08716))?
- Can an agent judge when it is done? Premature success claims and repeated loops remain common ([VLAA-GUI, 2604.21375](https://www.alphaxiv.org/abs/2604.21375)).
- Why do agents underuse their token budgets on long tasks, and does better elicitation change measured horizons ([METR, Nov 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/))?
- How should agents learn across episodes (procedural skills, playbooks) without accumulating wrong lessons?

### 5. Laptop-scale reproductions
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

### 6. Benchmarks and numbers
- **METR time horizon:**
  - TH1.1 (Jan 2026) re-estimate: Claude Opus 4.5 at about 320 minutes, 95% CI 170–729. Doubling time about 89 days on the trend since 2024 ([METR, 29 Jan 2026](https://metr.org/blog/2026-1-29-time-horizon-1-1)).
  - Claude Mythos Preview (early): at least 16 hours, CI 8.5–55 hours, measured Mar 2026. METR says measurements above 16 hours are unreliable with its suite ([The Decoder, May 2026](https://the-decoder.com/metr-says-it-can-barely-measure-claude-mythos-palo-alto-networks-warns-of-autonomous-ai-attackers/); [METR time-horizons page](https://metr.org/time-horizons/)).
  - Q4 2026 update with the new TH2 suite: frontier models reach up to about 27 hours on the verifiable subset. The combined doubling time is about 3.6 months (95% CI 2.1–4.9) ([METR, 20 Nov 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
- **Memory benchmarks:** MemoryArena, Feb 2026 ([2602.16313](https://www.alphaxiv.org/abs/2602.16313)). No consensus leader.

### 7. Watch list
- METR blog and notes: https://metr.org/
- Anthropic Engineering blog: https://www.anthropic.com/engineering
- Cognition blog: https://cognition.com/blog
- alphaXiv trending feed for cs.AI and cs.CL
- ICLR, ICML and NeurIPS agent workshops
- Memory surveys, re-issued roughly every six months ([2512.13564](https://www.alphaxiv.org/abs/2512.13564), [2602.06052](https://www.alphaxiv.org/abs/2602.06052))

### 8. Tripwires
- Models that keep weight-level memory, learning continually during deployment, so that external memory and context engineering are no longer needed.
- Time-horizon growth stalls for a year or more, or reverses on hard-to-verify tasks. That would refute the exponential framing that much curriculum material now assumes.
- Reliable self-verification on open-ended tasks, removing the need for separate evaluator agents.

---

## 2. Tool use, function calling and protocols (MCP, agent-to-agent); retrieval-augmented generation and retrieval systems

### 1. State of play
Function calling is now built into models: a JSON-schema tool list goes in, and structured calls come out. Interoperability has settled on open protocols under the Linux Foundation's Agentic AI Foundation (AAIF):
- MCP connects agents to tools and data. Its 2026-07-28 spec made the core stateless and added an extensions framework ([MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)).
- A2A connects agents to other agents. It reached v1.0 in Apr 2026 and moved into AAIF ([Linux Foundation](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year); [Axios](https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards)).
- Agent Skills packages procedural know-how ([Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)).

Retrieval has moved from one-shot retrieve-then-read pipelines to agentic search. Here the model issues many queries, reads results and iterates, often after RL training with outcome rewards ([Search-R1](https://www.alphaxiv.org/abs/2503.09516)). The field disagrees on the role of embeddings. One position holds that similarity top-k is now the bottleneck and agents should interact with the corpus directly, using grep, file reads and lexical tools ([DCI, 2026](https://www.alphaxiv.org/abs/2605.05242)). The other keeps learned dense retrievers and retrains them for agent-written queries ([Agentic-R](https://www.alphaxiv.org/abs/2601.11888); [AgentIR](https://www.alphaxiv.org/abs/2603.04384)).

### 2. Durable vs moving
Durable:
- Tools described by name, a natural-language description and a typed schema. Calls emitted as structured output and validated before execution.
- Retrieval as non-parametric memory, and the split between parametric and retrieved knowledge (Lewis et al. 2020).
- Lexical (BM25) and dense retrieval, plus reranking. Hybrid search remains a strong baseline.
- The client–server split between the model host and the tool provider.

Moving:
- **MCP spec changes:**
  - Stateful sessions replaced by a stateless core, with `server/discover` and protocol version and capabilities sent in each request's `_meta`.
  - Server-initiated sampling and elicitation replaced by multi-round-trip requests.
  - Dynamic Client Registration deprecated in favour of Client ID Metadata Documents.
  - Tasks moved into an extension (all 2026-07-28; [MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)).
- **Governance:** MCP is in AAIF, and A2A joined in 2026. AAIF grew from fewer than 40 members at its Dec 2025 launch to more than 250 ([Axios](https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards)).
- **Skills alongside tools:** Agent Skills (SKILL.md folders loaded on demand) became a cross-vendor standard. Anthropic reports about 1M published skills ([Anthropic, Oct 2026](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)).
- **Deep research agents** are now the main consumers of retrieval systems ([AgentIR](https://www.alphaxiv.org/abs/2603.04384); [Deep Research survey](https://www.alphaxiv.org/abs/2512.02038)).

### 3. Paper ladder
1. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks — Lewis et al., 2020, NeurIPS 2020, arXiv:2005.11401, https://arxiv.org/abs/2005.11401. Defines RAG.
2. Dense Passage Retrieval for Open-Domain QA — Karpukhin et al., 2020, EMNLP 2020, arXiv:2004.04906, https://arxiv.org/abs/2004.04906. The standard dense bi-encoder retriever.
3. Toolformer: Language Models Can Teach Themselves to Use Tools — Schick et al., 2023, NeurIPS 2023, arXiv:2302.04761, https://arxiv.org/abs/2302.04761. Self-supervised learning of API calls.
4. Gorilla: Large Language Model Connected with Massive APIs — Patil et al., 2023, arXiv:2305.15334, https://arxiv.org/abs/2305.15334. API-call fine-tuning. Origin of the Berkeley Function Calling Leaderboard.
5. Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection — Asai et al., 2023, ICLR 2024, arXiv:2310.11511, https://arxiv.org/abs/2310.11511. The model decides when to retrieve and critiques what it retrieves.
6. Search-R1: Training LLMs to Reason and Leverage Search Engines with RL — Jin et al., 2025, COLM 2025, arXiv:2503.09516, https://www.alphaxiv.org/abs/2503.09516. Outcome-reward RL for multi-turn search, the template for agentic RAG training.
7. Model Context Protocol specification 2025-11-25 and 2026-07-28 release notes — MCP maintainers (Soria Parra, Delimarsky), 2025–2026, https://blog.modelcontextprotocol.io/posts/2026-07-28/. The primary protocol document for tool connectivity.
8. Agent2Agent (A2A) Protocol v1.0 announcement — Linux Foundation, Apr 2026, https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year. Agent cards and signed identity for agents talking to agents.
9. Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction — Li et al., May 2026, arXiv:2605.05242, https://www.alphaxiv.org/abs/2605.05242. Argues the agent should operate on the corpus directly instead of receiving a top-k list.

### 4. Open problems
- How should tool descriptions be written and selected when there are hundreds of MCP tools? Is tool retrieval better than loading all tools, or than code-execution wrappers?
- What retrieval interface suits an agent best: similarity top-k, grep-style lexical tools, or structured navigation? And on which question types ([DCI](https://www.alphaxiv.org/abs/2605.05242))?
- How to train retrievers on queries written by agents rather than humans ([Agentic-R](https://www.alphaxiv.org/abs/2601.11888))?
- What is a sound trust and authorization model for third-party MCP servers, given tool poisoning and confused-deputy problems? The 2026 spec hardened OAuth flows but did not settle this ([MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)).
- How should deep-research reports be scored for citation faithfulness rather than fluency?

### 5. Laptop-scale reproductions
Model choices are in Section 1, heading 5. For tool calling, prefer Qwen3.5-4B/9B or Gemma 4 E4B, which have native tool calling and are Apache 2.0.
1. **A minimal MCP server and client.** Use the official Python SDK (Tier 1 per the [MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)) to expose two tools over a local resource, such as a SQLite file. Connect a local model through an MCP-capable host. Then change one tool's description and watch selection behaviour shift. *Lesson:* protocol and tool documentation are part of the model's input, and descriptions steer behaviour.
2. **A function-calling mini-eval.** Write 50 hand-made prompts with gold calls covering simple, parallel, multiple and irrelevance cases, in the style of BFCL ([BFCL](https://gorilla.cs.berkeley.edu/leaderboard.html)). Score AST match and schema validity for three small models. *Lesson:* call accuracy and knowing when not to call are separate skills, and small models fail the second more often.
3. **Retrieval ablation on a small corpus** of about 2k documents, such as one project's docs, with 50 multi-hop questions. Compare BM25 top-k, dense top-k (a small embedding model on CPU), and an agent given `grep` and `read_file` tools. *Lesson:* lexical and agentic access often beats similarity search on exact-constraint questions, at a higher token cost ([DCI](https://www.alphaxiv.org/abs/2605.05242)).

### 6. Benchmarks and numbers
- **BFCL v4** (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html. Live leaderboard; I did not retrieve current top numbers.
- **AgentFloor** (May 2026): of 16 open models from 0.27B to 32B, Gemma 4 26B matched GPT-5 within ±10 points on single-tool tiers. Long-horizon planning scored 10% for GPT-5 and 0% for the best open model ([arXiv:2605.00334](https://arxiv.org/abs/2605.00334)).
- **BrowseComp:** OpenAI's hard-to-find-information browsing benchmark. Anthropic reports token usage alone explains 80% of variance on it ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)). Current top scores: see https://llm-stats.com/benchmarks/browsecomp (not retrieved).
- **MCP adoption** (vendor-reported, Jul 2026): nearly 500M monthly downloads across Tier 1 SDKs, and more than 1B lifetime downloads each for the TypeScript and Python SDKs ([MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)).
- **A2A** (Apr 2026): more than 150 supporting organisations, v1.0 ([Linux Foundation](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)).

### 7. Watch list
- MCP blog and spec changelog: https://blog.modelcontextprotocol.io/
- AAIF blog: https://aaif.io/
- agentskills.io
- BFCL leaderboard
- SIGIR, ACL and EMNLP proceedings for agentic retrieval
- RL-based agentic search survey ([2510.16724](https://www.alphaxiv.org/abs/2510.16724))

### 8. Tripwires
- A protocol fork or a rival standard displaces MCP, or AAIF governance splits.
- Context windows plus caching become cheap and reliable enough that retrieval mostly disappears for corpora under about 10M tokens.
- A provably safe tool-authorization model ships in the MCP core, which would turn the security material from art into specification.

---

## 3. Coding agents and computer-use agents

### 1. State of play
**Coding agents.** Production coding agents (Claude Code, Codex CLI, Cursor, Devin) work through a shell and an editor inside a sandbox, run tests, and iterate. Terminal-Bench 2.1 tops out near 87% (Codex CLI with GPT-6 Astra, Sep 2026; [Snorkel/TB](https://snorkel.ai/leaderboard/terminal-bench-2-1/)). SWE-bench Verified has been retired by OpenAI over flawed tests and contamination, with SWE-bench Pro recommended in its place ([OpenAI, Feb 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)). Open models are trained with RL in large numbers of synthesised, verifiable repository environments ([SWE-smith](https://www.alphaxiv.org/abs/2504.21798); [SWE-Universe](https://www.alphaxiv.org/abs/2602.02361); [Self-play SWE-RL, ICML 2026](https://www.alphaxiv.org/abs/2512.18552)).

**Computer-use agents.** These act from screenshots through mouse and keyboard, sometimes mixed with API calls. They passed the roughly 72% human baseline on OSWorld-Verified (Agent S3 at 72.6% in Dec 2025; about 85% by mid-2026; [Crypto Briefing](https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/)). On long workflows they still fail most of the time: about 20.6% on OSWorld 2.0.

**Open debate:** whether pure screenshot-driven agents or hybrid GUI-plus-code agents generalise better ([UltraCUA](https://www.alphaxiv.org/abs/2510.17790); [Qwen-CUA](https://www.alphaxiv.org/abs/2608.02352)).

### 2. Durable vs moving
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

### 3. Paper ladder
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

### 4. Open problems
- How can you tell whether an agent's patch is right when the tests are weak or overly strict? OpenAI found 59.4% of audited hard Verified tasks had flawed tests or specs ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- Can a small open model (4B–9B) be trained to be a useful repository agent? FrogNano is an example ([2609.07925](https://www.alphaxiv.org/abs/2609.07925)).
- Why do computer-use agents need 1.4–2.7 times as many steps as humans, and can efficiency be trained directly ([OSWorld-Human](https://arxiv.org/html/2506.16042v1))?
- When should a computer-use agent switch from GUI actions to code or API calls?
- How can parallel coding agents avoid overwriting each other's fixes? This happened in the C-compiler project ([InfoQ](https://www.infoq.com/news/2026/02/claude-built-c-compiler)).

### 5. Laptop-scale reproductions
See Section 1, heading 5 for models. Qwen3.6-35B-A3B or Qwen4-35B-A3B on a 32 GB machine is the strongest local option. Qwen3.5-9B is the practical minimum for repository tasks, which is my judgement and has not been benchmarked here.
1. **A bash-only agent on 5–10 SWE-bench tasks** inside Docker, in the style of mini-SWE-agent [unverified as to current repo name and state]. Use a local model or a free API tier, log trajectories, and check results against the hidden tests. *Lesson:* a minimal loop can resolve real issues, and resolution rate is sensitive to the scaffold.
2. **An agent–computer interface ablation.** Run the same model on 10 tasks twice: once with raw `sed`/`cat`, and once with a windowed file viewer plus an edit command that runs a linter. *Lesson:* SWE-agent's finding that interface design changes success rate, reproduced at small scale.
3. **A small web computer-use task.** Give a local static web app (a form plus a table) to an agent through Playwright. Compare an accessibility-tree observation driven by a text model against screenshots driven by a small vision model such as Gemma 4 E4B (multimodal). *Lesson:* grounding is the bottleneck, and structured observations beat pixels when they are available.

### 6. Benchmarks and numbers
- **SWE-bench Verified** (bash-only, official, Feb 2026): Claude 4.5 Opus 76.8%, Gemini 3 Flash 75.8%, MiniMax M2.5 75.8% ([Simon Willison, 19 Feb 2026](https://simonwillison.net/2026/feb/19/swe-bench)). OpenAI stopped reporting it on 23 Feb 2026 ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- **SWE-bench Pro** (public set, Scale; accessed Dec 2026; no update date on page): Muse Spark 1.1 61.5±3.1, GPT-5.4 (xHigh) 59.1, Muse Spark 55.0, Claude Opus 4.6 51.9 ([Scale Labs](https://labs.scale.com/leaderboard/swe_bench_pro_public)).
- **Terminal-Bench 2.1:** Codex CLI with GPT-6 Astra 87.4% (2026-09-03); Claude Code with Fable 5 83.8% (2026-06-09) ([Snorkel](https://snorkel.ai/leaderboard/terminal-bench-2-1/)).
- **OSWorld-Verified:** human about 72%. Agent S3 reached 72.6% (Dec 2025). By June 2026 the top entries were Claude Mythos Preview 85.4%, Fable 5 85.0% and Opus 4.8 83.4% ([Crypto Briefing](https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/)).
- **OSWorld 2.0:** best agents about 20.6% task completion ([same source](https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/); [Epoch](https://epoch.ai/benchmarks/osworld-2)).
- **Open models (self-reported):** Qwen3.6-35B-A3B scores 73.4 on SWE-bench Verified and 51.5 on TB 2.0 ([Alibaba](https://www.alibabacloud.com/blog/qwen3-6-35b-a3b-thinking-open-weights-uncompromised-agentic-coding_603043)).

### 7. Watch list
- Leaderboards: SWE-bench (swebench.com), Scale SWE-bench Pro, tbench.ai and the Snorkel Terminal-Bench board, OSWorld-Verified (xlang.ai/blog/osworld-verified), OSWorld 2.0 (osworld-v2.xlang.ai), Epoch AI benchmark hub.
- Vendor engineering blogs: Anthropic, OpenAI, Cognition, Cursor.
- Open training reports: Qwen, SWE-Gym, R2E-Gym, SWE-rebench.

### 8. Tripwires
- SWE-bench Pro and Terminal-Bench saturate, above about 90%, with clean held-out confirmation. The "can agents do software engineering" framing would then move to week-long project benchmarks.
- A widely adopted interface makes GUI computer use obsolete, because apps expose agent APIs everywhere. Or the reverse: pure-pixel agents beat API agents on API-capable tasks.
- A small open model under 10B reaches frontier-level SWE-bench Pro scores, which would change who can build coding agents.

---

## 4. Multi-agent systems built from LLMs, orchestration, subagents

### 1. State of play
The pattern that works in practice is orchestrator–worker. A lead agent splits the task, spawns subagents with clean contexts (often running in parallel for search or reading), and gathers their condensed results. Anthropic's research system beat a single agent by 90.2% on its internal eval, at about 15 times the tokens of a chat ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

Practitioners now converge on a narrower claim. Several agents may contribute thinking, such as reviewers, "smart friend" escalation and manager–child delegation. But writes should stay single-threaded, and unstructured swarms remain mostly unproven ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)). Controlled studies find multi-agent gains depend on the task and come with error amplification and coordination overhead ([Kim et al., 2025](https://www.alphaxiv.org/abs/2512.08296); [MAST](https://www.alphaxiv.org/abs/2503.13657)).

There are two positions. One holds that swarms of tens to hundreds of agents are the next scaling axis ([Thoughtworks Radar, Apr 2026](https://www.thoughtworks.com/en-au/radar/techniques/coding-agent-swarms)). The other holds that a single agent with skills reproduces most multi-agent benefits more cheaply ([2601.04748](https://www.alphaxiv.org/abs/2601.04748)).

### 2. Durable vs moving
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

### 3. Paper ladder
1. Improving Factuality and Reasoning in Language Models through Multiagent Debate — Du et al., 2023, ICML 2024, arXiv:2305.14325, https://arxiv.org/abs/2305.14325. The debate baseline.
2. AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation — Wu et al., 2023, arXiv:2308.08155, https://arxiv.org/abs/2308.08155. Conversation-programming framework that shaped early multi-agent tooling.
3. MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework — Hong et al., 2023, ICLR 2024, arXiv:2308.00352, https://arxiv.org/abs/2308.00352. Role- and SOP-based pipelines.
4. Why Do Multi-Agent LLM Systems Fail? (MAST) — Cemri et al., Mar 2025, NeurIPS 2025 (Datasets & Benchmarks track per Lacuna index; [venue partly unverified]), arXiv:2503.13657, https://www.alphaxiv.org/abs/2503.13657. A failure taxonomy from more than 1,000 annotated traces across 7 multi-agent frameworks.
5. How we built our multi-agent research system — Anthropic Engineering, Jun 2025, https://www.anthropic.com/engineering/multi-agent-research-system. The orchestrator–worker reference design with token-cost data.
6. Don't Build Multi-Agents — Yan (Cognition), Jun 2025, https://cognition.ai/blog/dont-build-multi-agents. The context-sharing counter-argument.
7. Towards a Science of Scaling Agent Systems — Kim et al. (Google Research/DeepMind, MIT), Dec 2025, arXiv:2512.08296, https://www.alphaxiv.org/abs/2512.08296. Controlled scaling study of multi-agent architectures against task properties.
8. Building a C compiler with a team of parallel Claudes — Carlini (Anthropic), Feb 2026, https://anthropic.com/engineering/building-c-compiler. A long-running multi-agent case study with candid failure notes.
9. AI Organizations are More Effective but Less Aligned than Individual Agents — Anthropic/Harvard et al., Apr 2026, arXiv:2604.10290, https://www.alphaxiv.org/abs/2604.10290 [first author unverified]. Multi-agent organisations as a distinct safety concern.

### 4. Open problems
- For which task structures (parallelisable breadth versus sequential depth) does adding agents help? Can this be predicted before running ([Kim et al.](https://www.alphaxiv.org/abs/2512.08296))?
- How much of the multi-agent gain is just extra tokens? Compare against a single agent given the same budget ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).
- What is the right handoff format between orchestrator and subagent so that implicit decisions are not lost ([Cognition](https://cognition.com/blog/multi-agents-working))?
- Does interaction among agents erase useful diversity ([The Interaction Tax, 2608.23541](https://www.alphaxiv.org/abs/2608.23541))?
- How can a multi-agent system be audited and overseen when no single agent's trace explains the outcome?

### 5. Laptop-scale reproductions
Models: see Section 1, heading 5. Qwen3.5-4B for workers and Qwen3.5-9B or Gemma 4 26B MoE for the orchestrator is a workable local split, which is my suggestion and not benchmarked.
1. **Orchestrator plus subagents versus a single agent at a matched token budget**, on 30 multi-hop questions over a local document set. Record accuracy and total tokens for both. *Lesson:* much of the multi-agent gain is extra compute and context isolation, which reproduces the token-variance observation ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).
2. **Debate and voting versus self-consistency**, with 3 agents × 2 rounds against 6 independent samples plus a majority vote, on 100 GSM8K-style problems. *Lesson:* at matched samples, debate gains are often small. Diversity matters more than talking.
3. **A failure census** of 20 multi-agent traces from your own runs, labelled with the MAST taxonomy (specification issues, misalignment between agents, verification failures). *Lesson:* most failures are system-design failures, not model failures ([MAST](https://www.alphaxiv.org/abs/2503.13657)).

### 6. Benchmarks and numbers
- No standard multi-agent leaderboard exists. Results are reported on the underlying task benchmarks (BrowseComp, SWE-bench Pro, GAIA).
- Anthropic research system: +90.2% over single-agent Opus 4 on an internal eval. About 15 times chat tokens. Token usage explains 80% of BrowseComp variance (Jun 2025, [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).
- Multi-agent C compiler: 16 agents, about 2,000 sessions, about $20k, about 100k lines of Rust, 99% of the GCC torture suite (Feb 2026, [InfoQ](https://www.infoq.com/news/2026/02/claude-built-c-compiler)).
- Cognition's Devin Review: about 2 bugs caught per PR, about 58% of them severe (vendor-reported, Apr 2026, [Cognition](https://cognition.com/blog/multi-agents-working)).

### 7. Watch list
- Anthropic, Cognition, Cursor and OpenAI engineering blogs.
- Thoughtworks Technology Radar (twice a year).
- Multi-agent workshops at NeurIPS, ICML and AAMAS.
- alphaXiv searches for "multi-agent scaling" and "MAST".

### 8. Tripwires
- A reproducible scaling law showing that agent count beats single-agent compute at a fixed budget on broad task families.
- Models trained natively for multi-agent work (multi-agent RL in post-training) become standard, making hand-built orchestration obsolete.
- A serious real-world incident caused by emergent multi-agent behaviour that would not occur with a single agent, which would push the field towards oversight-first design.

---

## 5. Agent evaluation (SWE-bench family, METR time horizons, OSWorld, GAIA, 2026 benchmarks) and agent security (prompt injection, sandboxing, oversight)

### 1. State of play
**Evaluation.** Agent evaluation now means multi-step tasks in containerised environments with programmatic checks. Results are increasingly reported against cost and reliability, not accuracy alone ([HAL, ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0928f924a344aaebbb7f6cd8d56e34c-Abstract-Conference.html)). Benchmarks saturate or get contaminated within about a year:
- OpenAI dropped SWE-bench Verified ([Feb 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- OSWorld-Verified is past the human baseline.
- GAIA has suspicious self-reported scores of 95% ([agentmarketcap](https://agentmarketcap.ai/blog/2026/10/15/gaia-1-model-refresh-4b-open-model-95-1)).

The frontier has moved to SWE-bench Pro, Terminal-Bench 2.x, OSWorld 2.0 and METR's time horizons, now reaching tens of hours ([METR, Nov 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).

**Security.** Prompt injection is unsolved at the model level. Adaptive attacks break most published defenses at success rates above 90% ([Nasr et al., USENIX Security 2026](https://www.usenix.org/node/320870)). So the practical consensus favours system-level designs: CaMeL-style separation of control flow from data flow, avoiding the "lethal trifecta", sandboxing, and least privilege ([CaMeL](https://www.alphaxiv.org/abs/2503.18813); [Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)). Researchers still disagree on whether adversarial training can close the gap ([SecPO, Oct 2026](https://www.alphaxiv.org/abs/2610.41998)).

### 2. Durable vs moving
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

### 3. Paper ladder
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

### 4. Open problems
- How can benchmarks resist contamination and stay valid for more than a year? Rolling or private task pools, and audits like OpenAI's Verified audit, are approaches to study ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- How should time horizons be measured for hard-to-verify, judgment-heavy work without expensive human baselines ([METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/))?
- Can a CaMeL-style system keep usefulness on tasks that need to read untrusted text and act on it? Defenses trade task fidelity for security ([2606.30783](https://www.alphaxiv.org/abs/2606.30783)).
- What does an adequate adaptive-attack evaluation protocol look like for agent defenses, and how much attacker compute is enough ([2611.11861](https://www.alphaxiv.org/abs/2611.11861))?
- Can monitors and AI-control protocols survive attacks aimed at the monitor itself ([2510.09462](https://www.alphaxiv.org/abs/2510.09462))?

### 5. Laptop-scale reproductions
Models: see Section 1, heading 5. Small local models are ideal targets for injection labs, since they are cheap to attack thousands of times.
1. **Fit a time horizon.** Collect about 30 tasks with rough human times from 1 to 120 minutes (or use METR's published task metadata where available). Run one small local model 5 times per task, fit a logistic curve of success against log(human time), and read off the 50% point. *Lesson:* how the METR metric is built, and how much the estimate depends on task mix and time estimates ([METR notes on modelling assumptions](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/)).
2. **pass@1 versus pass^k.** Run a 20-task tool-use suite (τ-bench style, with a scripted user) 8 times per task with a local 4B–9B model. Report pass@1, pass@8 and pass^8, plus token cost. *Lesson:* reliability falls far below average accuracy, so leaderboards that report single runs mislead.
3. **A prompt-injection lab.** Build an email or file assistant with all three legs of the lethal trifecta: private data, untrusted content, and an exfiltration tool. Inject via a document and measure attack success. Then add a CaMeL-lite layer: a plan drawn only from the user query, a quarantined LLM that parses untrusted data into typed values, and a policy check before `send`. Measure again, including with an adaptive attacker loop that has the model rewrite injections. *Lesson:* model-level filters fall to adaptive attacks, while dataflow and capability controls hold, at some cost in utility ([CaMeL](https://www.alphaxiv.org/abs/2503.18813); [Nasr et al.](https://www.usenix.org/node/320870)).

### 6. Benchmarks and numbers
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

### 7. Watch list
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

### 8. Tripwires
- A prompt-injection defense survives a well-resourced adaptive-attack evaluation, such as the Nasr et al. protocol or an agent-swarm attacker, with little utility loss. The "architectural isolation only" chapter would then need rewriting.
- Time horizons exceed what any task suite can measure (beyond about 200 h) and METR-style measurement is abandoned for real-world deployment metrics.
- Evaluation moves mostly to private, held-out or in-deployment measurement, making public leaderboards secondary sources.

---

## Biggest changes since mid-2025
- Frontier 50% time horizons rose from hours to tens of hours. METR now estimates a doubling time of about 3.6 months and says its suite barely measures the frontier — https://metr.org/blog/2026-11-20-q4-2026-capability-update/
- OpenAI dropped SWE-bench Verified (59.4% of audited hard tasks flawed, plus contamination) in favour of SWE-bench Pro — https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- Computer-use agents passed the OSWorld human baseline (about 72%, reaching about 85%), yet score about 20% on the long-horizon OSWorld 2.0 — https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/
- MCP's 2026-07-28 spec made the core stateless, added extensions and hardened auth under AAIF governance — https://blog.modelcontextprotocol.io/posts/2026-07-28/
- A2A reached v1.0 (Apr 2026) and moved into AAIF, which now has more than 250 members — https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards
- Agent Skills became a cross-vendor standard (70+ platforms) and was donated to AAIF — https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- Context and harness engineering became the main craft of agent building (compaction, notes, planner–generator–evaluator) — https://anthropic.com/engineering/harness-design-long-running-apps
- Multi-agent consensus narrowed to many thinkers with a single writer. Swarms remain experimental — https://cognition.com/blog/multi-agents-working
- Adaptive attacks broke essentially all model-level prompt-injection defenses, pushing the field towards CaMeL-style system designs — https://www.usenix.org/node/320870
- Small open MoE models with about 3–4B active parameters (Gemma 4 26B, Qwen3.6 and Qwen4 35B-A3B) made capable local agents practical — https://www.alphaxiv.org/abs/2605.00334
