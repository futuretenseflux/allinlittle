---
id: R-OA-02
title: 'Von Neumann algebras: modular theory, injectivity, subfactors and rigidity'
kind: field
hours: 22
requires: [S25, T09.04]
destinations: [D-OA]
moves_used: [SYMMETRIZE, CHARACTERIZE, DEFORM, OBSTRUCT, TRANSLATE]
cast: [figure-eight, function-spaces]
sources: ['Takesaki, Theory of Operator Algebras II, Springer 2003', 'Anantharaman and Popa, An Introduction to II_1 Factors, draft available from the authors', 'Jones and Sunder, Introduction to Subfactors, LMS Lecture Notes 234, 1997', 'Connes, Classification of injective factors, Ann. Math. 104 (1976)', 'Popa, Strong rigidity of II_1 factors arising from malleable actions of w-rigid groups I, arXiv:math/0305306']
---
# R-OA-02 Von Neumann algebras: modular theory, injectivity, subfactors and rigidity

## Purpose
The reader learns the structural core of von Neumann algebras beyond S25: modular theory, which controls type III; Connes's theorem that injective factors are hyperfinite; Jones's index theory; and Popa's deformation/rigidity method, in which group-theoretic properties of $G$ are read from the factor $L(G)$. This opens the rigidity literature and, with S19, the link to geometric group theory.

## Reader arrives knowing
- Double commutant theorem, factors and types, traces, group von Neumann algebras $L(G)$ (S25).
- Amenability and property (T) of groups at the level of statements (S25, S19 light).
- Unbounded operators and the spectral theorem (T09.04).

## Narrative arc
- Hook: a group $G$ gives a factor $L(G)$. When $G$ is the free group on two generators, what does $L(G)$ remember about $G$?
- Turn: for most types of group the factor remembers little (Connes: amenable ones all give the same factor), but for groups with property (T) or with an action, deformation techniques recover remarkable information.
- Payoff: strong rigidity; a first look at classification by invariants of II$_1$ factors.
- Cliffhanger: whether $L(\mathbb F_2)$ and $L(\mathbb F_3)$ are isomorphic is still open, and free probability (R-OA-03) is the main approach.

## Beats
1. [NEW] Comparison of projections and the type classification (L3 for II$_1$; L2 for II$_\infty$ and III): dimension functions, the trace, the fundamental group of a II$_1$ factor. Kernel: a finite factor admits a unique trace because projections are comparable.
2. [MOVE:SYMMETRIZE] Modular theory (L2): a faithful normal state, the operator $S$, polar decomposition $S=J\Delta^{1/2}$, the Tomita-Takesaki theorem $\Delta^{it}M\Delta^{-it}=M$, the KMS condition, Connes's cocycle theorem; types III$_\lambda$ (L1). Idea: the modular flow is the time evolution that makes the state an equilibrium state.
3. [MOVE:CHARACTERIZE] Amenability and injectivity (L2): Connes's theorem that injective factors with separable predual are hyperfinite, so $L(G)\cong R$ for every amenable ICC group. Proof ideas only (L1): reduction to the II$_1$ case, then approximation by finite-dimensional subalgebras using the injectivity.
4. [NEW] Group measure space construction and Cartan subalgebras (L2): crossed products by free ergodic probability-measure-preserving actions; the Feldman-Moore correspondence with orbit equivalence relations; Connes's correspondences (bimodules).
5. [MOVE:DEFORM] Popa's deformation/rigidity (L2): malleable deformations of Bernoulli shifts, spectral gap and relative property (T), intertwining by bimodules; Popa's results on $L(G)$ for $G$ with infinite normal subgroup having relative property (T), including prescribing fundamental groups. State precisely what the deformation is, what the rigidity is, and how they are played against each other.
6. [MOVE:OBSTRUCT] Free group factors (L2): $L(\mathbb F_n)$ is a prime (Ge), solid (Ozawa), strongly solid (Ozawa-Popa, L1); no Cartan subalgebra (Voiculescu, L1). The obstruction is a failure of approximation that cannot be removed by passing to subalgebras.
7. [MOVE:TRANSLATE] Subfactors and the Jones index (L2): the basic construction, the index $[N\subseteq M]$ is in $\{4\cos^2(\pi/n)\}\cup[4,\infty]$; Temperley-Lieb and the Jones polynomial (L1); the dictionary to tensor categories and planar algebras (S36).

## Problems
**P1** [forge · prove · tags: SYMMETRIZE] @beat-1 — Show that a II$_1$ factor has a unique tracial state, using comparison of projections. *Why:* the structural input for every later analysis.
**P2** [wield · compute · tags: SYMMETRIZE] @beat-2 — For $M=M_n(\mathbb C)$ with the state $\varphi=\operatorname{tr}(h\,\cdot)$, compute $\Delta$, $J$ and the modular flow, and check KMS. *Why:* the finite-dimensional case of Tomita-Takesaki.
**P3** [wield · prove · tags: CHARACTERIZE] @beat-3 — Show that $L(\mathbb Z)$ is abelian and that $L(S_\infty^{\mathrm{fin}})$, for the finitely supported permutations of $\mathbb N$, is hyperfinite. *Why:* first instances of amenable-to-hyperfinite.
**P4** [forge · prove · tags: OBSTRUCT] @beat-6 — Show that $L(\mathbb F_2)$ does not have property $\Gamma$, and deduce that it is not isomorphic to $R$. *Why:* Murray and von Neumann's first non-hyperfinite factor argument.
**P5** [wield · compute · tags: TRANSLATE] @beat-7 — Compute the index of $M_n\subseteq M_{nk}$ and of $N\subseteq N\rtimes G$ for a finite outer action. *Why:* examples of the index.
**P6** [probe · explain · tags: DEFORM] @beat-5 — Explain, from the introduction of Popa's paper, what a deformation is, what it deforms, and which property of the group makes it rigid. *Why:* the kernel of the method before reading the technical sections.

## Leaves the reader with
- Terms: modular operator, modular flow, KMS state, injective, hyperfinite, Cartan subalgebra, orbit equivalence, malleable deformation, intertwining, Jones index, basic construction.
- Results: Tomita-Takesaki (L2); Connes's injective classification (L2); Popa's rigidity (L2); the index spectrum below 4 (L2).

## Removal test
Without this rung the reader cannot read the rigidity and subfactor strands, or the type III and ergodic-theory links.

## Builder notes
Follow Anantharaman-Popa for beats 1, 3 to 6, Takesaki for modular theory, Jones-Sunder for beat 7. The statements attributed in beat 6 are classical and should be confirmed against Anantharaman-Popa before writing. The Popa paper cited is part I; its abstract is the source for the prescribed-fundamental-group statement.
