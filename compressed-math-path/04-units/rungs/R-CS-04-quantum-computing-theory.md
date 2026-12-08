---
id: R-CS-04
title: 'Quantum computing theory'
kind: field
hours: 22
requires: [T11.07, T03.07, S33]
destinations: [D-CS]
moves_used: [BOUND, SPLIT, LINEARIZE, DUALIZE, FIX, TRANSLATE, RANDOMIZE]
cast: [roots-of-unity, matrices-2x2, graphs]
sources: ['de Wolf, Quantum Computing: Lecture Notes, arXiv:1907.09415', 'Watrous, The Theory of Quantum Information, Cambridge University Press (2018)', 'Nielsen and Chuang, Quantum Computation and Quantum Information, 10th anniversary ed., Cambridge University Press (2010)', 'Kitaev, Shen and Vyalyi, Classical and Quantum Computation, American Mathematical Society (2002)', 'Aaronson and Arkhipov, The computational complexity of linear optics, Theory of Computing 9 (2013) 143-252', 'Ji, Natarajan, Vidick, Wright and Yuen, MIP*=RE, arXiv:2001.04383']
---
# R-CS-04 Quantum computing theory

## Purpose
T11.07 gave qubits, Grover and Shor. S33 listed the quantum classes. This rung builds the proof techniques of the field: lower bounds for quantum queries, the hidden subgroup framework, the quantum analog of NP, nonlocal games, and error correction in outline. The reader can read current quantum complexity papers, including the 2020 theorem that entangled provers decide every recursively enumerable language.

## Reader arrives knowing
- Qubits, unitary gates, measurement, Grover and Shor (T11.07).
- Spectral theorem and singular values (T03.07); characters of finite abelian groups (T05.10).
- Complexity classes with oracles, QMA and BQP as definitions (S33).
- Semidefinite programming as an idea (T09.13).

## Narrative arc
- Hook: Grover finds a needle in $\sqrt N$ steps. Why not $\log N$? A proof that no quantum algorithm can, is a proof about polynomials.
- Turn: Algorithms and proofs both live in the Fourier analysis of finite abelian groups. DUALIZE the group, and the hidden subgroup problem becomes sampling from characters.
- Payoff: A proof architecture for MIP*=RE and for oracle separations between QMA and QCMA, with the reader knowing what each ingredient is for.

## Beats
1. [MOVE:BOUND] Quantum query lower bounds (L3 for the polynomial method). After $T$ queries the acceptance probability is a real polynomial of degree at most $2T$ in the input bits; Grover is optimal by comparing with the degree of symmetrized OR. The adversary method as a semidefinite bound (L2).
2. [MOVE:SPLIT] Phase estimation and the hidden subgroup problem (L3 for abelian groups). Simon's problem and Shor's algorithm as sampling a character orthogonal to the hidden subgroup, then solving linear equations. Non-abelian cases and the connection to lattice problems (L1). Regev's 2023 multi-dimensional factoring idea (L1).
3. [MOVE:LINEARIZE] Hamiltonian simulation and linear algebra (L2). Product formulas; the idea of qubitization and quantum singular value transformation; the HHL linear-system algorithm and why input and output assumptions matter; dequantization of recommendation systems (Tang) (L1).
4. [NEW] QMA and local Hamiltonians (L2). The class QMA; the local Hamiltonian problem is QMA-complete (Kitaev, via a history-state construction); Hamiltonians as the quantum analog of constraint satisfaction; the quantum PCP conjecture stated (L1); the 2025 oracle separation of QMA from QCMA (L1).
5. [MOVE:FIX] Nonlocal games (L3 for CHSH and Tsirelson). The CHSH game has classical value $3/4$ and quantum value $\cos^2(\pi/8)$; Tsirelson's bound by vectors and semidefinite programming. Then MIP*, the entangled value, the compression idea of MIP*=RE, and the refutation of Connes' embedding conjecture (L1).
6. [NEW] Error correction in outline (L2). Stabilizer codes, Knill-Laflamme conditions, CSS codes, the threshold theorem stated; a pointer to R-IT-04 and R-IT-05 for the coding side.
7. [MOVE:RANDOMIZE] Quantum advantage (L2). Boson sampling and the permanent; why exact sampling is hard unless the polynomial hierarchy collapses; what is not known for noisy devices.

## Problems
**P1** [forge · prove · tags: TCS-T-031, BOUND] @beat-1 — Show that after $T$ queries to a bit string $x$ each amplitude of the final state is a polynomial of degree at most $T$ in the $x_i$, so the acceptance probability has degree at most $2T$. *Why:* the first lemma of the polynomial method.
**P2** [wield · prove · tags: TCS-T-031] @beat-1 — Use the symmetrization of a polynomial that approximates OR on $\{0,1\}^N$ to prove that approximate degree is $\Omega(\sqrt N)$, citing Markov's inequality. *Why:* the quantitative form of Grover's optimality.
**P3** [wield · compute · tags: TCS-T-030, SPLIT] @beat-2 — Run Simon's algorithm by hand for $n=3$ and hidden string $s=101$; list the constraints obtained and recover $s$. *Why:* the hidden subgroup pattern in the smallest example.
**P4** [forge · prove · tags: TCS-P-023] @beat-2 — For $f(x)=a^x\bmod N$, express the reduction from factoring to order finding, and say which step is quantum. *Why:* locates the quantum content of Shor.
**P5** [wield · compute · tags: TCS-T-030] @beat-5 — Write the quantum strategy for CHSH explicitly as measurements on a Bell pair and compute its winning probability. *Why:* the value $\cos^2(\pi/8)$ is derived, not quoted.
**P6** [forge · prove · tags: DUALIZE, TCS-P-022] @beat-5 — Prove that the quantum value of CHSH is at most $\cos^2(\pi/8)$ using unit vectors and a $2\times2$ argument. *Why:* Tsirelson's bound, in the form that generalizes to SDP.
**P7** [probe · critique · tags: TCS-P-023] @beat-3 — A paper claims an exponential quantum speedup for solving $Ax=b$. List the assumptions on $A$ and on the output that must hold for the claim to be meaningful. *Why:* trains reading of speedup claims.
**P8** [connect · explain · tags: TCS-T-014] @beat-4 — Explain why an oracle separation of QMA from QCMA does not show that the two classes differ without an oracle, and what it does show about any future proof that they are equal. *Why:* the meaning of relativized results.

## Leaves the reader with
- Terms: approximate degree, adversary bound, hidden subgroup, history state, local Hamiltonian, nonlocal game, entangled value, stabilizer code, boson sampling.
- Results: polynomial method (kernel: acceptance probability has degree at most twice the number of queries); abelian hidden subgroup algorithm; CHSH quantum value $\cos^2(\pi/8)$; statements of MIP*=RE and Kitaev's theorem.

## Removal test
Without this rung D-CS has no quantum computing theory; D-OA loses its link to nonlocal games through MIP*=RE.

## Builder notes
Beats 1 to 2 and 6: de Wolf. Beat 4: Kitaev-Shen-Vyalyi and Watrous; the QMA versus QCMA oracle result is arXiv:2511.09551 (Bostanci, Haferkamp, Nirkhe, Zhandry), which the builder must re-check, since oracle separations of this kind have a history of revisions. Beat 5 follows the abstract and introduction of MIP*=RE only. Check the current status of Regev's factoring algorithm and quantum advantage claims at build time.
