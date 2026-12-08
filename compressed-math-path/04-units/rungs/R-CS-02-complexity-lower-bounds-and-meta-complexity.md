---
id: R-CS-02
title: 'Complexity II: lower bounds, meta-complexity and proof complexity'
kind: field
hours: 22
requires: [S33]
destinations: [D-CS]
moves_used: [TRANSLATE, EXTREMIZE, BOUND, FIX, APPROXIMATE, SPLIT]
cast: [machines, graphs, finite-fields, polynomials]
sources: ['Arora and Barak, Computational Complexity: A Modern Approach, Cambridge University Press (2009), ch. 6, 14, 22', 'Jukna, Boolean Function Complexity, Springer (2012)', 'Williams, Nonuniform ACC circuit lower bounds, Journal of the ACM 61 (2014), article 2', 'Ben-Sasson and Wigderson, Short proofs are narrow: resolution made simple, Journal of the ACM 48 (2001) 149-169', 'Williams, Simulating time with square-root space, arXiv:2502.17779 (STOC 2025)', 'Huang, Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture, Annals of Mathematics 190 (2019) 949-955']
---
# R-CS-02 Complexity II: lower bounds, meta-complexity and proof complexity

## Purpose
S33 explains why strong circuit lower bounds are hard (natural proofs) and surveys proof complexity at the level of recognition. This rung teaches the lower bounds that do exist, the algorithmic method that produced the best of them, the study of complexity of complexity itself, and the new results on time versus space. After it the reader can read current complexity papers and knows which techniques have been proved to fail.

## Reader arrives knowing
- Complexity classes, reductions, diagonalization and the natural-proofs barrier (T11.07, S33).
- Expanders, pseudorandom generators and derandomization (S33).
- Fields and polynomial interpolation over $\mathbb{F}_q$ (T05.06, T01.09).
- The Fourier transform on $\mathbb{F}_2^n$ and spectra of graphs (T05.10, T11.05).

## Narrative arc
- Hook: We cannot prove that SAT needs more than linear-size circuits, yet we can prove that parity needs exponential size for constant-depth circuits. What exactly is different about the models where we win?
- Turn: Lower bounds come from algorithms. A slightly-better-than-brute-force algorithm for a circuit class yields a lower bound against it (TRANSLATE).
- Payoff: The 2025 theorem that time $t$ can be simulated in space about $\sqrt{t}$, and the sensitivity theorem, one page of linear algebra after a decade open.

## Beats
1. [NEW] Constant-depth circuits (L3 for the Razborov-Smolensky argument, L2 for the switching lemma). Parity is not in $\mathrm{AC}^0$ by H\aa stad's switching lemma (idea); MOD$_3$ is not in $\mathrm{AC}^0[2]$ by approximating circuits with low-degree polynomials over $\mathbb{F}_2$. Kernel: each gate is approximated by a low-degree polynomial, but parity-like functions are far from all of them.
2. [MOVE:TRANSLATE] The algorithmic method (L2). A faster-than-$2^n$ satisfiability algorithm for ACC circuits implies $\mathrm{NEXP}\not\subseteq\mathrm{ACC}^0$ (Williams). Kernel: if NEXP had small circuits, nondeterministic time hierarchy plus the SAT algorithm would contradict itself. Then near-maximum circuit lower bounds for symmetric exponential time with one bit of advice (Chen, Hirahara, Ren) as a statement (L1).
3. [MOVE:FIX] Hardness versus randomness, reversed (L2). Derandomizing polynomial identity testing implies circuit lower bounds (Kabanets-Impagliazzo, stated); the two directions together say algorithms and lower bounds are the same subject.
4. [NEW] Meta-complexity (L2). The minimum circuit size problem and time-bounded Kolmogorov complexity $K^t$; the equivalence of one-way functions with mild average-case hardness of $K^t$ (Liu-Pass, stated, used in R-CS-03); hardness of MCSP and why it is not known to be NP-hard (L1).
5. [MOVE:BOUND] Proof complexity (L2). Resolution; the width-size relationship (Ben-Sasson and Wigderson, L3 on the main inequality); exponential lower bounds for pigeonhole principle (Haken, L2); cutting planes and polynomial calculus (L1); what a SAT solver is proving.
6. [NEW] Space and time (L2). Tree Evaluation in space $O(\log n\log\log n)$ (Cook-Mertz); the new simulation of time $t$ by space $\tilde O(\sqrt t)$ (Williams): the proof idea of block-respecting computations and tree evaluation as a subroutine; what this does to the picture of P versus PSPACE.
7. [MOVE:SPLIT] Query complexity and the sensitivity theorem (L3). Block sensitivity, degree, certificate complexity; Huang's proof via a signed adjacency matrix $A_n$ of the cube with $A_n^2=nI$ and Cauchy interlacing. Kernel: an induced subgraph on more than half the vertices has largest eigenvalue at least $\sqrt n$, hence a vertex of degree at least $\sqrt n$.

## Problems
**P1** [forge · prove · tags: TCS-T-015, BOUND] @beat-1 — Show that the OR of $m$ bits is computed, on all but a $2^{-k}$ fraction of inputs, by the degree-$k$ polynomial $1-\prod_{j=1}^{k}(1-\langle r_j,x\rangle)$ over $\mathbb{F}_2$ for suitably chosen vectors $r_j$ (choose them at random and average). *Why:* the gate-approximation lemma at the heart of Razborov-Smolensky.
**P2** [wield · prove · tags: TCS-T-012] @beat-2 — Use the nondeterministic time hierarchy to prove that if SAT on circuits of size $m$ can be solved in time $2^n/n^{\omega(1)}$ for $n$-bit inputs, some language in NEXP lacks polynomial-size circuits of the corresponding kind. Where is the speedup used? *Why:* the reader traces the TRANSLATE step.
**P3** [probe · critique · tags: TCS-T-014] @beat-2 — A student claims the algorithmic method proves $\mathrm{P}\ne\mathrm{NP}$ from any algorithm for circuit SAT. Find the error. *Why:* distinguishes what class the speedup applies to.
**P4** [wield · prove · tags: TCS-T-011] @beat-4 — Show that the minimum circuit size problem is in NP, and that a polynomial-time algorithm for it would break any pseudorandom function. *Why:* the first fact in meta-complexity.
**P5** [forge · prove · tags: TCS-P-010, INDUCT] @beat-5 — Prove that any resolution refutation of an unsatisfiable $k$-CNF has size at least $\exp(\Omega((w-k)^2/n))$, where $w$ is the least width of any refutation of the formula, $k$ the width of its initial clauses and $n$ the number of variables (Ben-Sasson and Wigderson). *Why:* reduces size lower bounds to width.
**P6** [wield · estimate · tags: COMPUTE] @beat-6 — Given an algorithm using $T$ steps, compare $T/\log T$, $\sqrt{T\log T}$ and $T^{1/3}$ for $T=2^{60}$, and say which bound each result gives. *Why:* calibrates what "square-root space" buys.
**P7** [forge · prove · tags: SPLIT, EXTREMIZE] @beat-7 — Define $A_n$ recursively by $A_1=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$ and $A_{n}=\begin{psmallmatrix}A_{n-1}&I\\I&-A_{n-1}\end{psmallmatrix}$; prove $A_n^2=nI$ and that $A_n$ has trace zero, so eigenvalues $\pm\sqrt n$ each with multiplicity $2^{n-1}$. *Why:* the algebraic engine of Huang's proof.
**P8** [connect · prove · tags: TCS-T-028] @beat-7 — Finish Huang's proof: use interlacing to show that an induced subgraph on $2^{n-1}+1$ vertices has an eigenvalue at least $\sqrt n$, then bound its largest degree. *Why:* completes a recent theorem from one lemma.

## Leaves the reader with
- Terms: switching lemma, ACC, algorithmic method, easy witness, MCSP, $K^t$, resolution width, block-respecting computation, sensitivity, certificate complexity.
- Results: parity not in $\mathrm{AC}^0$; $\mathrm{NEXP}\not\subseteq\mathrm{ACC}^0$ (kernel: speedup contradicts hierarchy); width-size resolution; sensitivity theorem (kernel: signed cube matrix squares to $nI$).

## Removal test
Without this rung D-CS has no route into the lower-bound literature. D-CO loses a source of spectral technique but no required rung.

## Builder notes
Beat 2: follow Williams (2014); the Chen-Hirahara-Ren result is arXiv:2309.12912. Beat 6: Cook-Mertz is ECCC TR23-174 and STOC 2024; Williams is arXiv:2502.17779. Check later versions, since this is a young result. Pitfall: the Razborov-Smolensky bound is for MOD$_q$ against $\mathrm{AC}^0[p]$ with $p,q$ distinct primes; state it exactly.
