---
id: R-CT-01
title: 'Category theory II: Kan extensions, monads and enrichment'
kind: field
hours: 22
requires: [T05.13, T07.11, S02]
destinations: [D-CT]
moves_used: [CHARACTERIZE, TRANSLATE, DUALIZE, LOCALIZE, COMPUTE]
cast: [polynomials, small-groups, integers]
sources: ['Mac Lane, Categories for the Working Mathematician (2nd ed., Springer GTM 5, 1998)', 'Riehl, Category Theory in Context (Dover, 2016)', 'Kelly, Basic Concepts of Enriched Category Theory (Cambridge, 1982; reprint TAC 10, 2005)', 'Loregian, Coend calculus, arXiv:1501.02503 (Cambridge, 2021)', 'Adamek and Rosicky, Locally Presentable and Accessible Categories (Cambridge, 1994)', 'Mac Lane and Moerdijk, Sheaves in Geometry and Logic (Springer, 1992)']
---
# R-CT-01 Category theory II: Kan extensions, monads and enrichment

## Purpose
The reader moves from "categories as language" (T05.13) to categories as a working tool: Kan extensions as the master concept, monads and their algebras, ends and coends, enriched categories, and presentable categories. Afterwards any category-theoretic argument in an algebra, topology or geometry paper is readable, and the $\infty$-categorical rungs have their 1-categorical template.

## Reader arrives knowing
- Categories, functors, natural transformations, limits and colimits, adjunctions and the Yoneda lemma (T05.13).
- Chain complexes, derived functors and the derived category as a localization (T07.11, S02).
- Free and forgetful functors for groups, rings and modules (T05.01, T05.04).
- The tensor-Hom adjunction (T05.12).

## Narrative arc
- Hook: limits, colimits, adjoints, ends and Yoneda all look like different notions. One definition covers all of them.
- Turn: the Kan extension of a functor along another functor. Every adjunction, limit and colimit is a Kan extension, and the formula as a coend makes it computable. CHARACTERIZE the concepts by one universal property.
- Payoff: monadicity (when is a category "algebras for a monad?"), enrichment (replace sets of morphisms by objects of another category), and the reflective subcategories and presentable categories on which homotopy theory is built.

## Beats
1. [MOVE:CHARACTERIZE] Kan extensions: left and right Kan extensions as adjoints to precomposition; pointwise formulas as (co)limits over comma categories; limits, colimits and adjoints as special cases. Kernel: the left Kan extension along $K$ is left adjoint to precomposition with $K$, and the pointwise formula is the colimit that the universal property forces.
2. [NEW] Ends and coends: the Hom functor as an end; natural transformations as ends; the coend formula for tensor and for Kan extensions; the co-Yoneda lemma and density, "every presheaf is a colimit of representables". Use as a computational calculus (L3 for definitions and Fubini, L2 for examples).
3. [MOVE:TRANSLATE] Monads and algebras: monads as monoids in endofunctors; Eilenberg-Moore and Kleisli categories; every adjunction gives a monad and the comparison functor; Beck's monadicity theorem (statement, L2, with proof idea). Examples: groups, rings, modules, compact Hausdorff spaces as algebras for the ultrafilter monad (L2). Kernel: split coequalizers make the forgetful functor create all the colimits it needs.
4. [NEW] Lawvere theories (L2): algebraic theories as categories with finite products, models as product-preserving functors, and the equivalence with finitary monads on Set; the difference between "algebraic" and "monadic".
5. [MOVE:DUALIZE] Enriched categories (L2): categories enriched in a monoidal category $\mathcal{V}$; weighted limits; $\mathcal{V}$-functors and the enriched Yoneda lemma; examples: preadditive, simplicially enriched, dg-categories (to be read as the model of derived categories in S02). Kernel: replace Hom-sets by Hom-objects and the composition by a $\mathcal{V}$-morphism.
6. [MOVE:LOCALIZE] Reflective subcategories and localization: adjoint functor theorems (general and special, statements and proof ideas), reflective and coreflective subcategories, localization of a category at a class of maps (the derived category as an example), accessible and locally presentable categories (statement of the adjoint functor theorem for them, L2).
7. [NEW] Grothendieck toposes and elementary toposes as a destination: categories of sheaves on a site, the subobject classifier, geometric morphisms as adjoint pairs (L1 to L2); the connection with logic and with the internal language, to be revisited in R-CT-03.

## Problems
**P1** [forge · prove · tags: CHARACTERIZE, ALG-T-043] @beat-1 — Show that right Kan extension of $F\colon\mathcal{C}\to\mathcal{E}$ along the unique functor $\mathcal{C}\to\mathbf{1}$ is the limit of $F$ and the left Kan extension is the colimit. *Why:* limits and colimits as Kan extensions.
**P2** [forge · prove · tags: CHARACTERIZE] @beat-1 — Show that if $G$ is right adjoint to $F$ then $G$ is the right Kan extension of $\mathrm{id}$ along $F$ and that $F$ preserves it. *Why:* adjunctions as Kan extensions.
**P3** [wield · prove · tags: ALG-P-038] @beat-2 — Using the coend formula, prove the co-Yoneda lemma: for a presheaf $P$, $P\cong\int^{c}P(c)\times\mathcal{C}(-,c)$, and deduce that $P$ is a colimit of representables. *Why:* the calculus applied once to a statement the reader knows.
**P4** [wield · compute · tags: COMPUTE] @beat-3 — Identify the monad $T$ on $\mathbf{Set}$ for which $T$-algebras are monoids, and show the free-forgetful adjunction for groups is monadic by verifying Beck's hypotheses. *Why:* a monadicity check in a case where the answer is known.
**P5** [probe · counterexample · tags: CHARACTERIZE] @beat-3 — Show that the forgetful functor $\mathbf{Top}\to\mathbf{Set}$ is not monadic, and say which hypothesis of Beck's theorem fails (hint: conservativity). *Why:* a counterexample shows what monadicity requires.
**P6** [wield · construct · tags: DUALIZE] @beat-5 — Show that a $\mathbf{Ab}$-enriched category with one object is a ring, and that an $\mathbf{Ab}$-functor between such categories is a ring homomorphism; describe the enriched Yoneda lemma for it. *Why:* enrichment recovering a notion the reader owns.
**P7** [connect · explain · tags: LOCALIZE] @beat-6 — Explain how the derived category $D(R)$ arises by localizing the category of chain complexes at the quasi-isomorphisms and why no adjoint functor theorem is needed to prove it exists as a locally small category. *Why:* ties the localization beat to S02.

## Leaves the reader with
- Terms: Kan extension; end; coend; weighted limit; monad; algebra for a monad; monadic functor; Lawvere theory; enriched category; reflective subcategory; locally presentable category; site; topos.
- Results: limits, colimits and adjoints are Kan extensions (kernel: the universal property of precomposition). The co-Yoneda lemma. Beck's monadicity theorem (statement, L2). The adjoint functor theorems (statements).
- Moves: CHARACTERIZE, TRANSLATE and DUALIZE at research level.

## Removal test
Without it, S12 reads as a collection of definitions without the 1-categorical template, and D-AT, D-KT, D-AG lose their working fluency in categorical arguments.

## Builder notes
Riehl for the primary narrative and Mac Lane for beat 3; Loregian for ends and coends; Kelly for enriched categories. Avoid size issues by fixing universes in a remark. Pitfall: the direction of coends and conventions for weighted limits; fix one set throughout.
