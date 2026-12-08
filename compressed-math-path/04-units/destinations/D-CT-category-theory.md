---
id: D-CT
title: 'Category theory'
arxiv: math.CT
msc: ['18', '55U35', '03G30']
ladder: [S02, S11, R-CT-01, S12, R-CT-02, R-CT-03, F1, F2]
optional: []
hours: 196
as_of: '2026-12'
---
# D-CT Category theory

## Scope
Category theory studies mathematical structures by their maps and by the universal properties those maps determine. Subfields: classical category theory (limits, adjunctions, monads, Kan extensions, enriched categories, toposes), two-dimensional and monoidal category theory (bicategories, tensor categories, string diagrams), higher category theory ($\infty$-categories, $(\infty,n)$-categories, higher algebra, derived geometry), categorical logic and type theory (including homotopy type theory), and applications to topology, algebra and now analysis (condensed mathematics) and mathematical physics (topological field theory). Neighbors: D-AT (homotopy theory is the origin of $\infty$-categories), D-KT (K-theory as a functor on stable $\infty$-categories), D-AG (derived and stacky geometry), D-QA (tensor categories), D-LO (categorical logic).

The ladder follows the higher-categorical path, with one rung of classical category theory at the base and one on monoidal and 2-categories. Categorical logic and type theory appear in R-CT-03 only at survey level.

## The ladder
Trunk prerequisites for a reader who skipped part of the trunk: T05.13 (categories and exactness), T07.11 (homological algebra), T05.12 (tensor products), T07.07 to T07.10 for topological examples.

1. **S02 Spectral sequences and derived categories** (22 h): derived categories as the first example of localizing a category.
2. **S11 Homotopy theory** (24 h): spaces, Eilenberg-MacLane spaces, spectra and model categories at L2.
3. **R-CT-01 Category theory II** (22 h): Kan extensions, ends and coends, monads, enrichment, presentable categories.
4. **S12 Higher categories** (24 h): quasi-categories and the basic language of $\infty$-categories.
5. **R-CT-02 Monoidal categories, bicategories and string diagrams** (20 h): coherence, duals, the cobordism hypothesis.
6. **R-CT-03 Infinity-topoi, presentable categories and the foundations connection** (24 h): straightening, $\mathrm{Pr}^L$, descent, condensed mathematics, univalent universes.
7. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h).

R-CT-01 may be read before S11 and S12 by a reader who wants the classical material first; S12 and R-CT-03 need S11.

## Frontier seed
All arXiv identifiers below were opened on 2026-12-07 for authors, title and year. Journal and book details marked [from memory] were not checked.

### Landmark results
- **Higher topos theory.** Lurie's *Higher Topos Theory* (arXiv:math/0608040, 2006; Princeton, 2009 [from memory]) developed quasi-categories, presentable $\infty$-categories and $\infty$-topoi, and with *Higher Algebra* (online) is the base of the modern language.
- **The cobordism hypothesis.** Lurie gave the statement and a proof sketch for the classification of fully extended topological field theories by fully dualizable objects (arXiv:0905.0465, 2009); Ayala and Francis gave a proof in the framed case through factorization homology and a stratified setting (arXiv:1705.02240, 2017).
- **Infinity-category theory from scratch.** Riehl and Verity developed the theory of quasi-categories in the model-independent language of $\infty$-cosmoi (arXiv:1608.05314, 2016); their book *Elements of Infinity-Category Theory* (Cambridge, 2022 [from memory]) is the standard modern textbook along with Cisinski.
- **Enriched infinity-categories.** Gepner and Haugseng built enriched $\infty$-categories from non-symmetric $\infty$-operads (arXiv:1312.3178, 2013).
- **Simplicial model of univalent foundations.** Kapulkin and Lumsdaine constructed the Kan-complex model of homotopy type theory after Voevodsky (arXiv:1211.2851, 2012); Cohen, Coquand, Huber and Mortberg gave a constructive cubical model (arXiv:1611.02108, 2016).
- **Strict univalent universes.** Shulman proved that every $(\infty,1)$-topos has strict univalent universes, so homotopy type theory has semantics in all of them (arXiv:1904.07004, 2019).
- **Synthetic infinity-categories.** Riehl and Shulman gave a type theory for synthetic $\infty$-categories (arXiv:1705.07442, 2017).
- **The univalence principle.** Ahrens, North, Shulman and Tsementzis (arXiv:2102.06275, 2021) showed that for a notion of structure defined in univalent foundations, equivalent structures have the same properties.
- **Condensed mathematics.** Clausen and Scholze's lectures give a framework where topological algebra and analysis live in abelian-like categories of sheaves on profinite sets; their lecture notes were reissued in 2026 as citable versions (Scholze, arXiv:2605.03658, "Lectures on Condensed Mathematics"; Clausen-Scholze, arXiv:2605.11731, "Condensed Mathematics and Complex Geometry").
- **K-theory of large categories.** Efimov (arXiv:2405.12169, 2024) extended localizing invariants to dualizable presentable categories, a use of $\mathrm{Pr}^L$ in D-KT.
- **Two-dimensional categories.** Johnson and Yau's book on bicategories and 2-categories (arXiv:2002.06055, 2020; Oxford, 2021 [from memory]) systematizes the coherence theory.

### Active programs and open problems
- Foundations of $(\infty,n)$-categories and agreement of models; proofs of the cobordism hypothesis in the oriented and unframed cases (partially open [from memory]).
- Synthetic $\infty$-category theory in type theory (Riehl-Shulman and followers); the computational content of univalence (cubical type theory).
- Condensed and pyknotic mathematics: extending the framework to more analysis (liquid and solid modules, analytic stacks) and to complex-analytic geometry.
- Higher algebra in $\mathrm{Pr}^L$ and categorified representation theory, in connection with D-RT and D-QA.
- Coherence and strictification questions for $(\infty,n)$-categories and weak higher structures.
- Applied category theory (compositional systems, categorical probability, categorical semantics of programs) [unverified in this pass].

### On-ramps
- Riehl, *Category Theory in Context* (Dover, 2016); Mac Lane, *Categories for the Working Mathematician* (GTM 5).
- Loregian, *Coend calculus*, arXiv:1501.02503.
- Johnson and Yau, *2-Dimensional Categories*, arXiv:2002.06055.
- Riehl and Verity, *Elements of Infinity-Category Theory* (Cambridge, 2022) and arXiv:1608.05314.
- Cisinski, *Higher Categories and Homotopical Algebra* (Cambridge, 2019).
- Lurie, *Higher Topos Theory* and *Higher Algebra*; the Kerodon online project [from memory].
- The univalent foundations program, *Homotopy Type Theory: Univalent Foundations of Mathematics* (2013) [from memory].
- Scholze, *Lectures on Condensed Mathematics*, arXiv:2605.03658.

### Where the field talks
arXiv math.CT (with math.AT, math.LO, cs.LO); journals: Theory and Applications of Categories, Journal of Pure and Applied Algebra, Advances in Mathematics, Higher Structures, Compositionality; meetings [from memory]: the International Category Theory Conference (annual), the Applied Category Theory conference, the HoTT/UF meetings, Oberwolfach workshops; the nLab as a reference wiki (use with care).

## F1 Frontier map: instructions for this field
Search arXiv math.CT for the last 24 months and the neighboring listings math.AT, math.LO, cs.LO; ICM 2026 proceedings (not opened here); recent Bourbaki talks. Cover at least: (1) the state of $(\infty,n)$-categories and the cobordism hypothesis; (2) $\infty$-cosmoi and formal category theory; (3) type theory and homotopy type theory (synthetic $\infty$-categories, cubical and univalence-principle work); (4) condensed, pyknotic and analytic-stack mathematics and what has been formalized; (5) presentable categories and higher algebra in applications (D-KT, D-RT); (6) applied category theory, cautiously. Open every paper, check corrections, and state the search date prominently.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
1. Riehl and Verity, arXiv:1608.05314: reproduce the $\infty$-cosmos definition and the proof that adjunctions and limits behave as in 1-category theory in one example (the homotopy 2-category).
2. Riehl and Shulman, arXiv:1705.07442: reproduce the Segal and Rezk types and a proof in the synthetic language.
3. Gepner and Haugseng, arXiv:1312.3178: reproduce enrichment in one concrete case ($\mathrm{Ab}$-enriched or spectrum-enriched $\infty$-categories).
4. Shulman, arXiv:1904.07004: reproduce the statement for the $\infty$-topos of spaces and understand strict universes there.
5. Efimov, arXiv:2405.12169: reproduce the definition of continuous K-theory and its value for compactly generated categories.

Starter exercises:
- Formalize a monadicity check (R-CT-01 P4) in a proof assistant [reproducible; check Mathlib status first].
- Compute coends for the dimension formula of a tensor product of two finite-dimensional representations (known).
- Determine which classical theorems about adjunctions in a 2-category hold in a bicategory (known; Johnson-Yau).
- Decide whether the straightening statement of R-CT-03 beat 1 specializes to a statement about covering spaces that the reader can verify (known).
- Give the condensed set of a $\sigma$-compact locally compact Hausdorff space and check what is lost for non-compactly-generated spaces (likely known; verify in the lecture notes).

## Honest notes
- Categorical logic, type theory and condensed mathematics, listed by the skeleton as a single field rung, are reduced to beats 5 and 7 of R-CT-03. A reader specializing in type theory or condensed mathematics will need a further rung; I judged that three rungs should carry the shared higher-categorical spine first, and I flag this as the main omission.
- The skeleton's "$\infty$-categories II" was partly absorbed by R-CT-03 and partly left to S12; the boundary between S12 and R-CT-03 should be checked by the builder of S12, which I did not see.
- The ladder gives language and statements; the proofs of straightening, the cobordism hypothesis and Shulman's theorem are outside the ladder.
- Not swept: 2025 to 2026 literature other than the 2026 reissues of the condensed lecture notes, which I opened only at abstract level; ICM 2026; the applied category theory landscape. Journal and book details marked [from memory] were not opened.
