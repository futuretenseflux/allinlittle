---
id: D-AC
title: 'Commutative algebra'
arxiv: math.AC
msc: ['13']
ladder: [S16, R-AC-03, S03, R-AC-01, R-AC-02, R-AC-04, F1, F2]
optional: [S05, S04, S01]
hours: 190
as_of: '2026-12'
---
# D-AC Commutative algebra

## Scope
Commutative algebra studies commutative rings, their ideals and their modules. Its questions come from three sources: geometry (a ring is the ring of functions on a possibly singular space, so ring-theoretic properties measure singularities), arithmetic (rings such as $\mathbb{Z}_p[[x]]$ mix characteristic $0$ and characteristic $p$), and computation and combinatorics (free resolutions, Hilbert functions, Grobner bases, monomial ideals). Main subfields today: homological methods (depth, Cohen-Macaulay and Gorenstein rings, the homological conjectures); characteristic-$p$ methods (Frobenius, tight closure, F-singularities) and their mixed-characteristic analogues via perfectoid rings; combinatorial commutative algebra and the theory of syzygies; local cohomology and D-modules; and multiplier ideals and singularities of pairs. Neighboring destinations are D-AG (the geometric twin), D-NTA (perfectoid methods from the arithmetic side), D-CO (face rings, matroids) and D-RA (noncommutative rings).

## The ladder
Trunk prerequisites: T10.03 and T10.04 (rings as spaces, integrality, dimension, local rings), T05.04 to T05.07 (rings and modules), T07.11 (homological algebra), T10.12 (schemes at L2). The skeleton lists S05 as a light addition for this field. I have made it optional, because S05 requires S04 and S01 and so would add about 66 hours to a short ladder; the rungs below need only affine cohomology (local cohomology, in S16) and S03.

1. S16 Commutative algebra II: homological methods (20 h): depth, Koszul complex, Cohen-Macaulay and Gorenstein rings, canonical modules, local cohomology, Hilbert functions; the base of the field.
2. R-AC-03 Combinatorial commutative algebra and free resolutions (20 h): monomial ideals, Stanley-Reisner rings, Hochster's formula, Boij-Soderberg theory, Stillman's conjecture. Placed early because it is computational and builds fluency with resolutions.
3. S03 Schemes I (24 h): schemes and coherent sheaves, blow-ups and fibers; needed for singularities and for R-AC-04.
4. R-AC-01 Frobenius, tight closure and F-singularities (22 h): the characteristic-$p$ toolkit.
5. R-AC-02 Homological conjectures and perfectoid methods (24 h): the direct summand conjecture and big Cohen-Macaulay algebras.
6. R-AC-04 Local cohomology, D-modules and multiplier ideals (22 h): the characteristic-$0$ twin of test ideals.
7. F1 Frontier map (20 h). 8. F2 Apprenticeship (40 h or more).

Total about 190 hours, shorter than most fields because the shared machinery is lighter. A reader who wants geometric singularity theory should add S04, S05 and S01 (optional) and read D-AG's R-AG-04.

## Frontier seed
Every item below was checked against its arXiv abstract page or journal page in December 2026 unless marked.

### Landmark results
- **Direct summand conjecture.** Andre proved that a regular local ring is a direct summand of every module-finite extension in mixed characteristic, using perfectoid methods (arXiv:1609.00345; Publ. Math. IHES 127 (2018) `[from memory]`).
- **Big Cohen-Macaulay algebras and extended plus closure.** Heitmann and Ma showed that the extended plus closure has the colon-capturing property in complete local rings with F-finite residue field, and recovered the direct summand conjecture and Briancon-Skoda in mixed characteristic (arXiv:1708.05761).
- **Absolute integral closure.** Bhatt proved that modulo any power of $p$ the absolute integral closure of an excellent Noetherian domain is Cohen-Macaulay, and obtained Kodaira-type vanishing up to finite covers in mixed characteristic (arXiv:2008.08070).
- **Singularities in mixed characteristic.** Ma and Schwede defined mixed-characteristic versions of rational, F-rational, log terminal and F-regular singularities, with multiplier and test ideals, from perfectoid big Cohen-Macaulay algebras (arXiv:1806.09567). Bhatt, Ma, Patakfalvi, Schwede, Tucker, Waldron and Witaszek introduced perfectoid purity, a mixed-characteristic analog of F-purity (arXiv:2409.17965).
- **Stillman's conjecture.** Ananyan and Hochster proved that projective dimension is bounded independent of the number of variables (arXiv:1610.09268); Erman, Sam and Snowden gave two further proofs using big polynomial rings (arXiv:1801.09852; Inventiones 2019 per the DOI).
- **Betti tables.** Eisenbud and Schreyer proved the Boij-Soderberg conjectures on the cone of Betti tables and characterized cohomology tables of vector bundles on projective space (arXiv:0712.1843).
- **Regularity.** McCullough and Peeva disproved the Eisenbud-Goto regularity conjecture: the regularity of prime ideals is not bounded by a polynomial in the degree (J. Amer. Math. Soc. 31 (2018), 473 to 496).
- **The $g$-conjecture.** Adiprasito proved the $g$-conjecture for spheres and McMullen's characterization of face numbers of simplicial rational homology spheres, by a Lefschetz property for face rings (arXiv:1812.10454).
- **Thickenings.** Bhatt, Blickle, Lyubeznik, Singh and Zhang proved stabilization of the cohomology of thickenings of local complete intersections in characteristic $0$ and Kodaira vanishing for them (arXiv:1605.09492).
- **Test ideals and multiplier ideals.** Hara and Yoshida (arXiv:math/0211008) introduced the comparison between test ideals and multiplier ideals under reduction to large characteristic; this is the older result against which the mixed-characteristic work is read.

### Active programs and open problems
- Serre's positivity conjecture on intersection multiplicities `[from memory]`, and the existence of canonical, functorial big Cohen-Macaulay algebras.
- Deformation of perfectoid purity and F-purity: the paper of Baily, Dovgodko, Simpson and Westbrook ties it to Cohen-Macaulayness of absolute integral closures of non-excellent rings (arXiv:2504.02966).
- Perfectoid ring theory itself: Kinouchi and Shimomoto study tilts through Galois cohomology (arXiv:2505.01922).
- The full mixed-characteristic dictionary: comparison of perfectoid test ideals with multiplier ideals and the connection to the minimal model program (R-AG-04).
- Containments of symbolic powers and ordinary powers beyond the Ein-Lazarsfeld-Smith bound `[from memory]`.
- Explicit bounds in Stillman's theorem: the proofs give existence, not usable bounds `[from memory]`.
- Hilbert-Kunz multiplicity and F-signature questions in F-singularity theory (Ma-Polstra's book is the guide).

### On-ramps
- Ma and Polstra, F-Singularities: A Commutative Algebra Approach (book draft, www.math.purdue.edu/~ma326/F-singularitiesBook.pdf; 13 chapters, from Kunz's theorem to big Cohen-Macaulay algebras).
- Schwede and Tucker, A survey of test ideals (arXiv:1104.2000).
- Miller and Sturmfels, Combinatorial Commutative Algebra (GTM 227); Eisenbud, The Geometry of Syzygies (GTM 229); Bruns and Herzog, Cohen-Macaulay Rings.
- Twenty-Four Hours of Local Cohomology (GSM 87, AMS, 2007); Lazarsfeld, Positivity II (multiplier ideals).
- Scholze, Perfectoid spaces (Publ. IHES 116 (2012)) and Bhatt's expository accounts (check at build time).

### Where the field talks
arXiv math.AC (and math.AG for singularities); journals J. Algebra, Trans. AMS, Math. Annalen, Advances, Inventiones, Algebra and Number Theory, J. Commutative Algebra; the Macaulay2 and Singular communities (software workshops); MSRI/SLMath special years on commutative algebra; the regular "Commutative Algebra and its connections to Geometry" type conferences `[unverified names]`; problem lists inside Ma-Polstra and in the Huneke and Hochster survey papers.

## F1 Frontier map: instructions for this field
Search the last 24 months of math.AC and the commutative-algebra cross-lists of math.AG and math.NT. Check each seed item for corrections or follow-ups, in particular whether the arXiv-only papers above have appeared in journals. Cover: (1) big Cohen-Macaulay algebras, perfectoid and prismatic methods, and what remains of the homological conjectures; (2) F-singularities and their mixed-characteristic analogues (perfectoid purity, deformation, adjunction); (3) syzygies: Stillman-type results, Boij-Soderberg theory, regularity, Koszul and Green-Lazarsfeld type conjectures (check the current state); (4) the face-ring and Lefschetz methods behind the $g$-conjecture; (5) local cohomology, D-modules and Lyubeznik numbers; (6) multiplier ideals, symbolic powers and their uniform containment; (7) computation: Grobner and resolution algorithms, and machine-assisted exploration. Tie each thread to R-AC-01 to R-AC-04 and say where it exceeds the ladder (prismatic cohomology, the proof of Stillman's conjecture in detail).

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
- Hara and Yoshida, A generalization of tight closure and multiplier ideals (arXiv:math/0211008; Trans. AMS 355 (2003)). Reproduce the comparison for a diagonal hypersurface and the Briancon-Skoda type theorem.
- Erman, Sam and Snowden, Big polynomial rings and Stillman's conjecture (arXiv:1801.09852). Reproduce the argument for quadrics, then the reduction of Stillman's conjecture to Noetherianity of an inverse limit.
- McCullough and Peeva, Counterexamples to the Eisenbud-Goto regularity conjecture (J. Amer. Math. Soc. 31 (2018)). Reproduce one explicit computation of regularity and projective dimension for the construction.
- Heitmann and Ma, Extended plus closure in complete local rings (arXiv:1708.05761). A stretch paper: reproduce the reduction to complete regular local rings and the role of André's lemma.

Starter exercises (status in brackets, to be checked by the builder):
- Compute F-pure thresholds of $x^a+y^b$ modulo several primes and describe the dependence on $p$ modulo $\operatorname{lcm}(a,b)$ (known for many cases `[from memory]`; a systematic table is a good exercise).
- Compare Betti tables of a generic ideal with those of its initial ideals under several term orders over small examples, and record where the Betti numbers jump (known in principle; examples are the point).
- For small triangulated manifolds, tabulate Cohen-Macaulayness of the face ring over $\mathbb{Q}$ and $\mathbb{F}_2$ (known).
- Search by computer for monomial ideals with $I^{(3)}\not\subseteq I^2$ and describe the smallest examples (partly known `[unverified]`).
- Compute Lyubeznik numbers of Stanley-Reisner rings of small complexes (known formulas exist; extension to other classes is research-adjacent).

## Honest notes
A 190 hour ladder reaches the statements and ideas of the field's current main results but not their proofs: André's and Bhatt's theorems rest on perfectoid and prismatic technology that this ladder only treats at L2 and L1, and the proofs of Stillman's conjecture and the $g$-conjecture are L1 here. I changed the skeleton's field-rung order, placing combinatorial commutative algebra before the characteristic-$p$ rung to give the reader fluent computation first, and made S05 optional for the reason given above. Not verified: journal references marked `[from memory]`, the existence and names of recurring conferences, the status of Serre's positivity conjecture, and the Harbourne-type symbolic power examples. I did not open Hochster's survey, Scholze's perfectoid paper, or Bhatt's expository account.
