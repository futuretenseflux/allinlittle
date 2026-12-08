---
id: R-IT-03
title: 'Information-theoretic methods in statistics, combinatorics and probability'
kind: field
hours: 20
requires: [R-IT-01, S29]
destinations: [D-IT, D-CO, D-ST]
moves_used: [DOUBLE-COUNT, BOUND, TRANSLATE, EXTREMIZE, DUALIZE, APPROXIMATE]
cast: [graphs, finite-fields, gaussian-bell, random-walk]
sources: ['Polyanskiy and Wu, Information Theory: From Coding to Learning, Cambridge University Press (2025), parts I, V and VI (prepublication version at people.lids.mit.edu/yp/homepage/data/itbook-export.pdf)', 'Radhakrishnan, Entropy and counting, in Computational Mathematics, Modeling and Algorithms, Narosa (2003)', 'Tao, Sumset and inverse sumset theory for Shannon entropy, Combinatorics, Probability and Computing 19 (2010) 603-639', 'Gowers, Green, Manners and Tao, On a conjecture of Marton, arXiv:2311.05762', 'Yu, Assouad, Fano, and Le Cam, in Festschrift for Lucien Le Cam, Springer (1997) 423-435', 'Samorodnitsky, On the entropy of a noisy function, arXiv:1508.01464 (IEEE Transactions on Information Theory 2016)']
---
# R-IT-03 Information-theoretic methods in statistics, combinatorics and probability

## Purpose
Entropy is a tool for proof far outside communication. This rung teaches the main applications: counting by entropy, the entropic route to the polynomial Freiman-Ruzsa theorem, lower bounds for statistical estimation, noise and Boolean functions, the entropy power inequality, and transport-entropy and generalization bounds. The reader leaves able to turn a counting or estimation problem into an entropy inequality.

## Reader arrives knowing
- Entropy, mutual information, Fano's inequality, types and Sanov's theorem (R-IT-01).
- Concentration of measure and VC theory (S29).
- Fourier analysis on $\mathbb{F}_2^n$ and the Gaussian (T05.10, T06.09).
- Minimax risk and decision theory (T06.14).

## Narrative arc
- Hook: How many cubes can you stack so that each of the three coordinate shadows is small? A counting problem about boxes is answered by a three-line inequality for entropy.
- Turn: Entropy is subadditive, and subadditivity, applied to the right random variable, replaces a hard combinatorial argument. Choose the variable cleverly and the answer follows.
- Payoff: The same idea proves the Loomis-Whitney inequality, sharp counts of matchings, and (with a new notion of distance for random variables) the 2023 resolution of Marton's conjecture in characteristic 2.

## Beats
1. [MOVE:DOUBLE-COUNT] Shearer's lemma (L3). If every coordinate lies in at least $k$ of the sets $S_1,\dots,S_m$, then $k\,H(X)\le\sum_jH(X_{S_j})$. Consequences: the Loomis-Whitney inequality $|A|^{2}\le|\pi_{12}(A)||\pi_{13}(A)||\pi_{23}(A)|$ (L3), bounds on triangle counts, and Radhakrishnan's entropy proof of the Bregman-Minc bound on permanents of 0-1 matrices (L2). Kernel: chain rule and "conditioning reduces entropy".
2. [MOVE:TRANSLATE] Entropy in additive combinatorics (L2). The entropic Ruzsa distance $d(X,Y)=H(X'-Y')-\tfrac12H(X)-\tfrac12H(Y)$ for independent copies; it is a pseudo-metric (L3 proof of the triangle inequality using submodularity); Tao's entropic Plunnecke-Ruzsa calculus; the polynomial Freiman-Ruzsa theorem in $\mathbb{F}_2^n$ of Gowers, Green, Manners and Tao with the idea: an entropic decrease argument shows that a random variable with small doubling is close to a uniform subgroup coset.
3. [MOVE:BOUND] Lower bounds in statistics (L3). Fano's method, Le Cam's two-point method, Assouad's lemma; the mutual information method (L2); metric entropy and Yang-Barron (L1). Application: minimax rate of estimating a mean of a Gaussian vector in an $\ell_2$ ball.
4. [NEW] Noise and Boolean functions (L2). Strong data processing inequality; the contraction coefficient of binary symmetric channels; Mrs. Gerber's lemma; the Courtade-Kumar conjecture that the dictator function maximizes $I(f(X);Y)$ for $Y$ a noisy copy of $X\in\{0,1\}^n$; Samorodnitsky's proof for high noise and the status of the conjecture in general (open).
5. [MOVE:APPROXIMATE] Entropy power inequality (L2). Statement $e^{2h(X+Y)}\ge e^{2h(X)}+e^{2h(Y)}$; Fisher information and de Bruijn's identity; entropic central limit theorem (Barron) with idea; the heat equation (T09.05) as monotone flow of entropy.
6. [MOVE:DUALIZE] Transport-entropy and generalization (L2). Pinsker's inequality and the Donsker-Varadhan variational formula; Marton's and Talagrand's transport-entropy inequalities; generalization error of a learning algorithm bounded by $\sqrt{I(S;W)/n}$ (Xu and Raginsky), via the variational formula.

## Problems
**P1** [forge · prove · tags: TCS-T-028, DOUBLE-COUNT] @beat-1 — Prove Shearer's lemma for a cover in which every coordinate is covered at least $k$ times, then deduce Loomis-Whitney. *Why:* the central lemma and its first application.
**P2** [wield · prove · tags: DOUBLE-COUNT] @beat-1 — Use Shearer's lemma on a uniformly random ordered triangle $(x,y,z)$, with each pair an ordered edge among $2m$ choices, to show that a graph with $m$ edges has at most $(2m)^{3/2}$ ordered triangles. *Why:* an entropy proof of a graph-counting result.
**P3** [forge · prove · tags: TCS-T-028, BOUND] @beat-2 — Prove that $d(X,Y)\ge0$ and the triangle inequality $d(X,Z)\le d(X,Y)+d(Y,Z)$ for the entropic Ruzsa distance, using submodularity of entropy. *Why:* the structural fact the PFR argument rests on.
**P4** [probe · counterexample · tags: TCS-T-028] @beat-2 — Show that $d(X,Y)=0$ does not force $X=Y$; find all $X$ in $\mathbb{F}_2^n$ with $d(X,X)=0$. *Why:* exposes that $d$ is a pseudo-distance and identifies the cosets of subgroups as the equality case.
**P5** [forge · prove · tags: STA-P-026, STA-T-008] @beat-3 — Prove Fano's method: if $M$ hypotheses are separated and $\tfrac1M\sum I(\theta;X)\le\beta$, any estimator errs with probability at least $1-(\beta+\log2)/\log M$. Apply to the Gaussian mean problem to get a minimax lower bound. *Why:* the first minimax lower bound by information.
**P6** [wield · estimate · tags: STA-P-026] @beat-3 — Use Le Cam's method to show that estimating the bias of a coin to accuracy $\varepsilon$ with error $1/3$ needs $\Omega(\varepsilon^{-2})$ flips. *Why:* the simplest information lower bound.
**P7** [probe · explain · tags: TCS-T-028] @beat-4 — State the Courtade-Kumar conjecture and check it by hand for $n=2$ and $n=3$ with majority and dictator. *Why:* learn the question from small cases.
**P8** [forge · prove · tags: TCS-T-028, APPROXIMATE] @beat-5 — Verify de Bruijn's identity $\tfrac{d}{dt}h(X+\sqrt t Z)=\tfrac12J(X+\sqrt tZ)$ for a Gaussian $X$, where $Z$ is standard Gaussian and $J$ is Fisher information. *Why:* the simplest case of the heat-flow identity.

## Leaves the reader with
- Terms: Shearer's lemma, Ruzsa distance, doubling, Fano method, Le Cam method, Assouad lemma, strong data processing inequality, Fisher information, entropy power, Donsker-Varadhan formula, transport-entropy inequality.
- Results: Shearer's lemma (kernel: subadditivity from the chain rule); Loomis-Whitney; Fano lower bounds; entropy power inequality (statement); the Xu-Raginsky generalization bound.

## Removal test
Without this rung D-IT loses its links to combinatorics and learning; D-CO loses an entropic route to PFR and counting results; D-ST loses an information view of minimax bounds.

## Builder notes
Beat 2: follow the abstract and introduction of arXiv:2311.05762 and Tao (2010); check which version states which constants. Beat 4: Samorodnitsky (2016). Beat 6: Polyanskiy-Wu chapters on transport and the mutual information method. Pitfall: the entropic proof of PFR needs conditional versions of the triangle inequality; present only the statement if hours run short.
