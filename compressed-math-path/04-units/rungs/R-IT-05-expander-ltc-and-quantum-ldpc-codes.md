---
id: R-IT-05
title: 'High-dimensional expanders, locally testable codes and quantum LDPC codes'
kind: field
hours: 22
requires: [R-IT-02, R-IT-04]
destinations: [D-IT, D-CS]
moves_used: [LOCALIZE, OBSTRUCT, SPLIT, SYMMETRIZE, BOUND, DUALIZE]
cast: [graphs, finite-fields, torus]
sources: ['Dinur, Evra, Livne, Lubotzky and Mozes, Locally testable codes with constant rate, distance, and locality, arXiv:2111.04808 (STOC 2022)', 'Panteleev and Kalachev, Asymptotically good quantum and locally testable classical LDPC codes, arXiv:2111.03654 (STOC 2022)', 'Leverrier and Zemor, Quantum Tanner codes, arXiv:2202.13641 (FOCS 2022)', 'Breuckmann and Eberhardt, Quantum low-density parity-check codes, PRX Quantum 2 (2021) 040101', 'Bravyi and Terhal, A no-go theorem for a two-dimensional self-correcting quantum memory based on stabilizer codes, New Journal of Physics 11 (2009) 043029', 'Vasic et al., Quantum low-density parity-check codes, arXiv:2510.14090']
---
# R-IT-05 High-dimensional expanders, locally testable codes and quantum LDPC codes

## Purpose
In 2021 two long-open problems were solved at once: the existence of locally testable codes with constant rate, distance and locality, and of asymptotically good quantum LDPC codes. The tools were Cayley graphs, products of codes and expanding square complexes. The reader learns these tools and reaches the papers.

## Reader arrives knowing
- Tanner graphs, expander codes, linear-time decoding (R-IT-02).
- Stabilizer and CSS codes, homology of the torus (R-IT-04, T07.09).
- Expanders and the expander mixing lemma (S33).
- Cayley graphs and groups acting on graphs (T05.01, T11.05).

## Narrative arc
- Hook: A quantum code must satisfy two conditions at once, one for bit flips and one for phase flips. Can a code with both conditions be sparse, have linear distance and constant rate?
- Turn: Place the code on a square complex built from a group with two generating sets. Local codes live on corners, expansion forces global distance, and the two checks commute by construction.
- Payoff: The reader can follow the structure of the left-right Cayley complex, explain why the classical locally testable code and the quantum Tanner code come from the same object, and see what remains open.

## Beats
1. [NEW] Locally testable codes (L2). Definition: a code is testable with $q$ queries and soundness $\rho$ if a random check of $q$ positions rejects words at distance $\delta$ with probability at least $\rho\delta$; Hadamard code and linearity test (L3); the "$c^3$" problem: constant rate, distance and locality; relations to PCPs (S33).
2. [MOVE:SPLIT] Tanner codes and expansion (L3). A Tanner code on a $d$-regular graph with local code of relative distance $\delta$ has relative distance at least $\delta(\delta-\lambda/d)$ by the expander mixing lemma; products of codes and their robustness; the difference between robust and non-robust products (L2).
3. [MOVE:SYMMETRIZE] Left-right Cayley complexes (L2). For a group $G$ with two symmetric generating sets $A$ and $B$ the squares $\{g,ag,gb,agb\}$ form a complex; the left and right actions commute (kernel); the corner structure gives two Tanner graphs sharing edges; the lifted-product viewpoint (L1).
4. [NEW] Quantum Tanner codes and lifted products (L2). The Leverrier-Zemor code: qubits on squares, $X$ and $Z$ checks given by two classical local codes on rows and columns; why commutation follows from tensor structure; the proof idea for linear distance by an expansion argument; Panteleev-Kalachev lifted products (L1).
5. [MOVE:OBSTRUCT] Homological view (L2). A CSS code as a chain complex $\mathbb{F}_2^{C_2}\to\mathbb{F}_2^{C_1}\to\mathbb{F}_2^{C_0}$; $k$ equals $\dim H_1$; distance as systole and cosystole; hypergraph product of two classical codes gives distance of order $\sqrt n$; Bravyi-Terhal limits on locality (statement). Why geometric locality in two dimensions forbids linear distance.
6. [MOVE:BOUND] Decoding and the road to hardware (L1-L2). Small-set-flip decoding of expander codes; capacity-approaching sparse quantum codes with linear-time decoding (Komoto and Kasai); open problems: practical decoders, fault tolerance with constant overhead; what is known about the hashing bound.

## Problems
**P1** [forge · prove · tags: TCS-P-021, BOUND] @beat-2 — Prove that a Tanner code on a $d$-regular graph with local codes of relative distance $\delta$ and second eigenvalue $\lambda$ has relative distance at least $\delta(\delta-\lambda/d)$. *Why:* the central expansion argument, reused in every beat.
**P2** [wield · prove · tags: TCS-T-015] @beat-1 — Show that the tensor product of two linear codes with minimum distances $d_1,d_2$ has minimum distance $d_1d_2$, and explain why this loss of relative distance to $\delta_1\delta_2$ shows that iterated products cannot give constant distance with constant locality. *Why:* explains why products alone do not suffice.
**P3** [forge · construct · tags: SYMMETRIZE] @beat-3 — For $G=\mathbb{Z}/n\times\mathbb{Z}/n$ with generating sets $A=\{\pm e_1\}$, $B=\{\pm e_2\}$ describe the square complex and identify it with a familiar surface. *Why:* the smallest example, a torus.
**P4** [forge · prove · tags: DUALIZE, TCS-P-021] @beat-5 — Show that for classical parity-check matrices $H_1,H_2$ the hypergraph-product matrices $H_X=(H_1\otimes I\mid I\otimes H_2^{\mathsf T})$ and $H_Z=(I\otimes H_2\mid H_1^{\mathsf T}\otimes I)$ satisfy $H_XH_Z^{\mathsf T}=0$ over $\mathbb{F}_2$. *Why:* commutation of the $X$ and $Z$ checks is the content of the construction.
**P5** [wield · compute · tags: TCS-P-021] @beat-5 — Compute $n$, $k$ and $d$ for the hypergraph product of two copies of the $[7,4,3]$ Hamming code. *Why:* a worked example with a good ratio.
**P6** [probe · explain · tags: OBSTRUCT] @beat-5 — Explain why the Bravyi-Terhal bound for stabilizer codes on a 2D lattice rules out linear distance and what feature of the Cayley complex avoids the obstruction. *Why:* locates the geometric obstruction.
**P7** [connect · critique · tags: TCS-P-021] @beat-6 — A paper claims a quantum code with rate $0.5$ and linear-time decoding near the hashing bound. List what a referee should check (assumed noise model, decoder, distance versus threshold behavior). *Why:* trains reading claims about codes.

## Leaves the reader with
- Terms: locally testable code, soundness, robust product, left-right Cayley complex, quantum Tanner code, lifted product, hypergraph product, systole, cosystole, qLDPC conjecture.
- Results: Tanner-code distance by expander mixing; hypergraph product commutes; statement of the $c^3$-LTC theorem and of the asymptotically good qLDPC theorem (with the structure of their proofs).

## Removal test
Without this rung D-IT stops at the classical theory and the reader cannot read papers on locally testable or quantum LDPC codes; D-CS loses the HDX thread behind new PCP results.

## Builder notes
Read the abstracts and introductions of the three 2021-22 papers listed, and Breuckmann-Eberhardt for context. Do not reproduce the distance proofs in full. The construction details differ among the three papers (lifted products over non-abelian groups versus squares); say so. Check recent follow-ups and decoder results at build time. The cast slug torus is used for P3.
