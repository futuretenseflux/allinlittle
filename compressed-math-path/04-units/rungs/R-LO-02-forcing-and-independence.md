---
id: R-LO-02
title: 'Forcing and independence'
kind: field
hours: 24
requires: [T12.03]
destinations: [D-LO, D-GN]
moves_used: [EXTEND, DENSIFY, INDUCT, FIX, OBSTRUCT, CHARACTERIZE]
cast: [cantor-set, integers, machines]
sources: ['Kunen, Set Theory, College Publications, 2011, chapters IV to VIII', 'Jech, Set Theory, The Third Millennium Edition, Springer, 2003, part II', 'Blass, Combinatorial cardinal characteristics of the continuum, in Handbook of Set Theory, Springer, 2010, chapter 6', 'Viale, Strong forcing axioms and the continuum problem, arXiv:2305.07784', 'Asperó and Schindler, Martin''s Maximum++ implies Woodin''s axiom (*), Annals of Mathematics 193 (2021)']
---
# R-LO-02 Forcing and independence

## Purpose
The reader leaves able to carry out and read forcing arguments: build a generic extension, compute what holds in it, and use forcing axioms. This is the working technique of modern set theory and of set-theoretic topology (D-GN uses it from here). T12.03 gave forcing as an idea (L1-L2); this rung makes it a tool.

## Reader arrives knowing
- ZFC, ordinals, cardinals, cofinality, Konig's theorem, the cumulative hierarchy and the constructible universe (T12.03).
- Godel's completeness theorem and the compactness theorem, so that "a countable model of ZFC" is a coherent working assumption (T12.01).
- Absoluteness of $\Delta_0$ statements (T12.03, L2) and elementary submodels (T12.01).
- Baire category and the Cantor set as $2^{\mathbb{N}}$ (T04.03, T07.07).

## Narrative arc
- Hook: the continuum hypothesis is neither provable nor refutable. Cohen's trick is to enlarge a model by adding one new real that is "as undefined as possible".
- Turn: once the construction is general (posets, dense sets, names), one asks which properties of the poset keep cardinals and cofinalities alive. Chain conditions and properness are the answers.
- Payoff: forcing axioms. Martin's Axiom, the Proper Forcing Axiom and Martin's Maximum say that every consistent-looking object is already there; they settle Souslin's problem and are the tools of D-GN. The recent proof that MM++ implies Woodin's axiom (*) shows two competing axioms collide.

## Beats
1. [NEW] Forcing posets, dense sets, generic filters; names; the generic extension $M[G]$ of a countable transitive model; the forcing theorem (truth is forced and definability of forcing) and why $M[G]$ satisfies ZFC (L3 on definitions, L2 on proofs). Kernel: a generic filter meets every dense set in the ground model, so every statement is decided by some condition in the filter.
2. [MOVE:EXTEND] Cohen forcing $\mathrm{Fn}(\kappa\times\omega,2)$ adds $\kappa$ new reals. The Delta-system lemma gives the countable chain condition, and the countable chain condition preserves cofinalities and cardinals. The continuum can be made large; with $\sigma$-closed forcing, made small (L3). Kernel: an uncountable family of finite sets contains an uncountable Delta-system, so conditions with the same root are compatible.
3. [NEW] Easton's theorem on the continuum function at regular cardinals (L2); the Levy collapse; products and finite-support iterations; the iteration of ccc posets is ccc (L2). Absoluteness of $\Sigma^1_2$ statements (Shoenfield) as the limit of what forcing can change about the reals (L2).
4. [MOVE:DENSIFY] Cardinal characteristics of the continuum: $\mathfrak b$, $\mathfrak d$, $\mathfrak s$, $\mathfrak p$, $\mathfrak t$, $\mathrm{cov}(\mathcal M)$, $\mathrm{non}(\mathcal M)$ and Cichon's diagram, with the ZFC inequalities proved (L3) and the Cohen, random, Hechler and Mathias models described (L2). Kernel: a Cohen real over a model avoids every meager Borel set coded in it.
5. [NEW] Souslin's problem. A Souslin line gives a Souslin tree. A Souslin tree exists under the diamond principle (L2, construction by recursion of length $\omega_1$) and none exists under Martin's Axiom (L3 for the reduction). Both outcomes are consistent. This is the first appearance of an axiom of the form "every ccc poset has a generic for $\aleph_1$ dense sets".
6. [NEW] Martin's Axiom $\mathrm{MA}_{\aleph_1}$ and its consistency by finite-support iteration (L2); consequences ($2^{\aleph_0}$ regular, Souslin's hypothesis, productivity of ccc). Proper forcing, PFA and Martin's Maximum stated; the large cardinal needed (a supercompact) mentioned; the Open Coloring Axiom and the automorphisms of $\mathcal P(\omega)/\mathrm{fin}$ (L1).
7. [MOVE:FIX] The meeting of two axioms. Woodin's axiom (*) and MM++ each imply $2^{\aleph_0}=\aleph_2$; Asperó and Schindler proved that MM++ implies (*) (arXiv:1906.10213). The reader reads the statement, the role of large cardinals, and Viale's exposition of the proof (L1).

## Problems
**P1** [forge · prove · tags: LOG-T-028] @beat-1 — Let $M$ be a countable transitive model and $\mathbb{P}=\mathrm{Fn}(\omega,2)$. Show no $\mathbb{P}$-generic filter over $M$ lies in $M$, by finding for each $H\in M$ a dense set $D_H\in M$ that $H$ misses. *Why:* the minimal use of density, the move behind all genericity.
**P2** [forge · prove · tags: INDUCT] @beat-2 — Prove the Delta-system lemma for an uncountable family of finite sets, and deduce that $\mathrm{Fn}(I,2)$ has the countable chain condition for every set $I$. *Why:* the engine of cardinal preservation.
**P3** [wield · prove · tags: DENSIFY] @beat-4 — In the extension of a model of CH by $\aleph_2$ Cohen reals, show $\mathrm{non}(\mathcal M)=\aleph_1$ and $\mathrm{cov}(\mathcal M)=2^{\aleph_0}=\aleph_2$. *Why:* the first computation of a characteristic in a forcing model.
**P4** [forge · prove · tags: BOUND] @beat-4 — Prove in ZFC that $\aleph_1\le\mathfrak b\le\mathfrak d\le 2^{\aleph_0}$ and that $\mathfrak b$ is regular. *Why:* the ZFC side of the diagram, by diagonalization.
**P5** [forge · prove · tags: DENSIFY] @beat-6 — Show $\mathrm{MA}_{\aleph_0}$ is a theorem of ZFC, and that "$\mathrm{MA}_{\mathfrak c}$" is false: the family $\{D_x:x\in2^\omega\}$, $D_x=\{p\in\mathrm{Fn}(\omega,2): p\not\subseteq x\}$, has no generic filter. *Why:* shows exactly where the restriction to fewer than $\mathfrak c$ dense sets comes from.
**P6** [probe · prove · tags: OBSTRUCT] @beat-5 — Let $T$ be a pruned Souslin tree and order it by $t\le s$ when $t$ extends $s$. Show this poset is ccc, and that the dense sets $D_\alpha=\{t:\mathrm{ht}(t)\ge\alpha\}$ for $\alpha<\omega_1$ have no filter meeting them all. Conclude $\mathrm{MA}_{\aleph_1}$ implies there is no Souslin tree. *Why:* the standard proof, with the role of each hypothesis exposed.
**P7** [connect · construct · tags: INDUCT, EXTEND] @beat-4 — Assuming CH, build by recursion of length $\omega_1$ an uncountable set $X\subseteq\mathbb{R}$ meeting every meager set in a countable set (a Luzin set). Show it fails under $\mathrm{MA}_{\aleph_1}$. *Why:* the same set exists or fails depending on the axiom; the cast's Cantor set returns as the arena.

## Leaves the reader with
- Terms: forcing poset, generic filter, name, forcing relation, ccc, $\sigma$-closed, proper, Delta-system, finite-support iteration, Cohen real, Souslin tree, $\mathrm{MA}_{\aleph_1}$, PFA, MM, cardinal characteristic.
- Results: the forcing theorem; $\mathrm{Fn}(I,2)$ is ccc; Cohen forcing violates CH; $\mathrm{MA}_{\aleph_1}$ implies no Souslin tree; diamond implies a Souslin tree; Cichon's ZFC inequalities.

## Removal test
D-LO loses its set-theoretic core and the frontier of strong forcing axioms. D-GN loses the tool that makes its independence results readable: consistency of S spaces, Efimov spaces and the Moore-Mrowka problem all run through this rung.

## Builder notes
Follow Kunen for the proof of the forcing theorem; use Jech for iteration; use Blass for characteristics. Build the unit with the "countable transitive model" convention and a remark on how to avoid it (Boolean-valued models or forcing over $V$). Check that Viale's note and the Annals reference are still current. Pitfall: readers conflate "$M[G]$ exists" with "$G$ exists in $V$"; spend a paragraph on the countable-model hypothesis.
