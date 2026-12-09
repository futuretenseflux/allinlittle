---
id: R-LO-01
title: 'Model theory II: stability, NIP and o-minimality'
kind: field
hours: 24
requires: [T12.04]
destinations: [D-LO]
moves_used: [TRANSFER, TRANSLATE, CHARACTERIZE, BOUND, COMPACTIFY, EXTEND]
cast: [polynomials, finite-fields, integers]
sources: ['Tent and Ziegler, A Course in Model Theory, Cambridge University Press and ASL, 2012', 'Marker, Model Theory: An Introduction, Springer GTM 217, 2002', 'van den Dries, Tame Topology and O-minimal Structures, LMS Lecture Note Series 248, Cambridge University Press, 1998', 'Pillay, Geometric Stability Theory, Oxford University Press, 1996', 'Simon, A Guide to NIP Theories, Lecture Notes in Logic 44, Cambridge University Press, 2015', 'Pila and Wilkie, The rational points of a definable set, Duke Math. J. 133 (2006)', 'Chernikov and Starchenko, Regularity lemma for distal structures, arXiv:1507.01482']
---
# R-LO-01 Model theory II: stability, NIP and o-minimality

## Purpose
The reader leaves able to read current papers in model theory and in its applications to arithmetic geometry. T12.04 gave quantifier elimination, types and saturation (L2) and a glimpse of o-minimality (L1). This rung builds the three working dividing lines of modern model theory (stable, NIP, o-minimal), proves the basic theorems about each, and shows how definability yields counting theorems that prove results about rational points and Shimura varieties.

## Reader arrives knowing
- Types, saturation, quantifier elimination for dense linear orders, algebraically closed fields and real closed fields (T12.04).
- Compactness and ultraproducts (T12.01); semialgebraic sets and Tarski-Seidenberg (T12.04).
- Zariski topology, dimension of algebraic sets (Books 5 and 10), enough to read "definable set in an algebraically closed field".

## Narrative arc
- Hook: in an algebraically closed field the definable subsets of the line are finite or cofinite. In the real field they are finite unions of points and intervals. One sentence of tameness in each case, and from it a whole geometry follows. Which structures are tame, and what does tameness buy?
- Turn: tameness has several independent forms. Counting types (stability), forbidding a combinatorial pattern (NIP), and forcing order-geometry (o-minimality) are different dividing lines, each with its own structure theory and its own applications.
- Payoff: the Pila-Wilkie counting theorem for definable sets in an o-minimal structure, and how it proved the Manin-Mumford and Andre-Oort conjectures.

## Beats
1. [NEW] The monster model, types over sets, Stone spaces of types, definable closure, algebraic closure, indiscernible sequences and Ramsey's theorem as the tool that produces them (L3). Kernel: compactness plus Ramsey gives an indiscernible sequence realizing any pattern that is consistent along arbitrarily long finite sequences.
2. [NEW] Stability: the order property, counting types, definability of types; omega-stable theories, Morley rank and degree (L3 for rank in algebraically closed fields, via LOG-T-016); forking independence as a notion of independence for all stable theories (L2). Morley's categoricity theorem in outline: prime models over sets, then strongly minimal sets (L2).
3. [MOVE:CHARACTERIZE] Strongly minimal sets and pregeometries: algebraic closure gives a notion of dimension, and the structure of the model is determined by that dimension. Zilber's trichotomy conjecture, and Hrushovski's counterexample as a warning that tame does not mean classical (L1). Kernel: a strongly minimal set carries a dimension function for which models are classified by one cardinal.
4. [NEW] The independence property and VC dimension. Sauer-Shelah lemma proved (L3). Stable theories are NIP; the random graph has the independence property; ordered structures such as dense linear orders are NIP but unstable (L2).
5. [NEW] O-minimality: definition, monotonicity theorem, cell decomposition (L2, with the idea of the proof), definable dimension and Euler characteristic, uniform finiteness. Examples: real closed fields, $\mathbb{R}_{an}$, Wilkie's theorem that $\mathbb{R}_{\exp}$ is o-minimal (statement only, L1).
6. [MOVE:BOUND] The Pila-Wilkie theorem: a definable set in an o-minimal expansion of the real field has few rational points of height up to $T$ outside its algebraic part: $O_\epsilon(T^\epsilon)$ for every $\epsilon>0$ (L2, with the idea: parametrize by cells, then bound points by Bombieri-Pila style determinant arguments). Kernel: rational points near a smooth parametrized piece lie on few hypersurfaces of bounded degree.
7. [MOVE:TRANSFER] The Pila-Zannier strategy: Manin-Mumford for abelian varieties as definability (the uniformization map restricted to a fundamental domain), counting (Pila-Wilkie), and Galois lower bounds. The same plan, with canonical heights, proves Andre-Oort (Pila, Shankar, Tsimerman, with Esnault and Groechenig, arXiv:2109.08788). The o-minimal GAGA theorem of Bakker, Brunebarbe and Tsimerman (arXiv:1811.12230) as a definable analytic geometry (L1). Hrushovski's route to approximate subgroups through stable group theory (arXiv:0909.2190) is the other great application (L1).

## Problems
**P1** [forge · prove · tags: LOG-T-012, LOG-T-016] @beat-2 — Compute $S_1(K)$ for a countable algebraically closed field $K$ and for $(\mathbb{Q},<)$; show the first is countable and the second is not; compute the Morley rank of $\mathbb{A}^n$ over $K$. *Why:* the first example of a stable and an unstable theory side by side.
**P2** [probe · explain · tags: OBSTRUCT] @beat-3 — The theory of $(\mathbb{N},S)$, with successor as the only symbol, is strongly minimal and $S$ is an injective definable self-map that is not onto. Yet every injective polynomial self-map of $\mathbb{C}^n$ is onto (T12.01). Find which ingredient of the compactness proof is missing for $(\mathbb{N},S)$. *Why:* strong minimality alone does not give Ax-Grothendieck; locates the role of finite fields.
**P3** [forge · prove · tags: BOUND, INDUCT] @beat-4 — If a family $\mathcal F$ of subsets of an $n$-element set shatters no $(d+1)$-element set, show $|\mathcal F|\le\sum_{i\le d}\binom ni$. *Why:* the Sauer-Shelah lemma, the combinatorial heart of NIP.
**P4** [probe · counterexample · tags: LOG-T-005] @beat-4 — Show the random graph has the independence property by shattering any finite set of vertices with the extension axioms. Then list from the unit one stable theory, one unstable NIP theory and one theory that is not NIP. *Why:* fixes the map of dividing lines with examples.
**P5** [wield · prove · tags: CHARACTERIZE] @beat-5 — Prove that in any o-minimal expansion of $(\mathbb{R},<,+,\cdot)$ the set $\mathbb{Z}$ is not definable, so $\sin$ on all of $\mathbb{R}$ is not definable there. *Why:* the quickest use of o-minimality as an obstruction.
**P6** [wield · explain · tags: BOUND] @beat-6 — The graph of $x\mapsto e^x$ on $[1,2]$ is definable in $\mathbb{R}_{\exp}$. Using the Lindemann-Weierstrass theorem, show it has no rational point with $x$ rational and nonzero, and say what Pila-Wilkie adds for real-algebraic points of height up to $T$. *Why:* a transcendental set where the theorem's bound is visible.
**P7** [connect · explain · tags: TRANSFER] @beat-7 — Describe in five sentences the three steps of the Pila-Zannier strategy for Manin-Mumford on an elliptic curve, naming where definability, counting and arithmetic each enter. *Why:* the reader must own the architecture before reading the Andre-Oort papers.

## Leaves the reader with
- Terms: monster model, indiscernible sequence, stable, omega-stable, Morley rank, strongly minimal, pregeometry, independence property, VC dimension, NIP, o-minimal, cell, definable family, distal, Pila-Wilkie, height.
- Results: Sauer-Shelah (shifting argument on a minimal counterexample); Morley's theorem (outline); the cell decomposition theorem (induction on the number of variables); Pila-Wilkie (statement and idea); the Pila-Zannier strategy as a pattern.

## Removal test
Without this rung D-LO loses the language of stability, NIP and o-minimality used in all model-theoretic papers, and the application chain from logic to rational points. D-AG and D-NTA readers lose the route to the o-minimal proofs of Andre-Oort and of definable period maps.

## Builder notes
Follow Tent-Ziegler for beats 1 to 2 and 4, Marker for ranks, van den Dries for beat 5, Simon for NIP. For beats 6 and 7 follow the introductions of the cited papers and a survey of the Pila-Zannier method. Check the Andre-Oort reference for a journal version. Pitfall: stability is a statement about all formulas; do not present the Zilber trichotomy as a theorem.
