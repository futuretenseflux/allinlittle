---
id: R-CT-03
title: 'Infinity-topoi, presentable categories and the foundations connection'
kind: field
hours: 24
requires: [S12, R-CT-01]
destinations: [D-CT]
moves_used: [COMPLETE, LOCALIZE, TRANSLATE, CHARACTERIZE, ENCODE]
cast: [cantor-set, torus, circle]
sources: ['Lurie, Higher Topos Theory, arXiv:math/0608040 (Princeton, 2009), ch. 1 to 6', 'Lurie, Higher Algebra (online), ch. 1 to 4', 'Cisinski, Higher Categories and Homotopical Algebra (Cambridge, 2019)', 'Riehl and Verity, Elements of Infinity-Category Theory (Cambridge, 2022)', 'Shulman, All (infinity,1)-toposes have strict univalent universes, arXiv:1904.07004', 'Scholze, Lectures on Condensed Mathematics, arXiv:2605.03658', 'Efimov, K-theory and localizing invariants of large categories, arXiv:2405.12169']
---
# R-CT-03 Infinity-topoi, presentable categories and the foundations connection

## Purpose
The reader finishes S12 able to use $\infty$-categories and now learns the second layer: straightening, Kan extensions, presentable and stable $\infty$-categories as a symmetric monoidal world $\mathrm{Pr}^L$, $\infty$-topoi, and two applications that mark the frontier: condensed mathematics and the univalent interpretation of type theory. Afterwards the reader can follow the introductions of papers in each.

## Reader arrives knowing
- The definition of quasi-categories, limits, colimits, adjunctions and the $\infty$-category of spectra (S12).
- Kan extensions, monads, ends and presentable 1-categories (R-CT-01).
- Sheaves on a site and sheaf cohomology (S01, with R-CT-01 beat 7).
- The Cantor set as a profinite set and compact Hausdorff spaces (T04.03; cast `cantor-set`).

## Narrative arc
- Hook: a sheaf of sets on a space has a gluing condition with equalities; a sheaf of spaces has it with homotopies. What replaces a category of sheaves, and what logic lives inside it?
- Turn: the Grothendieck construction becomes straightening: functors into $\infty$-categories are the same as fibrations. Presentable $\infty$-categories are the ones with a small generating set, and they assemble into a symmetric monoidal $\infty$-category. $\infty$-topoi are the presentable $\infty$-categories with descent. COMPLETE homotopy theory by sheaves.
- Payoff: condensed mathematics as sheaves of anima on profinite sets, and a univalent universe in every $\infty$-topos: the reason why type theory has models in homotopy theory.

## Beats
1. [NEW] Straightening and unstraightening: cocartesian fibrations over an $\infty$-category correspond to functors into $\mathrm{Cat}_\infty$ (statement, L2; Lurie); the Grothendieck construction as its 1-categorical shadow, from R-CT-01. Use: presheaves and the $\infty$-categorical Yoneda lemma (L3 as a statement, L2 proof idea).
2. [MOVE:CHARACTERIZE] Kan extensions and adjoints in $\infty$-categories: pointwise formulas with $\infty$-categorical colimits; the adjoint functor theorem for presentable $\infty$-categories (L2). Presentable $\infty$-categories as localizations of presheaf categories; $\mathrm{Pr}^L$ and the Lurie tensor product, dualizable objects of $\mathrm{Pr}^L_{\mathrm{st}}$ (statements, L2). Kernel: a presentable $\infty$-category is a left-exact-or-accessible localization of presheaves.
3. [MOVE:LOCALIZE] Localizations and descent: Bousfield localization at a set of maps; sheaves for a Grothendieck topology as a localization of presheaves; hypercompletion and the difference between Cech descent and hyperdescent (L2).
4. [NEW] $\infty$-topoi: Giraud-style definition (presentable, colimits universal, groupoid objects effective, statements L2); the $\infty$-topos of spaces; $\mathrm{Sh}(X)$ of a topological space, and geometric morphisms as adjunctions with left exact left adjoint; the classifying $\infty$-topos of a group; truncated objects and Postnikov towers inside an $\infty$-topos. Tie to S01: sheaf cohomology is mapping into Eilenberg-MacLane objects.
5. [MOVE:ENCODE] Condensed mathematics: condensed sets and anima as sheaves on the site of profinite (extremally disconnected) sets with finite jointly surjective covers; compactly generated spaces embed fully faithfully; condensed abelian groups form an abelian category with exact products, compact projective generators and a closed tensor product (statements, L2); the aim to treat analysis as algebra over a more flexible category. The reader sees where the Cantor set sits and why nonexamples fail.
6. [MOVE:TRANSLATE] Higher algebra in $\mathrm{Pr}^L$: monoidal $\infty$-categories, $E_k$-algebras and their module categories; Morita theory for $E_1$-algebras (L2); dualizable presentable categories and continuous K-theory (Efimov, statements, L1), the setting of localizing invariants in D-KT.
7. [MOVE:TRANSLATE] Type theory and homotopy theory (L1): Martin-Lof identity types are paths, univalence as the statement that equivalent types are equal; Voevodsky's simplicial-set model (Kapulkin-Lumsdaine), cubical models, and Shulman's theorem that every $\infty$-topos has strict univalent universes. What follows: internal language of an $\infty$-topos and synthetic homotopy theory. Frontier level only; the proofs are not in the ladder.

## Problems
**P1** [wield · explain · tags: TRANSLATE] @beat-1 — Explain why functors $BG\to\mathcal{S}$ from the one-object groupoid of a discrete group $G$ to spaces are spaces with $G$-action, with the corresponding fibration over $BG$ having fiber $X$, and that the colimit of the functor is the homotopy orbit space $X_{hG}$. *Why:* the case where straightening reproduces the Borel construction.
**P2** [forge · prove · tags: CHARACTERIZE] @beat-2 — Show that a presentable $\infty$-category with a set of compact projective generators is a category of presheaves on their full subcategory with finite coproducts (sifted-colimit completion), and give an example. *Why:* the algebraic template from which the stable case (modules over a ring spectrum) comes.
**P3** [wield · compute · tags: LOCALIZE] @beat-3 — Cover the circle by two open arcs $U,V$ whose intersection is two disjoint arcs. By descent, show the global sections of the constant sheaf of spaces with value $A$ are $A\times_{A\times A}A\simeq\operatorname{Map}(S^1,A)$, the free loop space. *Why:* descent computing a familiar space.
**P4** [wield · explain · tags: COMPLETE] @beat-4 — Explain why, in the hypercomplete $\infty$-topos $\mathrm{Sh}(X)$ of a reasonable space $X$, the space of global sections of the sheaf $K(A,n)$ has $\pi_0$ equal to $H^n(X;A)$, citing the representability theorem of S11. *Why:* cohomology as mapping spaces in a topos.
**P5** [wield · explain · tags: ENCODE] @beat-5 — Write the condensed set associated to $[0,1]$ and to the Cantor set and describe the underlying sets of $S$-points for $S$ profinite; say why the condensed structure remembers more than the underlying set. *Why:* the reader sees "points of a space tested on profinite sets".
**P6** [probe · critique · tags: TRANSLATE] @beat-7 — A student claims that univalence is incompatible with classical set theory. Say what is true (the models exist in classical set-theoretic mathematics), and what changes about the logic. *Why:* separates a foundational slogan from a theorem.

## Leaves the reader with
- Terms: straightening; presentable $\infty$-category; $\mathrm{Pr}^L$; $\infty$-topos; descent; hypercompletion; condensed set; internal language; univalent universe; dualizable category.
- Results: straightening (statement). Presentable $\infty$-categories as localizations of presheaves. Giraud characterization (statement). Cohomology as maps into Eilenberg-MacLane objects of a topos.
- Moves: ENCODE profinite sets as test objects; COMPLETE as sheafification.

## Removal test
Without it, D-CT lacks the language of current research on $\infty$-topoi, condensed mathematics and univalent foundations; D-AG and D-KT lose their route to derived and condensed methods.

## Builder notes
Lurie's HTT is a reference, not a text; follow Cisinski or Riehl-Verity for the main line and keep the proofs at the level of ideas. Beats 5 and 7 are survey level; cite the lecture notes and the abstracts. Check the live status of the Clausen-Scholze notes and of Lurie's current online versions at build time. Pitfall: sizes and universes for $\mathrm{Pr}^L$; state them once.
