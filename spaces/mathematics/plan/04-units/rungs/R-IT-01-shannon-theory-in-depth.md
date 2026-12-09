---
id: R-IT-01
title: 'Shannon theory in depth'
kind: field
hours: 22
requires: [T11.08, S29]
destinations: [D-IT]
moves_used: [BOUND, RANDOMIZE, SPLIT, EXTREMIZE, DUALIZE, DOUBLE-COUNT]
cast: [random-walk, gaussian-bell, graphs]
sources: ['Cover and Thomas, Elements of Information Theory, 2nd ed., Wiley (2006)', 'Csiszar and Korner, Information Theory: Coding Theorems for Discrete Memoryless Systems, 2nd ed., Cambridge University Press (2011)', 'Polyanskiy and Wu, Information Theory: From Coding to Learning, Cambridge University Press (2025), prepublication version at people.lids.mit.edu/yp/homepage/data/itbook-export.pdf', 'Polyanskiy, Poor and Verdu, Channel coding rate in the finite blocklength regime, IEEE Transactions on Information Theory 56 (2010) 2307-2359', 'El Gamal and Kim, Network Information Theory, Cambridge University Press (2011)', 'Lovasz, On the Shannon capacity of a graph, IEEE Transactions on Information Theory 25 (1979) 1-7']
---
# R-IT-01 Shannon theory in depth

## Purpose
T11.08 proved Shannon's theorems for one source and one channel in the limit of long blocks. This rung teaches the toolkit that research papers use: types, information density, finite-blocklength bounds, Gaussian and multi-user channels, rate-distortion, and the zero-error theory with its link to semidefinite programming. The reader can read the first half of a current information theory paper and know every standard step.

## Reader arrives knowing
- Entropy, mutual information, relative entropy, the noisy channel coding theorem by random coding (T11.08).
- Concentration inequalities and large deviations (S29, T06.09).
- Lagrangian duality and KKT conditions (T09.13).
- Graph theory and Shannon-style counting (T11.02).

## Narrative arc
- Hook: Shannon's theorem says rate below capacity is achievable as block length goes to infinity. A communication engineer asks: at length 1000 and error $10^{-3}$, how much rate do I lose?
- Turn: The answer is a Gaussian approximation, $C-\sqrt{V/n}\,Q^{-1}(\varepsilon)$, with a second constant (dispersion) that measures the fluctuation of information density.
- Payoff: The reader owns a one-page proof of the capacity theorem from a single inequality, a finite-length refinement, and a surprising semidefinite bound on graph capacity that settled a problem open for twenty years.

## Beats
1. [MOVE:DOUBLE-COUNT] Types (L3). Number of types is polynomial in $n$; the type class of $P$ has size between $(n+1)^{-|\mathcal X|}2^{nH(P)}$ and $2^{nH(P)}$; Sanov's theorem and the Chernoff-Stein lemma: the best error exponent for testing $P_0$ against $P_1$ with the other error bounded is $D(P_0\Vert P_1)$. Kernel: count sequences by their type, and each type class by multinomials.
2. [MOVE:RANDOMIZE] One-shot channel coding (L2). Feinstein's threshold bound; the converse by the meta-converse; information density and its variance. Finite blocklength: $\log M^*(n,\varepsilon)=nC-\sqrt{nV}Q^{-1}(\varepsilon)+O(\log n)$ for the binary symmetric channel and others (statement, L2). Strong converse (L2).
3. [MOVE:EXTREMIZE] Gaussian channels (L3). Capacity $\tfrac12\log(1+P/N)$; parallel channels and water-filling by KKT; colored noise; the entropy power inequality stated.
4. [MOVE:SPLIT] Multiple users. Slepian-Wolf theorem for distributed source coding (L3); the multiple-access channel capacity region (L2), with time-sharing and convexity; the degraded broadcast channel (L2); the interference channel as an open problem (L1); network coding and the max-flow min-cut theorem for multicast (Ahlswede, Cai, Li and Yeung; L2).
5. [NEW] Rate-distortion (L2). $R(D)=\min I(X;\hat X)$ over test channels; the Gaussian case $\tfrac12\log(\sigma^2/D)$; achievability by random codebooks and typicality; source-channel separation.
6. [MOVE:BOUND] Zero-error information theory (L2 for the cycle $C_5$). The Shannon capacity $\Theta(G)$ of a graph; Lovasz's theta function $\vartheta(G)$ as a semidefinite program with $\Theta(G)\le\vartheta(G)$; $\Theta(C_5)=\sqrt5$. Kernel: $\vartheta$ is multiplicative under the strong product and bounds the independence number.

## Problems
**P1** [forge · prove · tags: TCS-T-028, DOUBLE-COUNT] @beat-1 — Prove that the number of sequences of type $P$ is at least $(n+1)^{-|\mathcal X|}2^{nH(P)}$. *Why:* the lower bound that makes all type arguments sharp up to polynomial factors.
**P2** [wield · prove · tags: TCS-T-019, PRB-T-011] @beat-1 — Derive Sanov's theorem for a finite alphabet and apply it to the probability that a fair coin shows more than $0.6n$ heads. *Why:* compares the type method with Chernoff.
**P3** [forge · prove · tags: TCS-P-020, RANDOMIZE] @beat-2 — Prove Feinstein's bound: there is a code with $M$ codewords and error at most $\Pr[i(X;Y)\le\log M+\gamma]+2^{-\gamma}$. *Why:* the one-shot form behind every finite-length result.
**P4** [wield · compute · tags: TCS-P-019, EXTREMIZE] @beat-2 — For a binary symmetric channel with crossover $0.11$ compute $C$ and $V$ and estimate the largest rate at $n=1000$, $\varepsilon=10^{-3}$. *Why:* turns the Gaussian approximation into a number.
**P5** [forge · prove · tags: EXTREMIZE, TCS-P-019] @beat-3 — Maximize $\sum_i\tfrac12\log(1+P_i/N_i)$ subject to $\sum P_i=P$ and $P_i\ge0$; derive water-filling. *Why:* the KKT conditions of T09.13 in a classical setting.
**P6** [forge · prove · tags: TCS-T-029] @beat-4 — Prove the converse part of the Slepian-Wolf theorem: lossless coding of correlated $X,Y$ with separate encoders needs rates $R_X\ge H(X\mid Y)$, $R_Y\ge H(Y\mid X)$, $R_X+R_Y\ge H(X,Y)$. *Why:* the standard use of the chain rule and Fano.
**P7** [forge · prove · tags: BOUND] @beat-6 — Prove that $\Theta(C_5)\ge\sqrt5$ by showing the strong square of $C_5$ has an independent set of size 5. Then state what $\vartheta$ gives for the upper bound. *Why:* the zero-error problem Shannon posed and Lovasz solved.
**P8** [probe · counterexample · tags: TCS-T-028] @beat-4 — The multiple-access capacity region of the binary adder channel is not a rectangle. Compute the corner points and explain what time-sharing adds. *Why:* shows why multi-user capacity regions have shape.

## Leaves the reader with
- Terms: type, type class, information density, dispersion, water-filling, test channel, Slepian-Wolf region, capacity region, strong product, Lovasz theta, Shannon capacity of a graph.
- Results: types are polynomial in number; Chernoff-Stein exponent is $D(P_0\Vert P_1)$; Gaussian capacity and water-filling; Slepian-Wolf; $\Theta(C_5)=\sqrt5$ (kernel: lower bound by an explicit 5-set, upper bound by the semidefinite $\vartheta$).

## Removal test
Without this rung D-IT has no route to modern papers on channel coding, multi-user information theory or finite-blocklength limits; D-ST loses a source for minimax lower bounds (via R-IT-03).

## Builder notes
Beats 1 to 3: Cover-Thomas and Csiszar-Korner. Beat 2: Polyanskiy-Poor-Verdu for the dispersion statements. Beats 4 to 5: El Gamal-Kim. Beat 6: Lovasz (1979). Pitfall: give the dispersion formula for each channel exactly, and say that the $O(\log n)$ term does depend on the channel. Check the status of Polyanskiy-Wu: the CUP edition may be out.
