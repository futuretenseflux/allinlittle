---
id: D-RT
title: 'Representation theory'
arxiv: math.RT
msc: ['17B', '20C', '20G', '22E', '16G']
ladder: [S01, S02, S09, S10, S36, R-RT-01, R-RT-02, R-RT-03, F1, F2]
optional: [S14, S15]
hours: 240
as_of: '2026-12'
---
# D-RT Representation theory

## Scope
Representation theory studies a symmetry object by letting it act linearly: a group, a Lie algebra, an algebra, a quiver. Its classical heart is the classification of simple representations and the computation of their characters and multiplicities. Since about 1980 the field has been driven by one discovery: the numbers one wants (multiplicities, dimensions, decomposition numbers) are dimensions of cohomology of geometric objects, usually flag varieties and their relatives, and the algebra of representations is a shadow of a categorical structure.

The main subfields, as this ladder sees them:
- Lie algebras and algebraic groups, in characteristic zero and in characteristic $p$: highest weights, category $\mathcal O$, tilting modules.
- Geometric representation theory: $D$-modules and perverse sheaves on flag varieties, Springer theory, the affine Grassmannian.
- Hecke algebras and their categorifications: Kazhdan-Lusztig theory, Soergel bimodules.
- Representations of real and $p$-adic reductive groups and automorphic representations, and the Langlands programs (arithmetic, geometric, and the Fargues-Scholze form).
- Quiver varieties, quantum groups and categorification (shared with D-QA and D-RA).

Neighbors: D-NTA and D-NTB (automorphic forms, Galois representations), D-AG (flag varieties, moduli), D-QA (quantum groups, tensor categories), D-RA (finite-dimensional algebras), D-MP (field theory), D-GR (finite groups).

## The ladder
The reader should have, from the trunk, T05.10 and T05.11 (representations of finite groups, semisimple algebras), T08.04 and T08.05 (Lie groups, root systems), T07.11 (homological algebra), T10.08 and T10.12 (varieties and schemes). Hours are planned reader time.
1. S01 Sheaf theory and cohomology (20 h): sheaves on flag varieties, local systems; needed for perverse sheaves.
2. S02 Spectral sequences and derived categories (22 h): the language of every later rung.
3. S09 Semisimple Lie algebras and compact Lie groups (24 h): Verma modules, highest weights, Weyl character formula.
4. S10 Algebraic groups (22 h): Borel subgroups, flag varieties, Bruhat decomposition, reductive groups and root data.
5. S36 Quivers, Hopf algebras and quantum groups (22 h): quiver representations, quantum $\mathfrak{sl}_2$, tensor categories.
6. R-RT-01 Category O, Hecke algebras and Soergel bimodules (22 h): Kazhdan-Lusztig polynomials from three sides, Soergel's conjecture, characteristic $p$.
7. R-RT-02 Flag varieties, D-modules and perverse sheaves (24 h): Beilinson-Bernstein, the geometric proof, Springer theory.
8. R-RT-03 The affine Grassmannian, geometric Satake and the Langlands programs (24 h): the dual group, the three forms of Langlands.
9. F1 Frontier map (20 h), F2 Apprenticeship (40 h).

Optional: S15 Automorphic forms and representations (26 h), for readers going to $p$-adic groups and number theory; S14 Etale cohomology (24 h), for $\ell$-adic sheaves in Langlands settings. Total with F1 and F2: about 240 hours.

## Frontier seed
### Landmark results
All identifiers below were opened on arXiv in December 2026 unless marked.
- **Hodge theory of Soergel bimodules.** Elias and Williamson prove Soergel's conjecture for every Coxeter group, giving positivity of Kazhdan-Lusztig polynomials by a Hodge-theoretic argument on bimodules. Ann. of Math. 180 (2014), arXiv:1212.0791.
- **Torsion explosion.** Williamson observes that numbers from Schubert calculus for $\mathrm{SL}_n$ appear in intersection forms controlling Soergel bimodules and parity sheaves, and that they grow exponentially. This gives many counterexamples to Lusztig's conjecture on simple modules in characteristic $p$, and to the James conjecture for symmetric groups. arXiv:1309.5055 (published in J. Amer. Math. Soc., 2017 [from memory]).
- **Tilting characters and the $p$-canonical basis.** Riche and Williamson conjecture that translation functors give an action of the diagrammatic Hecke category of the affine Weyl group on the principal block in characteristic $p$, which would give character formulas for simple and tilting modules via the $p$-canonical basis. They prove it for $\mathrm{GL}_n$ using 2-Kac-Moody actions. arXiv:1512.08296.
- **Noncommutative Springer resolution.** Bezrukavnikov and Mirkovic, with an appendix by Sommers, prove most of Lusztig's conjectures on canonical bases in equivariant $K$-theory of Springer fibers, check their consequences for Lie algebra representations in almost all characteristics $p$, and build a noncommutative resolution of the nilpotent cone. arXiv:1001.2562.
- **Singular support and geometric Langlands.** Arinkin and Gaitsgory formulate the categorical conjecture with nilpotent singular support. arXiv:1201.6343.
- **Geometric Langlands.** A series of five papers titled "Proof of the geometric Langlands conjecture" (2024) by Gaitsgory, Raskin and coauthors treats the conjecture in characteristic zero: I (Gaitsgory-Raskin) constructs the functor in one direction and shows that the de Rham and Betti, restricted and non-restricted, tempered and non-tempered forms are equivalent, arXiv:2405.03599; II arXiv:2405.03648, III arXiv:2409.07051, IV arXiv:2409.08670, V arXiv:2409.09856 complete the argument. I read only the abstract of II to V.
- **Local Langlands as geometry.** Fargues and Scholze develop the geometric Langlands program on the Fargues-Fontaine curve: $\ell$-adic sheaves on $\mathrm{Bun}_G$, a geometric Satake equivalence there, the stack of $L$-parameters, and $L$-parameters attached to irreducible smooth representations of $G(E)$. arXiv:2102.13459. Hamann, Hansen and Scholze continue with geometric Eisenstein series, arXiv:2409.07363 (2024).
- **Coulomb branches.** Braverman, Finkelberg and Nakajima define the Coulomb branches of 3d $\mathcal N=4$ gauge theories mathematically via the affine Grassmannian. Adv. Theor. Math. Phys. 22 (2018), arXiv:1601.03586.
- **Categorification of quantum groups.** Khovanov-Lauda (arXiv:0803.4121, Represent. Theory 13, 2009) and Rouquier (arXiv:0812.5023) construct the diagrammatic algebras whose modules categorify $U_q^-$.
- **Relative Langlands duality.** Ben-Zvi, Sakellaridis and Venkatesh. arXiv:2409.04677 (2024).

### Active programs and open problems
- Lusztig's conjecture and the exact set of primes: the $p$-canonical basis conjectures and their computation.
- Positivity and Hodge theory for Hecke categories beyond Coxeter groups; affine and Kac-Moody versions.
- The mod-$p$ and $p$-adic local Langlands correspondences and the categorical local Langlands of Fargues-Scholze, especially for $\mathrm{GL}_n$ and in the Dat-Helm-Kurinczuk-Moss moduli of Langlands parameters (arXiv:2009.06708).
- Geometric Langlands in positive characteristic and the Betti and de Rham versions; the relative Langlands program.
- Symplectic duality, quiver varieties and Coulomb branches.
- Unitary dual of real reductive groups: classification and its computer verification, [unverified].

### On-ramps
- Zhu, An introduction to affine Grassmannians and the geometric Satake equivalence, arXiv:1603.05593.
- Elias, Makisumi, Thiel, Williamson, Introduction to Soergel Bimodules (Springer, 2020).
- Achar, Perverse Sheaves and Applications to Representation Theory (AMS, 2021).
- Frenkel, Lectures on the Langlands Program and Conformal Field Theory, arXiv:hep-th/0512172.
- The introductions of the five geometric Langlands papers and of Fargues-Scholze.

### Where the field talks
arXiv math.RT and math.AG; journals: Representation Theory, Selecta Mathematica, Journal of the AMS, Inventiones; the seminars at IHES, MSRI/SLMath, and Oberwolfach workshops on representation theory; Bourbaki seminar surveys on the geometric Langlands proof and on Soergel bimodules [unverified].

## F1 Frontier map: instructions for this field
Search arXiv math.RT and math.AG for the last 24 months. Cover at least: (1) Hecke categories and $p$-canonical bases; (2) the geometric Langlands proof and its follow-ups (Betti, characteristic $p$, relative); (3) Fargues-Scholze and the categorical local Langlands; (4) modular and mixed-characteristic geometric representation theory; (5) categorification, quiver varieties and Coulomb branches; (6) real groups. Tie each technique to a rung: perverse sheaves to R-RT-02, Soergel bimodules to R-RT-01, geometric Satake to R-RT-03, and say plainly when a technique (derived algebraic geometry, condensed mathematics, higher categories) is beyond the ladder. Open every paper cited and state the date of the search. Recheck the status of the 2024 papers on geometric Langlands (revisions, refereeing).

## F2 Apprenticeship: candidate papers and starter questions
Candidates, readable from this ladder (builder confirms with the reader):
- Elias-Williamson, The Hodge theory of Soergel bimodules: reproduce the dihedral and rank-two cases and the shape of the induction.
- Williamson, Schubert calculus and torsion explosion: reproduce the computation of the smallest torsion examples.
- Mirkovic-Vilonen, Geometric Langlands duality and representations of algebraic groups over commutative rings (arXiv:math/0401222): reproduce the case of $\mathrm{SL}_2$ and the weight functors.
- Arinkin-Gaitsgory, Singular support of coherent sheaves (arXiv:1201.6343), the first sections only.

Starter exercises: compute Kazhdan-Lusztig polynomials for $S_5$ or $S_6$ by program and compare with the Bruhat intervals; compute the $p$-canonical basis for small $p$ and $S_n$ by computer and check against the literature [probably known]; describe the Satake category for $\mathrm{SL}_3$ and $\mathrm{Sp}_4$ by hand to the first nontrivial fusion; construct the Springer correspondence for $\mathrm{GL}_4$; find the generators of the spherical Hecke algebra of $\mathrm{GL}_3(\mathbb Q_p)$. Search before calling any variation open.

## Honest notes
- The ladder omits representations of real and $p$-adic groups beyond the spherical case; a reader aiming at that side needs S15 (optional) and further texts (Bump, Bernstein-Zelevinsky notes, Knapp-Vogan), none of which is specified here. Also omitted: modular representation theory of finite groups, symmetric groups and Hecke algebras at roots of unity beyond one beat of R-RT-01, quiver varieties in depth, vertex algebras, and derived algebraic geometry, which the geometric Langlands papers use heavily and which S12 touches only lightly.
- The original skeleton listed five field-rung topics; I covered them in three rungs, moving categorification to S36 and F1, and absorbing real and $p$-adic groups into R-RT-03 as parts of the Satake and Langlands story.
- The geometric Langlands proof is read by statement only; a reader cannot reach its proofs in 240 hours. I opened the abstract of paper I and the listing of papers II to V, not their full text.
- Journal references marked [from memory] were not opened. Lists of seminars and survey articles marked [unverified] come from memory of the field.
