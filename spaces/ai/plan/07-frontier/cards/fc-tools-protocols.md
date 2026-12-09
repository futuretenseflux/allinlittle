---
id: fc-tools-protocols
title: Tool use, protocols and retrieval
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U40
feeds_ascents:
- A02
source: evidence/research/frontier_agents.md
---

# Tool use, protocols and retrieval

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Function calling is now built into models: a JSON-schema tool list goes in, and structured calls come out. Interoperability has settled on open protocols under the Linux Foundation's Agentic AI Foundation (AAIF):
- MCP connects agents to tools and data. Its 2026-07-28 spec made the core stateless and added an extensions framework ([MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)).
- A2A connects agents to other agents. It reached v1.0 in Apr 2026 and moved into AAIF ([Linux Foundation](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year); [Axios](https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards)).
- Agent Skills packages procedural know-how ([Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)).

Retrieval has moved from one-shot retrieve-then-read pipelines to agentic search. Here the model issues many queries, reads results and iterates, often after RL training with outcome rewards ([Search-R1](https://www.alphaxiv.org/abs/2503.09516)). The field disagrees on the role of embeddings. One position holds that similarity top-k is now the bottleneck and agents should interact with the corpus directly, using grep, file reads and lexical tools ([DCI, 2026](https://www.alphaxiv.org/abs/2605.05242)). The other keeps learned dense retrievers and retrains them for agent-written queries ([Agentic-R](https://www.alphaxiv.org/abs/2601.11888); [AgentIR](https://www.alphaxiv.org/abs/2603.04384)).

## Durable vs moving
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

## Paper ladder
1. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks — Lewis et al., 2020, NeurIPS 2020, arXiv:2005.11401, https://arxiv.org/abs/2005.11401. Defines RAG.
2. Dense Passage Retrieval for Open-Domain QA — Karpukhin et al., 2020, EMNLP 2020, arXiv:2004.04906, https://arxiv.org/abs/2004.04906. The standard dense bi-encoder retriever.
3. Toolformer: Language Models Can Teach Themselves to Use Tools — Schick et al., 2023, NeurIPS 2023, arXiv:2302.04761, https://arxiv.org/abs/2302.04761. Self-supervised learning of API calls.
4. Gorilla: Large Language Model Connected with Massive APIs — Patil et al., 2023, arXiv:2305.15334, https://arxiv.org/abs/2305.15334. API-call fine-tuning. Origin of the Berkeley Function Calling Leaderboard.
5. Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection — Asai et al., 2023, ICLR 2024, arXiv:2310.11511, https://arxiv.org/abs/2310.11511. The model decides when to retrieve and critiques what it retrieves.
6. Search-R1: Training LLMs to Reason and Leverage Search Engines with RL — Jin et al., 2025, COLM 2025, arXiv:2503.09516, https://www.alphaxiv.org/abs/2503.09516. Outcome-reward RL for multi-turn search, the template for agentic RAG training.
7. Model Context Protocol specification 2025-11-25 and 2026-07-28 release notes — MCP maintainers (Soria Parra, Delimarsky), 2025–2026, https://blog.modelcontextprotocol.io/posts/2026-07-28/. The primary protocol document for tool connectivity.
8. Agent2Agent (A2A) Protocol v1.0 announcement — Linux Foundation, Apr 2026, https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year. Agent cards and signed identity for agents talking to agents.
9. Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction — Li et al., May 2026, arXiv:2605.05242, https://www.alphaxiv.org/abs/2605.05242. Argues the agent should operate on the corpus directly instead of receiving a top-k list.

## Open problems
- How should tool descriptions be written and selected when there are hundreds of MCP tools? Is tool retrieval better than loading all tools, or than code-execution wrappers?
- What retrieval interface suits an agent best: similarity top-k, grep-style lexical tools, or structured navigation? And on which question types ([DCI](https://www.alphaxiv.org/abs/2605.05242))?
- How to train retrievers on queries written by agents rather than humans ([Agentic-R](https://www.alphaxiv.org/abs/2601.11888))?
- What is a sound trust and authorization model for third-party MCP servers, given tool poisoning and confused-deputy problems? The 2026 spec hardened OAuth flows but did not settle this ([MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)).
- How should deep-research reports be scored for citation faithfulness rather than fluency?

## Laptop-scale reproductions
Model choices are in Section 1, heading 5. For tool calling, prefer Qwen3.5-4B/9B or Gemma 4 E4B, which have native tool calling and are Apache 2.0.
1. **A minimal MCP server and client.** Use the official Python SDK (Tier 1 per the [MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)) to expose two tools over a local resource, such as a SQLite file. Connect a local model through an MCP-capable host. Then change one tool's description and watch selection behaviour shift. *Lesson:* protocol and tool documentation are part of the model's input, and descriptions steer behaviour.
2. **A function-calling mini-eval.** Write 50 hand-made prompts with gold calls covering simple, parallel, multiple and irrelevance cases, in the style of BFCL ([BFCL](https://gorilla.cs.berkeley.edu/leaderboard.html)). Score AST match and schema validity for three small models. *Lesson:* call accuracy and knowing when not to call are separate skills, and small models fail the second more often.
3. **Retrieval ablation on a small corpus** of about 2k documents, such as one project's docs, with 50 multi-hop questions. Compare BM25 top-k, dense top-k (a small embedding model on CPU), and an agent given `grep` and `read_file` tools. *Lesson:* lexical and agentic access often beats similarity search on exact-constraint questions, at a higher token cost ([DCI](https://www.alphaxiv.org/abs/2605.05242)).

## Benchmarks and numbers
- **BFCL v4** (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html. Live leaderboard; I did not retrieve current top numbers.
- **AgentFloor** (May 2026): of 16 open models from 0.27B to 32B, Gemma 4 26B matched GPT-5 within ±10 points on single-tool tiers. Long-horizon planning scored 10% for GPT-5 and 0% for the best open model ([arXiv:2605.00334](https://arxiv.org/abs/2605.00334)).
- **BrowseComp:** OpenAI's hard-to-find-information browsing benchmark. Anthropic reports token usage alone explains 80% of variance on it ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)). Current top scores: see https://llm-stats.com/benchmarks/browsecomp (not retrieved).
- **MCP adoption** (vendor-reported, Jul 2026): nearly 500M monthly downloads across Tier 1 SDKs, and more than 1B lifetime downloads each for the TypeScript and Python SDKs ([MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)).
- **A2A** (Apr 2026): more than 150 supporting organisations, v1.0 ([Linux Foundation](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)).

## Watch list
- MCP blog and spec changelog: https://blog.modelcontextprotocol.io/
- AAIF blog: https://aaif.io/
- agentskills.io
- BFCL leaderboard
- SIGIR, ACL and EMNLP proceedings for agentic retrieval
- RL-based agentic search survey ([2510.16724](https://www.alphaxiv.org/abs/2510.16724))

## Tripwires
- A protocol fork or a rival standard displaces MCP, or AAIF governance splits.
- Context windows plus caching become cheap and reliable enough that retrieval mostly disappears for corpora under about 10M tokens.
- A provably safe tool-authorization model ships in the MCP core, which would turn the security material from art into specification.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "Model Context Protocol specification update {year}"
- "agent-to-agent protocol {year}"
- "function calling benchmark {year}"
- "retrieval-augmented generation survey {year}"
