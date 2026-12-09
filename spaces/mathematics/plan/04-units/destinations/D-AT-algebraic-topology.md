---
id: D-AT
title: 'Algebraic topology'
arxiv: math.AT
msc: ['55', '57R90', '18N']
ladder: [S01, S02, S11, S06, S12, R-AT-01, R-AT-02, R-AT-03, F1, F2]
optional: [S07]
hours: 240
as_of: '2026-12'
---
# D-AT Algebraic topology

## Scope
Algebraic topology studies spaces up to deformation through algebraic invariants: homotopy groups, homology and cohomology, and their refinements. Its modern core is homotopy theory, the study of the category of spaces and of its linearization, spectra. Main subfields: stable homotopy theory (stable stems, the Adams spectral sequence, chromatic homotopy theory), unstable and rational homotopy theory, equivariant and motivic homotopy theory, the topology of manifolds (cobordism, surgery, moduli spaces of manifolds), higher-categorical and operadic methods, and applied topology (persistent homology). Neighbors: D-KT (K-theory is a cohomology theory studied with the same machinery), D-CT (the $\infty$-categories used throughout), D-GT (manifolds in low dimensions), D-AG (motivic and Hodge-theoretic analogues).

This ladder takes a reader from qualifying-exam breadth to the point where the stable and chromatic literature and the modern manifold literature can be read with understanding. It follows the "stable and chromatic" branch most closely; equivariant, motivic, rational and applied branches are outside the three field rungs and appear only in F1.

## The ladder
Trunk prerequisites for a reader who skipped part of the trunk: T07.07 to T07.12 (topology, fundamental group, homology, homological algebra, cohomology), T08.01 to T08.03 (manifolds and forms), T05.13 (categories).

1. **S01 Sheaf theory and cohomology** (20 h): local coefficients, Leray, and the sheaf language in which cohomology theories are compared and used in later papers.
2. **S02 Spectral sequences and derived categories** (22 h): every computation in this field runs through a spectral sequence.
3. **S11 Homotopy theory** (24 h): fibrations, Hurewicz and Whitehead, Eilenberg-MacLane spaces, Postnikov towers, spectra at L2.
4. **S06 Characteristic classes and K-theory** (22 h): Thom isomorphism, Chern character, Adams operations, Bott periodicity.
5. **S12 Higher categories** (24 h): the $\infty$-category of spectra and $E_n$-algebras, the language of all recent work.
6. **R-AT-01 Stable homotopy and the Adams spectral sequence** (22 h): Steenrod algebra, Ext computations, Hopf and Kervaire invariants.
7. **R-AT-02 Complex cobordism and chromatic homotopy theory** (24 h): formal group laws, height, nilpotence, telescope conjecture.
8. **R-AT-03 Cobordism, surgery and moduli of manifolds** (24 h): Pontryagin-Thom, exotic spheres, Madsen-Weiss and homological stability.
9. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h).

Optional: S07 (elliptic operators and Hodge theory) for readers drawn to index theory and geometric topology.

## Frontier seed
All arXiv identifiers below were opened on 2026-12-07 and checked for authors, title and year. Journal publication details marked [from memory] have not been checked.

### Landmark results
- **Kervaire invariant one, all dimensions.** Hill, Hopkins and Ravenel proved there are no framed manifolds of Kervaire invariant one in dimensions $2^{j+1}-2$ for $j\ge7$ (arXiv:0908.3724, 2009; Ann. of Math. 2016 [from memory]). Lin, Wang and Xu proved $h_6^2$ is a permanent cycle, so the remaining case, dimension 126, exists: such manifolds exist in and only in dimensions 2, 6, 14, 30, 62, 126 (arXiv:2412.10879, 2024).
- **The telescope conjecture is false.** Burklund, Hahn, Levy and Schlank proved that at every prime and every height at least 2 the telescopic and chromatic localizations differ, using algebraic K-theory of $BP\langle n\rangle^{h\mathbb{Z}}$ (arXiv:2310.17459, 2023).
- **Chromatic Nullstellensatz.** Burklund, Schlank and Yuan: Lubin-Tate theories of algebraically closed fields are exactly the $T(n)$-local $E_\infty$-rings satisfying an analog of Hilbert's Nullstellensatz; consequently every nonzero $T(n)$-local $E_\infty$-ring maps to one (arXiv:2207.09929, 2022).
- **Redshift.** Hahn and Wilson proved that K-theory raises chromatic height by one for truncated Brown-Peterson spectra (arXiv:2012.00864, 2020; pairs with Land-Mathew-Meier-Tamme, arXiv:2001.10425, in D-KT).
- **Stable stems through dimension 90.** Isaksen, Wang and Xu computed the 2-primary stable stems with $\mathbb{C}$-motivic, Adams-Novikov and machine methods (arXiv:2001.04511, 2020); Burklund, Isaksen and Xu refine this with $\mathbb{F}_2$-synthetic methods (arXiv:2408.00987, 2024).
- **Moduli spaces of manifolds.** Galatius and Randal-Williams: group completion for monoids of moduli spaces (arXiv:0905.2855, 2009), and homological stability for moduli of high-dimensional manifolds $\#^g(S^n\times S^n)$ (arXiv:1203.6830, 2012); survey in arXiv:1811.08151, 2018.
- **Boundaries of highly connected manifolds.** Burklund, Hahn and Senger, using synthetic spectra and Galois reconstruction (arXiv:1910.14116, 2019; arXiv:2010.10325, 2020).
- **Descent in equivariant homotopy.** Mathew, Naumann and Noel on nilpotence and descent (arXiv:1507.06869, 2015).

### Active programs and open problems
- Understanding the structure of $K(n)$- and $T(n)$-local categories now that the telescope conjecture fails: what replaces it? (Open; see 2310.17459 and 2207.09929.)
- Hopkins' chromatic splitting conjecture and the Picard and Brauer groups of $K(n)$-local categories [from memory; check at build time].
- Computing stable stems beyond dimension 90 and understanding the vanishing line and periodicity in the synthetic and motivic settings.
- Smooth structures: the smooth four-dimensional Poincare conjecture and the number of smooth structures on $S^4$ are open (a standard open problem).
- Homotopy type of diffeomorphism groups $B\mathrm{Diff}(D^n,\partial)$ and exotic phenomena; stability ranges and the stable cohomology of moduli of manifolds (Galatius-Randal-Williams program).
- Synthetic spectra and categorical methods in chromatic homotopy, and equivariant refinements of the Kervaire method.

### On-ramps
- Ravenel, *Complex Cobordism and Stable Homotopy Groups of Spheres* (2nd ed., AMS Chelsea, 2004).
- Lurie, *Chromatic Homotopy Theory* (lecture notes, online).
- Galatius and Randal-Williams, *Moduli spaces of manifolds: a user's guide*, arXiv:1811.08151.
- Isaksen, Wang and Xu, arXiv:2001.04511, as a tour of the current computational methods.
- Chazal and Michel, *An introduction to topological data analysis*, arXiv:1710.04019, for the applied branch.
- Hatcher, *Algebraic Topology* and *Spectral Sequences* (online), as references for the trunk.

### Where the field talks
arXiv math.AT (and math.KT, math.CT); journals: Annals of Mathematics, Journal of Topology, Geometry and Topology, Algebraic and Geometric Topology, Advances in Mathematics, Homology Homotopy and Applications; recurring meetings [from memory]: the Talbot workshop, the Oberwolfach workshop on algebraic topology, the Bonn and Copenhagen homotopy theory seminars; Kirby's problem list and Ravenel's open-problems lists for open questions.

## F1 Frontier map: instructions for this field
Search arXiv math.AT for the last 24 months and the ICM 2026 proceedings (the Philadelphia congress took place in July 2026; this author could not open its program and lists no ICM results). Cover at least these threads: (1) chromatic homotopy after the telescope counterexample (height, redshift, purity, Nullstellensatz, descent); (2) the stable stems (Adams-Novikov, motivic, synthetic) and the Kervaire problem now closed; (3) moduli of manifolds, diffeomorphism groups of discs and spheres, homological stability; (4) equivariant and motivic homotopy theory; (5) $E_n$-algebras, operads and factorization homology as the language of the unstable world; (6) applied topology and persistent homology (use Chazal-Michel as the entry). Verify each cited result against its arXiv page and check for corrections. Tie each technique to R-AT-01, R-AT-02, R-AT-03 or S11, S12, and say plainly when it is beyond the ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (all opened for authorship and abstract; reading difficulty is a judgment):
1. Burklund, Hahn, Levy, Schlank, arXiv:2310.17459: the telescope disproof. Reproduce: the statement at height 2 and the computation strategy of $T(2)_*K$ in the Galois-extension examples at $n=1$, $p\ge7$ named in the abstract. Hard; read with R-KT-01 and R-KT-03 in hand.
2. Burklund, Schlank, Yuan, arXiv:2207.09929: the chromatic Nullstellensatz. Reproduce: the height-1 case and its relation to $KU$ and the $p$-adic numbers.
3. Hill, Hopkins, Ravenel, arXiv:0908.3724: the reduction to equivariant detection and the gap theorem. Reproduce: the proof that $h_j^2$ is detected in the $C_8$-fixed points setup in outline, and the elementary parts of the slice machinery.
4. Galatius and Randal-Williams, arXiv:1203.6830: homological stability for $\#^g(S^n\times S^n)$. Reproduce: the stability statement for $n$ fixed in a low range and the role of the group-completion theorem.
5. Isaksen, Wang, Xu, arXiv:2001.04511 (computational): reproduce the Adams $E_2$ page through stem 20 by machine, and compare with the published charts.

Starter exercises (labeled by likely status; search before claiming novelty):
- Compute the 3-primary Adams-Novikov $E_2$ page through stem 30 by computer and compare with the known table (known; a computation exercise).
- Compute $\pi_*(L_{K(1)}S)$ at the prime 2 by hand from the fixed points of the Adams operations on $KU_2^\wedge$ (known).
- For the cobordism category with tangential structure $\theta$, compute the rational cohomology of $\Omega^\infty MT\theta(2)$ for $\theta=\mathrm{Spin}$ and $\mathrm{SO}$ and compare (probably known).
- Check which classes $h_i h_j$ and $h_i^2$ survive in the Adams $E_2$ page through stem 40 and compare with the literature (known).
- Extend the beat-6 computation of R-AT-03 by determining $|\Theta_{11}|$ and $|\Theta_{15}|$ from Kervaire-Milnor and the stable stems (known).

## Honest notes
- Three field rungs cannot cover the field. Unstable homotopy theory (the EHP sequence, Goodwillie calculus), equivariant and motivic homotopy theory (beyond a mention), rational homotopy and operads, and applied topology are not carried by field rungs. The skeleton listed five topics; I kept the stable and chromatic path (two rungs) and the manifold path (one rung), because these have the clearest on-ramp from S11, S06 and S12. A reader attracted to equivariant or motivic homotopy should add S12-based reading and the Hill-Hopkins-Ravenel and Isaksen-Wang-Xu papers early; a fourth rung on equivariant and motivic homotopy would be the first addition.
- The ladder reaches the statements and abstracts of the nilpotence theorem, the telescope disproof and the Kervaire invariant theorem; their proofs need weeks to months beyond it. The F2 candidates are ranked by what is reproducible from the ladder; paper 1 and paper 3 are partial reproductions only.
- The 2025 and 2026 literature was not swept: the arXiv listing API rate-limited the searches and the ICM 2026 program page could not be opened. Everything dated 2025 or 2026 must be found in F1.
- Journal references not marked as opened are from memory. Open problems listed without a source are standard but unverified in this pass.
