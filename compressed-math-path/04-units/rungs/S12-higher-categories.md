---
id: S12
title: 'Higher categories'
kind: shared
hours: 24
requires: [S11, T05.13]
destinations: [D-CT, D-AT, D-AG, D-KT, D-QA]
moves_used: [CHARACTERIZE, GLUE, TRANSLATE, OBSTRUCT, LOCALIZE]
cast: [sphere, circle, integers]
sources: ['Lurie, Higher Topos Theory, Annals of Mathematics Studies 170, Princeton University Press, 2009', 'Lurie, Higher Algebra, online book, version of September 2017', 'Riehl and Verity, Elements of infinity-Category Theory, Cambridge University Press, 2022', 'Cisinski, Higher Categories and Homotopical Algebra, Cambridge University Press, 2019', 'Land, Introduction to Infinity-Categories, Birkhauser, 2021', 'Groth, A short course on infinity-categories, arXiv:1007.2925', 'Goerss and Jardine, Simplicial Homotopy Theory, Progress in Mathematics 174, Birkhauser, 1999']
---
# S12 Higher categories

## Purpose
The reader learns to read papers written in the language of $\infty$-categories: quasi-categories, limits and colimits, adjunctions, stable $\infty$-categories and spectra, operads and $E_n$-algebras, and, at the level of recognition, $\infty$-topoi and derived geometry. The aim is fluency in use, not a rebuilding of foundations. This opens current work in homotopy theory, derived algebraic geometry, algebraic K-theory, factorization algebras and condensed mathematics.

## Reader arrives knowing
- Categories, functors, adjoints, limits and colimits, Yoneda (T05.13).
- Fibrations, Eilenberg-MacLane spaces, spectra and model categories at level L2 (S11).
- Derived categories as triangulated categories, and the failure of cones to be functorial (S02, via S11).
- Simplicial complexes and singular chains (T07.09).

## Narrative arc
- Hook: In the homotopy category of spaces, a homotopy-commutative square does not determine a map of cofibres; in a derived category, cones are not functorial. Passing to homotopy classes too early throws away the homotopies themselves.
- Turn: Keep the homotopies, and the homotopies between them, forever. A simplicial set with fillers for inner horns does this with one simple axiom.
- Payoff: Stable $\infty$-categories, in which fiber and cofibre sequences coincide, explain triangulated categories; the sphere spectrum is a commutative ring in this world; $E_n$-algebras interpolate between associative and commutative.

## Beats
1. [NEW] Simplicial sets: faces, degeneracies, the nerve of a category, the singular complex, geometric realization as left adjoint. Horns; Kan complexes. Nerves are exactly the simplicial sets with unique inner horn fillers (L3). Kernel: composition is the filler of $\Lambda^2_1$; associativity is uniqueness in dimension 3.
2. [MOVE:GLUE] Quasi-categories: inner horn fillers, not unique. Homotopy category $\operatorname{ho}C$; mapping spaces are Kan complexes. Examples: nerves; Kan complexes as $\infty$-groupoids; the $\infty$-category of spaces; the derived $\infty$-category via the dg nerve (L2). Joyal's theorem that a quasi-category whose homotopy category is a groupoid is a Kan complex (statement).
3. [MOVE:CHARACTERIZE] Functor $\infty$-categories; joins and slices; limits and colimits as terminal objects of slices; adjunctions. Colimits in spaces are homotopy colimits. Other models (complete Segal spaces, simplicial categories, localization of a model category) and their equivalence (L1); straightening as the Grothendieck construction (L1).
4. [MOVE:LOCALIZE] Presentable $\infty$-categories and the adjoint functor theorem (L1 to L2); Dwyer-Kan localization: inverting weak equivalences of a model category yields an $\infty$-category.
5. [MOVE:OBSTRUCT] Stable $\infty$-categories: pointed, finite limits and colimits, pullback squares equal pushout squares. The homotopy category is triangulated (statement). Spectra as the stabilization of pointed spaces; the derived $\infty$-category $\mathcal D(A)$ of an abelian category.
6. [MOVE:TRANSLATE] Symmetric monoidal $\infty$-categories (L1); operads; little cubes and $E_n$-operads; $E_1$ as coherently associative, $E_\infty$ as coherently commutative; $n$-fold loop spaces are $E_n$-algebras; Dunn additivity stated. The sphere spectrum and $H\mathbb{Z}$ as $E_\infty$-rings.
7. [NEW] $\infty$-topoi as sheaves of spaces; derived rings and derived intersections; why derived fiber products correct intersection theory (L1). A reading guide: what a paper means by "the $\infty$-category of", "space" and "commutative ring".

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Prove that a simplicial set is isomorphic to the nerve of a category if and only if every inner horn has a unique filler. *Why:* the definition of a quasi-category is read off from this theorem by dropping one word.
**P2** [discover · explain · tags: GLUE] @beat-2 — Take the constant map $c\colon S^1\to S^2$ in both rows of a square with identity vertical maps. Show that each self-homotopy of $c$, a class $k\in\pi_2(S^2)\cong\mathbb{Z}$, induces a map of cofibres $S^2\vee S^2\to S^2\vee S^2$, and that different $k$ give non-homotopic maps. *Why:* creates the need to remember homotopies as data.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-2 — For a quasi-category $C$, show homotopy of 1-simplices is an equivalence relation and that composition in $\operatorname{ho}C$ is well defined and associative, using fillers of $\Lambda^2_1$ and $\Lambda^3_1$, $\Lambda^3_2$. *Why:* the reader does the one hands-on horn-filling computation everyone does once.
**P4** [wield · compute · tags: GLUE] @beat-3 — Compute the pushout of $\ast\leftarrow S^1\to\ast$ in topological spaces and in the $\infty$-category of spaces, and the pullback $\ast\times_X\ast$ in the latter. *Why:* homotopy colimits are the colimits of the $\infty$-category; $\Sigma$ and $\Omega$ appear as a pushout and a pullback.
**P5** [wield · compute · tags: OBSTRUCT] @beat-5 — In $\mathcal D(\mathbb{Z})$ compute the fiber and the cofibre of multiplication by $n$ on $\mathbb{Z}$, and show that in any stable $\infty$-category $\operatorname{fib}(f)\simeq\Sigma^{-1}\operatorname{cofib}(f)$. *Why:* the defining feature of stability in the simplest example.
**P6** [connect · prove · tags: TRANSLATE] @beat-6 — Prove by the Eckmann-Hilton argument that $\pi_2$ is abelian, then explain why $\Omega^2X$ is homotopy commutative while $\Omega X$ need not be, and what an $E_2$-structure records beyond homotopy commutativity. *Why:* $E_n$ as the precise interpolation between associative and commutative.
**P7** [probe · compute · tags: LOCALIZE] @beat-7 — Compute $\operatorname{Tor}^{k[x]}_*(k,k)$ where $k=k[x]/(x)$, and interpret it as the derived self-intersection of the origin in the affine line. *Why:* the ordinary intersection is a point; the derived one remembers a class in degree 1, which is what intersection theory needs.

## Leaves the reader with
- Terms: simplicial set, nerve, horn, Kan complex, quasi-category, $\infty$-groupoid, homotopy category, mapping space, slice, limit and colimit in an $\infty$-category, adjunction, presentable, localization, stable $\infty$-category, spectrum, operad, $E_n$-algebra, $E_\infty$-ring, $\infty$-topos, derived intersection.
- Notation: $\Delta^n$, $\Lambda^n_k$, $N(C)$, $\operatorname{Sing}X$, $\operatorname{ho}C$, $\operatorname{Map}_C(x,y)$, $\mathcal S$, $\operatorname{Sp}$, $\mathcal D(A)$, $E_n$, $\mathbb S$.
- Results: nerve characterization (fillers are compositions; uniqueness gives associativity). Homotopy category of a quasi-category (horn fillers in dimensions 2 and 3). Fiber equals shifted cofibre in stable $\infty$-categories (pullbacks are pushouts). Joyal's theorem, triangulated homotopy categories, Dunn additivity (statements).

## Removal test
D-CT loses the core of modern category theory; D-AT and D-KT lose the language in which stable homotopy theory and algebraic K-theory are written after 2010; D-AG loses access to derived algebraic geometry; D-QA loses factorization algebras and the cobordism hypothesis.

## Builder notes
Follow Groth's short course and Land's book for beats 1 to 5 (both are written for this reader); Riehl-Verity for the model-independent viewpoint in beat 3; Lurie's Higher Algebra chapter 1 for stability and chapter 5 for $E_n$-algebras; Cisinski as an alternative for foundations. Cite Higher Topos Theory by section, never prove from it. At build time check whether condensed mathematics (Clausen-Scholze lecture notes) has become standard enough to merit a forward pointer here. Pitfall: do not let beat 3 grow into foundations; state the hard theorems.
