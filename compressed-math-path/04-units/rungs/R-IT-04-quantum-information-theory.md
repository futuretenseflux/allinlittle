---
id: R-IT-04
title: 'Quantum information theory'
kind: field
hours: 22
requires: [T11.07, T03.07, R-IT-01]
destinations: [D-IT, D-CS, D-OA, D-MP]
moves_used: [BOUND, RANDOMIZE, SPLIT, DUALIZE, FIX, TRANSLATE, LINEARIZE]
cast: [matrices-2x2, finite-fields, graphs]
sources: ['Wilde, Quantum Information Theory, 2nd ed., Cambridge University Press (2017)', 'Watrous, The Theory of Quantum Information, Cambridge University Press (2018)', 'Nielsen and Chuang, Quantum Computation and Quantum Information, 10th anniversary ed., Cambridge University Press (2010)', 'Hastings, Superadditivity of communication capacity using entangled inputs, Nature Physics 5 (2009) 255-257 (arXiv:0809.3972)', 'Gottesman, Stabilizer codes and quantum error correction, Caltech PhD thesis (1997), arXiv:quant-ph/9705052', 'Calderbank and Shor, Good quantum error-correcting codes exist, Physical Review A 54 (1996) 1098-1105']
---
# R-IT-04 Quantum information theory

## Purpose
Classical information theory has a quantum counterpart in which entropy, channels and codes survive in changed form, and one theorem (additivity of capacity) breaks. The reader learns states and channels, quantum entropies, the Holevo-Schumacher-Westmoreland theorem, entanglement as a resource, and stabilizer codes. This rung supplies the language of quantum error correction used in R-IT-05 and R-CS-04.

## Reader arrives knowing
- Qubits, unitary gates, measurement (T11.07).
- Spectral theorem and positive semidefinite matrices (T03.07).
- Entropy, capacity, typical sets, random coding (R-IT-01).
- Tensor products of vector spaces (T05.12).

## Narrative arc
- Hook: Classical capacity is additive: using two channels together does not beat using each alone. Hastings showed in 2008 that for quantum channels it fails.
- Turn: States are positive matrices of trace one, channels are completely positive maps, and entropy is $-\operatorname{tr}\rho\log\rho$. Almost every classical inequality has a quantum version, with the strong subadditivity of entropy as the hard one.
- Payoff: A proof of the classical capacity of a quantum channel as a regularized formula, a clear statement of what is and is not additive, and the stabilizer formalism that turns binary codes into quantum codes.

## Beats
1. [NEW] States and channels (L2). Density operators, partial trace, purification; Kraus representation and the Choi matrix; Stinespring dilation (L2, with the idea); trace distance and fidelity.
2. [MOVE:BOUND] Quantum entropy (L3 for the first items). Von Neumann entropy; Klein's inequality $D(\rho\Vert\sigma)\ge0$; subadditivity and the Araki-Lieb inequality; strong subadditivity of Lieb and Ruskai (statement, L2); monotonicity of relative entropy under channels (statement, L2).
3. [MOVE:RANDOMIZE] Compression and classical capacity (L3 for Schumacher). Typical subspaces and Schumacher compression; the Holevo bound $I(X;B)\le\chi$ from monotonicity of relative entropy; the Holevo-Schumacher-Westmoreland theorem: $C(\mathcal N)=\lim_n\tfrac1n\chi(\mathcal N^{\otimes n})$ (L2, with random coding and the pretty good measurement).
4. [MOVE:SPLIT] Entanglement (L3). Schmidt decomposition; teleportation and superdense coding; entropy of entanglement; monogamy (L1); why a pure state's marginals have equal entropy.
5. [MOVE:FIX] Quantum capacity and the failure of additivity (L2). Coherent information; the Lloyd-Shor-Devetak theorem for quantum capacity (statement); additivity of minimum output entropy violated by Hastings, with random-unitary channels whose output entropy is lowered by entangled inputs, which by known equivalences violates additivity of the Holevo quantity (statements only); superactivation (L1); degenerate codes.
6. [NEW] Stabilizer and CSS codes (L3). The Knill-Laflamme conditions; Pauli group and stabilizer subgroups; CSS construction from classical codes $C_2\subseteq C_1$, giving $[[n,k_1-k_2,d]]$ with $d\ge\min(d(C_1),d(C_2^\perp))$; the toric code on an $L\times L$ torus as $[[2L^2,2,L]]$ with stabilizers acting on 4 qubits (L2); the hypergraph product (L2).

## Problems
**P1** [forge · prove · tags: TCS-T-028, BOUND] @beat-2 — Prove Klein's inequality $D(\rho\Vert\sigma)\ge0$ by diagonalizing and applying the classical inequality to a doubly stochastic matrix. *Why:* the quantum entropy toolkit begins here.
**P2** [wield · compute · tags: TCS-P-022, SPLIT] @beat-4 — Compute the reduced states and entropies of the Bell state and of a three-qubit GHZ state. *Why:* first sight of entanglement entropy.
**P3** [forge · prove · tags: TCS-P-022] @beat-4 — Prove the Schmidt decomposition by the singular value decomposition of the coefficient matrix. *Why:* SVD (T03.07) becomes the main tool of entanglement.
**P4** [wield · prove · tags: TCS-P-022, DUALIZE] @beat-4 — Write the teleportation circuit and prove that Bob's state equals Alice's input after the correction. *Why:* an exact calculation with linear algebra.
**P5** [forge · prove · tags: TCS-T-029, BOUND] @beat-3 — Derive the Holevo bound from monotonicity of relative entropy under the partial trace and under measurement. *Why:* the bound that limits what a qubit can carry.
**P6** [wield · prove · tags: TCS-P-021] @beat-6 — From the $[7,4,3]$ Hamming code $C_1$ and its dual $C_2=C_1^\perp\subseteq C_1$, derive the Steane code and give its parameters. *Why:* the first CSS code.
**P7** [forge · prove · tags: TCS-P-021, OBSTRUCT] @beat-6 — On the $L\times L$ toric code, show that stabilizers commute, that $k=2$, and that $d=L$. *Why:* homology of the torus (T07.09) appears as logical operators.
**P8** [probe · explain · tags: TCS-T-028] @beat-5 — Explain what additivity of the Holevo quantity would have said, and why its failure forces the regularized formula in HSW. *Why:* pins down what the Hastings theorem changes.

## Leaves the reader with
- Terms: density operator, channel, Kraus operators, Choi matrix, von Neumann entropy, fidelity, Holevo quantity, Schmidt decomposition, coherent information, stabilizer, logical operator, CSS code, toric code.
- Results: Klein's inequality; Schumacher compression; Holevo bound; HSW theorem (regularized formula); Knill-Laflamme conditions; CSS parameters (kernel: classical $X$ and $Z$ checks commute when $C_2\subseteq C_1$).

## Removal test
Without this rung D-IT has no quantum information; R-IT-05 cannot be read; D-OA loses a bridge to nonlocal games.

## Builder notes
Follow Wilde for beats 2 to 5 and Gottesman or Nielsen-Chuang for beat 6. Beat 5: describe the Hastings example only as a statement; the full proof is beyond the rung. Do not call strong subadditivity "proved here". Check the status of the quantum capacity formula.
