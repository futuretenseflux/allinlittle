---
id: D-CS
title: 'Theoretical computer science'
arxiv: cs.CC, cs.DS, cs.CR
msc: ['68', '03D15', '94A60']
ladder: [S30, S29, S33, R-CS-01, R-CS-02, R-CS-03, R-CS-04, R-CS-05, F1, F2]
optional: [S32]
hours: 230
as_of: '2026-12'
---
# D-CS Theoretical computer science

## Scope
Theoretical computer science asks what can be computed, at what cost, and what can be proved about the answer. Its main subfields are algorithms (how fast can a problem be solved), complexity (why some problems seem to resist every algorithm), cryptography (using that resistance as a resource), quantum computation (what changes if the machine obeys quantum mechanics) and learning theory (what can be inferred from examples, and at what computational cost). It is mathematics in method: theorems, reductions, and lower bounds proved by algebra, combinatorics, analysis and probability. Its nearest neighbors here are D-CO (extremal and spectral methods), D-IT (coding and entropy), D-OC (convex optimization), D-ML (learning), D-LO (computability and proof complexity) and D-OA (through nonlocal games).

## The ladder
The trunk units a reader must have are T11.04 to T11.08, T06.10 and T06.14, T09.13, T05.10, T03.07 and T05.06.

1. **S30 Convex optimization and first-order methods** (20 h). Supplies the optimization used in modern graph algorithms.
2. **S29 High-dimensional probability and learning theory** (22 h). Concentration, VC theory and sketching tools.
3. **S33 Advanced complexity and pseudorandomness** (22 h). PCP theorem, expanders, derandomization, communication and quantum classes. The common core of the field.
4. **R-CS-01 Algorithms II: spectral, continuous and sublinear methods** (20 h). Multiplicative weights, sketching, Laplacian solvers, SDP rounding, interior-point flows, property testing.
5. **R-CS-02 Complexity II: lower bounds, meta-complexity and proof complexity** (22 h). Circuit lower bounds, the algorithmic method, time versus space, resolution, the sensitivity theorem.
6. **R-CS-03 Foundations of cryptography** (20 h). Reductions as proofs, pseudorandomness, zero knowledge, lattices, obfuscation.
7. **R-CS-04 Quantum computing theory** (22 h). Polynomial method, hidden subgroup, QMA, nonlocal games and MIP*.
8. **R-CS-05 Average-case complexity, learning and computational-statistical gaps** (20 h). Learning, planted problems, the low-degree method, unique games.
9. **F1 Frontier map** (20 h). **F2 Apprenticeship** (40 h or more).

Optional: S32 Additive combinatorics and higher-order Fourier analysis (20 h), for readers heading to communication complexity lifting, pseudorandomness from additive combinatorics and lower bounds via Gowers norms. A reader may take R-CS-01 to R-CS-05 in any order after S33, except that R-CS-03 is best read before R-CS-05.

## Frontier seed
Each item below was checked against its arXiv, ECCC, ePrint or journal abstract page in December 2026, unless marked.

### Landmark results
- **MIP*=RE.** Ji, Natarajan, Vidick, Wright and Yuen proved that a classical verifier with entangled provers can decide every recursively enumerable language; this refutes Connes' embedding conjecture. arXiv:2001.04383 (2020).
- **Maximum flow in almost-linear time.** Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva compute exact maximum and minimum-cost flows in $m^{1+o(1)}$ time. arXiv:2203.00671 (2022).
- **The 2-to-2 games theorem.** Khot, Minzer and Safra proved that pseudorandom sets in the Grassmann graph expand almost perfectly, completing the 2-to-2 conjecture. Annals of Mathematics 198 (2023), 1-92.
- **Sensitivity conjecture.** Huang showed that every induced subgraph of the $n$-cube on more than half the vertices has maximum degree at least $\sqrt n$; sensitivity and degree of a Boolean function are polynomially related. arXiv:1907.00847 (2019).
- **Indistinguishability obfuscation from well-founded assumptions.** Jain, Lin and Sahai built obfuscation from subexponential hardness of four assumptions. IACR ePrint 2020/1003 (STOC 2021).
- **One-way functions and Kolmogorov complexity.** Liu and Pass showed one-way functions exist exactly when time-bounded Kolmogorov complexity is mildly hard on average. arXiv:2009.11514 (2020).
- **Near-maximum circuit lower bounds.** Chen, Hirahara and Ren: a language in symmetric exponential time with one bit of advice needs circuits of size at least $2^n/n$. arXiv:2309.12912 (2023).
- **Tree Evaluation and square-root space.** Cook and Mertz put Tree Evaluation in space $O(\log n\log\log n)$ (ECCC TR23-174, 2023); building on it, Williams proved that time $t$ can be simulated in space about $\sqrt{t\log t}$ (arXiv:2502.17779, 2025; STOC 2025 best paper per the SIGACT page).
- **Beating Dijkstra's sorting barrier.** Duan, Mao, Mao, Shu and Yin gave a deterministic $O(m\log^{2/3}n)$ algorithm for single-source shortest paths with non-negative weights in directed graphs. arXiv:2504.17033 (2025; STOC 2025 best paper).
- **Faster matrix multiplication.** Alman, Duan, Vassilevska Williams, Xu, Xu and Zhou: $\omega<2.371177$. arXiv:2404.16349v2 (2024). Later bounds may exist.
- **Efficient quantum factoring.** Regev: a quantum algorithm for factoring with about $\sqrt n$ runs of a circuit of $n^{3/2}$ gates, under a number-theoretic heuristic. arXiv:2308.06572 (2023).
- **QMA versus QCMA.** Bostanci, Haferkamp, Nirkhe and Zhandry constructed a classical oracle separating the two (arXiv:2511.09551; reported as a STOC 2026 best paper on the Columbia news page). The same listing names Chen, Chen, Cui, Pires and Stockwell on monotonicity testing needing almost $\sqrt n$ queries; I did not open that paper.
- Also named in the SIGACT best-paper list for STOC 2025: Bafna, Minzer, Vyas and Yun, *Quasi-linear size PCPs with small soundness from HDX*; I have the title only.

### Active programs and open problems
- P versus NP, and superlinear circuit lower bounds for any explicit function in NP.
- Is $\omega=2$? Is there a combinatorial route to fast matrix multiplication?
- Derandomization: is $\mathrm{BPP}=\mathrm{P}$? Is Tree Evaluation in $\mathrm{L}$?
- The Unique Games Conjecture, and its relation to the 2-to-2 theorem.
- Obfuscation and public-key cryptography from standard lattice assumptions alone; post-quantum security.
- The quantum PCP conjecture.
- The log-rank conjecture in communication complexity.
- Whether almost-linear algorithms extend to shortest paths with negative weights, matching and other flow-like problems.
- Computational-statistical gaps: the low-degree conjecture and planted clique.

### On-ramps
- Arora and Barak, *Computational Complexity: A Modern Approach*, Cambridge University Press, 2009.
- Wigderson, *Mathematics and Computation*, Princeton University Press, 2019.
- Goldreich, *Computational Complexity: A Conceptual Perspective*, Cambridge University Press, 2008; and *Foundations of Cryptography*, 2001 and 2004.
- de Wolf, *Quantum Computing: Lecture Notes*, arXiv:1907.09415.
- Rao and Yehudayoff, *Communication Complexity and Applications*, Cambridge University Press, 2020.
- O'Donnell, *Analysis of Boolean Functions*, Cambridge University Press, 2014.
- Goldreich's "My Choices" pages at wisdom.weizmann.ac.il/~oded/MC list and annotate recent papers.

### Where the field talks
arXiv cs.CC, cs.DS, cs.CR and quant-ph; the Electronic Colloquium on Computational Complexity (eccc.weizmann.ac.il); IACR ePrint (eprint.iacr.org). Conferences STOC, FOCS, SODA, CCC, ITCS, CRYPTO, QIP. Journals: Journal of the ACM, SIAM Journal on Computing, Computational Complexity, Theory of Computing. Simons Institute programs.

## F1 Frontier map: instructions for this field
Search the last 24 months of cs.CC, cs.DS, cs.CR and quant-ph, ECCC and ePrint, and the accepted-paper lists and best-paper pages of STOC, FOCS and CCC. Check each seed item: has the matrix multiplication bound moved, has the shortest-path result been extended, has the square-root space simulation been improved or applied, and has any open problem above fallen? Choose six to ten threads, one per cluster: flows and shortest paths; matrix multiplication; time versus space; circuit lower bounds and meta-complexity; PCPs and hardness of approximation with high-dimensional expanders; cryptography after iO; quantum complexity; average-case hardness. Open every paper cited. Tie each technique to a rung: spectral and SDP methods to R-CS-01, lower-bound methods to R-CS-02, reductions to R-CS-03, polynomial method to R-CS-04, low-degree method to R-CS-05. Say plainly when a technique, such as high-dimensional expanders or the dynamic data structures behind maximum flow, lies beyond the ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Huang, *Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture* (arXiv:1907.00847). Short and self-contained. Reproduce the interlacing argument and the signed matrix.
2. Liu and Pass, *On one-way functions and Kolmogorov complexity* (arXiv:2009.11514). Reproduce the direction from one-way functions to hardness of $K^t$ and the key lemma that links them.
3. Cook and Mertz, *Tree Evaluation is in space $O(\log n\log\log n)$* (ECCC TR23-174), then Williams (arXiv:2502.17779) if time allows. Reproduce the algebraic encoding of the tree's values and the space bound for a small tree.
4. Goemans and Williamson max-cut analysis as a warm-up for a more recent SDP paper, chosen with the reader at build time.

Starter exercises:
- Find the largest induced subgraph of the $n$-cube with maximum degree below $\sqrt n$ for small $n$ by computer and compare with Huang's bound. Known question; counting for small $n$ is new to the reader.
- Compute the CHSH-like quantum value of another two-player XOR game by semidefinite programming. Known theory (Tsirelson), small cases are exercises.
- Run multiplicative weights on random zero-sum games and plot regret against $\sqrt{T\log N}$; vary learning rates. Known.
- For small circuits, compute the minimum circuit size of all Boolean functions on four inputs, and compare with the counting bound. Probably known; check the literature before claiming anything.
- Compare the rate of the sweep-cut spectral partitioning with the optimum on small random graphs. Known folklore; novelty is unlikely.

## Honest notes
A 230-hour ladder reaches the language and main tools of the field, not its machinery: it does not teach the data structures behind almost-linear flows, the proof that PCPs exist with high-dimensional expanders, the details of lattice-based obfuscation, or the proof of MIP*=RE. The field-rung topics differ from the orchestrator's first list in one way: PCPs, hardness of approximation and unique games are split between S33 and R-CS-05 instead of forming a separate rung. Not verified: the claims "almost linear for negative weights", "BPP=P" and similar open-problem statements rest on my general knowledge, not on a source opened here. The STOC 2026 best-paper claims come from a university news page; the SIGACT page did not yet list 2026. The abstract page for MIP*=RE showed a version dated late 2026; the original submission was January 2020.
