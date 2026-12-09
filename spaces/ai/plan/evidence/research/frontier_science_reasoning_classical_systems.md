# Frontier research: AI for science, automated maths, neuro-symbolic, classical AI, ML systems, alternative paradigms

As of 9 December 2026. Research only; every 2025–2026 claim carries a URL. Pre-2025 classics are cited from the standard record; items marked [unverified] could not be confirmed by search in this pass.

---

## 1. AI for science

### State of play
Structure prediction is mature: AlphaFold 3-style co-folding of proteins, nucleic acids and ligands is standard, with open rivals such as Boltz-2, which adds binding-affinity prediction ([bioRxiv](https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/)). Design has moved to all-atom generative diffusion (RFdiffusion3, Dec 2025, [IPD](https://www.ipd.uw.edu/2025/12/rfdiffusion3-now-available)). Weather is the clearest win: ML ensembles now beat physics models on most scores and run in minutes (WeatherNext 2, [Google](https://blog.google/technology/google-deepmind/weathernext-2/?linkId=27987866)). The newest front is agentic "AI scientists" (Kosmos, AI co-scientist, AlphaEvolve). Views differ on how much they add. Supporters point to long autonomous runs that produce checkable findings ([Kosmos](https://arxiv.org/abs/2511.02824)). Sceptics point to independent checks where only some hypotheses held up ([radiation-biology test](https://arxiv.org/abs/2511.13825v1)) and to claims that cannot be checked because the systems are proprietary ([IsoDDE coverage](https://the-decoder.com/googles-ai-drug-discovery-spinoff-isomorphic-labs-claims-major-leap-beyond-alphafold-3/)).

### Durable vs moving
- Durable: equivariant / geometry-aware architectures; diffusion and flow generative models over 3D structure; learning from large curated public databases (PDB, ERA5, Materials Project); the need for wet-lab or physical validation; evaluation by time-split or held-out-similarity splits.
- Durable: ML emulators replacing expensive simulators (weather, interatomic potentials) when trained on simulator or reanalysis output.
- Moving: affinity prediction approaching FEP quality at much lower cost (Boltz-2, Jun 2025, [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/)); closed "beyond AlphaFold 3" engines (IsoDDE, Feb 2026, [link](https://the-decoder.com/googles-ai-drug-discovery-spinoff-isomorphic-labs-claims-major-leap-beyond-alphafold-3/)).
- Moving: all-atom binder and enzyme design, released open with weights (RFdiffusion3, [link](https://www.ipd.uw.edu/2025/12/rfdiffusion3-now-available)).
- Moving: probabilistic weather ensembles at hourly resolution, now operational products ([WeatherNext 2](https://blog.google/technology/google-deepmind/weathernext-2/?linkId=27987866)).
- Moving: LLM-agent science loops (evolutionary code search, multi-agent hypothesis generation, 12-hour autonomous data-analysis runs), plus frontier-lab case-study collections ([GPT-5 science experiments](https://arxiv.org/abs/2511.16072v1)).

### Paper ladder
1. Highly accurate protein structure prediction with AlphaFold — Jumper et al., 2021, Nature — https://www.nature.com/articles/s41586-021-03819-2 — the reference point for ML in structural biology.
2. De novo design of protein structure and function with RFdiffusion — Watson et al., 2023, Nature — https://www.nature.com/articles/s41586-023-06415-8 — made diffusion the default for protein design.
3. Learning skillful medium-range global weather forecasting (GraphCast) — Lam et al., 2023, Science / arXiv 2212.12794 — https://arxiv.org/abs/2212.12794 — showed ML beating operational numerical weather prediction.
4. Towards an AI co-scientist — Gottweis et al., 2025, arXiv 2502.18864 — https://arxiv.org/abs/2502.18864 — multi-agent hypothesis generation with tournament ranking.
5. Boltz-2: towards accurate and efficient binding affinity prediction — Passaro et al., 2025, bioRxiv 10.1101/2025.06.14.659707 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/ — open co-folding model plus affinity.
6. AlphaEvolve: a coding agent for scientific and algorithmic discovery — Novikov et al., 2025, arXiv 2506.13131 — https://arxiv.org/abs/2506.13131 — LLM-guided evolutionary search with automatic evaluators.
7. Skillful joint probabilistic weather forecasting from marginals (FGN, behind WeatherNext 2) — 2025, arXiv 2506.10772 — https://arxiv.org/abs/2506.10772 — current state of the art in ML ensemble forecasting. First author [unverified].
8. Kosmos: an AI scientist for autonomous discovery — Mitchener et al., 2025, arXiv 2511.02824 — https://arxiv.org/abs/2511.02824 — longest-horizon autonomous research agent with an external audit of its claims.

### Open problems
- How do you build a benchmark for "AI scientist" output that resists leakage of later-published results and rewards novelty, not rediscovery?
- Can co-folding models generalise to ligands and folds far from the training set, and how should out-of-distribution splits be built (the gap IsoDDE claims to close)?
- How do you calibrate the uncertainty of ML weather ensembles for extremes that are rare in ERA5?
- Can automated evaluators (simulators, assays) be made cheap enough to close the AlphaEvolve-style loop in wet-lab domains?
- How should a human expert audit a 42,000-line autonomous analysis efficiently?

### Laptop-scale reproductions
- Run ESMFold or Boltz-2 inference on a few small proteins in free Colab and compare with PDB structures (TM-score). Lesson: confidence scores (pLDDT) versus actual error.
- Train a small graph network on a coarse ERA5 subset (WeatherBench 2 data) to predict 500 hPa geopotential 24 h ahead, and compare with persistence and climatology. Lesson: ML emulators, and why sensible baselines matter.
- A mini-AlphaEvolve: an LLM (free API tier) mutates Python heuristics for bin-packing or cap-set construction, with an automatic scorer. Lesson: the evaluator, not the LLM, sets what can be discovered.

### Benchmarks and numbers
- WeatherNext 2 beats the previous WeatherNext on 99.9% of variables and lead times (0–15 days), and forecasts are about 8x faster (Nov 2025): https://blog.google/technology/google-deepmind/weathernext-2/?linkId=27987866
- Boltz-2 approaches FEP accuracy for affinity at at least 1000x lower compute (Jun 2025): https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/
- IsoDDE claims about 2x AlphaFold 3 accuracy on out-of-distribution protein–ligand structures. Proprietary, no open benchmark (Feb 2026): https://the-decoder.com/googles-ai-drug-discovery-spinoff-isomorphic-labs-claims-major-leap-beyond-alphafold-3/
- Kosmos: 79.4% of report statements judged accurate; one 20-cycle run judged equal to about 6 months of researcher time (Nov 2025): https://arxiv.org/abs/2511.02824
- Standard arenas: CASP (protein structure), WeatherBench 2, Matbench Discovery (https://arxiv.org/abs/2308.14920) for materials. No single current top number was confirmed for Matbench in this pass.

### Watch list
CASP and CAPRI rounds; WeatherBench 2 and ECMWF ML forecast scorecards; Matbench Discovery leaderboard; bioRxiv (synthetic biology, bioinformatics); Nature / Science; Google DeepMind, Isomorphic, IPD (Baker lab), MIT Jameel Clinic, FutureHouse/Edison, Microsoft Research AI for Science blogs; NeurIPS AI4Science and GEM workshops.

### Tripwires
- An AI-designed drug candidate whose design was mainly computational passes a Phase II trial with clear attribution.
- An autonomous agent makes a discovery that is independently replicated and accepted in a top journal with the agent as the main contributor, with no human-chosen hypothesis.
- ML weather or climate models fully replace physics-based numerical weather prediction as the primary operational forecast at a major centre.

---

## 2. Automated mathematics and formal reasoning

### State of play
In late 2026 there are two routes that are starting to merge. Informal reasoning LLMs reached IMO gold in natural language in July 2025 ([DeepMind](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/?asuniq=a0372b9e)). Formal provers in Lean (AlphaProof in [Nature](https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/), [Seed-Prover](https://www.arxiv.org/abs/2507.23726), [Aristotle](https://arxiv.org/abs/2510.01346), DeepSeek-Prover-V2) now solve most of PutnamBench ([leaderboard snapshot](https://benchmarklist.com/benchmarks/putnambench/)). The frontier has moved to research problems: agents have settled several open Erdős problems ([TechCrunch](https://www.techcrunch.com/2026/01/14/ai-models-are-starting-to-crack-high-level-math-problems/), [Feng et al.](https://arxiv.org/abs/2601.22401), [Tsoukalas et al.](https://arxiv.org/abs/2605.22763)). One camp holds that Lean verification is essential for trust. Others see informal models plus human checking as enough. Feng et al. warn that many "solutions" turned out to be rediscoveries of existing literature.

### Durable vs moving
- Durable: interactive theorem provers (Lean 4 plus Mathlib, Isabelle, Coq/Rocq) as ground truth; proof search over tactic states; expert iteration / RL from the verifier's signal; subgoal decomposition.
- Durable: benchmarks built from formalised competition problems (miniF2F, PutnamBench).
- Moving: competition maths is essentially saturated (IMO gold in 2025, both informal and formal) ([DeepMind](https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/?asuniq=a0372b9e)).
- Moving: agentic autoformalisation of whole research results (Gauss formalised the strong Prime Number Theorem, [Math Inc](https://math-inc.github.io/strongpnt)).
- Moving: AI contributions to open problems, with careful accounting of novelty versus literature retrieval ([Feng et al.](https://arxiv.org/abs/2601.22401)).
- Moving: benchmark hygiene. FrontierMath v2 corrected errors affecting 42% of problems (Jun 2026, [Epoch](https://epoch.ai/benchmarks/frontiermath-tier-4/)).

### Paper ladder
1. Generative language modeling for automated theorem proving (GPT-f) — Polu & Sutskever, 2020, arXiv 2009.03393 — https://arxiv.org/abs/2009.03393 — first LLM-driven prover contributing to a formal library.
2. LeanDojo: theorem proving with retrieval-augmented language models — Yang et al., 2023, arXiv 2306.15626 — https://arxiv.org/abs/2306.15626 — open Lean tooling and premise retrieval; the standard starting kit.
3. DeepSeek-Prover-V2: formal reasoning via RL for subgoal decomposition — Ren et al., 2025, arXiv 2504.21801 — https://arxiv.org/abs/2504.21801 — open-weights recipe joining informal plans to formal proofs.
4. Seed-Prover: deep and broad reasoning for automated theorem proving — ByteDance Seed, 2025, arXiv 2507.23726 — https://www.arxiv.org/abs/2507.23726 — lemma-centric whole-proof refinement at IMO level.
5. Aristotle: IMO-level automated theorem proving — Harmonic, 2025, arXiv 2510.01346 — https://arxiv.org/abs/2510.01346 — formal IMO gold-level system, later used to formalise Erdős solutions.
6. Olympiad-level formal mathematical reasoning with reinforcement learning (AlphaProof) — Hubert et al., 2025, Nature — https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/ — AlphaZero-style RL in Lean with test-time RL.
7. Semi-autonomous mathematics discovery with Gemini: a case study on the Erdős problems — Feng et al., 2026, arXiv 2601.22401 — https://arxiv.org/abs/2601.22401 — honest accounting: 4 novel solutions out of about 700 open problems screened.
8. Advancing mathematics research with AI-driven formal proof search — Tsoukalas et al., 2026, arXiv 2605.22763 — https://arxiv.org/abs/2605.22763 — Lean agents settle 9 open Erdős problems and 44 OEIS conjectures at a few hundred dollars per problem.

### Open problems
- How can autoformalisation be checked to be faithful (that the Lean statement means what the informal one says) without a human reading every statement?
- Can provers build reusable libraries (new definitions and lemmas) rather than one-off proofs?
- How should the novelty of an AI-found proof be measured against existing literature ("subconscious plagiarism")?
- Can small open provers (7B or less) close the gap to frontier systems on PutnamBench with better search or verifier-guided RL?
- What benchmarks measure research-level maths without contamination once the problems are public?

### Laptop-scale reproductions
- Install Lean 4 plus Mathlib, then use an open prover (e.g. a DeepSeek-Prover-V2 7B checkpoint in Colab) on 20 miniF2F problems. Lesson: pass@k and the verifier as a perfect reward.
- Best-first tactic search with a small model or a free-tier API via LeanDojo, compared with whole-proof sampling. Lesson: search versus sampling trade-offs.
- Autoformalise 10 textbook statements with a free LLM tier and hand-audit faithfulness. Lesson: proofs that type-check can still prove the wrong theorem.

### Benchmarks and numbers
- IMO 2025: Gemini Deep Think gold-medal standard in natural language, certified by graders (Jul 2025): https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/?asuniq=a0372b9e
- PutnamBench (Lean, about 670 problems): Aleph Prover 668 solved; Leanstral 1.5 587/672; Seed-Prover 1.5 581 (snapshot May–Jul 2026, aggregator): https://benchmarklist.com/benchmarks/putnambench/ (check the official PutnamBench leaderboard).
- Erdős problems: 15 moved from open to solved over about three weeks around new year 2025/26, 11 crediting AI (Jan 2026): https://www.techcrunch.com/2026/01/14/ai-models-are-starting-to-crack-high-level-math-problems/
- FrontierMath v2 released 12 Jun 2026 (338 problems, 43 in Tier 4): https://epoch.ai/benchmarks/frontiermath-tier-4/. No current top score confirmed in this pass.

### Watch list
Lean Zulip "Machine Learning for Theorem Proving" stream; erdosproblems.com and Terence Tao's blog; PutnamBench and miniF2F leaderboards; Epoch AI FrontierMath; AITP, ITP, CICM and NeurIPS MATH-AI workshops; Harmonic, Math Inc, ByteDance Seed, DeepMind blogs; arXiv cs.LO, cs.AI, math.HO.

### Tripwires
- A major open conjecture (not an Erdős-style problem) is proved by an AI system with a Lean-checked proof that experts accept.
- Autoformalisation becomes reliable enough that journals require or routinely accept machine-checked proofs.
- Informal-only models become so reliable that formal verification stops mattering in practice.

---

## 3. Neuro-symbolic AI and program synthesis

### State of play
The ARC benchmarks set the agenda. The 2025 winners relied on refinement loops and test-time training: NVARC 24% on ARC-AGI-2, tiny recursive networks, LLM-guided program evolution ([ARC 2025 report](https://arxiv.org/abs/2601.10904)). By December 2026 ARC-AGI-2 was effectively solved in competition, with 91.25% on the private set. Four teams passed 85% and triggered the Grand Prize. On interactive ARC-AGI-3 the best entry reached 72.56% ([ARC 2026 results](https://arcprize.org/blog/arc-prize-2026-results-analysis)). Frontier models scored under 1% at its March launch ([ARC-AGI-3 paper](https://arxiv.org/abs/2603.24621)). Winning agents build explicit symbolic models, such as emulators or small DSLs, and test plans before acting. That is neuro-symbolic in practice, whatever the label. There is disagreement over how to read this. Some see it as evidence for program induction. Others see harness engineering plus contamination, a risk the ARC organisers themselves flag ([report](https://arxiv.org/abs/2601.10904)).

### Durable vs moving
- Durable: search over programs in a DSL guided by a learned prior; library learning / abstraction (DreamCoder); verify-then-accept loops with an external checker (solver, interpreter, unit tests); generate-and-test with LLMs as proposal distributions (FunSearch, AlphaEvolve, "LLM-Modulo").
- Moving: test-time training and per-task fine-tuning as standard practice ([ARC 2025 report](https://arxiv.org/abs/2601.10904)).
- Moving: tiny models trained from scratch with recursion are competitive. TRM, a 7M-parameter network, gets about 45% on ARC-AGI-1 ([arXiv 2510.04871](https://arxiv.org/abs/2510.04871)).
- Moving: benchmark focus has shifted from static grids to interactive environments where the agent must explore and infer the rules (ARC-AGI-3, [paper](https://arxiv.org/abs/2603.24621)). ARC-AGI-4 is planned for Q1 2027 ([ARC](https://arcprize.org/competitions/2026)).
- Moving: harness or adapter design now changes frontier scores several-fold, and on ARC-AGI-3 an adapter reported 56% → 100% ([ARC 2026 results](https://arcprize.org/blog/arc-prize-2026-results-analysis)).

### Paper ladder
1. On the measure of intelligence — Chollet, 2019, arXiv 1911.01547 — https://arxiv.org/abs/1911.01547 — defines ARC and skill-acquisition efficiency.
2. DreamCoder: growing generalizable, interpretable knowledge with wake-sleep Bayesian program learning — Ellis et al., 2021, PLDI / arXiv 2006.08381 — https://arxiv.org/abs/2006.08381 — the canonical library-learning program synthesiser.
3. Mathematical discoveries from program search with large language models (FunSearch) — Romera-Paredes et al., 2024, Nature — https://www.nature.com/articles/s41586-023-06924-6 — LLM as mutation operator plus evaluator.
4. Solving olympiad geometry without human demonstrations (AlphaGeometry) — Trinh et al., 2024, Nature — https://www.nature.com/articles/s41586-023-06747-5 — neural proposer plus symbolic deduction engine.
5. LLMs can't plan, but can help planning in LLM-Modulo frameworks — Kambhampati et al., 2024, ICML position / arXiv 2402.01817 — https://arxiv.org/abs/2402.01817 — the generate-then-verify argument.
6. Less is more: recursive reasoning with tiny networks — Jolicoeur-Martineau, 2025, arXiv 2510.04871 — https://arxiv.org/abs/2510.04871 — 7M-parameter recursive model; ARC Prize 2025 paper award.
7. ARC Prize 2025: technical report — Chollet, Knoop, Kamradt, Landers, 2026, arXiv 2601.10904 — https://arxiv.org/abs/2601.10904 — survey of refinement loops, test-time training and zero-pretraining methods.
8. ARC-AGI-3: a new challenge for frontier agentic intelligence — ARC Prize Foundation, 2026, arXiv 2603.24621 — https://arxiv.org/abs/2603.24621 — interactive, human-calibrated environments.

### Open problems
- Do ARC-AGI-2 winners transfer to new abstraction tasks they have not seen, or have they fitted the benchmark's distribution?
- Can an agent learn a reusable DSL across tasks, instead of a fresh one per task, and does that help sample efficiency?
- How should "efficiency relative to humans" be measured fairly when agents can run cheap internal simulations?
- When does an LLM in a verifier loop beat a pure enumerative synthesiser at equal compute?
- Can tiny recursive models be pushed beyond grid puzzles (e.g. Sudoku → program repair)?

### Laptop-scale reproductions
- Train TRM, or the CompressARC zero-pretraining method, on a handful of ARC-AGI-1 tasks in free Colab. Lesson: test-time fitting of small networks.
- A tiny DSL enumerator (BFS over grid transformations) on the 400 ARC-AGI-1 training tasks, CPU, under an hour. Lesson: how far brute-force program search goes, and where it stops.
- LLM-proposes / Python-verifies loop on 20 ARC tasks with a free API tier: sample programs, run them on the training pairs, keep the ones that pass. Lesson: the verifier filters most errors, and the remaining failures are about generalisation.

### Benchmarks and numbers
- ARC-AGI-2, Kaggle 2025: 24.03% (NVARC); Gemini 3 Pro plus a refinement harness 54% at $31 per task (Jan 2026 report): https://arxiv.org/abs/2601.10904
- ARC-AGI-2, Kaggle 2026: 91.25% (Yi-Chia Chen / Fields Model), four teams above 85% (Dec 2026): https://arcprize.org/blog/arc-prize-2026-results-analysis
- ARC-AGI-3: frontier models under 1% at launch (Mar 2026): https://arxiv.org/abs/2603.24621. Kaggle best 72.56% (Tufa Labs). The $700k Grand Prize is unclaimed (Dec 2026): https://arcprize.org/blog/arc-prize-2026-results-analysis
- TRM about 45% ARC-AGI-1, about 8% ARC-AGI-2 at 7M parameters: https://arxiv.org/abs/2601.10904

### Watch list
arcprize.org leaderboard and blog; ARC Prize Kaggle code (open-sourced winners); NeurIPS and ICLR program-synthesis / NeSy workshops; the NeSy conference; AAAI 2026 neuro-symbolic track; Chollet / Ndea and Tufa Labs write-ups.

### Tripwires
- A system clears ARC-AGI-3 at human efficiency with no task-specific harness, and the result transfers to ARC-AGI-4 on release.
- A single pretrained model with no external symbolic machinery matches search-based synthesis on held-out abstraction benchmarks at equal compute. That would weaken the core neuro-symbolic argument.
- A learned-library approach (DreamCoder-like) is shown to scale to large real-world codebases.

---

## 4. Classical AI today (planning, SAT/SMT/CP, knowledge representation)

### State of play
Classical solvers remain the reliable core wherever correctness is required: chip and software verification, scheduling, configuration. They keep improving every year through the SAT, SMT and IPC competitions ([SAT 2025 slides](https://satcompetition.github.io/2025/satcomp25slides.pdf), [SMT-COMP 2025](https://smt-comp.github.io/2025/results/results-parallel)). The change is in how they connect to LLMs. LLMs translate natural language into PDDL or constraints, write generalised planners as code ([GenePlan, ICAPS 2026](https://arxiv.org/abs/2603.09481)), and evolve solver heuristics ([AutoModSAT](https://arxiv.org/abs/2507.22876)). Solvers act as verifiers and tools for LLM agents. Opinion is divided. One planning study finds frontier reasoning models now roughly match a strong classical baseline on IPC-style tasks ([Corrêa et al.](https://arxiv.org/abs/2511.09378)). The LLM-Modulo camp says verified guarantees still require a symbolic checker. Knowledge graphs now mostly serve as retrieval structure for LLMs (GraphRAG).

### Durable vs moving
- Durable: STRIPS/PDDL modelling; heuristic search (A*, delete-relaxation heuristics, landmarks); CDCL SAT with clause learning, restarts and inprocessing; DPLL(T) for SMT; constraint propagation; description logics / OWL and RDF; competitions as the yardstick.
- Moving: LLMs as modellers and translators (NL → PDDL, NL → MiniZinc/SMT); see the survey "LLMs as planning formalizers" ([arXiv 2503.18971](https://arxiv.org/abs/2503.18971)).
- Moving: LLM-driven evolution of solver heuristics and generalised plans ([AutoModSAT](https://arxiv.org/abs/2507.22876), [IJCAI 2026 SAT heuristics](https://www.ijcai.org/proceedings/2026/257), [GenePlan](https://ojs.aaai.org/index.php/ICAPS/article/view/42885)).
- Moving: frontier LLMs approaching classical planners on standard benchmarks, though weaker on obfuscated domains ([arXiv 2511.09378](https://arxiv.org/abs/2511.09378)).
- Moving: graph-structured retrieval (GraphRAG-style) is becoming the main industrial use of knowledge graphs.

### Paper ladder
1. STRIPS: a new approach to the application of theorem proving to problem solving — Fikes & Nilsson, 1971, AIJ — https://doi.org/10.1016/0004-3702(71)90010-5 — the planning formalism still underneath PDDL.
2. The Fast Downward planning system — Helmert, 2006, JAIR — https://doi.org/10.1613/jair.1705 — the planner most research still builds on.
3. Z3: an efficient SMT solver — de Moura & Bjørner, 2008, TACAS — https://doi.org/10.1007/978-3-540-78800-3_24 — the SMT workhorse used by verification and LLM tool-calls.
4. Knowledge graphs — Hogan et al., 2021, ACM Computing Surveys / arXiv 2003.02320 — https://arxiv.org/abs/2003.02320 — a broad modern KR/KG survey.
5. From local to global: a graph RAG approach to query-focused summarization — Edge et al., 2024, arXiv 2404.16130 — https://arxiv.org/abs/2404.16130 — KGs as LLM retrieval structure.
6. Discovering heuristics in a complex SAT solver with large language models (AutoModSAT) — Sun et al., 2025, arXiv 2507.22876 — https://arxiv.org/abs/2507.22876 — LLM-evolved heuristics; reports about 30% PAR-2 gain over Kissat/CaDiCaL on its test sets.
7. Frontier LLMs rival state-of-the-art planners (v1 title: "The 2025 planning performance of frontier LLMs") — Corrêa, Pereira, Seipp, 2025–26, arXiv 2511.09378 — https://arxiv.org/abs/2511.09378 — careful head-to-head with obfuscated domains.
8. GenePlan: evolving better generalized PDDL plans using LLMs — Murray et al., 2026, ICAPS — https://ojs.aaai.org/index.php/ICAPS/article/view/42885 — LLM-evolved Python generalised planners near the state of the art.

### Open problems
- When an LLM writes a PDDL domain, how do you check that it models the intended problem and not just a solvable one?
- Do LLM-evolved SAT heuristics generalise beyond the benchmark families they were evolved on, or do they overfit to competition sets?
- Can an LLM decide when to call a solver, and which encoding to use (SAT vs SMT vs MIP vs CP), better than a portfolio selector?
- What is the right benchmark for "LLM plus planner", given that plain IPC tasks are now partly memorised?
- Can knowledge graphs give LLM answers provenance and consistency guarantees that retrieval over text cannot?

### Laptop-scale reproductions
- Run Fast Downward (LAMA configuration) on IPC Blocksworld/Logistics, then ask a free-tier LLM for plans on the same instances and on obfuscated versions, validating with VAL. Lesson: memorisation versus planning.
- Encode Sudoku or N-queens in PySAT and in Z3, and compare solve times and encodings. Lesson: encoding choice dominates.
- An LLM writes a PDDL domain from an English description, and Fast Downward plus VAL check it. Lesson: the solver guarantees soundness relative to the model, not the real world.

### Benchmarks and numbers
- Planning: in the latest arXiv version (2511.09378), Gemini 3.1 Pro solves 245/360 tasks versus 234 for the strongest planner baseline; LLM performance drops on obfuscated domains: https://arxiv.org/abs/2511.09378
- Generalised planning: GenePlan mean SAT score 0.91 versus 0.93 state of the art, and 0.64 for chain-of-thought (ICAPS 2026): https://arxiv.org/abs/2603.09481
- SAT Competition 2025: MallobSat (KIT) reported first place [track details unverified]: https://satres.kikit.kit.edu/news/2025-08-15-satcomp. Results slides: https://satcompetition.github.io/2025/satcomp25slides.pdf
- SMT-COMP 2025 results: https://smt-comp.github.io/2025/results/results-parallel

### Watch list
ICAPS (and the IPC), SAT conference plus SAT Competition, CAV and SMT-COMP, CP / MiniZinc Challenge, KR, ISWC, AAAI 2026 and IJCAI planning/search tracks; Fast Downward and Kissat/CaDiCaL release notes; Kambhampati and Seipp group arXiv output.

### Tripwires
- An LLM-generated solver or planner wins a main track of the SAT Competition or IPC outright.
- Frontier LLMs match optimal or satisficing planners on obfuscated, large-instance IPC domains without any tool calls.
- A standard emerges where LLM agents routinely emit machine-checkable certificates (e.g. DRAT proofs, plan validation) for every answer.

---

## 5. ML systems and compute

### State of play
Frontier training compute keeps growing at about 5x per year, and the largest AI datacentres are approaching 1 GW ([Epoch, Nov 2026](https://epoch.ai/trends)). Training stacks combine 3D/4D parallelism (tensor, pipeline, data/ZeRO, expert and context parallelism) with low precision. FP8 is standard, and 4-bit pretraining (NVFP4) has been demonstrated at scale ([arXiv 2509.25149](https://arxiv.org/abs/2509.25149v1)). The benchmark pace: Llama 3.1 405B trains to target in about 7 minutes on 8,192 GB200s ([MLPerf Training 6.0](https://developer.nvidia.com/blog/nvidia-blackwell-tops-mlperf-training-6-0-with-industry-leading-scale-and-performance)). Inference is now where most systems work happens. The core techniques are paged KV caches, continuous batching, speculative decoding, MoE expert parallelism, and prefill/decode disaggregation. Disaggregation is itself debated: an MLSys 2026 study finds it pays mainly for prefill-heavy workloads and large models ([MLSys 2026](https://proceedings.mlsys.org/paper_files/paper/2026/hash/d49cee5f3a79d97d719df255689d83d7-Abstract-Conference.html)). Energy is a binding constraint ([IEA via S&P](https://www.spglobal.com/commodity-insights/en/news-research/latest-news/electric-power/041025-global-data-center-power-demand-to-double-by-2030-on-ai-surge-iea)).

### Durable vs moving
- Durable: roofline thinking (compute versus memory-bandwidth bound); IO-aware kernels (FlashAttention lineage); the data/tensor/pipeline parallelism taxonomy and ZeRO-style sharding; KV-cache management as the core inference problem; MLPerf as the shared yardstick.
- Moving: 4-bit training and inference formats (NVFP4/MXFP4) moving from research to production recipes ([NVFP4](https://arxiv.org/abs/2509.25149v1)).
- Moving: disaggregated and colocated prefill/decode serving tuned per model, as in public SGLang recipes for DeepSeek-V4.1 ([LMSYS, Nov 2026](https://www.lmsys.org/blog/2026-11-19-deepseek-v41-h20)).
- Moving: hybrid linear-attention/SSM models becoming first-class in serving engines ([PyTorch/vLLM blog](https://pytorch.org/blog/hybrid-models-as-first-class-citizens-in-vllm/)).
- Moving: datacentre scale (1M+ H100-equivalents at one site) and power procurement as research-relevant constraints ([Epoch](https://epoch.ai/trends)).

### Paper ladder
1. Megatron-LM: training multi-billion parameter language models using model parallelism — Shoeybi et al., 2019, arXiv 1909.08053 — https://arxiv.org/abs/1909.08053 — tensor parallelism.
2. ZeRO: memory optimizations toward training trillion parameter models — Rajbhandari et al., 2019, arXiv 1910.02054 — https://arxiv.org/abs/1910.02054 — sharded data parallelism (the basis of FSDP).
3. FlashAttention: fast and memory-efficient exact attention with IO-awareness — Dao et al., 2022, arXiv 2205.14135 — https://arxiv.org/abs/2205.14135 — the kernel-design mindset.
4. Efficient memory management for LLM serving with PagedAttention (vLLM) — Kwon et al., 2023, SOSP / arXiv 2309.06180 — https://arxiv.org/abs/2309.06180 — the modern serving baseline.
5. DistServe: disaggregating prefill and decoding for goodput-optimized LLM serving — Zhong et al., 2024, OSDI / arXiv 2401.09670 — https://arxiv.org/abs/2401.09670 — origin of prefill/decode disaggregation.
6. DeepSeek-V3 technical report — DeepSeek-AI, 2024, arXiv 2412.19437 — https://arxiv.org/abs/2412.19437 — FP8 training, MoE and pipeline co-design at frontier scale on a budget.
7. Pretraining large language models with NVFP4 — NVIDIA, 2025, arXiv 2509.25149 — https://arxiv.org/abs/2509.25149v1 — 4-bit pretraining recipe.
8. Beyond the buzz: a pragmatic take on inference disaggregation — Mitra et al., 2026, MLSys — https://proceedings.mlsys.org/paper_files/paper/2026/hash/d49cee5f3a79d97d719df255689d83d7-Abstract-Conference.html — large design-space study of when disaggregation helps.

### Open problems
- At what scale and for which layers does 4-bit training stay stable, and what recipe choices matter most?
- How should serving systems schedule mixed workloads (long-context agents, short chat, reasoning traces) under latency SLOs?
- Can fault tolerance and checkpointing keep up at 100k+ accelerators without losing a large fraction of goodput?
- What are energy-per-token and energy-per-capability trends, measured with consistent methods?
- How should KV-cache compression or offload be co-designed with model architecture (MLA, sliding window, hybrids)?

### Laptop-scale reproductions
- Implement naive versus tiled (Flash-style) attention in Triton or NumPy on a free Colab GPU and measure memory and time against sequence length. Lesson: IO-awareness.
- Run vLLM (or llama.cpp on CPU) with a 0.5–1B model and sweep batch size and context length to plot throughput and latency. Lesson: memory-bound decode versus compute-bound prefill.
- Train a small GPT (nanoGPT) in FP32, BF16 and simulated FP8/FP4 fake-quantisation and compare loss curves. Lesson: where low precision breaks.

### Benchmarks and numbers
- MLPerf Training 6.0: Llama 3.1 405B in 7.07 min on 8,192 GB200 GPUs (Jun 2026): https://developer.nvidia.com/blog/nvidia-blackwell-tops-mlperf-training-6-0-with-industry-leading-scale-and-performance
- Training compute growth about 5x per year since 2020; AI-chip performance per dollar up about 49% per year; largest datacentre (Colossus 2) about 1.5M H100-equivalents (Epoch, updated 5 Nov 2026): https://epoch.ai/trends
- Datacentre electricity about 415 TWh in 2024, projected 945 TWh by 2030 (IEA, Apr 2025): https://www.spglobal.com/commodity-insights/en/news-research/latest-news/electric-power/041025-global-data-center-power-demand-to-double-by-2030-on-ai-surge-iea
- Example serving gain: DeepSeek-V4.1-Flash intra-node prefill/decode disaggregation gives 2.91x output throughput versus a TP4 baseline on H20-3e (Nov 2026): https://www.lmsys.org/blog/2026-11-19-deepseek-v41-h20

### Watch list
MLSys, OSDI/SOSP, ASPLOS, ISCA, Hot Chips; MLPerf Training and Inference rounds (MLCommons); Epoch AI trends and data hub; SemiAnalysis; vLLM, SGLang/LMSYS, PyTorch blogs; NVIDIA, AMD, Google TPU technical blogs; IEA energy reports.

### Tripwires
- A non-GPU architecture (wafer-scale, photonic, analogue in-memory) wins a mainstream MLPerf frontier-LLM training category.
- Power, not chips, becomes the publicly binding cap, so that frontier training compute growth falls well below about 5x per year for two or more years.
- Decentralised or low-communication training (DiLoCo-style) produces a frontier-competitive model.

---

## 6. Alternative paradigms with active research communities

### State of play
These approaches have very different levels of traction.
- **State-space / linear-recurrent models** are mainstream as components. Many 2025–26 production models use hybrids of linear-attention or SSM layers with full attention, e.g. Qwen3-Next and Qwen3.5, Kimi Linear, Nemotron 3 ([Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/)). Mamba-3 was an ICLR 2026 oral ([ICLR](https://www.iclr.cc/virtual/2026/oral/10010353)).
- **JEPA** has strong lab backing: V-JEPA 2, LeJEPA, and LeCun's AMI Labs, which raised about $1.03B in March 2026 ([TNW](https://thenextweb.com/news/yann-lecun-ami-labs-world-models-billion)). It has no frontier-scale result yet.
- **Energy-based models** are a revived niche (Energy-Based Transformers, ICLR 2026 oral, [ICLR](https://iclr.cc/virtual/2026/oral/10008833)).
- **Neuromorphic / spiking** has scalable hardware but lacks a "killer app" ([IEEE Spectrum](https://spectrum.ieee.org/neuromorphic-computing-2671121824)).
- **Biologically plausible learning** is mainly academic, though predictive coding now trains 100+ layer networks ([NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7ea5ad70c984262c064ee9859f7e5f56-Abstract-Conference.html)).
- **Continuous-time models** (neural ODEs, liquid networks) remain a smaller community.

### Durable vs moving
- Durable: linear recurrences / SSMs as a constant-memory alternative to attention; self-supervised prediction in latent space (avoiding pixel or token reconstruction); energy functions as a unifying view of inference; local learning rules and the credit-assignment problem; event-driven sparse computation for energy efficiency.
- Moving: hybrids (about 3:1 linear-to-full attention) have replaced pure SSMs as the deployment form ([Raschka](https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/)). Mamba-3 adds complex-valued state and MIMO decoding ([arXiv 2603.15569](https://arxiv.org/html/2603.15569)).
- Moving: JEPA training is getting simpler and more principled, e.g. LeJEPA's isotropic-Gaussian regulariser that drops heuristics ([arXiv 2511.08544](https://arxiv.org/abs/2511.08544)). Video world models are used for robot planning (V-JEPA 2, [arXiv 2506.09985](https://arxiv.org/abs/2506.09985)).
- Moving: energy-based "System 2" verification at inference (EBT, [arXiv 2507.02092](https://arxiv.org/abs/2507.02092)).
- Moving: spiking-style LLMs converted from or trained alongside transformers (SpikingBrain, [arXiv 2509.05276](https://arxiv.org/abs/2509.05276)).

### Paper ladder
1. Self-supervised learning from images with a joint-embedding predictive architecture (I-JEPA) — Assran et al., 2023, arXiv 2301.08243 — https://arxiv.org/abs/2301.08243 — the first JEPA at scale.
2. Mamba: linear-time sequence modeling with selective state spaces — Gu & Dao, 2023, arXiv 2312.00752 — https://arxiv.org/abs/2312.00752 — input-dependent SSMs.
3. Neuromorphic computing at scale — Kudithipudi et al., 2025, Nature 637 — https://ideas.repec.org/a/nat/nature/v637y2025i8047d10.1038_s41586-024-08253-8.html — the field's own roadmap and review.
4. μPC: scaling predictive coding to 100+ layer networks — Innocenti et al., 2025, NeurIPS / arXiv 2505.13124 — https://arxiv.org/abs/2505.13124 — biologically plausible learning at depth.
5. V-JEPA 2: self-supervised video models enable understanding, prediction and planning — Assran et al., 2025, arXiv 2506.09985 — https://arxiv.org/abs/2506.09985 — JEPA as a world model for robot planning.
6. Energy-based transformers are scalable learners and thinkers — Gladstone et al., 2025, arXiv 2507.02092 / ICLR 2026 oral — https://arxiv.org/abs/2507.02092 — EBMs with scaling claims.
7. LeJEPA: provable and scalable self-supervised learning without the heuristics — Balestriero & LeCun, 2025, arXiv 2511.08544 — https://arxiv.org/abs/2511.08544 — theory-grounded JEPA objective.
8. Mamba-3: improved sequence modeling using state space principles — Lahoti et al., 2026, ICLR / arXiv 2603.15569 — https://arxiv.org/html/2603.15569 — current SSM frontier.

### Open problems
- Can a JEPA-style world model beat a generative video model on downstream planning at equal compute, measured on a shared benchmark?
- What is the best ratio and placement of SSM/linear layers versus full attention, and why do hybrids recover the retrieval ability that pure SSMs lose?
- Can energy-based inference-time verification beat best-of-N sampling with a learned reward model at equal FLOPs?
- Is there a task where neuromorphic hardware wins on energy per correct answer against a quantised GPU/NPU baseline, end to end?
- Can predictive coding or forward-only learning match backprop on transformer training, not just CNNs and MLPs?

### Laptop-scale reproductions
- Train a tiny Mamba/S4 versus a tiny transformer on selective-copy and associative-recall synthetic tasks (CPU or free Colab). Lesson: where SSMs fail at recall and why hybrids help.
- An I-JEPA / LeJEPA-style objective on CIFAR-10 with a small ViT, evaluated by linear probe (free Colab, under an hour for a few epochs). Lesson: latent prediction and collapse prevention.
- Train an SNN with surrogate gradients (snnTorch) on MNIST or N-MNIST and count spikes or synaptic operations. Lesson: accuracy versus sparsity trade-off.
- (Alternative) Predictive coding versus backprop MLP on MNIST. Lesson: inference-time equilibrium costs.

### Benchmarks and numbers
- Mamba-3 (1.5B): SISO variant +0.6 average downstream accuracy over Gated DeltaNet; MIMO adds +1.2 (Mar 2026): https://arxiv.org/html/2603.15569
- AMI Labs seed round about $1.03B for JEPA / world-model research (Mar 2026): https://thenextweb.com/news/yann-lecun-ami-labs-world-models-billion
- Predictive coding trained on networks of 100+ layers (NeurIPS 2025): https://arxiv.org/abs/2505.13124
- There is no shared leaderboard across these paradigms. Their traction shows mainly in adoption: hybrid SSMs in released LLMs ([Raschka](https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/)) and serving support ([vLLM](https://pytorch.org/blog/hybrid-models-as-first-class-citizens-in-vllm/)).

### Watch list
ICLR / NeurIPS / ICML (SSM and self-supervised learning tracks); Tri Dao and Albert Gu blogs (e.g. https://tridao.me/blog/2026/mamba3-part1/); Meta FAIR and AMI Labs releases; Telluride and NICE neuromorphic workshops, Intel Neuromorphic Research Community, SpiNNcloud; COSYNE and NeurIPS NeurAI workshops for biologically plausible learning; Raschka's architecture gallery.

### Tripwires
- A frontier-competitive LLM ships with no full-attention layers at all (pure SSM or linear recurrence).
- A JEPA / AMI Labs world model clearly beats generative world models on a public embodied-planning benchmark at frontier scale.
- A neuromorphic system serves a production LLM workload at an order-of-magnitude lower energy per token, independently measured.

---

## Biggest changes since mid-2025

- IMO gold reached by natural-language reasoning models (Jul 2025) and by formal Lean provers; competition maths is effectively saturated: https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/?asuniq=a0372b9e
- AI begins settling open research problems (Erdős problems, OEIS conjectures), often with Lean verification, alongside documented rediscovery and hype issues: https://arxiv.org/abs/2601.22401 , https://arxiv.org/abs/2605.22763
- PutnamBench near-saturated by formal provers (668 solved by the top entry, 2026): https://benchmarklist.com/benchmarks/putnambench/
- ARC-AGI-2 effectively beaten in open competition (91.25%, Dec 2026). The interactive ARC-AGI-3 went from <1% for frontier models in March to 72.56% for the best Kaggle entry: https://arcprize.org/blog/arc-prize-2026-results-analysis
- Long-horizon "AI scientist" agents with external audits (Kosmos), plus AlphaEvolve-style evaluator-driven discovery: https://arxiv.org/abs/2511.02824 , https://arxiv.org/abs/2506.13131
- Open all-atom design and affinity models (RFdiffusion3, Boltz-2) alongside closed engines claiming about 2x AlphaFold 3 out of distribution (IsoDDE): https://www.ipd.uw.edu/2025/12/rfdiffusion3-now-available , https://the-decoder.com/googles-ai-drug-discovery-spinoff-isomorphic-labs-claims-major-leap-beyond-alphafold-3/
- ML ensemble weather forecasting made faster and hourly (WeatherNext 2 / FGN): https://blog.google/technology/google-deepmind/weathernext-2/?linkId=27987866
- Frontier LLMs reported to match strong classical planners on IPC-style tasks, and LLM-evolved heuristics entering SAT and planning venues: https://arxiv.org/abs/2511.09378 , https://www.ijcai.org/proceedings/2026/257
- 4-bit (NVFP4) pretraining and routine prefill/decode disaggregation; datacentres approaching 1 GW: https://arxiv.org/abs/2509.25149v1 , https://epoch.ai/trends
- Hybrid SSM/linear-attention layers enter mainstream open LLMs, and JEPA gets a $1B+ dedicated lab: https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/ , https://thenextweb.com/news/yann-lecun-ami-labs-world-models-billion
