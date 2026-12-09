---
id: R-GT-02
title: 'Knot and link homologies, concordance and algorithms'
kind: field
hours: 22
requires: [S18, T07.11]
destinations: [D-GT]
moves_used: [OBSTRUCT, ENCODE, DEFORM, COMPUTE, TRANSLATE, DUALIZE]
cast: [figure-eight, three-sphere, circle]
sources: ['Bar-Natan, On Khovanov''s categorification of the Jones polynomial, Algebraic and Geometric Topology 2 (2002)', 'Rasmussen, Khovanov homology and the slice genus, Inventiones Mathematicae 182 (2010)', 'Ozsvath, Stipsicz and Szabo, Grid Homology for Knots and Links, AMS Mathematical Surveys and Monographs 208, 2015', 'Piccirillo, The Conway knot is not slice, arXiv:1808.02923', 'Kronheimer and Mrowka, Khovanov homology is an unknot-detector, arXiv:1005.4346', 'Manolescu, From knots to four-manifolds, arXiv:2601.05425']
---
# R-GT-02 Knot and link homologies, concordance and algorithms

## Purpose
The reader learns to compute Khovanov homology of small knots by hand, to extract from it the Rasmussen invariant, to read the definition and main properties of knot Floer homology, and to use both as obstructions to a knot bounding a disc or surface in the 4-ball. This opens the knot-theory half of current geometric topology.

## Reader arrives knowing
- Knot diagrams, Reidemeister moves, Seifert surfaces and genus, the Alexander and Jones polynomials by skein relations (S18).
- Chain complexes, homology, long exact sequences, mapping cones (T07.10, T07.11).
- The complement of a knot, Dehn surgery (S18).
- Knot group of the trefoil (T07.08, `figure-eight`).

## Narrative arc
- Hook: the Jones polynomial is a Laurent polynomial; Khovanov showed it is the shadow of a homology theory, and the homology is strictly stronger.
- Turn: a deformation of the differential (Lee, Rasmussen) turns the homology into a bound for the minimal genus of a surface in the 4-ball, and gives a proof of the Milnor conjecture on torus knots without gauge theory.
- Payoff: Piccirillo showed the Conway knot, which had resisted all classical obstructions since 1970, is not slice, by one trick of replacing a knot with another having the same trace and then applying Rasmussen's invariant.
- Cliffhanger: Khovanov homology detects the unknot; does the Jones polynomial?

## Beats
1. [MOVE:ENCODE] The cube of resolutions of a diagram and Bar-Natan's formalism; Khovanov homology as homology of a chain complex of graded vector spaces, with the Jones polynomial as graded Euler characteristic. Kernel: invariance under each Reidemeister move is a chain homotopy equivalence that cancels a contractible summand. Prove invariance under one move (L3), cite the others (L2).
2. [MOVE:COMPUTE] Computation: unknot, Hopf link, trefoil and its mirror, figure-eight knot (cast `figure-eight`); the skein exact triangle (L2); behavior under mirror image through duality (MOVE:DUALIZE). Use a program for 8-crossing knots; understand why programs are needed.
3. [MOVE:DEFORM] Lee's deformation, the spectral sequence, and the Rasmussen invariant $s$. Kernel: a cobordism between knots induces a filtered map that is an isomorphism on the deformed homology, so $|s(K)|\le 2g_4(K)$. The Milnor conjecture for $T_{p,q}$ as an application (L3).
4. [NEW] Concordance: slice and ribbon knots, the concordance group, classical obstructions (Fox-Milnor, signatures), and the knot trace trick. Piccirillo's argument for the Conway knot (L2): find a second knot with the same 0-trace, show it has $s\ne0$.
5. [NEW] Knot Floer homology (L2): Heegaard diagrams for knots as pairs of Lagrangian tori in a symmetric product; the combinatorial version by grid diagrams, built and computed for the trefoil; the Alexander polynomial as Euler characteristic; detection of genus, and of fiberedness; the concordance invariant $\tau$ (statements). Kernel: a grid diagram turns holomorphic discs into empty rectangles.
6. [MOVE:TRANSLATE] Relations between theories (L1): the spectral sequence from reduced Khovanov homology of a link to the Floer homology of the branched double cover; Kronheimer-Mrowka's instanton version giving detection of the unknot; stable-homotopy refinements; the skein lasagna module of Morrison-Walker-Wedrich and its use by Ren and Willis for four-manifolds.
7. [NEW] Algorithms and complexity (L2): unknot recognition is in NP; Lackenby's polynomial bound on Reidemeister moves between an unknot diagram and the trivial one; normal surfaces and Haken's algorithm as background; why knot homologies are exponential in crossings, and Bar-Natan's local algorithm.

## Problems
**P1** [wield · compute · tags: COMPUTE] @beat-2 — Compute the Khovanov homology of the right-handed trefoil from the cube of resolutions, and recover its Jones polynomial. *Why:* the first full computation, done once by hand.
**P2** [forge · prove · tags: OBSTRUCT, ENCODE] @beat-1 — Prove invariance of the Khovanov complex under the first Reidemeister move. *Why:* shows the mechanism behind every invariance proof.
**P3** [wield · prove · tags: OBSTRUCT] @beat-3 — Using $|s|\le 2g_4$, show $g_4(T_{2,2k+1})=k$. *Why:* the simplest case of the Milnor conjecture, using no gauge theory.
**P4** [probe · counterexample · tags: OBSTRUCT] @beat-4 — Using that the Conway knot has Alexander polynomial $1$ and signature $0$, explain why the Fox-Milnor condition and the signature give no obstruction to its being slice. *Why:* explains why a new invariant was needed.
**P5** [forge · compute · tags: COMPUTE, ENCODE] @beat-5 — Write a grid diagram for the trefoil and enumerate empty rectangles to compute the hat version of knot Floer homology. *Why:* makes the Floer package computable.
**P6** [connect · explain · tags: DUALIZE] @beat-6 — Explain why the Euler characteristics of both Khovanov homology and knot Floer homology are polynomials known from S18, and why neither theory is determined by its Euler characteristic. *Why:* the common pattern of categorification.
**P7** [probe · conjecture · tags: DEFORM] @beat-3 — Find a pair of knots that Rasmussen's $s$ does not separate but Khovanov homology does, using a computer. *Why:* calibrates what each layer of the theory sees.

## Leaves the reader with
- Terms: Khovanov homology, Bar-Natan complex, Lee homology, Rasmussen invariant, slice genus, concordance, knot trace, knot Floer homology, grid diagram, $\tau$.
- Results: Khovanov homology categorifies the Jones polynomial; $|s|\le2g_4$; Milnor conjecture for torus knots; the Conway knot is not slice (with proof idea); Khovanov homology detects the unknot (statement).

## Removal test
D-GT loses all knot-homology literature and concordance; the F2 candidates on slice obstructions and exotic phenomena become unreadable.

## Builder notes
Follow Bar-Natan for beats 1 and 2, Rasmussen for 3, Ozsvath-Stipsicz-Szabo for 5. Beat 6 is a map, no proofs. Verify the current state of the unknot-detection question for the Jones polynomial and of the complexity statements in beat 7 at build time.
