---
id: R-LO-03
title: 'Large cardinals, determinacy and descriptive set theory'
kind: field
hours: 24
requires: [R-LO-02]
destinations: [D-LO]
moves_used: [ENCODE, CHARACTERIZE, EXTREMIZE, COMPACTIFY, FIX, DENSIFY]
cast: [cantor-set, graphs, machines]
sources: ['Kanamori, The Higher Infinite, 2nd ed., Springer, 2003', 'Kechris, Classical Descriptive Set Theory, Springer GTM 156, 1995', 'Moschovakis, Descriptive Set Theory, 2nd ed., AMS, 2009', 'Steel, An outline of inner model theory, in Handbook of Set Theory, Springer, 2010', 'Muller and Sargsyan, Godel''s Program in Set Theory, arXiv:2412.07325', 'Marks, A determinacy approach to Borel combinatorics, arXiv:1304.3830', 'Pikhurko, Borel combinatorics of locally finite graphs, arXiv:2009.09113']
---
# R-LO-03 Large cardinals, determinacy and descriptive set theory

## Purpose
Large cardinals are the yardstick of consistency strength; determinacy is what they buy for sets of reals; descriptive set theory is where the reals are classified by definability. The reader learns the three together because current research ties them: the program to settle the continuum hypothesis by inner models, and the recent use of determinacy and distributed algorithms in graph colorings.

## Reader arrives knowing
- Forcing, generic extensions, Cohen reals, $\mathrm{MA}$, absoluteness of $\Sigma^1_2$ statements (R-LO-02).
- The constructible universe, ordinals and cardinals, the perfect set property for closed and analytic sets (T12.03).
- Polish spaces as complete separable metric spaces, Baire category, Borel sets (T04.03, T06.01, T07.07).
- Arithmetization and the arithmetical hierarchy (T12.02).

## Narrative arc
- Hook: every closed uncountable set of reals has a perfect subset, and no Borel set can be a counterexample to the perfect set property. But with choice we can build a set without it. How much definability keeps the reals tame, and what axioms say how far?
- Turn: infinite games turn a question about definable sets into a question about strategies. Large cardinals give strategies; strategies give regularity.
- Payoff: classification problems become mathematics. The Glimm-Effros dichotomy places an equivalence relation relative to equality of reals; graph colorings by definable functions become games.

## Beats
1. [NEW] Large cardinals: inaccessible, measurable (ultrapower, critical point, $j\colon V\to M$), strong, Woodin, supercompact, with the consistency-strength ordering (L2). Scott's theorem that a measurable cardinal gives $V\neq L$; Kunen's inconsistency (statement). Kernel: a normal measure on $\kappa$ gives an elementary embedding with critical point $\kappa$, and $\kappa$ must be inaccessible.
2. [NEW] Inner models: $0^\#$, indiscernibles, Jensen's covering lemma (L1); mice and the core model idea (L1). Woodin's Ultimate-L program and the Sealing scenario as the two current candidates for a Godel-style solution of the continuum problem (L1; Muller-Sargsyan, arXiv:2412.07325).
3. [MOVE:CHARACTERIZE] The Borel and projective hierarchies; analytic and co-analytic sets; the Suslin theorem, Lusin separation, the perfect set theorem for analytic sets (L3); Kondo uniformization (L2). The Solovay model: starting from an inaccessible, a Levy-collapse extension in which all projective sets are Lebesgue measurable and have the Baire property (L2, with the idea).
4. [NEW] Infinite games and determinacy: open and closed games are determined (Gale-Stewart, L3); Borel determinacy (Martin; L2, with the idea of the unraveling); the axiom of determinacy and its consequences for regularity (L2); projective determinacy from Woodin cardinals (L1).
5. [MOVE:ENCODE] Classification: Borel reducibility, smooth equivalence relations, $E_0$, the Silver and Glimm-Effros dichotomies (statements, L2); $E_0$ is not smooth (L3); orbit equivalence relations of Polish group actions and the idea of turbulence (L1).
6. [MOVE:FIX] Descriptive graph combinatorics: Borel and measurable chromatic numbers; the greedy coloring; Marks's use of Borel determinacy to prove that the bound $\Delta+1$ cannot be improved in the Borel setting (L2); the link between distributed algorithms and Borel colorings (Bernshteyn, arXiv:2004.04905); the Todorcevic-Vidnyanszky theorem that no simple basis exists for Borel graphs of infinite Borel chromatic number (arXiv:1710.05079) (L1).
7. [RETURN:cantor-set] The Cantor set as the universal zero-dimensional Polish space: every Polish space is a continuous image of the Baire space, every analytic set is a projection of a closed set, and every question of this unit lives in $2^{\mathbb N}$ or $\mathbb N^{\mathbb N}$.

## Problems
**P1** [forge · prove · tags: LOG-P-020, INDUCT] @beat-3 — Prove that every uncountable closed subset of a Polish space contains a perfect set (Cantor-Bendixson), and give the Cantor-Bendixson rank of a countable compact set. *Why:* the model for the perfect set property and the use of transfinite recursion on ranks.
**P2** [forge · prove · tags: EXTREMIZE] @beat-4 — Prove the Gale-Stewart theorem: every game on $\mathbb{N}$ with open payoff set for player I is determined. *Why:* the simplest proof that an infinite game has a winning strategy, from which the Borel case is built by unraveling.
**P3** [wield · prove · tags: LOG-T-026, FIX] @beat-1 — Show a measurable cardinal $\kappa$ is regular, uncountable and a strong limit, hence inaccessible. *Why:* the first use of $\kappa$-completeness of the ultrafilter as a weapon.
**P4** [probe · construct · tags: LOG-T-025, INDUCT] @beat-3 — Using the axiom of choice construct a Bernstein set, and show it has neither the Baire property nor Lebesgue measurability. Say what the constructed set is not, in view of the perfect set theorem for analytic sets. *Why:* the dividing line between definable sets and arbitrary ones.
**P5** [forge · prove · tags: ENCODE, DENSIFY] @beat-5 — On $2^{\mathbb N}$ let $E_0$ relate sequences that differ in finitely many places. Show every $E_0$-invariant set with the Baire property is meager or comeagre, and deduce $E_0$ is not smooth. *Why:* the zero-one law behind every non-classification result.
**P6** [wield · prove · tags: ENCODE] @beat-6 — Let $G$ be a Borel graph on a Polish space in which every vertex has finite degree. Show it has a Borel proper coloring with countably many colors: color $x$ by the least $n$ for which $x\in U_n$ and $U_n$ contains no neighbor of $x$. Use the Lusin-Novikov theorem (a Borel set with countable sections has Borel projection) to see the color classes are Borel. *Why:* the countable coloring from which Borel greedy bounds are cut down.

## Leaves the reader with
- Terms: measurable cardinal, elementary embedding, inner model, projective set, analytic set, determinacy, Borel reducibility, smooth, Borel chromatic number.
- Results: Cantor-Bendixson (rank induction); Gale-Stewart (the winning region argument); measurable implies inaccessible; $E_0$ is not smooth (genericity); Borel determinacy and Solovay's model (statements with ideas).

## Removal test
D-LO loses large cardinals, determinacy and the definable-classification branch. D-GN's Polish group chapter still works, since R-GN-03 reintroduces what it uses. D-CO loses the route into descriptive combinatorics.

## Builder notes
Follow Kanamori for beats 1 and 4, Kechris for 3 and 5, and the cited papers for 6. Check that Muller-Sargsyan is still the best exposition of the two candidate programs, and that the Ultimate-L conjecture is still open. The Todorcevic-Vidnyanszky statement should be restated from the paper, not from memory. Pitfall: Borel determinacy is a theorem of ZFC, but Friedman showed its proof needs uncountably many iterations of the power set; do not present it as a routine induction.
