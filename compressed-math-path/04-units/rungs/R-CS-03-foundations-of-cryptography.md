---
id: R-CS-03
title: 'Foundations of cryptography'
kind: field
hours: 20
requires: [T11.08, S33]
destinations: [D-CS]
moves_used: [TRANSLATE, RANDOMIZE, OBSTRUCT, FIX, BOUND]
cast: [machines, finite-fields, integers]
sources: ['Goldreich, Foundations of Cryptography, vol. 1 (2001) and vol. 2 (2004), Cambridge University Press', 'Katz and Lindell, Introduction to Modern Cryptography, 3rd ed., CRC Press (2020)', 'Regev, On lattices, learning with errors, random linear codes, and cryptography, Journal of the ACM 56(6) (2009), article 34', 'Peikert, A decade of lattice cryptography, Foundations and Trends in Theoretical Computer Science 10 (2016) 283-424', 'Liu and Pass, On one-way functions and Kolmogorov complexity, arXiv:2009.11514 (FOCS 2020)', 'Jain, Lin and Sahai, Indistinguishability obfuscation from well-founded assumptions, IACR ePrint 2020/1003 (STOC 2021)']
---
# R-CS-03 Foundations of cryptography

## Purpose
T11.08 showed RSA and Diffie-Hellman as constructions. This rung shows cryptography as a theory: definitions that can be proved against, assumptions ranked by strength, and reductions that carry them. The reader can read a paper on lattice schemes, zero knowledge or obfuscation and judge what its security claim means.

## Reader arrives knowing
- One-way functions, RSA, discrete logarithm (T11.08); reductions and NP-completeness (T11.07).
- Randomized and non-uniform complexity, pseudorandom generators (S33).
- Finite fields and polynomial interpolation (T05.06, T01.09).
- Concentration bounds (T06.10, T11.04).

## Narrative arc
- Hook: "This scheme is secure" is meaningless without saying against whom, from what assumption, and what security means. A definition is a game.
- Turn: Everything in private-key cryptography follows from one assumption, a one-way function, by a chain of reductions TRANSLATE-ing hardness into randomness, then into encryption.
- Payoff: A map of the field into five worlds ranked by the strength of what is assumed, and the news that one point on the map is now reached from standard assumptions.

## Beats
1. [NEW] Definitions (L3). Negligible functions; computational indistinguishability; one-way function; the hybrid argument. A security proof is a reduction: an adversary against the scheme becomes an adversary against the assumption, with polynomial overhead.
2. [MOVE:TRANSLATE] Hardness into randomness (L3 for the first two items). Hard-core bits and the Goldreich-Levin theorem: if an adversary predicts $\langle r,x\rangle$ better than guessing from $f(x)$ and $r$, it can list-decode and invert $f$. Then pseudorandom generators from one-way permutations; the HILL theorem for general one-way functions (L2, idea only); pseudorandom functions by the GGM tree (L3).
3. [NEW] Encryption and authentication (L3 on definitions). CPA security from a pseudorandom function; message authentication codes; the gap between secure against passive and against active adversaries. Public-key encryption from trapdoor permutations (L2).
4. [NEW] Zero knowledge (L2). Interactive proofs for graph isomorphism and the three-coloring protocol of Goldreich, Micali and Wigderson; simulator definition; commitment schemes; the Fiat-Shamir transform and what is lost (L1).
5. [NEW] Lattices (L2). Short integer solution and learning with errors; Regev's reduction from worst-case lattice problems to LWE (idea, L2); public-key encryption from LWE; fully homomorphic encryption and bootstrapping (L1).
6. [MOVE:RANDOMIZE] Secrets and computation. Shamir secret sharing (L3, by interpolation); oblivious transfer and Yao's garbled circuits (L2); the BGW protocol (L1). Information-theoretic security versus computational security.
7. [MOVE:OBSTRUCT] The map of worlds (L2). Impagliazzo's five worlds; black-box separations (L1); one-way functions are equivalent to mild average-case hardness of time-bounded Kolmogorov complexity (Liu-Pass, L2 statement); indistinguishability obfuscation and its construction from four well-founded assumptions (Jain-Lin-Sahai, L1); what post-quantum security means after Shor.

## Problems
**P1** [forge · prove · tags: TCS-T-027, BOUND] @beat-1 — Use a hybrid argument to prove that if $G$ is a length-doubling generator and $G'(s)=G(G(s)_{\text{left}})\Vert G(s)_{\text{right}}$ then $G'$ is a pseudorandom generator stretching further. *Why:* the standard form of every hybrid proof.
**P2** [forge · prove · tags: TCS-T-026, TRANSLATE] @beat-2 — Prove Goldreich-Levin for the case where the predictor is correct with probability $3/4+\varepsilon$. *Why:* the pairwise-independence step is the whole idea.
**P3** [wield · prove · tags: TCS-T-026] @beat-2 — Build a pseudorandom function from a length-doubling generator by the GGM tree and prove its security with a hybrid over tree levels. *Why:* the reader builds the standard reduction.
**P4** [wield · critique · tags: TCS-P-018] @beat-3 — A scheme encrypts by $c=m\oplus F_k(0)$ with the same key each time. Give the attack and state which definition it violates. *Why:* separates deterministic from CPA-secure encryption.
**P5** [forge · construct · tags: RANDOMIZE] @beat-4 — Write a simulator for the three-coloring protocol and explain which assumption makes the simulated transcript indistinguishable. *Why:* the reader meets a simulator proof.
**P6** [wield · prove · tags: TCS-P-017] @beat-6 — Prove that Shamir sharing with threshold $t$ over $\mathbb{F}_p$ leaks nothing to $t-1$ parties and allows reconstruction by $t$. *Why:* secrecy and recovery are two facts about interpolation.
**P7** [probe · counterexample · tags: TCS-T-017] @beat-7 — Show that if pseudorandom generators exist with security against all polynomial-time adversaries, then no such generator is secure against adversaries running in exponential time. *Why:* sets the stage for derandomization versus cryptography.
**P8** [connect · explain · tags: OBSTRUCT] @beat-7 — Place each of RSA, LWE encryption, one-way functions, indistinguishability obfuscation on the map of worlds and say what would follow if each failed. *Why:* turns the map into a tool.

## Leaves the reader with
- Terms: negligible, indistinguishability, hybrid argument, hard-core predicate, pseudorandom function, CPA security, zero knowledge, simulator, commitment, LWE, SIS, garbled circuit, obfuscation.
- Results: Goldreich-Levin (kernel: predicting an inner product lets one list-decode a Hadamard codeword); pseudorandom function from generator (kernel: tree of generators with hybrid by level); Shamir sharing; one-way functions and $K^t$ (statement).

## Removal test
Without this rung D-CS has no cryptography; the reader cannot read a paper from CRYPTO, Eurocrypt or the cryptography track of STOC. D-IT loses nothing required.

## Builder notes
Beats 1 to 4 follow Goldreich vol. 1 and vol. 2 or Katz-Lindell. Beat 5: Regev (2009) and Peikert (2016). Beat 7: the Liu-Pass theorem is a statement about mild average-case hardness, not worst-case; state it carefully, and check the current status of obfuscation constructions, which have seen follow-up work. Do not write security claims about concrete parameters.
