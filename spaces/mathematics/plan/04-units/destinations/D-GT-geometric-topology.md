---
id: D-GT
title: 'Geometric topology'
arxiv: math.GT
msc: ['57', '20F34', '53D10']
ladder: [S19, S18, S06, S07, S17, R-GT-01, R-GT-02, R-GT-03, R-GT-04, F1, F2]
optional: [S11, S35]
hours: 262
as_of: '2026-12'
---
# D-GT Geometric topology

## Scope
Geometric topology studies manifolds, especially in dimensions two, three and four, and the objects drawn in them: knots, links, surfaces, contact structures and the groups of symmetries. Dimension two is classified. Dimension three is organized by Thurston's geometrization, which says every closed 3-manifold is cut into pieces carrying one of eight geometries, hyperbolic being the generic one. Dimension four is the hard case: smooth and topological manifolds part ways, and the main tools come from mathematical physics (gauge theory) and from symplectic geometry (Floer theory). Knots are the bridge: a knot determines a 3-manifold by surgery and a 4-manifold by a handle, and invariants of knots feed invariants of both.

The main subfields are: knot theory and its homologies; 3-manifolds and their groups; four-manifolds; Floer theories; mapping class groups and Teichmuller theory; contact and low-dimensional symplectic topology. Neighboring destinations are D-GR (groups: cube complexes and lattices are the algebraic side of hyperbolic 3-manifolds), D-SG (symplectic and contact geometry in higher dimension), D-AT (algebraic topology and the homotopy theory behind high-dimensional manifold theory, which this ladder does not cover), D-DG (Ricci flow and geometric analysis) and D-MP (topological field theories).

## The ladder
Trunk prerequisites for a reader skipping ahead: T07.08 to T07.12, T08.01 to T08.08.

1. S19 Geometric group theory (20 h): quasi-isometry, hyperbolic groups, trees, the language for fundamental groups of 3-manifolds.
2. S18 Three-manifolds and hyperbolic geometry (22 h): Heegaard splittings, surgery, geometrization, Jones polynomial by skein relations.
3. S06 Characteristic classes and K-theory (22 h): Pontryagin and Euler classes, index theorem statement, needed for Rokhlin and the Seiberg-Witten index.
4. S07 Elliptic operators on manifolds and Hodge theory (22 h): Fredholm theory and Dirac operators, which gauge theory runs on. (The canopy skeleton does not list D-GT as a user of S07; it should.)
5. S17 Symplectic topology: foundations (22 h): Lagrangians and pseudoholomorphic curves, the language of Floer theory.
6. R-GT-01 Surfaces, mapping class groups and Teichmuller theory (22 h): the groups of surface symmetries; open books and fibered manifolds.
7. R-GT-02 Knot and link homologies, concordance and algorithms (22 h): Khovanov and knot Floer homology; slice obstructions.
8. R-GT-03 Four-manifolds and gauge theory (26 h): Kirby calculus, Donaldson, Seiberg-Witten, exotic structures.
9. R-GT-04 Floer homology and contact three-manifolds (24 h): Heegaard Floer, bordered Floer, contact structures.
10. F1 Frontier map (20 h) and F2 Apprenticeship (40 h).

Optional: S11 Homotopy theory (for high-dimensional manifold theory, surgery theory and exotic spheres), S35 Quantum field theory for mathematicians (for Chern-Simons theory and the physics origin of Floer theories).

## Frontier seed
Every item below was checked against an opened arXiv page unless marked.

### Landmark results
- **Virtual Haken conjecture.** Every closed hyperbolic 3-manifold has a finite cover containing an embedded incompressible surface, and in fact a finite cover that fibers over the circle. Agol, with Groves and Manning, 2012, arXiv:1204.2810, built on Wise's work on cube complexes (see D-GR).
- **Surface subgroups.** Every closed hyperbolic 3-manifold contains an immersed essential closed surface with fundamental group injecting. Kahn and Markovic, 2009, arXiv:0910.5501 (title: Immersing almost geodesic surfaces in a closed hyperbolic three manifold).
- **Khovanov homology detects the unknot.** Kronheimer and Mrowka, 2010, arXiv:1005.4346.
- **The triangulation conjecture fails in high dimensions.** Manolescu, 2013, arXiv:1303.2354, using Pin(2)-equivariant Seiberg-Witten Floer homology.
- **The Conway knot is not slice.** Piccirillo, 2018, arXiv:1808.02923; answers a question open since the 1970s.
- **The homology cobordism group has an infinite-rank summand.** Dai, Hom, Stoffregen and Truong, 2018, arXiv:1810.06145.
- **Bordered Floer homology by immersed curves.** Hanselman, Rasmussen and Watson, 2016, arXiv:1604.03466.
- **Exotic diffeomorphisms.** Kronheimer and Mrowka, arXiv:2001.08771: a Dehn twist on the sum of two K3 surfaces is topologically but not smoothly isotopic to the identity.
- **Khovanov homology and exotic four-manifolds.** Ren and Willis, arXiv:2402.10452 (2024), distinguish an exotic pair of knot traces with the skein lasagna module; Nahm, arXiv:2510.10809 (2025), gives a simpler Khovanov argument and shows exotic Mazur manifolds exist without gauge theory.
- **Unknotting number is not additive.** Brittenham and Hermiller, arXiv:2506.24088 (2025), answering question 1.69(B) of Kirby's problem list negatively. (An Annals page for it appeared in search results; publication status not checked.)
- **Ricci flow and diffeomorphism groups.** Bamler and Kleiner, arXiv:1712.06197 (title verified): the generalized Smale conjecture for 3-manifolds; and arXiv:1909.08710 on contractibility of spaces of metrics. [Statements from memory; confirm against the abstracts.]
- **Reidemeister moves.** Lackenby, arXiv:1302.0180: an unknot diagram with $c$ crossings is simplified by at most $(236c)^{11}$ moves.

### Active programs and open problems
Stated as open as of the dates of the sources cited; F1 must recheck. [From the standard Kirby problem list and surveys; not rechecked line by line.]
- Does a second smooth structure on $S^4$ exist (the smooth four-dimensional Poincare conjecture)? The 11/8 conjecture for spin four-manifolds (Furuta proved 10/8).
- The slice-ribbon conjecture; which concordance invariants are complete?
- Does the Jones polynomial detect the unknot? (Khovanov homology does.)
- Understand the homology cobordism group and the topological-versus-smooth gap in dimension four through Floer theory (survey: Savk, arXiv:2209.10735).
- Four-manifold programme of Manolescu: study 4-manifolds through knots on their boundaries, using Heegaard Floer theory and skein lasagna modules (arXiv:2601.05425).
- Moduli space dynamics: orbit closures and counting on moduli spaces (Eskin-Mirzakhani, arXiv:1302.3320; survey by Wright, arXiv:1905.01753).
- Linearity and residual properties of mapping class groups; Gromov's surface subgroup question for hyperbolic groups (D-GR).
- Knot Floer and Khovanov complexity: polynomial-time unknot recognition.

### On-ramps
- Manolescu, From knots to four-manifolds, arXiv:2601.05425 (survey, 2026).
- Savk, A survey of the homology cobordism group, arXiv:2209.10735.
- Ozsvath, Stipsicz and Szabo, Grid Homology for Knots and Links, AMS 2015.
- Gompf and Stipsicz, 4-Manifolds and Kirby Calculus, AMS 1999; Kirby, Problems in low-dimensional topology.
- Farb and Margalit, A Primer on Mapping Class Groups, Princeton 2012.
- Kronheimer and Mrowka, Monopoles and Three-Manifolds, Cambridge 2007.
- Manolescu is a plenary speaker at ICM 2026 (Simons Foundation announcement, July 2025); whether 2601.05425 is his proceedings article was not verified.

### Where the field talks
arXiv math.GT (and math.SG, math.GR for cross-lists); journals Geometry and Topology, Algebraic and Geometric Topology, Journal of Topology, Inventiones, Annals; the Kirby problem list; conferences: Georgia Topology Conference, Gokova Geometry-Topology, Cascade and Floer seminars, the Simons Collaboration on New Structures in Low-Dimensional Topology, ICM 2026 sections.

## F1 Frontier map: instructions for this field
Refresh the 24-month math.GT listing and the cross-lists to math.SG and math.GR. Cover at least these threads: (1) four-manifold exotica via Khovanov homology and lasagna modules; (2) Floer theory and homology cobordism, including involutive and equivariant versions; (3) concordance and slice problems after Piccirillo; (4) knots: unknotting number, complexity, and detection results; (5) 3-manifolds: cubulation, virtual properties, Ricci flow results; (6) mapping class groups, Teichmuller dynamics and big mapping class groups; (7) contact topology and Reeb dynamics. For each, open the newest paper that closes or extends a seed item and state whether the seed still stands. Check ICM 2026 proceedings in the topology section. Check for corrections or retractions on every gauge-theoretic and Floer-theoretic claim.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (to be refreshed):
1. Piccirillo, The Conway knot is not slice (arXiv:1808.02923). Reproduce the trace argument, compute the Rasmussen invariant of the replacement knot by a program.
2. Nahm, Khovanov homology can distinguish exotic Mazur manifolds (arXiv:2510.10809). Reproduce the key distinction on the smallest example.
3. Dai, Hom, Stoffregen and Truong (arXiv:1810.06145). Reproduce the algebraic involutive package on one family.
4. Lackenby, A polynomial upper bound on Reidemeister moves (arXiv:1302.0180); long, for a reader with a strong 3-manifold background.

Starter exercises:
- Find, by computer, knots whose knot traces coincide with those of knots with different Rasmussen invariants (known method; search is original in small crossing ranges). Probably known for small crossing numbers; search tables first.
- For a family of torus knots, compute the first few groups of Khovanov homology and compare with the $\tau$ invariant from knot Floer homology.
- Compute the mapping class group action on $H_1$ for the monodromy of small fibered knots and look for a pattern in the stretch factors.
- Work out which Seiberg-Witten calculations in the K3 case extend to a new family of elliptic surfaces. Probably known.
- State a version of unknotting number additivity for a restricted family and decide it by computation. May be open.

## Honest notes
The ladder reaches the language of papers in knot homologies, four-manifolds and Floer theory but not full proofs of transversality and gluing, which fill books. High-dimensional manifold theory (surgery theory, exotic spheres, h-cobordism) is not covered and needs S11 and more. Dimension three beyond S18 (JSJ in depth, the proof of geometrization by Ricci flow) is not covered; D-DG carries Ricci flow. The field rungs differ from the skeleton's list in one respect: the "hyperbolic three-manifolds after geometrization" topic is placed in D-GR as R-GR-02 and contact topology is joined to Floer theory in R-GT-04 because the two meet in the invariants. S07 was added. Not verified: the Annals publication status of Brittenham-Hermiller, the exact statements in the Bamler-Kleiner abstracts, and whether 2601.05425 is an ICM proceedings paper. Journal references were mostly not listed on arXiv pages and are omitted.
