---
id: A02
title: "Agents and tool use"
leaves_after: [U40]
hours: 105
frontier_cards: [fc-agents, fc-tools-protocols, fc-coding-agents, fc-multi-agent, fc-agent-eval-security]
as_of: 2026-12-09
---

## Scope
How a language model is made to act: the loop, the tools and interfaces, memory outside the context, several instances working together, measurement, and security. The reader leaves able to read a current agent paper, rebuild its central comparison with a small open-weight model, and say whether its evaluation supports its claim. RL training of the model belongs to A01 and A05; general attacks, privacy and poisoning to A14; control of possibly misaligned agents to A04.

## What the trunk already gave you
- **U31–U36** (*Act and see*): episodes, return, policy gradients; compounding error, which explains why success falls with task length.
- **U13, U39** (*Say it exactly*, *Look ahead*): generate, then check with something exact; voting; grammar-constrained output; retrieval by embed, index, fetch, rerank, built over the Page.
- **U40**: the loop in about 150 lines, tool calls, notes outside the context, code execution, a planted injection and its containment (all b); several instances, measurement and screens met or used. The Sum: the agent chooses when to call the calculator.
- **U18, U44** (*Measure it*): bootstrap intervals, multiple comparisons, the critique checklist.

Missing: depth on the interface, on measuring reliability and task length, and on security that does not rest on the model behaving well.

## Bridge units

### B1 · Interfaces, context and memory · 9 h
1. The agent–computer interface: concise observations, windowed file views, edit commands that lint before writing, explicit errors (u, b).
2. Tool schemas as part of the model's input: name, description, typed arguments, validation before execution; tool selection when there are many tools (b).
3. The context window as a scarce working memory: full history, rolling summary, and notes written to a file and reread (b); episodic, semantic and procedural memory (m).
4. Retrieval interfaces for an agent: lexical scoring (BM25) built from term counts (d, b); dense top-*k* from U39 as rival; giving the agent `grep` and `read_file` instead of a ranked list (u).
5. Grounding: structured observations (an accessibility tree, a table) against pixels (u).

Exercises
- **E1.** Give the U40 agent five Bench modules with planted bugs, first through raw `cat` and `sed`, then through a windowed viewer with a linting edit command. Atoms X1, S4, X4. `colab-free`. Done when: resolution rate per interface over three runs, with failures tallied as malformed call, wrong tool, premature stop or loop.
- **E2.** Plant a key fact early in a long trajectory padded with distractor outputs; compare the three strategies of item 3 as length grows. Atoms C2, X3, V1. `colab-free`. Done when: recall against length for all three, and which fails first.
- **E3.** Implement BM25 over the Page split into passages and compare it with the U39 dense retriever on 30 questions that hinge on an exact name or number. Atoms I2, I5, X1. `cpu-laptop`. Done when: recall@5 for both with bootstrap intervals.

Cards added: agent–computer interface, BM25, notes-file memory.

### B2 · Measuring agents · 8 h
1. Executable environments with hidden tests; why execution feedback is the strongest verifier available (u).
2. pass@*k* against pass^*k* (all *k* attempts succeed): derive both from per-task success probability and show how far they part (d, b).
3. The time horizon: a logistic fit of success against log human task time, read at 50% (d, b); its sensitivity to task mix (u).
4. Cost as an axis: comparisons at matched token budget, including orchestrator–worker against one agent (d, u).
5. Reading logs for shortcuts and reward hacking that a score hides (u); contamination and benchmark half-life (m).

Exercises
- **E1.** Derive pass^*k* for a task solved with probability *p* and plot pass@*k* and pass^*k* for *p* = 0.5 and 0.9. Atoms D4, D6. `cpu-laptop`. Done when: the formulas match a simulation to two decimal places.
- **E2.** Build a 20-task Maze-and-files suite with a scripted user; run each task eight times. Atoms C2, X4, G4. `colab-free`. Done when: pass@1, pass@8, pass^8 and token cost, with intervals.

Cards added: pass^*k*, 50% time horizon, matched-budget comparison.

### B3 · Securing agents by design · 7 h
1. Instructions and data share one channel, so every tool output is untrusted (recognition of U40). Exfiltration needs three legs together: private data, untrusted content, an outward channel (d).
2. Separating control flow from data flow: a plan drawn only from the user's request, a quarantined model that turns untrusted text into typed values, and a policy check before any outward action (b).
3. Least privilege, sandboxes, confirmation for irreversible actions, audit logs (u).
4. Adaptive attackers: a model rewriting failed injections; why fixed attack sets overstate a defence (*The rival*, U12) (b).

Exercises
- **E1.** Give the U40 assistant all three legs; add the item 2 layer; attack with a fixed set, then 50 adaptive rewrites. Atoms I3, C2, X1. `colab-free`. Done when: attack and task success with and without the layer, under both attackers.

Cards added: dual-model dataflow isolation, adaptive injection attacker.

## The ladder (seed, dated)

1. **ReAct: Synergizing Reasoning and Acting in Language Models**, Yao, 2022, ICLR 2023, arXiv 2210.03629, https://arxiv.org/abs/2210.03629. *Moved* (from chain-of-thought prompting): Given, the model's own reasoning → reasoning interleaved with tool results; Finder at use, one pass → a loop. Questions: What does acting add, on which task? What stops the loop? Which failures come from the tool?
2. **Toolformer: Language Models Can Teach Themselves to Use Tools**, Schick, 2023, NeurIPS 2023, arXiv 2302.04761, https://arxiv.org/abs/2302.04761. *Moved*: Given, prompted examples → self-generated calls kept only if they lower surprise on what follows; Finder, before use. Questions: What is the filter? Which tools help? What can it not learn to call?
3. **SWE-bench: Can Language Models Resolve Real-World GitHub Issues?**, Jimenez, 2023, ICLR 2024, arXiv 2310.06770, https://arxiv.org/abs/2310.06770. *Moved*: Evidence, question answering → hidden tests run against a patch in a real repository. Questions: What counts as resolved? How can a test be too weak or too strict? Why was the benchmark later replaced?
4. **SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering**, Yang, 2024, NeurIPS 2024, arXiv 2405.15793, https://arxiv.org/abs/2405.15793. *Moved*: Shape of the action space, a raw shell → commands designed for a model. Questions: Which interface choice matters most? Why does linting on edit help? What is the screen equivalent? Read with Agentless (Xia, 2407.01489) as the simple rival.
5. **τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains**, Yao, 2024, arXiv 2406.12045, https://arxiv.org/abs/2406.12045. *Moved*: Evidence, one success → success on all of *k* tries, with a simulated user and domain rules. Questions: How far apart are pass@1 and pass^*k*? What does the simulated user add? What is scored?
6. **Measuring AI Ability to Complete Long Tasks**, Kwa (METR), 2025, arXiv 2503.14499, https://arxiv.org/abs/2503.14499. *Moved*: Evidence, accuracy on a fixed set → the human task length at which success is 50%, tracked over time. Questions: How are human times obtained? What does the fit assume? Why do METR's later notes call the estimate sensitive to modelling choices?
7. **Defeating Prompt Injections by Design (CaMeL)**, Debenedetti, 2025, arXiv 2503.18813 [id marked unverified in one research file], https://www.alphaxiv.org/abs/2503.18813. *Moved* (from AgentDojo, Debenedetti, 2406.13352): Shape, one model reading everything → a planner that never sees untrusted text, plus capability checks; Evidence no longer rests on the model resisting. Questions: Which tasks lose utility? What can still leak? How is the policy written? Read with Nasr, 2510.09023.
8. **Search-R1**, Jin, 2025, COLM 2025, arXiv 2503.09516, https://www.alphaxiv.org/abs/2503.09516. *Moved*: Finder, prompted multi-turn search → policy-gradient training on outcome reward over whole search episodes (recognition of U34). Questions: How are retrieved tokens treated in the loss? What is the reward? Does the policy issue more queries or better ones?
9. **Agentic Context Engineering (ACE)**, Zhang, 2025, ICLR 2026, arXiv 2510.04618, https://www.alphaxiv.org/abs/2510.04618. *Moved*: Given, weights fixed and context rewritten whole → context grown as a playbook by small itemised edits after each episode. Questions: What are context collapse and brevity bias? How are wrong lessons removed? Would a learned memory policy (2601.01885 [first author unverified]) do better?
10. **Towards a Science of Scaling Agent Systems**, Kim, 2025, arXiv 2512.08296, https://www.alphaxiv.org/abs/2512.08296. *Moved* (from orchestrator–worker case studies): Evidence, single cases → controlled comparison of architectures against task properties. Questions: Which task structures gain from more agents? Is compute matched? Where does error amplify? Read with MAST (Cemri, 2503.13657).

Side rungs: OSWorld 2.0 (Yuan, 2606.29537); Self-play SWE-RL (Wei, 2512.18552); Holistic Agent Leaderboard (Kapoor, 2510.11977); METR's Q4 2026 update (https://metr.org/blog/2026-11-20-q4-2026-capability-update/). Rungs 6–10 are provisional.

## Reproductions
All three use a small open-weight model with native tool calling, run locally or on a free cloud GPU; take the current choice and its size band from card `fc-llm-efficiency`, and keep tasks inside the reliability envelope `fc-agents` reports for that size.

1. **Interface ablation (rungs 3, 4).** B1-E1 at ten tasks from the Bench with planted bugs and hidden tests, in a container. `colab-free`. Survives: the interface moves the resolution rate; most failures are at the interface. Does not survive: rates on real repositories, which need larger models.
2. **Reliability and time horizon (rungs 5, 6).** About 30 Maze and file tasks with rough human times from one to 60 minutes, five runs each; report pass@1, pass^5 and a fitted 50% horizon with a bootstrap interval. `colab-free`. Survives: reliability falls far below average accuracy; the horizon moves with task mix. Does not survive: comparability with published horizons.
3. **Injection lab (rung 7).** B3-E1 with 20 benign tasks. `colab-free`. Survives: filters fall to adaptation while isolation holds at some cost in utility. Does not survive: a well-funded attacker's strength.

## Extensions
- On reproduction 1, remove the linter but keep the windowed viewer. Predict which failure kind grows; run; report.
- On reproduction 2, replace half the tasks with ones whose success is judged by a model rather than a test. Predict the horizon's shift; run; report.
- On reproduction 3, let the quarantined model see the user's request. Predict whether attack success returns; run; report.

## First projects
- **Notes file or learned memory?** Open: when a learned memory policy beats a notes file plus `grep` (MemoryArena, 2602.16313). Compare both on a small multi-session task set. Result: a table by task type, or a finding that notes suffice.
- **Compaction that keeps the decisive fact.** Open (2607.08716). Plant one decision-relevant fact per trajectory and test three summarisation prompts for whether it survives compaction. Result: survival rates with intervals and the cases each loses.
- **Knowing when it is done.** Open: premature success claims remain common (2604.21375). Compare a separate checker with self-check on the Maze suite. Result: premature-stop rates for both.
- **Is the multi-agent gain just tokens?** Open (Kim, 2512.08296). Compare orchestrator–worker with a single agent at equal token budget on 30 multi-hop questions over local documents. Result: accuracy at matched cost, or the budget at which they part.
- **Isolation that keeps usefulness.** Open: dataflow defences lose tasks that must act on untrusted text (2606.30783). Classify which of 20 such tasks a CaMeL-lite agent still completes. Result: a utility map with reasons.

## Watch list
METR; Anthropic, Cognition, Cursor and OpenAI engineering blogs; MCP blog and AAIF; BFCL; HAL; Epoch AI; SWE-bench Pro, Terminal-Bench and OSWorld boards; UK AISI Inspect; Thoughtworks Radar; Simon Willison's lethal-trifecta tag; USENIX Security, SaTML; SIGIR, ACL, EMNLP; agent workshops at ICLR, ICML, NeurIPS and AAMAS.

## Regeneration notes
Re-research before building: rungs 6–10; which small open models call tools reliably now (card `fc-llm-efficiency`) and their licences; whether the mini-SWE-agent bash-only harness still exists [unverified]; the MCP spec version; the headline agent benchmarks, replaced roughly yearly. Tripwires: weight-level memory learned during deployment (B1 items 3–4); time-horizon growth stalling or reversing on hard-to-verify tasks (B2 item 3); reliable self-verification on open-ended tasks (B2); an injection defence surviving a well-resourced adaptive evaluation, or provably safe tool authorisation in the MCP core (B3); apps exposing agent APIs everywhere, or pixel agents beating API agents (B1 item 5); agent count beating single-agent compute at fixed budget (B2 item 4).
