---
id: R-GN-03
title: 'Topological groups and topological dynamics'
kind: field
hours: 24
requires: [T07.07, T08.04, T09.10, R-GN-01]
destinations: [D-GN]
moves_used: [SYMMETRIZE, COMPACTIFY, FIX, DENSIFY, CHARACTERIZE, ENCODE]
cast: [cantor-set, padics, graphs, maps-of-circle]
sources: ['Arhangelskii and Tkachenko, Topological Groups and Related Structures, Atlantis Press and World Scientific, 2008', 'Kechris, Classical Descriptive Set Theory, Springer GTM 156, 1995, chapter 9', 'Pestov, Dynamics of Infinite-dimensional Groups: The Ramsey-Dvoretzky-Milman Phenomenon, AMS University Lecture Series 40, 2006', 'Kechris, Pestov and Todorcevic, Fraisse limits, Ramsey theory, and topological dynamics of automorphism groups, Geom. Funct. Anal. 15 (2005), arXiv:math/0305241', 'Ben Yaacov, Melleray and Tsankov, Metrizable universal minimal flows of Polish groups have a comeagre orbit, arXiv:1602.01068', 'Pardon, The Hilbert-Smith conjecture for three-manifolds, arXiv:1112.2324', 'Hubicka and Konecny, Twenty years of Nesetril''s classification programme of Ramsey classes, arXiv:2501.17293']
---
# R-GN-03 Topological groups and topological dynamics

## Purpose
A topological group is a space with a compatible group law; the large ones (automorphism groups of countable structures, homeomorphism groups) are Polish groups, and their actions on compact spaces form topological dynamics. The reader learns the Baire category technique for Polish groups, the Ellis semigroup of a flow, extreme amenability, and the Kechris-Pestov-Todorcevic bridge to Ramsey theory.

## Reader arrives knowing
- Topological groups as first met: $\mathbb{Z}_p$, the circle, $SL_2(\mathbb{R})$, Lie groups and the matrix exponential (T07.07, T08.04, cast).
- Metric spaces, completeness, Baire category, the Cech-Stone compactification and ultrafilters (R-GN-01).
- Dynamical systems, minimality and recurrence at the level of T09.10.
- Countable structures, elementary equivalence and back-and-forth (T12.01, T12.04); Ramsey's theorem (T11.03).

## Narrative arc
- Hook: the group of permutations of the natural numbers is complete separable metric, and still it is not locally compact. Which of the classical theorems about Lie groups survive, and what replaces them?
- Turn: ultrafilters give every group a universal compact flow; for the automorphism group of a Fraisse structure, that flow is computed by a finite Ramsey theorem.
- Payoff: Hilbert's fifth problem and the Hilbert-Smith conjecture on the classical side; metrizable universal flows and big Ramsey degrees on the modern side.

## Beats
1. [NEW] Topological groups: neighborhood filters, left and right uniformities, the Birkhoff-Kakutani metrization theorem, quotient groups, completions (L2). Polish groups and Baire category: Pettis's lemma that $AA^{-1}$ contains a neighborhood of $e$ for a nonmeager set $A$ with the Baire property (L3), hence Baire-measurable homomorphisms between Polish groups are continuous. Examples: $S_\infty$, $\mathrm{Homeo}[0,1]$, $\mathrm{Aut}(\mathbb{Q},<)$, $U(\ell^2)$.
2. [MOVE:SYMMETRIZE] Actions: orbit maps, Effros's theorem (an orbit is $G/G_x$ homeomorphically iff it is nonmeager in itself) (L3); closed subgroups of $S_\infty$ are exactly the automorphism groups of countable structures (L3). Kernel: a closed subgroup of $S_\infty$ is the automorphism group of the structure whose relations are its orbits on finite tuples.
3. [NEW] Hilbert's fifth problem: the Gleason-Montgomery-Zippin theorem (locally compact with no small subgroups implies Lie; statement, L1-L2). The Hilbert-Smith conjecture: a locally compact group acting faithfully on a connected manifold is a Lie group, reduced to excluding $\mathbb{Z}_p$-actions; Pardon proved it for three-manifolds (arXiv:1112.2324); open in higher dimensions [from memory] (L1).
4. [MOVE:COMPACTIFY] Flows: $G$-flows, minimal flows, the universal ambit $\beta G$, and the Ellis enveloping semigroup. The Ellis-Numakura lemma: a compact right-topological semigroup has an idempotent (L3, by Zorn). Hindman's theorem from an idempotent ultrafilter in $(\beta\mathbb N,+)$ (L3).
5. [NEW] The universal minimal flow $M(G)$ and extreme amenability (every compact flow has a fixed point). $M(G)$ for a locally compact group is non-metrizable unless $G$ is compact (L1) [from memory]; $\mathrm{Aut}(\mathbb{Q},<)$ and $\mathrm{Homeo}^+[0,1]$ are extremely amenable (Pestov; L1); $M(S_\infty)$ is the space of linear orders on $\mathbb{N}$ (Glasner-Weiss; L2).
6. [MOVE:FIX] The Kechris-Pestov-Todorcevic correspondence (arXiv:math/0305241): for the automorphism group of the Fraisse limit of a class, extreme amenability is equivalent to the Ramsey property of the class of finite ordered structures (L2, statement and the main computation). Cases: finite linear orders (finite Ramsey theorem) and finite ordered graphs (Nesetril-Rodl). When no ordered Ramsey expansion is extremely amenable, $M(\mathrm{Aut}(K))$ is computed from an expansion (statement, L1).
7. [NEW] The frontier: Ben Yaacov, Melleray and Tsankov prove that a metrizable universal minimal flow of a Polish group has a comeagre orbit (arXiv:1602.01068); exact big Ramsey degrees and the resulting metrizable flows (Balko et al., arXiv:2110.08409); Nesetril's classification program for Ramsey classes (Hubicka-Konecny survey, arXiv:2501.17293) (L1).

## Problems
**P1** [forge · prove · tags: DENSIFY] @beat-1 — If $G$ is a topological group and $A\subseteq G$ is a non-meager Baire-property set, prove $AA^{-1}$ contains a neighborhood of $e$. Deduce that a Baire-measurable homomorphism between Polish groups is continuous. *Why:* the central Baire category tool of the whole rung.
**P2** [wield · prove · tags: TOP-T-004] @beat-1 — Show $S_\infty$ with the topology of pointwise convergence is a Polish group and is not locally compact. *Why:* a first calculation with a group that is Polish but not Lie.
**P3** [forge · prove · tags: SYMMETRIZE, DENSIFY] @beat-2 — Let a Polish group $G$ act continuously and transitively on a Polish space $X$. Prove that the map $G/G_x\to X$ is a homeomorphism. *Why:* Effros's theorem in the transitive case, the group-theoretic form of the open mapping theorem.
**P4** [forge · prove · tags: COMPACTIFY, TOP-T-007] @beat-4 — Prove the Ellis-Numakura lemma and deduce Hindman's theorem from an idempotent ultrafilter in $(\beta\mathbb{N},+)$. *Why:* the first interplay of ultrafilters, compactness and combinatorics.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — Show $S_\infty$ is not extremely amenable: it acts on the compact space of linear orders on $\mathbb{N}$, and a swap of two points cannot fix a linear order. *Why:* the quickest non-example, and the source of the fact that $\mathrm{Aut}(\mathbb Q,<)$ needs order.
**P6** [wield · prove · tags: LOG-T-011, CHARACTERIZE] @beat-6 — State the Ramsey property for finite linear orders and show it is the finite Ramsey theorem. Apply the Kechris-Pestov-Todorcevic theorem to conclude that $\mathrm{Aut}(\mathbb{Q},<)$ is extremely amenable. Explain what role the order played compared with $S_\infty$ in P5. *Why:* the correspondence run on the simplest case.

## Leaves the reader with
- Terms: topological group, Polish group, flow, minimal flow, Ellis semigroup, universal minimal flow, extreme amenability, Fraisse limit, Ramsey class, big Ramsey degree.
- Results: Pettis's lemma ($AA^{-1}$ contains a neighborhood of $e$); Effros's theorem (transitive case); Ellis-Numakura (Zorn); KPT (statement with the finite Ramsey proof as model case); Pardon's three-manifold theorem (statement).

## Removal test
D-GN loses topological groups and dynamics; D-LO and D-DS lose the Ramsey-dynamics link; D-GR loses a topological route to Polish groups.

## Builder notes
Follow Kechris chapter 9 and Pestov for beats 1 to 2 and 5 to 6, Arhangelskii-Tkachenko for beat 1, Tao's *Hilbert's Fifth Problem and Related Topics* (AMS GSM 153, 2014) for beat 3. Fraisse limits and Ramsey classes are not in the trunk: define them from structures (T12.04) in a short preliminary section. Check the open-problem status of the Hilbert-Smith conjecture in dimension at least 4 and update the Hubicka-Konecny citation if published.
