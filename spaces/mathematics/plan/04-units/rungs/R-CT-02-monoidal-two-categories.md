---
id: R-CT-02
title: 'Monoidal categories, bicategories and string diagrams'
kind: field
hours: 20
requires: [R-CT-01, S12]
destinations: [D-CT]
moves_used: [GLUE, SYMMETRIZE, CHARACTERIZE, TRANSLATE, DUALIZE]
cast: [small-groups, polynomials, graphs]
sources: ['Johnson and Yau, 2-Dimensional Categories, arXiv:2002.06055 (Oxford, 2021)', 'Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories (AMS, 2015), ch. 1 to 2', 'Leinster, Basic Bicategories, arXiv:math/9810017', 'Selinger, A survey of graphical languages for monoidal categories, arXiv:0908.3347', 'Lurie, On the classification of topological field theories, arXiv:0905.0465', 'Ayala and Francis, The cobordism hypothesis, arXiv:1705.02240']
---
# R-CT-02 Monoidal categories, bicategories and string diagrams

## Purpose
The reader learns the algebra of categories with extra structure: monoidal and symmetric monoidal categories, bicategories and 2-categories, duals, and their pictorial calculus. Afterwards they can read papers on tensor categories, topological field theories and higher-algebra, and can say what the cobordism hypothesis states.

## Reader arrives knowing
- Kan extensions, monads and enriched categories (R-CT-01).
- $\infty$-categories at the level of reading definitions and statements (S12).
- Tensor products of modules and of vector spaces, algebras and bimodules (T05.12), representations (T05.10).
- Cobordisms of manifolds and the cobordism ring at the level of the cast `sphere` (T07.10 and T08.01).

## Narrative arc
- Hook: the category of vector spaces has two structures, composition of linear maps and tensor product. Together they obey laws that do not hold on the nose. How do we say "up to coherent isomorphism" without getting lost?
- Turn: a bicategory is a category in which morphisms have morphisms. Monoidal categories are one-object bicategories. GLUE the data by coherence theorems and draw it with string diagrams.
- Payoff: duals and traces as a purely categorical dimension, 2-dimensional topological field theory as commutative Frobenius algebras, and the statement of the cobordism hypothesis.

## Beats
1. [NEW] Monoidal categories: definition with associator and unitors, pentagon and triangle axioms; strict versus nonstrict; Mac Lane's coherence theorem (statement and idea, L2); examples: $(\mathbf{Set},\times)$, $(\mathrm{Vect}_k,\otimes)$, $(\mathrm{Mod}_R,\otimes_R)$, $(\mathrm{End}(\mathcal{C}),\circ)$. Kernel: a monoidal category is a bicategory with one object.
2. [MOVE:GLUE] Bicategories and 2-categories: 0-cells, 1-cells, 2-cells; lax and pseudo functors; $\mathrm{Cat}$ as a 2-category; adjunctions and monads in a 2-category (the formal theory of monads, L2); the 2-categorical Yoneda lemma (L2). Kernel: composition is a functor on hom-categories and associativity holds up to a coherent 2-isomorphism.
3. [NEW] String diagrams (Penrose, Joyal-Street): a monoidal category as the calculus of diagrams read from bottom to top; the isotopy invariance of diagrams as the coherence theorem (L2); string diagrams for monads and adjunctions. Kernel: the axioms of a monoidal category are the identifications that preserve isotopy.
4. [MOVE:SYMMETRIZE] Braided and symmetric monoidal categories: hexagon axioms, the symmetric group acting, the Drinfeld center (L2). Braidings as the first sign of higher dimensions; Eckmann-Hilton argument for monoids in a monoidal category and its role in $\pi_2$.
5. [MOVE:DUALIZE] Dualizable objects and traces: left and right duals in a monoidal category, evaluation and coevaluation, the zig-zag identities; finite-dimensional vector spaces are exactly the dualizable objects of $\mathrm{Vect}_k$; dimension as a categorical trace, rigid and pivotal categories (L2). Kernel: the zig-zag identities are the triangle identities for an adjunction in a one-object bicategory.
6. [MOVE:TRANSLATE] Morita theory as a bicategory: algebras, bimodules and intertwiners; Morita equivalence as equivalence in this bicategory (L2); Grothendieck construction and fibrations (L2). 2D TQFTs: the symmetric monoidal functors from the 2-dimensional cobordism category to $\mathrm{Vect}_k$ are the commutative Frobenius algebras (L2; statement and idea).
7. [NEW] The cobordism hypothesis (Baez-Dolan, Hopkins-Lurie, Lurie, Ayala-Francis): fully extended framed TQFTs with values in a symmetric monoidal $(\infty,n)$-category are classified by the fully dualizable objects (statement, L1). What can and cannot be asserted: proofs are by Lurie (sketch) and Ayala-Francis.

## Problems
**P1** [wield · prove · tags: CHARACTERIZE] @beat-1 — Show that a monoid in $(\mathbf{Set},\times)$ is a monoid, in $(\mathbf{Ab},\otimes)$ a ring, and in $(\mathrm{End}(\mathcal{C}),\circ)$ a monad. *Why:* one definition, three well-known structures.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-4 — Prove the Eckmann-Hilton argument: if a set has two unital binary operations satisfying the interchange law, the operations coincide and are commutative. *Why:* a key mechanism for higher structures, and it explains $\pi_2$ abelian.
**P3** [forge · construct · tags: GLUE] @beat-2 — Describe the 2-category whose objects are rings, 1-cells bimodules and 2-cells bimodule maps; check associativity up to isomorphism using tensor product of bimodules. *Why:* the first bicategory that is not strict.
**P4** [wield · prove · tags: DUALIZE] @beat-5 — Show that an object $V$ of $\mathrm{Vect}_k$ is dualizable iff it is finite-dimensional, and that the categorical trace of the identity is $\dim V$. *Why:* the classical notion of dimension as a categorical notion.
**P5** [wield · construct · tags: TRANSLATE] @beat-6 — Using only that the circle $S^1$ and the pair of pants generate the 2D cobordism category, extract the structure of a commutative Frobenius algebra on $Z(S^1)$ and say what the Euler characteristic of a closed surface does. *Why:* a worked case of a TQFT.
**P6** [probe · critique · tags: DUALIZE] @beat-7 — A student says that the cobordism hypothesis classifies all topological field theories. State what is classified (fully extended, framed, with a symmetric monoidal target) and give two ways the claim fails otherwise. *Why:* guards against overstating the theorem.

## Leaves the reader with
- Terms: monoidal category; coherence; bicategory; lax and pseudo functor; string diagram; braiding; dualizable object; trace; Morita bicategory; Frobenius algebra; cobordism hypothesis.
- Results: Mac Lane coherence (statement). Eckmann-Hilton (kernel: interchange law forces the two units and operations to agree). Dualizable objects of $\mathrm{Vect}_k$ are the finite-dimensional ones. 2D TQFTs are commutative Frobenius algebras (statement).
- Moves: GLUE with coherence; SYMMETRIZE with braidings.

## Removal test
Without it, D-CT loses the monoidal and 2-categorical half of the field; D-QA and D-RT lose the tensor-category language; D-MP and D-GT lose the TQFT statement.

## Builder notes
Johnson-Yau is the main text for beats 1 to 3; EGNO ch. 1 to 2 for beats 4 and 5; the two arXiv papers for the cobordism hypothesis in beat 7 are cited for the statements only. Pitfall: strict versus weak conventions; use pseudo-functors by default.
