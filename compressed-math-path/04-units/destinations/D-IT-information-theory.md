---
id: D-IT
title: 'Information theory'
arxiv: cs.IT (math.IT)
msc: ['94A', '94B', '81P']
ladder: [S29, S33, R-IT-01, R-IT-02, R-IT-03, R-IT-04, R-IT-05, F1, F2]
optional: [S30]
hours: 215
as_of: '2026-12'
---
# D-IT Information theory

## Scope
Information theory studies how much can be communicated, compressed or learned, and by what constructions. It began with Shannon's 1948 theorems on source and channel coding. Its main parts today are Shannon theory (limits of compression, channel coding, multi-user and network problems, finite-blocklength refinements), coding theory (explicit codes and their decoders: algebraic, sparse-graph, polar, list-decodable), quantum information (entropy, channels and codes for quantum systems) and the use of entropy and information inequalities as proof tools in statistics, combinatorics and probability. The destination is mathematical: the subject, as arXiv's math.IT mirror of cs.IT, shades into discrete mathematics and probability. Its neighbors here are D-CS (complexity and pseudorandomness), D-CO (entropy methods and codes from graphs), D-ST (minimax theory), D-ML (generalization), D-OA and D-MP (quantum information), and D-NTA (codes from curves).

## The ladder
Trunk prerequisites: T11.08 (information, codes and cryptography), T11.07 (quantum computation), T06.09 and T06.10 (limit theorems and martingales), T09.13 (convexity), T05.06 (finite fields), T03.07 (singular values) and T05.12 (tensor products).

1. **S29 High-dimensional probability and learning theory** (22 h). Concentration and VC theory for R-IT-01 and R-IT-03.
2. **S33 Advanced complexity and pseudorandomness** (22 h; used lightly). Expanders and PCPs for R-IT-02 and R-IT-05.
3. **R-IT-01 Shannon theory in depth** (22 h). Types, finite blocklength, Gaussian and multi-user channels, rate-distortion, zero-error capacity.
4. **R-IT-02 Coding theory II** (22 h). List decoding, codes from curves, LDPC and polar codes, Reed-Muller codes.
5. **R-IT-03 Information-theoretic methods in statistics, combinatorics and probability** (20 h). Shearer, entropic additive combinatorics, minimax lower bounds, entropy power.
6. **R-IT-04 Quantum information theory** (22 h). Channels, quantum entropy, Holevo-Schumacher-Westmoreland, entanglement, stabilizer codes.
7. **R-IT-05 High-dimensional expanders, locally testable codes and quantum LDPC codes** (22 h). The 2021 to 2022 breakthroughs.
8. **F1 Frontier map** (20 h). **F2 Apprenticeship** (40 h or more).

Optional: S30 Convex optimization (20 h), for readers who will work on capacity computation, the Lovasz theta function or information-theoretic optimization (used lightly in R-IT-01). The rungs R-IT-01 to R-IT-03 can be read in any order after S29 except that R-IT-03 needs R-IT-01.

## Frontier seed
Each item below was checked against its arXiv abstract page (or the cited page) in December 2026, unless marked.

### Landmark results
- **Polar codes.** Arikan showed that channel polarization yields capacity-achieving codes with $O(N\log N)$ encoding and decoding and block error probability $O(N^{-1/4})$ for binary-input symmetric channels. arXiv:0807.3917 (2008; IEEE Transactions on Information Theory 2009).
- **Reed-Muller codes achieve capacity.** Kudekar, Mondelli, Sasoglu and Urbanke proved it for the binary erasure channel under MAP decoding, for all rates (arXiv:1505.05831, 2015); Abbe and Sandon proved it for symmetric channels (arXiv:2304.02509, 2023), work that received the 2025 IEEE Information Theory Society Paper Award according to an EPFL news item.
- **Quantum additivity fails.** Hastings constructed random counterexamples to additivity of minimum output entropy, so entangled inputs can increase classical capacity of a quantum channel. arXiv:0809.3972 (Nature Physics 5, 2009).
- **Locally testable codes with constant rate, distance and locality.** Dinur, Evra, Livne, Lubotzky and Mozes, using left-right Cayley complexes. arXiv:2111.04808 (2021).
- **Asymptotically good quantum LDPC codes.** Panteleev and Kalachev, by lifted products over non-abelian groups, also giving good classical locally testable LDPC codes. arXiv:2111.03654 (2021).
- **Quantum Tanner codes.** Leverrier and Zemor gave a simplified variant with linear distance and better distance estimates. arXiv:2202.13641 (2022).
- **List-decoding capacity for Reed-Solomon codes.** Brakensiek, Gopi and Makam showed generic Reed-Solomon codes achieve list-decoding capacity (arXiv:2206.05256); Alrabiah, Guo, Guruswami, Li and Zhang improved the field size to linear (arXiv:2304.09445, with a version dated 2025).
- **Marton's conjecture in characteristic 2.** Gowers, Green, Manners and Tao proved the polynomial Freiman-Ruzsa conjecture over $\mathbb{F}_2$. arXiv:2311.05762 (2023). The proof uses entropy; that is the reason this item is on a destination for information theory, but the abstract page I opened does not itself mention entropy, so confirm in R-IT-03.
- **Sparse quantum codes near the hashing bound.** Komoto and Kasai built quantum LDPC codes approaching the hashing bound with decoding cost linear in the number of qubits. arXiv:2412.21171 (version of 2025).
- **Courtade-Kumar in the high-noise regime.** Samorodnitsky proved the conjecture for noise level within a constant of 1/2; the general case remains open per the abstract. arXiv:1508.01464.

### Active programs and open problems
- The Courtade-Kumar conjecture on the most informative Boolean function.
- Capacity of the deletion channel and of other channels with synchronization errors; the interference channel and general broadcast channel.
- Explicit codes with list-decoding at capacity over small alphabets, and optimal list sizes.
- Quantum LDPC codes with good parameters and practical decoders; fault tolerance with constant overhead.
- Do Reed-Muller codes achieve capacity on all binary-input memoryless symmetric channels at all rates, and with what error probability? Check the literature for the current state.
- Quantum capacity: is there a computable formula; how large is the gap between known bounds?
- Entropic and information-theoretic proofs of further combinatorial conjectures, extending the Marton proof to odd characteristic and integers.

### On-ramps
- Cover and Thomas, *Elements of Information Theory*, 2nd edition, Wiley, 2006.
- Polyanskiy and Wu, *Information Theory: From Coding to Learning*, Cambridge University Press (prepublication version at people.lids.mit.edu/yp/homepage/data/itbook-export.pdf; I opened it).
- Guruswami, Rudra and Sudan, *Essential Coding Theory*, free draft at cse.buffalo.edu/faculty/atri/courses/coding-theory/book/.
- Richardson and Urbanke, *Modern Coding Theory*, Cambridge University Press, 2008.
- Wilde, *Quantum Information Theory*, 2nd edition, Cambridge University Press, 2017.
- Vasic, Savin, Pacenti, Borah and Raveendran, *Quantum low-density parity-check codes*, arXiv:2510.14090 (2025), a review aimed at information theorists.
- Breuckmann and Eberhardt, *Quantum low-density parity-check codes*, PRX Quantum 2 (2021) 040101.

### Where the field talks
arXiv cs.IT (math.IT), quant-ph and cs.CC; journals IEEE Transactions on Information Theory, Information and Inference, Quantum, Communications in Mathematical Physics (for quantum information); conferences ISIT, ITW, Allerton, and for theory-leaning coding results STOC, FOCS and QIP. The IEEE Information Theory Society newsletter lists open problems and award papers.

## F1 Frontier map: instructions for this field
Search the last 24 months of cs.IT, quant-ph and cs.CC; the programs of ISIT, STOC, FOCS and QIP; and the IEEE Information Theory Society award pages. Verify every seed item, especially the status of capacity results for Reed-Muller and polar codes, the state of quantum LDPC codes (parameters, decoders, hardware proposals), and further list-decoding results. Select six to ten threads: finite-blocklength and dispersion; polar and RM codes; list decoding; sparse-graph codes and spatial coupling; high-dimensional expanders and locally testable codes; quantum LDPC codes and decoders; quantum capacity and additivity; entropy methods in combinatorics; information and learning. Open every paper cited. Tie each technique to a rung: types and information density to R-IT-01, algebraic and polarization arguments to R-IT-02, entropy inequalities to R-IT-03, stabilizer and CSS methods to R-IT-04, expansion to R-IT-05. Say plainly when a method (random matrix methods for capacity, proofs by recursive boosting and the deeper homological methods for codes) lies beyond the ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Arikan, *Channel polarization* (arXiv:0807.3917), the erasure-channel case. Reproduce the martingale argument and implement encoding for $N=16$.
2. Leverrier and Zemor, *Quantum Tanner codes* (arXiv:2202.13641). Reproduce the commutation of $X$ and $Z$ checks and the structure of the distance proof on a small group.
3. Brakensiek, Gopi and Makam, *Generic Reed-Solomon codes achieve list-decoding capacity* (arXiv:2206.05256), reading the reduction from list decoding to the existence of a generic matrix with a prescribed zero pattern (this needs the paper's own background, so the builder must prepare a reading guide).
4. Samorodnitsky, *On the entropy of a noisy function* (arXiv:1508.01464), if the reader is drawn to analysis on the cube.

Starter exercises:
- For $N=64$ and the erasure channel, compute the exact erasure probabilities of the polarized channels and compare the good fraction with $1-\delta$. Known; computation sharpens intuition.
- Test the Courtade-Kumar conjecture by computer for all Boolean functions on 4 and 5 variables at several noise levels. Probably known; check the literature before claiming anything.
- Compute the distance and rate of hypergraph products of small classical codes and compare with the quantum Gilbert-Varshamov bound. Known.
- Find the smallest $L$ at which some stabilizer code on the torus beats the toric code in $kd^2/n$. Open-ended; examine the Bravyi-Poulin-Terhal bound first.
- Estimate by simulation the finite-blocklength rate gap for polar codes against the normal approximation. Known qualitatively; quantities depend on the decoder.

## Honest notes
A 215-hour ladder reaches the main theorems of Shannon theory, the principal code families and the quantum basics, and the main ideas of the 2021 to 2022 breakthroughs, but not their full proofs; nor does it reach network information theory beyond the basics, information theory of learning and inference as a full subject, or the analytic methods (such as spatial coupling and scaling-exponent analysis) of modern coding research. Algebraic-geometry codes are taught in R-IT-02 with Riemann-Roch stated, because the trunk's curve theory (Book 10) is not a prerequisite; a reader who has it can skip the statement. The orchestrator's topic list also named information-theoretic methods in statistics and combinatorics, now R-IT-03, and quantum information, now R-IT-04 with the code part also in R-IT-05; I made locally testable codes a separate rung because the 2021 results sit between coding theory and complexity. Not verified: Polyanskiy-Poor-Verdu and Lovasz cited from memory of their standard references; the identification of the Marton proof as entropic. The EPFL page confirms the 2025 award; I did not open an IEEE page.
