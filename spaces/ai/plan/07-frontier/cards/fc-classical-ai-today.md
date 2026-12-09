---
id: fc-classical-ai-today
title: 'Classical AI today: planning, SAT/SMT, knowledge representation'
as_of: '2026-12-09'
review_by: '2027-12-09'
volatility: slow
feeds_units: []
feeds_ascents:
- A11
source: evidence/research/frontier_science_reasoning_classical_systems.md
---

# Classical AI today: planning, SAT/SMT, knowledge representation

As of 9 December 2026. Review by 9 December 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Classical solvers remain the reliable core wherever correctness is required: chip and software verification, scheduling, configuration. They keep improving every year through the SAT, SMT and IPC competitions ([SAT 2025 slides](https://satcompetition.github.io/2025/satcomp25slides.pdf), [SMT-COMP 2025](https://smt-comp.github.io/2025/results/results-parallel)). The change is in how they connect to LLMs. LLMs translate natural language into PDDL or constraints, write generalised planners as code ([GenePlan, ICAPS 2026](https://arxiv.org/abs/2603.09481)), and evolve solver heuristics ([AutoModSAT](https://arxiv.org/abs/2507.22876)). Solvers act as verifiers and tools for LLM agents. Opinion is divided. One planning study finds frontier reasoning models now roughly match a strong classical baseline on IPC-style tasks ([Corrêa et al.](https://arxiv.org/abs/2511.09378)). The LLM-Modulo camp says verified guarantees still require a symbolic checker. Knowledge graphs now mostly serve as retrieval structure for LLMs (GraphRAG).

## Durable vs moving
- Durable: STRIPS/PDDL modelling; heuristic search (A*, delete-relaxation heuristics, landmarks); CDCL SAT with clause learning, restarts and inprocessing; DPLL(T) for SMT; constraint propagation; description logics / OWL and RDF; competitions as the yardstick.
- Moving: LLMs as modellers and translators (NL → PDDL, NL → MiniZinc/SMT); see the survey "LLMs as planning formalizers" ([arXiv 2503.18971](https://arxiv.org/abs/2503.18971)).
- Moving: LLM-driven evolution of solver heuristics and generalised plans ([AutoModSAT](https://arxiv.org/abs/2507.22876), [IJCAI 2026 SAT heuristics](https://www.ijcai.org/proceedings/2026/257), [GenePlan](https://ojs.aaai.org/index.php/ICAPS/article/view/42885)).
- Moving: frontier LLMs approaching classical planners on standard benchmarks, though weaker on obfuscated domains ([arXiv 2511.09378](https://arxiv.org/abs/2511.09378)).
- Moving: graph-structured retrieval (GraphRAG-style) is becoming the main industrial use of knowledge graphs.

## Paper ladder
1. STRIPS: a new approach to the application of theorem proving to problem solving — Fikes & Nilsson, 1971, AIJ — https://doi.org/10.1016/0004-3702(71)90010-5 — the planning formalism still underneath PDDL.
2. The Fast Downward planning system — Helmert, 2006, JAIR — https://doi.org/10.1613/jair.1705 — the planner most research still builds on.
3. Z3: an efficient SMT solver — de Moura & Bjørner, 2008, TACAS — https://doi.org/10.1007/978-3-540-78800-3_24 — the SMT workhorse used by verification and LLM tool-calls.
4. Knowledge graphs — Hogan et al., 2021, ACM Computing Surveys / arXiv 2003.02320 — https://arxiv.org/abs/2003.02320 — a broad modern KR/KG survey.
5. From local to global: a graph RAG approach to query-focused summarization — Edge et al., 2024, arXiv 2404.16130 — https://arxiv.org/abs/2404.16130 — KGs as LLM retrieval structure.
6. Discovering heuristics in a complex SAT solver with large language models (AutoModSAT) — Sun et al., 2025, arXiv 2507.22876 — https://arxiv.org/abs/2507.22876 — LLM-evolved heuristics; reports about 30% PAR-2 gain over Kissat/CaDiCaL on its test sets.
7. Frontier LLMs rival state-of-the-art planners (v1 title: "The 2025 planning performance of frontier LLMs") — Corrêa, Pereira, Seipp, 2025–26, arXiv 2511.09378 — https://arxiv.org/abs/2511.09378 — careful head-to-head with obfuscated domains.
8. GenePlan: evolving better generalized PDDL plans using LLMs — Murray et al., 2026, ICAPS — https://ojs.aaai.org/index.php/ICAPS/article/view/42885 — LLM-evolved Python generalised planners near the state of the art.

## Open problems
- When an LLM writes a PDDL domain, how do you check that it models the intended problem and not just a solvable one?
- Do LLM-evolved SAT heuristics generalise beyond the benchmark families they were evolved on, or do they overfit to competition sets?
- Can an LLM decide when to call a solver, and which encoding to use (SAT vs SMT vs MIP vs CP), better than a portfolio selector?
- What is the right benchmark for "LLM plus planner", given that plain IPC tasks are now partly memorised?
- Can knowledge graphs give LLM answers provenance and consistency guarantees that retrieval over text cannot?

## Laptop-scale reproductions
- Run Fast Downward (LAMA configuration) on IPC Blocksworld/Logistics, then ask a free-tier LLM for plans on the same instances and on obfuscated versions, validating with VAL. Lesson: memorisation versus planning.
- Encode Sudoku or N-queens in PySAT and in Z3, and compare solve times and encodings. Lesson: encoding choice dominates.
- An LLM writes a PDDL domain from an English description, and Fast Downward plus VAL check it. Lesson: the solver guarantees soundness relative to the model, not the real world.

## Benchmarks and numbers
- Planning: in the latest arXiv version (2511.09378), Gemini 3.1 Pro solves 245/360 tasks versus 234 for the strongest planner baseline; LLM performance drops on obfuscated domains: https://arxiv.org/abs/2511.09378
- Generalised planning: GenePlan mean SAT score 0.91 versus 0.93 state of the art, and 0.64 for chain-of-thought (ICAPS 2026): https://arxiv.org/abs/2603.09481
- SAT Competition 2025: MallobSat (KIT) reported first place [track details unverified]: https://satres.kikit.kit.edu/news/2025-08-15-satcomp. Results slides: https://satcompetition.github.io/2025/satcomp25slides.pdf
- SMT-COMP 2025 results: https://smt-comp.github.io/2025/results/results-parallel

## Watch list
ICAPS (and the IPC), SAT conference plus SAT Competition, CAV and SMT-COMP, CP / MiniZinc Challenge, KR, ISWC, AAAI 2026 and IJCAI planning/search tracks; Fast Downward and Kissat/CaDiCaL release notes; Kambhampati and Seipp group arXiv output.

## Tripwires
- An LLM-generated solver or planner wins a main track of the SAT Competition or IPC outright.
- Frontier LLMs match optimal or satisficing planners on obfuscated, large-instance IPC domains without any tool calls.
- A standard emerges where LLM agents routinely emit machine-checkable certificates (e.g. DRAT proofs, plan validation) for every answer.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "automated planning LLM {year}"
- "SAT competition {year}"
- "SMT solver {year}"
- "knowledge graph LLM {year}"
