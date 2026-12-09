---
id: R-CS-05
title: 'Average-case complexity, learning and computational-statistical gaps'
kind: field
hours: 20
requires: [S29, S33]
destinations: [D-CS]
moves_used: [BOUND, TRANSLATE, SPLIT, RANDOMIZE, APPROXIMATE]
cast: [graphs, finite-fields, gaussian-bell]
sources: ['Kearns and Vazirani, An Introduction to Computational Learning Theory, MIT Press (1994)', 'O’Donnell, Analysis of Boolean Functions, Cambridge University Press (2014)', 'Kunisky, Wein and Bandeira, Notes on computational hardness of hypothesis testing: predictions using the low-degree likelihood ratio, arXiv:1907.11636', 'Bogdanov and Trevisan, Average-case complexity, Foundations and Trends in Theoretical Computer Science 2(1) (2006)', 'Khot, Minzer and Safra, Pseudorandom sets in Grassmann graph have near-perfect expansion, Annals of Mathematics 198 (2023) 1-92']
---
# R-CS-05 Average-case complexity, learning and computational-statistical gaps

## Purpose
Worst-case hardness says nothing about the random instance, and random instances are what statistics, learning and cryptography use. The reader learns the language of average-case hardness and learning, the evidence by which a problem is believed hard, and the 2-to-2 and Unique Games thread that organizes hardness of approximation.

## Reader arrives knowing
- Concentration, VC dimension and sample complexity (S29).
- PCP theorem, hardness of approximation, expanders, pseudorandomness (S33).
- Fourier analysis on $\mathbb{F}_2^n$ (T05.10).
- Hypothesis testing and the likelihood ratio (T06.14).

## Narrative arc
- Hook: Finding a clique of size $\log n$ in a random graph is easy. Finding one of size $\tfrac12\log n$ planted in it seems hard, and nobody can prove it. Why believe it?
- Turn: Evidence of hardness comes in layers: reductions, lower bounds in restricted algorithm families, and predictions by low-degree polynomials.
- Payoff: The reader can state the conjectured computational-statistical gap for a problem and say which proof technique supports it.

## Beats
1. [NEW] PAC learning with computation (L3). Learnability needs sample complexity from VC dimension and also an efficient algorithm; improper versus proper learning; hardness of learning from cryptographic assumptions (Kearns-Valiant, L2); the statistical query model (L2).
2. [MOVE:SPLIT] Learning by Fourier analysis (L3). The low-degree algorithm of Linial, Mansour and Nisan learns $\mathrm{AC}^0$ functions in quasipolynomial time, using that their Fourier weight concentrates on low degrees. Boosting (L2).
3. [MOVE:TRANSLATE] Noise as hardness (L2). Learning parity with noise, learning with errors, decoding random linear codes; LPN as a bridge to coding theory (R-IT-02).
4. [NEW] Average-case theory (L2). Distributional problems; random self-reducibility of the permanent (L3: interpolation of a degree-$n$ polynomial); Levin's average-case completeness (L1); the limits of worst-case to average-case reductions within NP (L1).
5. [MOVE:BOUND] Planted problems and the low-degree method (L2). Planted clique, community detection, sparse PCA; the second-moment method; low-degree likelihood ratio: if no low-degree polynomial distinguishes planted from null, conjecture no efficient algorithm does. Sum-of-squares as a proof system and its lower bounds (L1).
6. [MOVE:APPROXIMATE] Unique Games and noise stability (L2). The Unique Games Conjecture; the Majority-is-Stablest theorem; why UGC would give optimal approximation for max-cut; the 2-to-2 games theorem of Khot, Minzer and Safra (L1), proved through expansion of the Grassmann graph.

## Problems
**P1** [forge · prove · tags: TCS-T-015, BOUND] @beat-1 — Show that a statistical query of tolerance $\tau$ can be answered from $O(\tau^{-2}\log(1/\delta))$ random labeled examples with failure probability $\delta$, and say why this makes SQ algorithms into PAC algorithms. *Why:* the bridge between the two models.
**P2** [wield · prove · tags: SPLIT, TCS-P-001] @beat-2 — Show that a Boolean function with Fourier weight $1-\varepsilon$ on degrees at most $d$ can be learned from random examples by estimating the low-degree coefficients, and bound the sample size. *Why:* the low-degree algorithm in its simplest form.
**P3** [forge · prove · tags: TCS-T-018] @beat-4 — Prove that if the permanent of $n\times n$ matrices over $\mathbb{F}_p$ ($p>n+1$) can be computed correctly on a $1-1/(3n)$ fraction of inputs, it can be computed on all inputs by a randomized algorithm. *Why:* the polynomial self-reduction used for worst-to-average-case results.
**P4** [wield · estimate · tags: TCS-T-019, TCS-P-012] @beat-5 — In a random graph $G(n,1/2)$ show that with high probability the largest clique has size about $2\log_2 n$, and that degree counting finds a planted clique of size $c\sqrt{n\log n}$. *Why:* the baseline for the planted clique gap.
**P5** [wield · compute · tags: TCS-T-018] @beat-5 — For planted clique with clique size $k$, compute the squared norm of the degree-one part of the likelihood ratio (a sum over single edges) and show that it is large exactly when $k\gg\sqrt n$. *Why:* the first calculation of the low-degree method.
**P6** [probe · explain · tags: TCS-P-016] @beat-6 — Explain what Majority is Stablest says about the Gaussian noise-stability of balanced sets, and why dictators are not the extremizers among low-influence functions. *Why:* the reader sees why influence matters.
**P7** [connect · conjecture · tags: TCS-T-025] @beat-6 — State the Unique Games Conjecture and the 2-to-2 theorem, and list which hardness-of-approximation consequences of the former have been obtained from the latter. Check the literature. *Why:* a first small literature question, to be answered by search.

## Leaves the reader with
- Terms: PAC learning, statistical query, noise sensitivity, low-degree algorithm, distributional problem, planted clique, low-degree likelihood ratio, sum of squares, unique game, small-set expansion.
- Results: low-degree learning of $\mathrm{AC}^0$ (kernel: low-degree Fourier concentration); random self-reducibility of the permanent (kernel: restriction to a line gives a low-degree polynomial); statement of the 2-to-2 theorem.

## Removal test
Without this rung D-CS cannot talk about average-case hardness or why statistical problems have computational barriers; D-ML and D-ST lose a bridge but need no rung.

## Builder notes
Beats 1 and 2: Kearns-Vazirani and O'Donnell. Beat 5: Kunisky-Wein-Bandeira. Beat 6: state the 2-to-2 result as in the Annals paper's abstract; the UGC itself remains open, as does whether the consequences extend. Check whether the Unique Games Conjecture has been resolved since this was written.
