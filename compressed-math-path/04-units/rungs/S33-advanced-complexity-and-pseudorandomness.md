---
id: S33
title: 'Advanced complexity and pseudorandomness'
kind: shared
hours: 22
requires: [T11.07, T11.05]
destinations: [D-CS, D-CO, D-IT, D-ML]
moves_used: [TRANSLATE, RANDOMIZE, SPLIT, OBSTRUCT, BOUND, COMPUTE]
cast: [machines, graphs, finite-fields, polynomials]
sources: ['S. Arora and B. Barak, Computational Complexity: A Modern Approach, Cambridge University Press, 2009', 'S. Hoory, N. Linial and A. Wigderson, Expander graphs and their applications, Bull. Amer. Math. Soc. 43 (2006), 439-561', 'S. P. Vadhan, Pseudorandomness, Foundations and Trends in Theoretical Computer Science 7 (2012), 1-336', 'I. Dinur, The PCP theorem by gap amplification, J. ACM 54 (2007), article 12', 'A. Rao and A. Yehudayoff, Communication Complexity and Applications, Cambridge University Press, 2020', 'A. A. Razborov and S. Rudich, Natural proofs, J. Comput. System Sci. 55 (1997), 24-35', 'R. O''Donnell, Analysis of Boolean Functions, Cambridge University Press, 2014']
---
# S33 Advanced complexity and pseudorandomness

## Purpose
The reader can follow the central arguments of modern complexity theory: probabilistically checkable proofs and hardness of approximation, expanders, pseudorandom generators and derandomization, communication and circuit lower bounds, and the barriers that explain why lower bounds are hard. Afterwards they can read papers in complexity theory, pseudorandomness and the parts of combinatorics and information theory they draw on.

## Reader arrives knowing
- Turing machines, P, NP, reductions, Cook-Levin, hierarchy theorems, randomized classes; circuits, barriers, interactive proofs and PCP named (L1); quantum computation (L2) (T11.07, per its skeleton entry).
- Spectral graph theory, Cheeger's inequality, the expander mixing lemma, expanders (L2) (T11.05).
- Randomized algorithms and polynomial identity testing (T11.06).
- Finite fields and the Schwartz-Zippel style counting of roots (T05.06, T11.04).

## Narrative arc
- Hook: a proof of a theorem can be rewritten so that a verifier, reading three random bits of it, catches any error with constant probability. Why should that be possible, and why does it mean approximate answers are as hard as exact ones?
- Turn: robustness comes from codes and expanders: local tests for global structure. The same objects make randomness cheap.
- Payoff: hardness and randomness turn out to be two faces of one thing, and the attempts to prove lower bounds meet precise barriers.

## Beats
1. [MOVE:SPLIT] Fourier analysis on $\{0,1\}^n$: Walsh characters, Parseval, influences; the Blum-Luby-Rubinfeld linearity test proved; Kahn-Kalai-Linial and hypercontractivity (L1).
2. [NEW] The PCP theorem: as NP-hardness of gap constraint satisfaction; the exponential-size PCP from the Hadamard code proved; Dinur's gap amplification outlined (degree reduction by expanders, powering, composition) (L2).
3. [MOVE:TRANSLATE] Hardness of approximation: no PTAS for MAX-3SAT; clique by the FGLSS graph (L2); label cover; Håstad's optimal $7/8$ (L1); the Unique Games Conjecture and its consequences (L1).
4. [RETURN:graphs] Expanders: spectral, edge and vertex expansion; existence by random regular graphs; explicit families: Margulis-Gabber-Galil stated, the zig-zag product (L2), Ramanujan graphs (L1); random walks on expanders and error reduction; Reingold's $\mathrm{SL}=\mathrm{L}$ (L1).
5. [MOVE:RANDOMIZE] Pseudorandomness: $k$-wise independence from polynomials over $\mathbb F_q$; small-bias spaces; extractors and the leftover hash lemma (proved); pseudorandom generators; Nisan-Wigderson hardness versus randomness (L2); Impagliazzo-Wigderson (L1).
6. [MOVE:BOUND] Communication complexity: deterministic and randomized models; fooling sets and rank; equality in $O(\log n)$ randomized bits; disjointness needs $\Omega(n)$ (stated); lower bounds for streaming algorithms.
7. [MOVE:OBSTRUCT] Circuit lower bounds: Shannon's counting argument; parity is not in $\mathrm{AC}^0$ by Håstad's switching lemma (L2); Razborov-Smolensky (L2); monotone lower bounds for clique (L1). Barriers: relativization, natural proofs (Razborov-Rudich), algebrization (L1).
8. [NEW] Further fields (L1 unless marked): proof complexity (resolution, Haken's pigeonhole lower bound); fine-grained complexity (the strong exponential time hypothesis and edit distance); quantum classes (L2): BQP, $\mathrm{BQP}\subseteq\mathrm{PSPACE}$ by path sums, QMA and the local Hamiltonian problem.

## Problems
**P1** [forge · prove · tags: SPLIT] @beat-1 — Prove BLR: if $f\colon\mathbb F_2^n\to\mathbb F_2$ passes $f(x)+f(y)=f(x+y)$ with probability $1-\varepsilon$, then $f$ agrees with some linear function on at least a $1-\varepsilon$ fraction of inputs. *Why:* local testing via Fourier, the seed of PCPs.
**P2** [wield · construct · tags: TRANSLATE] @beat-2 — Build a verifier for satisfiability of quadratic equations over $\mathbb F_2$ that reads $O(1)$ bits of a proof made of the Hadamard encodings of $x$ and $x\otimes x$. *Why:* NP has exponentially long, constantly checkable proofs.
**P3** [wield · prove · tags: RANDOMIZE] @beat-3 — Show a random assignment satisfies $7/8$ of the clauses of an exact 3-CNF in expectation, and derandomize by conditional expectations. Then explain why the PCP theorem excludes a PTAS for MAX-3SAT unless $\mathrm P=\mathrm{NP}$. *Why:* the easy algorithm that Håstad proved optimal.
**P4** [wield · prove · tags: BOUND] @beat-4 — On a $d$-regular graph with normalized second eigenvalue $\lambda$, show a $t$-step random walk from the stationary law stays in a set of density $\mu$ with probability at most $(\mu+\lambda)^t$. *Why:* why expander walks save random bits.
**P5** [forge · prove · tags: RANDOMIZE] @beat-5 — Show $h_{a,b}(x)=ax+b$ over $\mathbb F_q$ is pairwise independent, and prove the leftover hash lemma: universal hashing extracts $k-2\log(1/\varepsilon)$ nearly uniform bits from min-entropy $k$. *Why:* randomness purified with a few seeds.
**P6** [wield · prove · tags: BOUND] @beat-6 — Show deterministic equality on $n$ bits needs $n+1$ bits of communication (fooling set), while polynomial fingerprints over $\mathbb F_p$ with $p>n^2$ give a randomized $O(\log n)$ protocol with error below $1/n$. *Why:* the gap between deterministic and randomized communication.
**P7** [forge · prove · tags: OBSTRUCT] @beat-7 — Count circuits of size $s$ to show that most Boolean functions on $n$ inputs need circuits of size at least $2^n/(10n)$ for large $n$. *Why:* hard functions exist, yet none is known explicitly.
**P8** [probe · critique · tags: OBSTRUCT] @beat-7 — A proposed lower-bound proof uses a property of truth tables that is easy to compute and holds for a random function. Identify these as constructivity and largeness, and explain why, if pseudorandom functions exist, such a proof cannot separate P from NP. *Why:* the natural-proofs barrier from inside.

## Leaves the reader with
- Terms: Walsh character, influence, linearity test; PCP, gap CSP, label cover, Unique Games; spectral expansion, zig-zag product, Ramanujan graph; $k$-wise independence, small-bias space, min-entropy, extractor, pseudorandom generator; communication protocol, fooling set; $\mathrm{AC}^0$, switching lemma; relativization, natural property; resolution; SETH; BQP, QMA.
- Notation: $\hat f(S)$, $\mathrm{PCP}(r,q)$, $\lambda(G)$, $H_\infty(X)$, $D(f)$, $R_\varepsilon(f)$, $\mathrm{AC}^0$, BQP.
- Results: BLR (Fourier mass on one character). Hadamard PCP. Inapproximability of MAX-3SAT from PCP. Expander walk bound. Leftover hash lemma (collision probability). Equality bounds. Shannon counting. PCP theorem by gap amplification, Nisan-Wigderson, switching lemma, $\mathrm{BQP}\subseteq\mathrm{PSPACE}$ (L2); Håstad $7/8$, UGC, natural proofs, Reingold (L1).

## Removal test
D-CS loses the core of complexity theory beyond the trunk. D-CO loses expanders and Boolean Fourier analysis. D-IT loses the coding-theoretic content of PCPs and extractors; D-ML loses hardness of learning and the computational barriers discussed in its frontier.

## Builder notes
Arora-Barak chapters 11, 18 to 22 and 13 for beats 2 to 7; O'Donnell chapters 1 and 7 for beats 1 and 2; Hoory-Linial-Wigderson for beat 4; Vadhan chapters 3, 6 and 7 for beat 5; Rao-Yehudayoff for beat 6; Razborov-Rudich for P8. T11.07 is being written now; check its final "Leaves the reader with" and drop from beat 2 any material it already proves.
