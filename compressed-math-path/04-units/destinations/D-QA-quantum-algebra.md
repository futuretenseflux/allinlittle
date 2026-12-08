---
id: D-QA
title: 'Quantum algebra'
arxiv: math.QA
msc: ['17B37', '16T05', '18M05', '81T40', '57K16']
ladder: [S09, S36, S35, R-QA-01, R-QA-02, R-QA-03, F1, F2]
optional: [S12]
hours: 200
as_of: '2026-12'
---
# D-QA Quantum algebra

## Scope
Quantum algebra is the algebra that quantum physics forced on mathematics, and which then took on a life of its own. Its objects are deformations of familiar structures: quantum groups deform enveloping algebras and function algebras on Lie groups; tensor and fusion categories deform the representation categories of groups; vertex algebras axiomatize the operators of two-dimensional conformal field theory; topological field theories extract what depends only on shape.

Main subfields as this ladder sees them:
- Quantum groups, crystals and canonical bases, including cluster algebras.
- Tensor, fusion, braided and modular categories, with their classification.
- Vertex algebras and conformal field theory, including moonshine and the vertex algebras arising from gauge theory.
- Topological field theories, the cobordism hypothesis, factorization homology.
- Knot invariants and their categorification: the Jones polynomial and Khovanov homology.
- Deformation quantization and integrable systems (not covered; see Honest notes).

Neighbors: D-RT (quantum groups, categorification, Hecke algebras), D-MP (field theory, integrable systems), D-GT (knots, Floer theories), D-OA (subfactors, tensor categories), D-CT (higher and monoidal categories), D-AG (cluster varieties, mirror symmetry), D-SG (Fukaya categories).

## The ladder
Trunk prerequisites: T05.11 (semisimple algebras and representations), T05.12 and T05.13 (tensor products, categories), T08.04 and T08.05 (Lie groups, root systems), T07.12 (cohomology). Hours are planned reader time.
1. S09 Semisimple Lie algebras and compact Lie groups (24 h): Verma modules, highest weights, the universal enveloping algebra.
2. S36 Quivers, Hopf algebras and quantum groups (22 h): Hopf algebras, $U_q(\mathfrak{sl}_2)$, braid group representations, crystals and cluster algebras at L2, tensor categories at L2.
3. S35 Quantum field theory for mathematicians (24 h): the physics behind the objects, Atiyah's axioms, Chern-Simons theory, two-dimensional conformal field theory.
4. R-QA-01 Quantum groups, crystals and canonical bases (22 h): the general $U_q(\mathfrak g)$, $R$-matrices, Kashiwara and Lusztig bases, roots of unity.
5. R-QA-02 Tensor, fusion and modular categories (22 h): pentagon, Drinfeld centers, $S$ and $T$, Reshetikhin-Turaev, classification results.
6. R-QA-03 Vertex algebras and topological field theories (26 h): vertex algebras, Huang's theorem, 2d TFT as Frobenius algebras, the cobordism hypothesis, factorization homology, gauge-theory vertex algebras.
7. F1 Frontier map (20 h), F2 Apprenticeship (40 h).

Optional: S12 Higher categories (24 h), for readers who want the cobordism hypothesis and factorization homology with proofs rather than as statements. About 200 hours with F1 and F2.

## Frontier seed
### Landmark results
Identifiers were looked up on arXiv in December 2026. Journal references marked [from memory] were not opened.
- **Fusion categories.** Etingof, Nikshych and Ostrik prove that the global dimension of a fusion category in characteristic zero is positive, that the $S$-matrix of any modular category is unitary, and that fusion categories and tensor functors are undeformable (generalized Ocneanu rigidity), so only finitely many realize a given fusion datum. Ann. of Math. 162 (2005) [from memory], arXiv:math/0203060.
- **Rank-finiteness.** Bruillard, Ng, Rowell and Wang prove that for each $r$ there are only finitely many modular categories of rank $r$ up to equivalence. J. Amer. Math. Soc. (2016) [from memory], arXiv:1310.7050.
- **Low-rank classification.** Rowell, Stong and Wang classify unitary modular tensor categories of rank at most four (70 of them) and conjecture finiteness for each rank. Commun. Math. Phys. 292 (2009), arXiv:0712.1377.
- **Witt group.** Davydov, Muger, Nikshych and Ostrik characterize Drinfeld centers of fusion categories as non-degenerate braided fusion categories containing a Lagrangian algebra, and study the Witt group quotient. arXiv:1009.2117.
- **Minimal modular extensions.** Johnson-Freyd and Reutter prove that every slightly degenerate braided fusion category admits a minimal nondegenerate extension, hence every pseudo-unitary super modular tensor category admits a minimal modular extension; the proof uses fusion 2-categories. J. Amer. Math. Soc. (2023), arXiv:2105.15167.
- **Topological orders.** Johnson-Freyd axiomatizes extended operators in topological orders by centerless multifusion $n$-categories and identifies topological orders with anomalous fully extended TQFTs. Commun. Math. Phys. (2022, DOI 10.1007/s00220-022-04380-3), arXiv:2003.06663.
- **Fusion 2-categories.** Douglas and Reutter define fusion 2-categories and a state-sum invariant of 4-manifolds (arXiv:1812.11933). Decoppet, Huston, Johnson-Freyd and Nikshych classify (multi)fusion 2-categories in terms of braided fusion categories and group cohomological data, with rank-finiteness and Ocneanu rigidity as corollaries (November 2024, arXiv:2411.05907).
- **Cobordism hypothesis.** Lurie's sketch of the classification of extended topological field theories (arXiv:0905.0465) and Ayala and Francis's proof (arXiv:1705.02240).
- **Factorization homology.** Ayala and Francis, J. Topol. 8 (2015), arXiv:1206.5522.
- **Vertex algebras from 4d.** Beem, Lemos, Liendo, Peelaers, Rastelli and van Rees attach a vertex algebra to every 4d $\mathcal N=2$ superconformal field theory. Commun. Math. Phys. 336 (2015), arXiv:1312.5344. Costello and Gaiotto (arXiv:1804.06460) and Creutzig and Gaiotto (arXiv:1708.00875) do the same for 3d $\mathcal N=4$ gauge theories and S-duality.
- **Modularity of vertex algebras.** Huang, Rigidity and modularity of vertex tensor categories, arXiv:math/0502533.
- **Canonical bases for cluster algebras.** Gross, Hacking, Keel and Kontsevich, J. Amer. Math. Soc. 31 (2018) [from memory], arXiv:1411.1394.
- **Quantum groups over surfaces.** Ben-Zvi, Brochier and Jordan (arXiv:1501.04652); Brochier, Jordan, Safronov and Snyder on invertible braided tensor categories (Algebr. Geom. Topol. 21 (2021), arXiv:2003.13812).
- **Knot homologies.** Kronheimer and Mrowka prove Khovanov homology detects the unknot (arXiv:1005.4346); Elias and Hogancamp compute torus link homology (Compositio Math. 155 (2019), arXiv:1603.00407), extended by Hogancamp and Mellit (arXiv:1909.00418).

### Active programs and open problems
- Classification of modular categories by rank beyond rank four, and rank-finiteness for fusion categories (the 2-categorical case follows from the 2024 classification; the 1-categorical case [unverified]).
- Which modular categories come from vertex operator algebras, and which are realized by physical systems.
- Higher fusion categories and the classification of topological orders in all dimensions; the Johnson-Freyd program.
- Vertex algebras from higher-dimensional field theories and the dictionary of Beem, Rastelli and coauthors, including their modularity.
- Categorification of quantum groups, cluster algebras and link homologies; relations to Hecke categories (D-RT).
- Whether the Jones polynomial detects the unknot (classical, open as far as I know [unverified]).
- Moonshine and its generalizations [unverified].

### On-ramps
- Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories (AMS, 2015).
- Frenkel and Ben-Zvi, Vertex Algebras and Algebraic Curves (AMS, 2004).
- Jantzen, Lectures on Quantum Groups (AMS, 1996); Lusztig, Introduction to Quantum Groups (Birkhauser, 1993).
- Bakalov and Kirillov, Lectures on Tensor Categories and Modular Functors (AMS, 2001).
- Kock, Frobenius Algebras and 2D Topological Quantum Field Theories (CUP, 2004).

### Where the field talks
arXiv math.QA with cross-lists to math.RT, math.GT, math.CT, hep-th and quant-ph; journals Communications in Mathematical Physics, Advances in Mathematics, Selecta Mathematica, Quantum Topology; conferences and workshops on tensor categories, topological phases and vertex algebras (names [unverified]).

## F1 Frontier map: instructions for this field
Search arXiv math.QA (and cross-lists from math.RT, math.GT, hep-th) for the last 24 months. Cover at least: (1) classification of fusion, modular and higher fusion categories and the status of rank-finiteness; (2) vertex algebras, moonshine, and the modularity of their module categories; (3) the gauge-theory origin of vertex algebras (4d and 3d); (4) the cobordism hypothesis, factorization algebras and their uses; (5) quantum groups, cluster algebras and categorified invariants; (6) knot homologies and their gauge-theoretic and categorical origins. Tie each technique to R-QA-01, R-QA-02 or R-QA-03, and say plainly when a technique (derived algebraic geometry, higher categories beyond S12, supersymmetric field theory) is beyond the ladder. Open every paper, state the date, and verify the fusion 2-category classification still stands as stated.

## F2 Apprenticeship: candidate papers and starter questions
Candidates, readable from this ladder:
- Rowell, Stong and Wang, On classification of modular tensor categories: reproduce the rank-two classification and the shape of the rank-three argument.
- Davydov, Muger, Nikshych and Ostrik, The Witt group of non-degenerate braided fusion categories: reproduce the computation of a small Witt-group class.
- Bruillard, Ng, Rowell and Wang, Rank-finiteness for modular categories: reproduce the Cauchy-theorem step on a small example.
- Beem et al., Infinite chiral symmetry in four dimensions: reproduce the free-field and $\mathfrak{sl}_2$ examples, reading the physics as given.

Starter exercises: find the $S$ and $T$ matrices of $\mathrm{Rep}(S_3)$'s Drinfeld center and check the modular relations; classify modular categories with fusion rule of $\mathbb Z/3$ or of Fibonacci squared by hand and compare with the literature; compute the Verlinde algebra of $\widehat{\mathfrak{sl}}_3$ at level 1 and 2; compute the Khovanov homology of the trefoil by hand; decide which pointed modular categories come from lattice vertex algebras. Search before calling any variation open; most low-rank questions are answered.

## Honest notes
- Deformation quantization and integrable systems, in the skeleton's field topics, are not covered by a rung; Kontsevich's formality theorem and the Yang-Baxter equation appear only in S36, S35 and R-QA-01. A reader aiming there needs a further rung.
- Quantum groups in depth, tensor categories and vertex algebras were each given one rung; the topological field theory and knot homology material is compressed into one rung (R-QA-03) with statements only for the cobordism hypothesis and Khovanov homology. S12 is optional and reading the cobordism-hypothesis proofs needs it.
- Unverified: the 1-categorical rank-finiteness statement for fusion categories and the status of the Jones unknot problem.
- Journals marked [from memory] were not opened. The 2026 listings of arXiv math.QA showed entries I did not confirm and so do not cite.
