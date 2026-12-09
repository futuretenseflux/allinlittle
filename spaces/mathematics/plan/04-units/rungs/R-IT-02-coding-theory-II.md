---
id: R-IT-02
title: 'Coding theory II: list decoding, algebraic-geometry codes and capacity-achieving codes'
kind: field
hours: 22
requires: [T11.08, T05.06, S33]
destinations: [D-IT, D-CS]
moves_used: [TRANSLATE, SPLIT, RANDOMIZE, BOUND, FIX, DUALIZE]
cast: [finite-fields, polynomials, graphs, cubics]
sources: ['Guruswami, Rudra and Sudan, Essential Coding Theory, draft at cse.buffalo.edu/faculty/atri/courses/coding-theory/book/', 'Richardson and Urbanke, Modern Coding Theory, Cambridge University Press (2008)', 'Arikan, Channel polarization: a method for constructing capacity-achieving codes for symmetric binary-input memoryless channels, IEEE Transactions on Information Theory 55 (2009) 3051-3073 (arXiv:0807.3917)', 'Stichtenoth, Algebraic Function Fields and Codes, 2nd ed., Springer (2009)', 'Sipser and Spielman, Expander codes, IEEE Transactions on Information Theory 42 (1996) 1710-1722', 'Abbe and Sandon, A proof that Reed-Muller codes achieve Shannon capacity on symmetric channels, arXiv:2304.02509 (FOCS 2023)']
---
# R-IT-02 Coding theory II

## Purpose
T11.08 gave Hamming, Reed-Solomon and the bounds, and mentioned LDPC and polar codes. This rung proves the main constructions behind modern error correction: unique and list decoding of algebraic codes, codes from curves, iterative decoding of sparse codes, and polar codes. It ends at the 2023 proof that Reed-Muller codes achieve capacity, so the reader sees the open front.

## Reader arrives knowing
- Linear codes, Hamming, Singleton, Gilbert-Varshamov, Reed-Solomon (T11.08).
- Finite fields and polynomial rings (T05.06, T01.09).
- Expanders and the expander mixing lemma (S33).
- Martingale convergence (T06.10), which polar codes use.

## Narrative arc
- Hook: Reed-Solomon codes correct up to half the minimum distance. Can anything correct more? Yes, if one allows a short list of candidates.
- Turn: Algebra and probability trade places. Polynomials give the list-decoding radius; sparse graphs give capacity-approaching codes with linear-time decoders; a martingale gives polar codes.
- Payoff: The reader can prove that polar codes achieve capacity on the erasure channel, and read statements about which classical code families are known to achieve capacity and which only conjecturally.

## Beats
1. [NEW] List decoding (L3 for the counting theorem). Radius $\rho$ is achievable at rate $1-H_q(\rho)-\varepsilon$ by random codes, and no code beats this (list-decoding capacity). Berlekamp-Welch unique decoding of Reed-Solomon as linear algebra (L3); Guruswami-Sudan list decoding to radius $1-\sqrt R$ by multiplicity interpolation (L2); folded Reed-Solomon codes reaching $1-R-\varepsilon$ (L2). Recent: random Reed-Solomon codes achieve list-decoding capacity (L1).
2. [MOVE:TRANSLATE] Codes from curves (L2). A curve over $\mathbb{F}_q$ and a divisor $D$ give the code of evaluations of $L(G)$; Riemann-Roch gives $k\ge\deg G-g+1$ and $d\ge n-\deg G$ (statement of Riemann-Roch only); the Tsfasman-Vladut-Zink theorem gives families beating Gilbert-Varshamov for square $q\ge49$.
3. [MOVE:RANDOMIZE] Sparse codes. Gallager's low-density parity-check codes, Tanner graphs; the Sipser-Spielman bit-flipping decoder for expander codes corrects a linear fraction of errors (L3); belief propagation and density evolution on the erasure channel with its threshold (L3 for the recursion, L2 beyond); spatial coupling (L1).
4. [MOVE:SPLIT] Polar codes (L3 on the erasure channel). The Arikan transform $G_N=B_NF^{\otimes n}$; channel combining and splitting; on the erasure channel the erasure probabilities satisfy $z\mapsto 2z-z^2$ and $z\mapsto z^2$; $Z_n$ is a martingale converging to $\{0,1\}$ almost surely; the fraction of good channels is the capacity. General channels (L2); successive-cancellation decoding with complexity $O(N\log N)$; speed of polarization (L1).
5. [NEW] Reed-Muller codes (L2). Evaluations of low-degree polynomials on $\mathbb{F}_2^m$; distance $2^{m-r}$; affine invariance; the relationship to polar codes; recent results that they achieve capacity on the erasure channel and on symmetric channels (L1).
6. [MOVE:BOUND] Beyond Hamming (L2). Delsarte's linear programming bound by duality; the MRRW bound stated (L1); concatenated codes and Justesen's explicit asymptotically good codes (L2).

## Problems
**P1** [forge · prove · tags: TCS-P-021, RANDOMIZE] @beat-1 — Prove that a random binary code of rate $R<1-H_2(\rho)-\varepsilon$ is $(\rho,L)$ list-decodable with $L=O(1/\varepsilon)$ with high probability, and that rate above this fails. *Why:* the counting theorem that defines the target.
**P2** [forge · algorithm · tags: TCS-P-021, COMPUTE] @beat-1 — Implement Berlekamp-Welch on $[16,8]$ Reed-Solomon over $\mathbb{F}_{17}$ with 4 errors, and say where the argument fails with 5. *Why:* the standard error-locator trick.
**P3** [wield · prove · tags: TCS-P-021] @beat-1 — Show how Guruswami-Sudan interpolation with multiplicity $s$ proves that the degree of the interpolating polynomial is small enough to give radius $1-\sqrt R$. *Why:* the numerology of the algorithm.
**P4** [wield · prove · tags: TCS-P-020] @beat-2 — For a curve of genus $g$ with $n$ rational points, prove the bounds $k\ge\deg G-g+1$ and $d\ge n-\deg G$ for the evaluation code, given Riemann-Roch. *Why:* shows how the genus enters the Singleton gap.
**P5** [forge · prove · tags: TCS-P-021, DOUBLE-COUNT] @beat-3 — Prove that the bit-flipping decoder corrects $\Omega(n)$ errors on a bipartite expander code with expansion above $3/4$. *Why:* the core argument of Sipser-Spielman.
**P6** [wield · compute · tags: TCS-P-019, FIX] @beat-3 — Compute the erasure threshold of the $(3,6)$ regular LDPC ensemble by solving the density evolution fixed-point equation. *Why:* the first density evolution calculation.
**P7** [forge · prove · tags: TCS-P-019, EXTREMIZE] @beat-4 — On the erasure channel with erasure probability $\delta$, the polarization step sends $z$ to $2z-z^2$ or $z^2$ with probability $\tfrac12$ each. Show that $Z_n$ is a bounded martingale, deduce that it converges almost surely, and show the limit lies in $\{0,1\}$ because $2z-z^2=z^2$ only when $z\in\{0,1\}$. *Why:* the proof that polarization happens.
**P8** [probe · explain · tags: TCS-P-021] @beat-5 — Reed-Muller codes have a rate that is not known to achieve capacity on every channel. Which rates and channels are covered by the results in beat 5, and which are open? Check the literature. *Why:* separates what is proved from what is believed.

## Leaves the reader with
- Terms: list decoding, list-decoding capacity, interpolation with multiplicity, folded Reed-Solomon code, algebraic-geometry code, Tanner graph, density evolution, polarization, channel combining and splitting, Reed-Muller code.
- Results: list-decoding capacity $1-H_q(\rho)$; Guruswami-Sudan radius $1-\sqrt R$; Sipser-Spielman linear-fraction decoding; polarization on the erasure channel (kernel: the erasure probability is a bounded martingale with fixed points 0 and 1).

## Removal test
Without this rung D-IT cannot reach coding theory papers from the last twenty years; D-CS loses the coding side of pseudorandomness and LPN.

## Builder notes
Follow Guruswami-Rudra-Sudan for beats 1, 3 and 6; Stichtenoth for beat 2 if the reader has seen curves (otherwise state Riemann-Roch); Arikan for beat 4; Richardson-Urbanke for density evolution. For P7, note that the average of $z^2$ and $2z-z^2$ is $z$, which makes $Z_n$ a bounded martingale; check this against Arikan. The recent random Reed-Solomon results are arXiv:2206.05256 and arXiv:2304.09445; re-check status.
