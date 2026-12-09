---
id: D-GN
title: 'General topology'
arxiv: math.GN
msc: ['54', '22A', '37B']
ladder: [R-LO-02, R-GN-01, R-GN-02, R-GN-03, F1, F2]
optional: [S31, S19]
hours: 150
as_of: '2026-12'
---
# D-GN General topology

## Scope
General topology studies the shapes that survive when only "nearness" is kept. Modern research divides into three living streams. Set-theoretic topology asks which spaces exist, and finds that the answer depends on the axioms: cardinal invariants, Souslin lines, S and L spaces, Efimov spaces, the Cech-Stone remainder of the integers. Continuum theory and dimension theory study compact connected metric spaces and their maps: the pseudo-arc, solenoids, inverse limits, dimension of wild spaces. Topological groups and topological dynamics study groups of symmetries with a topology, from Hilbert's fifth problem to automorphism groups of countable structures and their universal flows.

Neighbors: logic (D-LO, which supplies forcing and descriptive set theory), dynamical systems (D-DS, for dynamics on continua), group theory (D-GR) and geometric topology (D-GT, where wild embeddings and shape live), operator algebras (D-OA, for amenability) and functional analysis (D-FA).

The ladder uses no shared rungs; its set-theory rung is R-LO-02, shared with D-LO. A reader who skipped parts of the trunk needs T07.07 (topological spaces), T07.08 (the fundamental group), T04.03, T08.04 (Lie groups), T09.10 (dynamics) and T12.03 (set theory).

## The ladder
1. **R-LO-02 Forcing and independence** (24 h). Why: every independence result in set-theoretic topology uses it. Needs T12.03. The rest of D-LO is not needed.
2. **R-GN-01 Set-theoretic topology and cardinal invariants** (22 h). Why: cardinal functions, $\beta\mathbb{N}$, S and L spaces, forcing axioms in topology, Efimov's problem. Needs T07.07, R-LO-02.
3. **R-GN-02 Continua and dimension theory** (22 h). Why: inverse limits, the pseudo-arc, classification of homogeneous plane continua, dimension theory. Needs T07.07, T07.08. This rung is independent of R-LO-02 and R-GN-01, so a reader aiming at continua only can skip the first two.
4. **R-GN-03 Topological groups and topological dynamics** (24 h). Why: Polish groups, Ellis semigroups, universal minimal flows, the Ramsey-dynamics correspondence. Needs T08.04, T09.10, R-GN-01.
5. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: S31 (ergodic theory and homogeneous dynamics) deepens the dynamics side; S19 (geometric group theory) places Polish groups next to discrete ones.

## Frontier seed
Everything below was opened on 2026-12 unless marked [unverified] or [from memory].

### Landmark results
- **Homogeneous plane continua.** Hoehn and Oversteegen: every non-degenerate homogeneous plane continuum is a circle, a pseudo-arc or a circle of pseudo-arcs; the key is that the pseudo-arc is exactly the hereditarily indecomposable continuum of span zero (arXiv:1409.6324; Acta Mathematica 2016 [journal details unverified]). Companion: the arc and the pseudo-arc are the only hereditarily equivalent plane continua (arXiv:1812.08846).
- **Homogeneity beyond the plane.** Boronski, Prier, Smith and Sturm show continuously homogeneous hereditarily indecomposable continua are tree-like, partially answering a question of Lewis (arXiv:2606.25563, June 2026).
- **Plane embeddings of arc-like continua.** Ammerlaan, Anusic and Hoehn answer the 1972 Nadler-Quinn question: in any arc-like continuum, every point is accessible in some plane embedding (arXiv:2407.09677).
- **The Barge entropy conjecture.** Boronski, Cinc and Oprocha prove that every value in $[0,\infty]$ occurs as the entropy of a pseudo-arc homeomorphism (arXiv:2105.11133).
- **Fixed points.** Minc constructed a hereditarily indecomposable tree-like continuum without the fixed point property, answering Knaster and Bellamy (arXiv:math/9806092).
- **An L space in ZFC.** Moore: a non-separable hereditarily Lindelof regular space exists (J. Amer. Math. Soc. 19 (2006); arXiv:math/0501524).
- **Moore-Mrowka and CH.** Dow and Eisworth: CH is consistent with every compact Hausdorff space of countable tightness being sequential (arXiv:1409.0579).
- **Efimov spaces.** Dow: consistently a compact space with character below the splitting number contains no nontrivial convergent sequence, so is an Efimov space (arXiv:2012.02758).
- **Dynamics and Ramsey theory.** Kechris, Pestov and Todorcevic connected extreme amenability of automorphism groups with the Ramsey property (arXiv:math/0305241; Geom. Funct. Anal. 2005). Ben Yaacov, Melleray and Tsankov: a metrizable universal minimal flow of a Polish group has a comeagre orbit (arXiv:1602.01068). Balko, Chodounsky, Dobrinen, Hubicka, Konecny, Vena and Zucker: exact big Ramsey degrees for finitely constrained binary free amalgamation classes (arXiv:2110.08409). Survey of Nesetril's program: Hubicka and Konecny (arXiv:2501.17293).
- **Hilbert-Smith.** Pardon: every locally compact group acting faithfully on a connected 3-manifold is a Lie group (arXiv:1112.2324; J. Amer. Math. Soc. 26 (2013)).

### Active programs and open problems
- Efimov's problem in ZFC: does every infinite compact Hausdorff space contain a nontrivial convergent sequence or a copy of $\beta\mathbb{N}$? [from memory].
- Whether every non-separating plane continuum has the fixed point property [from memory]; see the continuum theory problems collected by Pearl (arXiv:math/0312456).
- Lewis's question on whether continuously homogeneous continua of this type are homogeneous; partly answered by the 2026 paper above.
- The Hilbert-Smith conjecture in dimension at least 4 [from memory].
- Nesetril's classification of Ramsey classes, and which Polish groups have metrizable universal minimal flows (Hubicka-Konecny survey).
- Cohomological dimension: Dranishnikov's 1988 answer to Alexandroff's problem and its descendants [unverified here].
- The extensive problem lists in Pearl's *Problems from Topology Proceedings* (arXiv:math/0312456), updated with solution status.

### On-ramps
Engelking, *General Topology* (Heldermann 1989); Juhasz, *Cardinal Functions in Topology: Ten Years Later* (1980); Todorcevic, *Partition Problems in Topology* (AMS 1989); Nadler, *Continuum Theory* (Dekker 1992); Hurewicz and Wallman, *Dimension Theory* (Princeton 1941); Engelking, *Theory of Dimensions, Finite and Infinite* (Heldermann 1995); Kechris, *Classical Descriptive Set Theory* (Springer 1995); Pestov, *Dynamics of Infinite-dimensional Groups* (AMS 2006); Arhangelskii and Tkachenko, *Topological Groups and Related Structures* (2008); Tao, *Hilbert's Fifth Problem and Related Topics* (AMS 2014).

### Where the field talks
arXiv math.GN with cross-lists to math.LO, math.DS and math.GT; journals *Topology and its Applications*, *Topology Proceedings*, *Fundamenta Mathematicae*, *Houston Journal of Mathematics*; recurring meetings: Toposym in Prague, the Spring Topology and Dynamics Conference in the United States, the SETTOP conferences on set theory and general topology, and the Summer Conference on Topology and Its Applications [meeting series from memory]. Problems: Pearl's compilation; the continuum theory problem pages.

## F1 Frontier map: instructions for this field
Search arXiv math.GN for the last 24 months, with cross-lists to math.LO and math.DS. Check each seed item. Pay special attention to: Efimov's problem and the Cech-Stone remainder (search authors Dow and Hart), the continuum theory threads (Hoehn, Oversteegen, Boronski, Anusic), the Ramsey-dynamics literature (Zucker, Dobrinen, Hubicka and coauthors), and any recent progress on the Hilbert-Smith conjecture. Select six to ten threads covering all three streams. Open every paper. Tie each technique to a rung or say it lies beyond (for example, the proof of Moore's theorem uses oscillations of coherent sequences, which R-GN-01 only states). Date the unit.

## F2 Apprenticeship: candidate papers and starter questions
Candidates, refresh at build time:
- Hoehn and Oversteegen, *A complete classification of hereditarily equivalent plane continua* (arXiv:1812.08846): short; reproduce the main step from R-GN-02's tools.
- Kechris, Pestov and Todorcevic (arXiv:math/0305241): reproduce the equivalence of extreme amenability and the Ramsey property for one concrete class, and recompute the universal minimal flow of $S_\infty$.
- Moore, *A solution to the L space problem* (arXiv:math/0501524): an ambitious choice; reproduce the coherent-sequence lemma and as much of the construction as possible.
- Ben Yaacov, Melleray and Tsankov (arXiv:1602.01068): reproduce the comeagre orbit theorem for an example, using R-GN-03.

Starter questions (search before claiming novelty):
- For the class of finite linear orders with a unary predicate, decide whether the automorphism group of the Fraisse limit is extremely amenable and compute its universal minimal flow. Known type of exercise.
- For inverse limits of $[0,1]$ under tent maps with slopes between 1 and 2, decide which are indecomposable. Partly known [from memory: work of Barge and Martin]; check the literature.
- Compute the cardinal functions of the double arrow space and the Alexandroff duplicate of $2^{\omega}$, and place each in the S-and-L space picture. Computation.
- Which of the examples of R-GN-01 are Efimov spaces in a model of your choosing? Possibly open; start with the cited papers.

## Honest notes
- The ladder is 150 hours, below the 200 to 300 estimate, because it relies on the trunk's topology and set theory; it stops before the heavy forcing of Efimov-space and Dowker-space constructions, hyperspaces, shape theory, generalized metric spaces, the full theory of cardinal invariants (pcf theory), and asymptotic dimension. For asymptotic dimension, use D-GR's geometric group theory rung S19.
- Field rungs follow the skeleton's topics (set-theoretic topology, continua and dimension, topological groups and dynamics). Descriptive set theory proper is not in this ladder; R-GN-03 reintroduces the Polish-space facts it needs. Fraisse limits and Ramsey classes are not taught in the trunk; R-GN-03 includes a short introduction (a trunk gap noted in the batch notes).
- Not opened: the journal page for Hoehn-Oversteegen (only arXiv was read), the proofs of Moore's and Dow-Eisworth's results, and the status of Efimov's problem in ZFC and of the fixed point problem for plane continua; these rest on memory.
