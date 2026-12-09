---
id: R-OA-01
title: 'Nuclear C*-algebras and their classification'
kind: field
hours: 22
requires: [S25, T09.04]
destinations: [D-OA]
moves_used: [APPROXIMATE, ENCODE, CHARACTERIZE, DENSIFY, OBSTRUCT]
cast: [function-spaces, circle]
sources: ['Brown and Ozawa, C*-Algebras and Finite-Dimensional Approximations, GSM 88, AMS 2008', 'Rordam, Larsen and Laustsen, An Introduction to K-Theory for C*-Algebras, LMS Student Texts 49, 2000', 'Rordam and Stormer, Classification of Nuclear C*-Algebras: Entropy in Operator Algebras, Springer 2002', 'Tikuisis, White and Winter, Quasidiagonality of nuclear C*-algebras, arXiv:1509.08318 (Ann. Math. 2017)', 'Carrion, Gabe, Schafhauser, Tikuisis and White, Classifying *-homomorphisms I, arXiv:2307.06480']
---
# R-OA-01 Nuclear C*-algebras and their classification

## Purpose
The reader learns the working core of the Elliott programme: which C*-algebras are well approximated by finite-dimensional ones, how K-theory and traces separate them, and what the classification theorem for simple nuclear algebras says and who proved which part. This opens the classification literature and the $C^*$ side of noncommutative geometry.

## Reader arrives knowing
- Gelfand-Naimark, states, GNS, group and crossed-product $C^*$-algebras, K-theory at level L2 (S25).
- Spectral theorem and functional calculus (T09.04).
- Direct limits as COMPLETE applied to algebras (T06.05 spirit).

## Narrative arc
- Hook: a commutative $C^*$-algebra is a space. A noncommutative one is a space with no points. Can we still tell two of them apart by computable invariants?
- Turn: when the algebra is approximable by matrix algebras, K-theory and traces already remember everything (Elliott).
- Payoff: the classification of unital simple separable nuclear $\mathcal Z$-stable $C^*$-algebras satisfying the UCT by their Elliott invariant.
- Cliffhanger: why $\mathcal Z$-stability is needed: algebras exist that are not distinguished by this invariant.

## Beats
1. [NEW] Completely positive maps (L3): Stinespring dilation, Arveson extension, Choi-Effros; the min and max tensor products. Kernel of Stinespring: a GNS construction for a completely positive map.
2. [MOVE:APPROXIMATE] Nuclearity (L2): the completely positive approximation property (maps through matrix algebras that tend to the identity pointwise); $C^*_r(G)$ nuclear for amenable $G$; the equivalence of nuclear, CPAP and injective bidual (Choi-Effros, Kirchberg); exactness (L1).
3. [MOVE:ENCODE] AF algebras (L3): Bratteli diagrams; the dimension group $(K_0,K_0^+,[1])$ is a complete invariant (Elliott). Kernel: an intertwining argument shuffles two inductive sequences until they interleave.
4. [NEW] Cuntz algebras $\mathcal O_n$ and purely infinite simple algebras (L2); computation of their $K$-theory; the Kirchberg-Phillips theorem classifying simple separable nuclear purely infinite algebras by KK-equivalence (statement). The universal coefficient theorem (UCT) as the bridge from KK to K-theory.
5. [MOVE:OBSTRUCT] The Elliott invariant (K-theory, traces, and their pairing) and what can go wrong (L2): the Jiang-Su algebra $\mathcal Z$ and $\mathcal Z$-stability; Villadsen's examples with rising dimension drop; nuclear dimension; Toms-Winter conjecture (statement). Dimension growth is the obstruction.
6. [MOVE:CHARACTERIZE] The classification theorem and its proof architecture (L1-L2): Elliott, Gong, Lin, Niu for the finite case; Tikuisis-White-Winter for quasidiagonality of traces; Castillejos, Evington, Tikuisis, White and Winter for nuclear dimension; Carrion-Gabe-Schafhauser-Tikuisis-White for a new self-contained approach via classifying $*$-homomorphisms. Read the introductions to place each step.

## Problems
**P1** [forge · prove · tags: APPROXIMATE] @beat-1 — A completely positive map $\varphi\colon A\to B(H)$ factors as $V^*\pi(\cdot)V$ with $\pi$ a representation. Prove it for $A=M_n$ by constructing the Hilbert space from $\varphi$. *Why:* the finite-dimensional instance of Stinespring.
**P2** [wield · prove · tags: APPROXIMATE] @beat-2 — Show that $C(X)$ for $X$ compact Hausdorff is nuclear by constructing the approximating maps from a partition of unity. *Why:* the first nuclear algebra and the template for the CPAP.
**P3** [wield · compute · tags: ENCODE] @beat-3 — Compute $(K_0,K_0^+,[1])$ for the UHF algebra $M_{2^\infty}$ and show it is not isomorphic to $M_{3^\infty}$. *Why:* the classical rigidity example for the AF invariant.
**P4** [wield · compute · tags: ENCODE] @beat-4 — Compute $K_0(\mathcal O_n)$ and $K_1(\mathcal O_n)$ from the Cuntz relations and the exact sequence for the Toeplitz extension. *Why:* a worked K-theory computation in a purely infinite algebra.
**P5** [probe · explain · tags: OBSTRUCT] @beat-5 — Say what in the Elliott invariant fails to separate algebras without $\mathcal Z$-stability, using the description of Villadsen's construction in the sources. *Why:* shows why a hypothesis is needed, not decorative.
**P6** [connect · critique · tags: CHARACTERIZE] @beat-6 — From the abstracts of the cited papers, say what each of the four papers adds to the classification theorem and which hypothesis each removes or proves. *Why:* practice placing a new paper on the map from its abstract.

## Leaves the reader with
- Terms: completely positive, Stinespring, nuclear, CPAP, AF algebra, dimension group, Cuntz algebra, UCT, Jiang-Su algebra, $\mathcal Z$-stable, nuclear dimension, Elliott invariant.
- Results: Stinespring (L3); amenable groups give nuclear reduced algebras (L2); Elliott's classification of AF algebras (L3); Kirchberg-Phillips (L2 statement); classification of simple nuclear $\mathcal Z$-stable UCT algebras (L1-L2).

## Removal test
Without this rung the reader cannot read the classification literature, the largest sustained programme in the field in the last twenty years.

## Builder notes
Follow Brown-Ozawa chapters 1 to 3 and Rordam-Larsen-Laustsen for K-theory; Rordam-Stormer for the programme as of 2002. For beat 6 read the introductions of the cited papers rather than reproducing proofs; confirm the current statement and any published versions of arXiv:2307.06480 at build time. Attributions of the classification theorem are spread over many authors; cite from the introductions, not from memory.
