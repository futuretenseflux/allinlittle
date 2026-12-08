---
id: D-GR
title: 'Group theory'
arxiv: math.GR
msc: ['20', '57M07', '22E40']
ladder: [R-GR-01, S19, R-GR-02, S10, R-GR-03, R-GR-04, F1, F2]
optional: [S18, S31, S25]
hours: 194
as_of: '2026-12'
---
# D-GR Group theory

## Scope
Group theory studies symmetry in the abstract. The field splits by the size of the groups. Finite groups: structure through Sylow and local analysis, characters and blocks, the classification of finite simple groups and the many results that use it. Infinite groups seen geometrically: groups acting on spaces (trees, hyperbolic spaces, cube complexes, symmetric spaces), where one asks which algebraic properties follow from geometry. Lattices in Lie groups and arithmetic groups, where algebra, number theory and dynamics meet. Infinite groups seen asymptotically or profinitely: growth, approximate subgroups, finite quotients, $L^2$-invariants, decision problems.

Neighboring destinations are D-GT (hyperbolic 3-manifolds are where most geometric group theory started), D-RT (representations, which this ladder meets through characters and blocks), D-DS (rigidity and homogeneous dynamics), D-CO (expanders, approximate groups, Cayley graphs), D-NTA (arithmetic groups, congruence subgroups) and D-OA (group von Neumann algebras).

## The ladder
Trunk prerequisites for a reader skipping ahead: T05.01 to T05.03, T05.10, T07.08, T08.04, T10.06.

1. R-GR-01 Finite groups: characters, local analysis and fusion (24 h): the toolkit and the shape of the classification, fusion systems, and the McKay and Brauer conjectures.
2. S19 Geometric group theory (20 h): quasi-isometry, hyperbolic groups, trees, amenability.
3. R-GR-02 Cube complexes, hyperbolic groups and the virtual Haken theorem (22 h): small cancellation, cubulation, special cube complexes, Agol and Wise.
4. S10 Algebraic groups (22 h): arithmetic groups and groups of Lie type are defined here.
5. R-GR-03 Lattices, rigidity and arithmetic groups (24 h): lattices, Margulis, property (T), congruence subgroup property, the Zimmer program.
6. R-GR-04 Growth, approximate groups and profinite methods (22 h): Gromov, Grigorchuk, Breuillard-Green-Tao, profinite rigidity, $L^2$-invariants.
7. F1 Frontier map (20 h) and F2 Apprenticeship (40 h).

Optional: S18 (3-manifolds and hyperbolic geometry, for context on cubulation), S31 (ergodic theory and homogeneous dynamics, for the Zimmer program), S25 (operator algebras, for $L^2$-invariants). R-GT-01 (mapping class groups) is a useful side branch.

## Frontier seed
Every item was checked against an opened page unless marked.

### Landmark results
- **Virtual Haken and virtual fibering.** Agol, with Groves and Manning, 2012, arXiv:1204.2810, using Wise's quasiconvex hierarchy (Wise, The Structure of Groups with a Quasiconvex Hierarchy, Annals of Mathematics Studies 209, Princeton 2021).
- **Zimmer's conjecture.** Actions of $SL_m(\mathbb{Z})$ on compact manifolds of small dimension have finite image: Brown, Fisher and Hurtado, 2016, arXiv:1608.04995; extended to many non-uniform lattices, arXiv:2105.14541 (2021). Survey: Fisher, arXiv:1711.07089.
- **Structure of approximate groups.** Breuillard, Green and Tao, 2011, arXiv:1110.5008, following Helfgott's product theorem for $SL_2(\mathbb{F}_p)$ (arXiv:math/0509024, Annals 2008).
- **Absolute profinite rigidity.** Bridson, McReynolds, Reid and Spitler, 2018, arXiv:1811.04394: certain Kleinian groups, including the fundamental group of the Weeks manifold, are determined among finitely generated residually finite groups by their finite quotients.
- **Property (T) for automorphism groups of free groups.** Kaluba, Kielak and Nowak, 2018, arXiv:1812.03456 (computer-assisted; the case $n\ge5$, with $n=5$ first done earlier by Kaluba, Nowak and Ozawa [from memory]).
- **Virtual fibering and $L^2$-invariants.** Kielak, 2018, arXiv:1809.09386: a finitely generated residually finite rationally solvable group is virtually fibered exactly when its first $L^2$-Betti number vanishes. Jaikin-Zapirain and Lopez-Alvarez, 2018, arXiv:1810.12135: the strong Atiyah and Luck approximation conjectures for one-relator groups.
- **Kaplansky for 3-manifold groups.** Fisher and Sanchez-Peralta, 2023, arXiv:2303.08165: the zero divisor conjecture for finitely generated torsion-free 3-manifold groups.
- **Brauer's height zero conjecture.** Malle, Navarro, Schaeffer Fry and Tiep, 2022, arXiv:2209.04736, complete the open implication for odd primes (Annals 2024).
- **The McKay conjecture.** Cabanes and Spath, 2024, arXiv:2410.20392 (Annals 2026): for any prime, a finite group and the normalizer of its Sylow subgroup have the same number of characters of degree prime to that prime; the proof builds on a reduction to simple groups and uses the classification.
- **Fusion systems.** Standard references: Aschbacher, Kessar and Oliver, Fusion Systems in Algebra and Topology, Cambridge 2011; Craven, The Theory of Fusion Systems, Cambridge 2011 (reviewed together by Linckelmann, Bulletin AMS 50 (2013), pp. 523 to 526).

### Active programs and open problems
Stated as open from standard surveys; F1 rechecks.
- Are all hyperbolic groups residually finite? Does every one-ended hyperbolic group contain a surface subgroup (Gromov's question)?
- The Zimmer program beyond $SL_n(\mathbb{Z})$: all higher-rank lattices, other regularity classes, and Zimmer's cocycle superrigidity conjectures.
- The full Kaplansky zero divisor conjecture and the Atiyah conjecture for broader classes.
- The Alperin weight conjecture and the finishing of the height zero conjecture for $p=2$ [status unverified].
- Classification of fusion systems and exotic fusion systems; the status of the classification of finite simple groups (second-generation proof; Solomon's afterword, Bulletin AMS 55 (2018), pp. 453 to 457, tracks it).
- Profinite rigidity: which 3-manifold and Kleinian groups are determined by finite quotients (survey: Reid, ICM 2018).
- Property (T) and expansion for groups of automorphisms (Out($F_n$), mapping class groups) without computer assistance.
- Burnside-type problems, amenability of Thompson's group $F$ [open, not rechecked].

### On-ramps
- Isaacs, Finite Group Theory, AMS 2008; Navarro, Character Theory and the McKay Conjecture, Cambridge 2018.
- Bridson and Haefliger, Metric Spaces of Non-Positive Curvature, Springer 1999; Clay and Mann (eds.), Office Hours with a Geometric Group Theorist, Princeton 2017.
- Witte Morris, Introduction to Arithmetic Groups; Bekka, de la Harpe and Valette, Kazhdan's Property (T), Cambridge 2008.
- Caprace, Finite and infinite quotients of discrete and indiscrete groups, arXiv:1709.05949.
- Tao, Hilbert's Fifth Problem and Related Topics, AMS 2014.

### Where the field talks
arXiv math.GR (cross-lists math.GT, math.RT, math.DS); journals Groups, Geometry and Dynamics, Geometry and Topology, Journal of Algebra, Inventiones; Oberwolfach meetings; Groups St Andrews; the Banff and MSRI geometric group theory programs; the Kourovka Notebook of open problems in group theory.

## F1 Frontier map: instructions for this field
Refresh the 24-month math.GR listing and cross-lists. Threads to cover: (1) cubulation and virtual properties beyond hyperbolic 3-manifolds, one-relator groups, and Gromov's questions; (2) finite group theory after the McKay and height zero theorems: remaining conjectures (Alperin, Dade, Eaton-Moreto) and reduction techniques; (3) the Zimmer program and rigidity for lattices; (4) approximate groups and expansion; (5) profinite rigidity and finite-quotient questions; (6) $L^2$-invariants and zero-divisor, Atiyah and Kaplansky conjectures; (7) Aut($F_n$), mapping class groups and property (T). Open every cited paper; confirm journal publication or corrections; check the classification of finite simple groups status.

## F2 Apprenticeship: candidate papers and starter questions
Candidates (to be refreshed):
1. Kaluba, Kielak, Nowak (arXiv:1812.03456): reproduce the Ozawa-style sum-of-squares criterion for property (T) on $SL_3(\mathbb{Z})$ by computer.
2. Kielak (arXiv:1809.09386): reproduce the argument for virtual fibering in a case, such as a free-by-cyclic group.
3. Helfgott's SL2 growth paper (arXiv:math/0509024): reproduce the key product estimate for $SL_2(\mathbb{F}_p)$ with $p$ small by computer.
4. Bridson-McReynolds-Reid-Spitler (arXiv:1811.04394): reproduce the group-theoretic part for one example. Long; for readers with S18.

Starter exercises:
- Compute the growth series of a small right-angled Artin group and test conjectures about the ratio of the exponential rate to the rank.
- Compute character degrees of odd degree for small simple groups and test McKay's counts by computer (known; training).
- Determine which saturated fusion systems on small $p$-groups are exotic, using tables in the literature; extend a table by one case if possible. May be done; search first.
- Study approximate subgroups of $SL_2(\mathbb{F}_p)$ by computer and find the exact threshold at which Helfgott-type expansion starts for small $p$. Probably known.
- Pose and test a version of Gromov's surface-subgroup question for a family of one-relator hyperbolic groups.

## Honest notes
The ladder reaches the language of the main subfields but not the proofs of Margulis superrigidity, of Agol's theorem or of the classification of finite simple groups; those are stated and used. Not covered: infinite permutation groups and model theory of groups (D-LO), Lie-algebra structure theory beyond S10, combinatorial group theory of automorphisms of free products (Out($F_n$) outer space beyond a mention), and group cohomology in depth (S13). The skeleton listed S19, S18 (optional), S10, S31 (optional), S25 (light); here S18 stays optional, S25 and S31 move to optional, and the rungs differ from the skeleton in naming the finite-group rung first and merging cube complexes with hyperbolic groups; mapping class groups sit in D-GT's R-GT-01. Not verified: the status of Brauer's height zero conjecture at $p=2$ and the Alperin conjecture, the authorship of the $n=5$ case for Aut($F_n$) property (T), and the open-problem list, which is from standard surveys and was not rechecked line by line. Journal references appear only where a source page gave them.
