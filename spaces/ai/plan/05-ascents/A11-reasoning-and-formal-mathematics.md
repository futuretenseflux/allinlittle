---
id: A11
title: "Reasoning, formal mathematics and neuro-symbolic AI, including classical AI today"
leaves_after: [U39]
hours: 115
frontier_cards: [fc-automated-math, fc-neurosymbolic, fc-classical-ai-today, fc-reasoning]
as_of: 2026-12-09
---

## Scope
This Ascent studies machines that produce answers a checker can verify: plans, satisfying assignments, programs and proofs. It is the path's home for classical AI in depth (planning, SAT and SMT solving, knowledge representation), for machine-checked mathematics in Lean, and for neuro-symbolic systems in which a learned model proposes and a symbolic engine checks. Reasoning-trained language models are studied here as proposers; how they are trained belongs to A01, and agent harnesses in general to A02.

## What the trunk already gave you
- **U10** (K-SEARCH): states, moves, A\* and admissibility, local search. Planners and proof search are this.
- **U11** (K-FOLD): dynamic programming and big-O counting.
- **U12**: Monte Carlo tree search with the upper-confidence rule.
- **U13** (K-EXACT): propositional logic, backtracking SAT with unit propagation (b), resolution (d), unification (u), forward chaining (b), constraint propagation and Sudoku (b), planning as search over facts (u), finding versus checking. Bridge B1 starts where U13's solver stops.
- **U35** (K-CACHE in depth): search results as training targets. Expert iteration for provers is this recognition.
- **U38**: training on checkable answers. The verifier as reward needs no new teaching.
- **U39**: writing out steps, voting, generate-then-check (b), grammar-constrained output (b), retrieval (b), the Sum with a calculator.
- **U40**: tool calls. A solver is a tool.

## Bridge units

### B1 · Modern solvers: CDCL and SMT (9 h)
Must teach:
1. Conflict analysis and clause learning: the implication graph, the first unique implication point, non-chronological backjumping (d, b).
2. Two watched literals, restarts and decision heuristics as engineering that makes CDCL fast (u).
3. Encodings: Tseitin transformation, cardinality constraints; why encoding choice dominates (d, b).
4. SMT as SAT plus theory solvers, the DPLL(T) loop in outline (d); using Z3 (u).
5. Certificates: an UNSAT proof (DRAT) as a checkable object (m); MIP and constraint programming as neighbouring tools (m).

Exercises:
- Add clause learning to U13's Bench solver; count conflicts and time on random 3-SAT near the hard ratio, with and without. Atoms I1, I5, X1, X4. `cpu-laptop`. Done when the learning solver is at least ten times faster on 150-variable instances, over ten seeds, and both agree on every answer.
- Check that U13's ripple-carry adder equals `a + b` for 32-bit inputs by encoding a miter in PySAT, then in Z3 bit-vectors. Atoms I6, D5, R4. `cpu-laptop`. Done when both report UNSAT for the miter, and a planted wrong gate yields a counterexample that the reader verifies by hand. (The Sum: the symbolic answer, now checked by a solver for all inputs of a width.)

Cards: CDCL, DPLL(T).

### B2 · Planning and knowledge representation (9 h)
Must teach:
1. STRIPS and PDDL: predicates, actions with preconditions and effects, domain versus problem file (b).
2. Delete relaxation and the heuristics built on it (h_max, h_add, h_FF); which is admissible (d, b).
3. Landmarks and the planner portfolio idea (m); running Fast Downward and validating plans with VAL (u).
4. Generalised planning: one program that solves every instance of a domain (m).
5. Knowledge representation: RDF triples, description logics and OWL, subsumption as checkable inference (m); knowledge graphs as retrieval structure for language models (u, recognised from U39).

Exercises:
- Write the Maze as a PDDL domain with keys and doors; build h_add and h_max in the Bench and run A\* with each. Atoms I1, I5, D4, X1. `cpu-laptop`. Done when h_max's plans are optimal on every seed, h_add expands fewer nodes, and the reader shows one case where h_add overestimates.
- Ask a language model to write the PDDL domain from an English description of the Maze; check it with Fast Downward and VAL. Atoms S3, G4, C2. `cpu-laptop` (free API tier or a small local model). Done when every defect in the generated domain is listed, including any that still yields valid but wrong plans.

Cards: STRIPS/PDDL planning, delete-relaxation heuristic, knowledge graph (meet).

### B3 · Proofs and programs as search targets (10 h)
Must teach:
1. Lean 4: propositions as types, a proof as a term, tactics as moves on a goal state (u).
2. Proof search: tactic states as search nodes, best-first search with a learned prior over tactics, premise retrieval (b on a toy, u in Lean).
3. The verifier as a perfect reward; expert iteration recognised from U35 and U38 (d).
4. Autoformalisation and faithfulness: a statement that type-checks can still say the wrong thing (u).
5. Program synthesis: enumerating programs in a small DSL with pruning by observational equivalence (b); library learning (m); a language model as proposal distribution inside a verify loop, recognised from U39 (u).

Exercises:
- Prove in Lean that the Bench's carry procedure from U01, written as a Lean function on digit lists, agrees with `Nat.add`. Atoms D4, I1. `cpu-laptop`. Done when Lean accepts the proof with no `sorry`. (The Sum: proved for all lengths, not checked for one width.)
- Build a breadth-first enumerator over a ten-primitive grid DSL and run it on 50 ARC-AGI-1 training tasks with a depth limit. Atoms I1, S1, X3. `cpu-laptop`. Done when solve rate against depth is plotted and one unsolved task is explained by what the DSL lacks.
- Autoformalise ten textbook statements with a free LLM tier and audit each by hand. Atoms R2, G4. `cpu-laptop`. Done when each is marked faithful or not, with the reason.

Cards: tactic proof search, DSL enumeration, verifier-in-the-loop.

## The ladder (seed, dated)

1. **STRIPS: a new approach to the application of theorem proving to problem solving** — Fikes & Nilsson, 1971, AIJ, https://doi.org/10.1016/0004-3702(71)90010-5. Moved (from situation calculus): Shape, a world state as a set of facts and actions as add and delete lists. Questions: What does the frame problem cost without STRIPS? What can STRIPS not express? Where is it in PDDL today?
2. **The Fast Downward planning system** — Helmert, 2006, JAIR, https://doi.org/10.1613/jair.1705. Moved (from rung 1): Shape, multi-valued state variables; Finder, heuristic search with causal-graph heuristics. Questions: Why translate to multi-valued variables? What does the causal graph give? Which configuration would you run first?
3. **Z3: an efficient SMT solver** — de Moura & Bjørner, 2008, TACAS, https://doi.org/10.1007/978-3-540-78800-3_24. Moved (from SAT): Shape, formulas over arithmetic, arrays and bit-vectors; Finder, DPLL(T). Questions: What does a theory solver return to the SAT core? Why is Z3 a common LLM tool? What is undecidable here?
4. **Generative language modeling for automated theorem proving (GPT-f)** — Polu & Sutskever, 2020, arXiv:2009.03393, https://arxiv.org/abs/2009.03393. Moved (from hand-written provers): Finder, a language model proposes tactics, search picks among them; Evidence, the proof checker. Questions: What is the search's unit of work? How was the model improved by its own proofs? What does pass@k hide?
5. **DreamCoder** — Ellis et al., 2021, PLDI, arXiv:2006.08381, https://arxiv.org/abs/2006.08381. Moved (from fixed-DSL synthesis): Shape, the DSL grows by learned abstractions; Finder, wake–sleep. Questions: What makes an abstraction worth keeping? What is the sleep phase training? Why has this not scaled to large codebases?
6. **Solving olympiad geometry without human demonstrations (AlphaGeometry)** — Trinh et al., 2024, Nature, https://www.nature.com/articles/s41586-023-06747-5. Moved (from rung 4): Given, synthetic theorems generated by the symbolic engine itself; the network proposes only auxiliary constructions. Questions: What does the deduction engine do alone? How is training data made? Which step is neural?
7. **LLMs can't plan, but can help planning in LLM-Modulo frameworks** — Kambhampati et al., 2024, ICML, arXiv:2402.01817, https://arxiv.org/abs/2402.01817. Moved: Evidence, guarantees come only from external verifiers; the model is a proposer. Questions: Which critics does the framework require? What would refute the title? How does it relate to U39's generate-then-check?
8. **DeepSeek-Prover-V2** — Ren et al., 2025, arXiv:2504.21801, https://arxiv.org/abs/2504.21801. Moved (from rung 4): Finder, an informal plan is decomposed into formal subgoals, trained by RL from the verifier. Questions: How are subgoals checked? What is the reward? What does the 7B model keep of the large one?
9. **Frontier LLMs rival state-of-the-art planners** — Corrêa, Pereira, Seipp, 2025–26, arXiv:2511.09378, https://arxiv.org/abs/2511.09378. Moved (from rung 7): Evidence, a head-to-head with obfuscated domains to separate planning from memory. Questions: What does obfuscation remove? How were plans validated? What would make you trust the comparison less?
10. **Advancing mathematics research with AI-driven formal proof search** — Tsoukalas et al., 2026, arXiv:2605.22763, https://arxiv.org/abs/2605.22763. Moved (from rung 8): Given, open research problems rather than competition sets; Evidence, Lean proofs plus a novelty check. Questions: How was novelty assessed? What did a proof cost? Which results needed human statements?

## Reproductions
1. **Encoding choice** (rung 3). Sudoku and N-queens in PySAT and Z3, two encodings each, timed. `cpu-laptop`. Survives: encoding dominates solver choice. Does not survive: industrial instance structure.
2. **Planner against language model** (rungs 2, 9). Fast Downward (LAMA) on a few Blocksworld and Logistics instances; a free-tier model on the same and on obfuscated renamings; VAL checks all. `cpu-laptop`. Survives: the obfuscation gap as a test for memorisation. Does not survive: the frontier models' absolute scores.
3. **Prover on miniF2F** (rungs 4, 8). An open 7B prover checkpoint on 20 miniF2F problems in Lean, pass@1 to pass@32. `colab-free`. Survives: the verifier as perfect reward and how pass@k grows with samples. Does not survive: large-budget search and RL.

## Extensions
- On reproduction 1: add symmetry-breaking clauses to N-queens. Predict the speed-up, run, report.
- On reproduction 2: give the model Fast Downward as a tool. Predict accuracy on obfuscated domains, run, report.
- On reproduction 3: replace whole-proof sampling with best-first tactic search via LeanDojo at equal model calls. Predict which wins, run, report.

## First projects
- **Faithful PDDL.** Open: a model-written domain can be solvable yet wrong. First experiment: twenty English domain descriptions with hidden reference domains; compare plan sets on probe instances. Result: a cheap faithfulness test and its miss rate.
- **Do evolved SAT heuristics transfer?** Open: AutoModSAT ([arXiv:2507.22876](https://arxiv.org/abs/2507.22876)) evolved on benchmark families. First experiment: evolve a branching heuristic for MiniSat-scale code on one family, test on three others. Result: a transfer matrix, possibly negative.
- **Choosing the encoding.** Open: can a model pick SAT, SMT, CP or MIP better than a portfolio selector? First experiment: fifty puzzles each solvable in all four; compare model choice with a learned selector on solve time. Result: a regret table.
- **Small provers with better search.** Open: can a 7B-or-smaller prover close the gap through search alone? First experiment: vary search width and depth at fixed compute on a miniF2F slice. Result: a compute–solve-rate curve.
- **Reusable libraries in program synthesis.** Open: per-task DSLs versus a library learned across tasks. First experiment: the B3 enumerator with a library of the top abstractions from solved ARC-AGI-1 tasks, on held-out tasks. Result: solve rate and search size with and without.

## Watch list
ICAPS and the IPC; SAT conference and Competition; CAV and SMT-COMP; CP and the MiniZinc Challenge; KR; ISWC; the Lean Zulip machine-learning stream; erdosproblems.com; PutnamBench and miniF2F leaderboards; Epoch AI FrontierMath; arcprize.org; AITP, ITP, NeSy and NeurIPS MATH-AI workshops. Current numbers are in `fc-automated-math`, `fc-neurosymbolic`, `fc-classical-ai-today` and `fc-reasoning`.

## Regeneration notes
Re-research the top rungs: Lean prover systems change quickly (candidates: Seed-Prover, Aristotle, AlphaProof, Feng et al. 2026); the ARC Prize 2025 report ([arXiv:2601.10904](https://arxiv.org/abs/2601.10904)) and ARC-AGI-3 ([arXiv:2603.24621](https://arxiv.org/abs/2603.24621)) are candidates for a neuro-symbolic rung; GenePlan for generalised planning. Tripwires: an LLM-generated solver or planner winning a main SAT or IPC track (B1 and B2 would add evolved heuristics at *use*); frontier models matching planners on obfuscated large instances without tools (B2's framing changes); routine machine-checkable certificates from agents (B1 item 5 moves to *build*); informal-only models becoming reliable enough that formal checking stops mattering (B3's case for Lean weakens).
