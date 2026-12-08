# canopy-1-algebra-and-number-theory: destinations and their field rungs

Reading copy; originals are in `04-units/destinations/` and `04-units/rungs/`.


---

---
id: D-AG
title: 'Algebraic geometry'
arxiv: math.AG
msc: ['14']
ladder: [S01, S02, S03, S04, S05, S07, S08, R-AG-01, R-AG-02, R-AG-03, R-AG-04, R-AG-05, F1, F2]
optional: [S16, S13, S14]
hours: 320
as_of: '2026-12'
---
# D-AG Algebraic geometry

## Scope
Algebraic geometry studies the solution sets of polynomial equations, called varieties and, in modern form, schemes, and the maps and families between them. It asks how to classify them (up to isomorphism or up to birational equivalence), how to count curves and points on them, how families of them are organized into moduli spaces, and what their cohomology and derived categories remember. Its main subfields are curves and surfaces, birational geometry and the minimal model program, moduli spaces and stacks, enumerative geometry and Gromov-Witten theory, Hodge theory, derived categories and stability conditions, and positive and mixed characteristic geometry. Neighboring destinations are D-AC (the algebra under local singularity theory), D-NTA (arithmetic geometry), D-CV and D-DG (Kahler and Calabi-Yau geometry), D-SG (mirror symmetry) and D-RT (flag varieties and moduli of bundles).

## The ladder
The trunk gives T10.03 to T10.12 (varieties, curves, schemes at L2), T07.11 and T07.12 (homological algebra and cohomology), T08.03 (differential forms). A reader who skipped these must read them first; `tools/path.py D-AG` prints the minimal set.

1. S01 Sheaf theory and cohomology (20 h): sheaf cohomology as a derived functor; the language of everything after.
2. S02 Spectral sequences and derived categories (22 h): Leray and Grothendieck spectral sequences; $D^b$ used in R-AG-05.
3. S03 Schemes I (24 h): morphisms, proper and separated, Proj, coherent sheaves, base change.
4. S04 Schemes II (22 h): divisors, line bundles, linear systems, differentials, blow-ups.
5. S05 Cohomology of schemes (24 h): Serre duality, flatness, cohomology and base change, Riemann-Roch.
6. S07 Elliptic operators and Hodge theory (22 h): the proof of the Hodge theorem. The skeleton lists S08 for D-AG but not its prerequisite S07; it is included here because S08 requires it.
7. S08 Complex manifolds and Kahler geometry (22 h): Hodge decomposition, Lefschetz, Kodaira vanishing.
8. R-AG-01 Surfaces and their classification (20 h): the model case of classification; blow-ups, Kodaira dimension.
9. R-AG-02 Intersection theory and enumerative geometry (18 h): Chow rings, Chern classes, Schubert calculus, virtual classes.
10. R-AG-03 Deformations, moduli spaces and stacks (22 h): tangent-obstruction theory, GIT, algebraic stacks, $\overline{\mathcal M}_g$.
11. R-AG-04 Birational geometry and the minimal model program (22 h): cone theorem, singularities of pairs, vanishing, BCHM, Fano varieties.
12. R-AG-05 Derived categories of coherent sheaves and Hodge structures (20 h): Fourier-Mukai, semiorthogonal decompositions, stability conditions, cubic fourfolds.
13. F1 Frontier map (20 h). 14. F2 Apprenticeship (40 h or more).

Optional: S16 (for singularities and local algebra, with D-AC), S13 then S14 (arithmetic and etale cohomology; needed for positive-characteristic geometry and the Weil conjectures). Total about 320 hours. The order of R-AG-04 and R-AG-05 can be swapped; R-AG-03 may be postponed by a reader headed straight for the minimal model program (R-AG-04 does not require it).

## Frontier seed
Every item below was checked against its arXiv abstract page in December 2026 unless marked. Journal references not shown on arXiv are `[from memory]`.

### Landmark results
- **Minimal models of general type.** Birkar, Cascini, Hacon and McKernan prove existence of minimal models and finite generation of the canonical ring for varieties of log general type (arXiv:math/0610203; J. Amer. Math. Soc. 2010 [from memory]). Hacon, McKernan and Xu then proved ACC for log canonical thresholds (arXiv:1208.4150) and boundedness of moduli of varieties of general type (arXiv:1412.1186).
- **Boundedness of Fano varieties.** Birkar proved the Borisov-Alexeev-Borisov conjecture: Fano varieties of fixed dimension with $\epsilon$-log canonical singularities form a bounded family (arXiv:1609.05543; page says "to appear in Ann. of Math.").
- **K-stability and Kahler-Einstein metrics.** Chen, Donaldson and Sun proved that a K-stable Fano manifold has a Kahler-Einstein metric (arXiv:1211.4566, 1212.4714, 1302.0282). Liu, Xu and Zhuang showed that valuations computing the stability threshold have finitely generated graded rings, which yields properness and projectivity of K-moduli and the Yau-Tian-Donaldson conjecture for singular log Fano pairs (arXiv:2102.09405).
- **Minimal model program in mixed characteristic.** Bhatt, Ma, Patakfalvi, Schwede, Tucker, Waldron and Witaszek established the program for threefolds with residue characteristic above five (arXiv:2012.15801), and developed perfectoid purity (arXiv:2409.17965).
- **Resolution of singularities.** Abramovich, Temkin and Wlodarczyk gave a functorial embedded resolution in characteristic zero by weighted blow-ups (arXiv:1906.07106; Algebra and Number Theory 18 (2024) according to the DOI on the page).
- **Hodge theory and o-minimality.** Bakker, Brunebarbe and Tsimerman proved Griffiths's conjecture that images of period maps are quasi-projective, by o-minimal GAGA (arXiv:1811.12230); Bakker, Klingler and Tsimerman proved algebraicity of Hodge loci (arXiv:1810.04801).
- **Moduli of curves.** Farkas, Jensen and Payne proved that $\overline{\mathcal M}_{22}$ and $\overline{\mathcal M}_{23}$ are of general type, by tropical methods (arXiv:2005.00622).
- **Mirror symmetry.** Gross and Siebert constructed algebraic mirrors of log Calabi-Yau pairs by theta functions and punctured Gromov-Witten invariants (arXiv:1909.07649); Gross, Hacking, Keel and Kontsevich proved the canonical-basis conjecture for cluster varieties (arXiv:1411.1394).
- **Stability conditions.** Bayer, Lahoz, Macri, Nuer, Perry and Stellari proved that stability conditions behave well in families (arXiv:1902.08184; Publ. Math. IHES 133 (2021)); Li constructed stability conditions on Fano threefolds of Picard number one (arXiv:1510.04089).
- **Rationality.** Katzarkov, Kontsevich, Pantev and Yu introduced Hodge atoms and claim to prove that a very general cubic fourfold is not rational (arXiv:2508.05105, August 2025). The arXiv page lists no journal reference; treat as a preprint until refereeing is confirmed `[unverified]`.

### Active programs and open problems
- Abundance conjecture and termination of flips in dimension at least four (Kollar-Mori, ch. 3 and 7).
- Minimal model program in mixed characteristic beyond dimension three and for residue characteristics two, three, five `[from memory]`.
- Open problems in K-stability, collected by Xu and Zhuang (arXiv:2601.15576, January 2026; the abstract page gives no further detail).
- Rationality of cubic fourfolds in the cases not covered by the new invariants, and Kuznetsov's conjecture on the Kuznetsov component `[unverified status]`.
- The Hodge conjecture; the Kodaira dimension of $\overline{\mathcal M}_g$ for the remaining genera between the known uniruled range and genus 22 `[from memory]`.
- Existence of Bridgeland stability conditions on all Calabi-Yau threefolds `[unverified status]`.
- Resolution of singularities in positive and mixed characteristic in all dimensions.

### On-ramps
- Hartshorne, Algebraic Geometry (GTM 52, Springer, 1977); Vakil, The Rising Sea (online notes).
- Kollar and Mori, Birational Geometry of Algebraic Varieties (Cambridge, 1998); Lazarsfeld, Positivity I and II (Springer, 2004).
- Huybrechts, Fourier-Mukai Transforms in Algebraic Geometry (Oxford, 2006); Macri and Schmidt, Lectures on Bridgeland stability (arXiv:1607.01262).
- Eisenbud and Harris, 3264 and All That (Cambridge, 2016); Harris and Morrison, Moduli of Curves (Springer, 1998).
- Xu and Zhuang, Open problems in K-stability of Fano varieties (arXiv:2601.15576). A book on K-stability by Xu (Cambridge) exists `[unverified]`.

### Where the field talks
arXiv math.AG; journals Annals, Inventiones, J. Amer. Math. Soc., Duke, Publ. IHES, Compositio, Algebraic Geometry, J. Algebraic Geom.; the International Congress of Mathematicians, Philadelphia, 23 to 30 July 2026 (dates per the Simons Foundation page; the AG program was not read); the AMS Summer Institute in Algebraic Geometry (held about every ten years `[from memory]`); Oberwolfach and SLMath workshops; problem collections such as Xu-Zhuang above.

## F1 Frontier map: instructions for this field
Search the last 24 months of math.AG, plus the ICM 2026 proceedings sections on algebraic geometry and the Bourbaki seminars of 2023 to 2026. First re-check the status of arXiv:2508.05105 and its follow-ups: whether published, whether any gap has been reported, and what it implies for Kuznetsov's conjecture. Cover at least: (1) the minimal model program in all characteristics and its termination; (2) Fano varieties, K-stability and K-moduli; (3) rationality and birational invariants; (4) derived categories and stability conditions, including Calabi-Yau threefolds; (5) curve counting and mirror symmetry; (6) moduli of curves and tropical methods; (7) Hodge theory, o-minimality and Hodge loci; (8) resolution and mixed characteristic. For each thread tie the technique to a rung (R-AG-01 to R-AG-05) and state where it passes beyond the ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers:
- Cools, Draisma, Payne and Robeva, A tropical proof of the Brill-Noether theorem (arXiv:1001.2774; Adv. Math. 230 (2012)). Reproduce the chip-firing argument on the chain of loops and the count of lingering lattice paths.
- Schreieder, Quadric surface bundles over surfaces and stable rationality (arXiv:1706.01358; Algebra Number Theory 12 (2018)). Reproduce the degeneration argument for one example; the unramified cohomology it uses needs S13 (optional).
- Li, Stability conditions on Fano threefolds of Picard number one (arXiv:1510.04089). A stretch paper; reproduce the case of a quartic double solid or a cubic threefold, with R-AG-05.
- A recent short paper chosen from the F1 map in birational geometry, if a self-contained one exists.

Starter exercises (status in brackets, to be checked by the builder before presenting as open):
- Compute the Hodge structure of K3 type on a cubic fourfold containing a plane and identify the associated K3 surface or Brauer class (known).
- Compute the log canonical thresholds of the ADE surface singularities and compare them with $F$-pure thresholds modulo small primes (known; a good link to D-AC).
- Compute low-genus tropical Brill-Noether loci for a chain of loops with unequal edge lengths and describe their components (partly known).
- Compute the nef and effective cones of $\overline{\mathcal M}_{0,n}$ for small $n$ and compare with known results (known for small $n$; open in general `[from memory]`).
- Find the K-stability of explicit toric Fano threefolds by computer using the barycenter criterion (known for toric; extension to non-toric degenerations is research).

## Honest notes
A 320 hour ladder reaches the statements and methods of the minimal model program, moduli and enumerative geometry, but not the proofs: the BCHM argument, K-stability theory and perfectoid methods are L1 or L2 at best. It does not reach arithmetic geometry (D-NTA), Gromov-Witten theory in full (D-SG), geometric Langlands or motives. I changed the skeleton's field-rung topics by splitting "curves, surfaces and classification" into a surface rung (curves live in S04, S05 and R-AG-03) and by folding Hodge theory into R-AG-05 beside derived categories. S07 was added because S08 requires it. Not verified: the journal references marked `[from memory]`, the ICM 2026 algebraic geometry program, the existence of Xu's K-stability book, and the refereed status of arXiv:2508.05105. Ladder hours exceed the usual 200 to 300 because the shared rungs for this field are heavy.

---

---
id: R-AG-01
title: 'Surfaces and their classification'
kind: field
hours: 20
requires: [S05, S08]
destinations: [D-AG]
moves_used: [OBSTRUCT, DEFORM, CHARACTERIZE, DOUBLE-COUNT, TRANSLATE, EXTREMIZE]
cast: [projective-plane, cubics, torus, sphere]
sources: ['Beauville, Complex Algebraic Surfaces, 2nd ed., LMS Student Texts 34, Cambridge University Press, 1996', 'Barth, Hulek, Peters and Van de Ven, Compact Complex Surfaces, 2nd ed., Springer, 2004', 'Hartshorne, Algebraic Geometry, ch. V', 'Reid, Chapters on Algebraic Surfaces, in Complex Algebraic Geometry (Park City 1993), IAS/Park City Math. Ser. 3, AMS, 1997', 'Huybrechts, Lectures on K3 Surfaces, Cambridge University Press, 2016']
---
# R-AG-01 Surfaces and their classification

## Purpose
The reader meets the one place where classification of varieties is complete: smooth projective surfaces over $\mathbb{C}$. The tools (intersection form, blow-ups, Kodaira dimension) are the same ones that the minimal model program later runs in every dimension, so this rung is the model case for R-AG-04. Afterwards the reader can read surface papers (K3, elliptic and general-type surfaces) and recognize which classes of surfaces any given paper lives in.

## Reader arrives knowing
- Cohomology of coherent sheaves, Serre duality, Riemann-Roch for curves and the statement of Riemann-Roch for surfaces (S05).
- Divisors, linear systems, blowing up, the canonical sheaf and adjunction (S04).
- Hodge decomposition, Kodaira vanishing, Lefschetz theorems on a compact Kahler manifold (S08).
- Curves of genus 0, 1, 2 and their canonical maps (T10.09).

## Narrative arc
- Hook: for curves the genus sorts everything into three kinds (sphere, torus, hyperbolic). How many kinds of surfaces are there, and is there a list?
- Turn: the self-intersection number $C\cdot C$ on a surface is negative for a rigid curve. A $(-1)$-curve can be erased, so every surface has a smallest model, and the question becomes what the smallest models look like.
- Payoff: the Enriques-Kodaira table. Every minimal surface is ruled, or has Kodaira dimension $0$ (K3, Enriques, abelian, bielliptic), or is elliptic, or is of general type.
- Cliffhanger: general-type surfaces are not in a finite list but in moduli spaces we know little about, and in higher dimension the minimal models may not exist as smooth objects (R-AG-04).

## Beats
1. [NEW] The intersection form on divisors of a surface and numerical equivalence; the Riemann-Roch theorem for surfaces and Noether's formula $12\chi(\mathcal O_X)=K^2+e(X)$ (L2: proof idea by Hirzebruch-Riemann-Roch, see R-AG-02); the Hodge index theorem (L3 proof from Riemann-Roch). Kernel: a divisor with $D\cdot D>0$ has a large linear system, which forces signature $(1,\rho-1)$.
2. [MOVE:OBSTRUCT] Blow-up of a point: $\operatorname{Pic}$ gains a class $E$ with $E\cdot E=-1$ and $K$ changes by $E$. Castelnuovo's contraction criterion: a smooth rational curve with self-intersection $-1$ is contractible. The failure to be minimal is exactly the existence of $(-1)$-curves; minimal models by descent on $\rho$. Kernel: the theorem on formal functions identifies the local ring at the contracted point.
3. [NEW] Ruled and rational surfaces. Birational ruledness, Hirzebruch surfaces, Castelnuovo's rationality criterion ($q=P_2=0$) stated (L2); the Zariski factorization theorem for birational maps of surfaces into blow-ups and blow-downs (L2). Del Pezzo surfaces and the 27 lines on a cubic surface (L3, with the cast `cubics` and `projective-plane`).
4. [NEW] Kodaira dimension from growth of plurigenera $h^0(mK)$; invariants $p_g,q,\chi,K^2$; the Enriques-Kodaira classification as a table (L2: statement and shape of proof, with the case $\kappa=0$ proved by Noether's formula and the Albanese map).
5. [MOVE:CHARACTERIZE] Surfaces with $\kappa=0$: K3 surfaces defined by $K=0$ and $q=0$ and shown to be all deformation equivalent (statement, L2); the period map and the Torelli theorem (L1); Enriques, abelian and bielliptic surfaces by their invariants. Quartic surfaces and Kummer surfaces as examples.
6. [NEW] Elliptic surfaces and Kodaira's table of singular fibers (L2); the canonical bundle formula; elliptic K3 surfaces. Surfaces of general type: Noether inequality, the Bogomolov-Miyaoka-Yau inequality $K^2\le 9\chi$ (statement, with equality for ball quotients, L1), Horikawa-type examples.
7. [MOVE:DEFORM] Number of components and dimension of moduli of surfaces of general type; why the geography of $(K^2,\chi)$ is a lattice-point problem; Kodaira-Spencer and the dimension count $10\chi-2K^2$ at a surface with unobstructed deformations (L1, to be completed in R-AG-03).
8. [NEW] Positive characteristic and non-classical phenomena (L1): quasi-elliptic fibrations, Bombieri-Mumford classification, failure of Kodaira vanishing (Raynaud).

## Problems
**P1** [wield · compute · tags: DOUBLE-COUNT] @beat-1 — On the blow-up of $\mathbb{P}^2$ at $n$ points compute $K^2$ and $e(X)$ and verify Noether's formula. *Why:* the reader sees the formula come out of the blow-up arithmetic, so that it is trusted afterward.
**P2** [forge · prove · tags: EXTREMIZE] @beat-1 — Prove the Hodge index theorem: if $H$ is ample and $D\cdot H=0$ then $D\cdot D\le 0$, with equality only for numerically trivial $D$. *Why:* the reader forges the inequality used throughout the classification.
**P3** [wield · classify · tags: OBSTRUCT] @beat-2 — Classify smooth rational curves of self-intersection $-1$, $0$, $1$ on $\mathbb{P}^2$ blown up at one point and say which can be contracted. *Why:* separates contractible curves from fibers and sections.
**P4** [wield · prove · tags: DOUBLE-COUNT] @beat-3 — On a smooth cubic surface show there are $27$ lines and compute their intersection numbers, using the blow-up model at six points. *Why:* the cast returns, now with the intersection form doing the work.
**P5** [probe · counterexample · tags: CHARACTERIZE] @beat-4 — Show that $p_g=0$ and $q=0$ do not suffice for rationality, using an Enriques surface. *Why:* tests the rationality criterion by dropping the hypothesis $P_2=0$.
**P6** [wield · compute · tags: TRANSLATE] @beat-5 — Show that a smooth quartic in $\mathbb{P}^3$ is a K3 surface by computing $K$ with adjunction and $q$ from the Lefschetz theorem. *Why:* the first K3 example, from tools of S04 and S08.
**P7** [connect · explain · tags: DEFORM] @beat-7 — For surfaces of general type on the Noether line $K^2=2p_g-4$ (Horikawa's double covers), say what the moduli count $10\chi-2K^2$ predicts and compare it with the number of parameters of the branch curve. *Why:* ties the classification to moduli.

## Leaves the reader with
- Terms: minimal surface; $(-1)$-curve; Kodaira dimension; plurigenera; Enriques-Kodaira classification; K3, Enriques, abelian, bielliptic, elliptic surface; geography of surfaces of general type.
- Results: Noether's formula; Hodge index theorem (a positive class forces negativity on its orthogonal complement); Castelnuovo contraction; surfaces have minimal models; the classification table; Bogomolov-Miyaoka-Yau (statement).
- Moves: OBSTRUCT (a negative curve is the failure of minimality), DEFORM (invariants constant in families), CHARACTERIZE (K3 by $K=0$, $q=0$).

## Removal test
Without this rung D-AG loses the worked model of classification and birational geometry, and R-AG-04 must teach minimal models from scratch in dimension $\ge3$. D-CV and D-DG readers lose nothing (not on their ladders).

## Builder notes
Follow Beauville for the main line (it is short and complete in the classification itself), and take Hartshorne ch. V for blow-ups and ruled surfaces. Take K3 surfaces from Huybrechts. Reid's notes give the quickest route to the geography. Check at build time: the statement of Castelnuovo's rationality criterion in positive characteristic; Bombieri-Mumford requires care and may be reduced to a remark. Pitfall: the signature of the intersection form is $(1,\rho-1)$ on the Neron-Severi group, not on $H^2$.

---

---
id: R-AG-02
title: 'Intersection theory and enumerative geometry'
kind: field
hours: 18
requires: [S05, S04]
destinations: [D-AG]
moves_used: [DOUBLE-COUNT, DEFORM, LOCALIZE, SYMMETRIZE, OBSTRUCT, COMPUTE]
cast: [projective-plane, cubics, finite-fields, solids]
sources: ['Fulton, Intersection Theory, 2nd ed., Springer, 1998', 'Eisenbud and Harris, 3264 and All That: A Second Course in Algebraic Geometry, Cambridge University Press, 2016', 'Fulton and Pandharipande, Notes on stable maps and quantum cohomology, in Algebraic Geometry (Santa Cruz 1995), Proc. Sympos. Pure Math. 62.2, AMS, 1997', 'Hartshorne, Algebraic Geometry, appendix A', 'Vakil, The Rising Sea, chapters on Chern classes and blow-ups']
---
# R-AG-02 Intersection theory and enumerative geometry

## Purpose
The reader learns to count: how many lines meet four given lines, how many conics are tangent to five given conics, how many rational curves lie on a quintic threefold. The tools are Chow rings, Chern classes, Schubert calculus and the beginning of virtual counts. Afterwards the reader can read the enumerative and moduli literature (Gromov-Witten and Donaldson-Thomas theory) at the level of statements and examples, and can compute with Chern classes in any paper that does.

## Reader arrives knowing
- Divisors, linear systems, line bundles and the Picard group (S04).
- Cohomology of coherent sheaves, Euler characteristic, Riemann-Roch for curves and surfaces (S05).
- Intersection form on surfaces and Bezout's theorem for plane curves (T10.08).
- Cell structure of projective space and Grassmannians as topological spaces (T07.10, T07.12).

## Narrative arc
- Hook: Schubert's nineteenth-century count (four lines in space have two common transversals) was done by a "principle of conservation of number" that nobody could justify. What makes the count correct?
- Turn: replace "moving to general position" by rational equivalence, and keep a ring of cycles with a product. Then count by computing in a ring (DOUBLE-COUNT meets COMPUTE).
- Payoff: the Chow ring of a Grassmannian, the 27 lines, $3264$ conics, Hirzebruch-Riemann-Roch and its relative form, and the surprise of a negative or fractional "count" that signals excess dimension.
- Cliffhanger: for a quintic threefold, the number of rational curves of degree $d$ is infinite or ill-defined unless the moduli space carries a virtual class. This is where R-AG-03 and the frontier (Gromov-Witten theory) begin.

## Beats
1. [NEW] Cycles and rational equivalence; Chow groups $A_k(X)$; proper pushforward, flat pullback; localization sequence; $A^*(\mathbb{P}^n)=\mathbb{Z}[h]/(h^{n+1})$ (L3). Kernel: a cycle is an alternating sum of subvarieties, equivalence is generated by the fiber difference over $0$ and $\infty$ of a family over $\mathbb{P}^1$.
2. [MOVE:DOUBLE-COUNT] The intersection product on smooth varieties, by moving lemma (statement) or by the diagonal (L3); projection formula; Bezout in $\mathbb{P}^n$; the degree of a Veronese variety. The delta from topology: intersection of cycles is a product on $A^*$ and agrees with cup product on cohomology via the cycle class map.
3. [NEW] Chern classes of vector bundles by Grothendieck's axioms and the projective bundle formula; the splitting principle; Chern classes of tangent bundles of $\mathbb{P}^n$ and of hypersurfaces; Euler characteristics (L3). Kernel: on $\mathbb{P}(E)$ the tautological line bundle gives a relation of degree $r$ in $h$.
4. [MOVE:SYMMETRIZE] Schubert calculus: the Chow ring of $G(k,n)$, Pieri and Giambelli (statement and use), the lines on a cubic surface and on a quintic threefold counted by the top Chern class of a bundle on $G(2,5)$ (L3). Torus localization (Bott residue) as a second way to compute the same numbers (L2).
5. [MOVE:OBSTRUCT] Excess intersection and the failure of expected dimension; the double point formula and blow-ups; counting conics tangent to five conics via the space of complete conics (L2). Kernel: the naive count is wrong by a contribution from a positive-dimensional component, measured by a Chern class of an excess bundle.
6. [NEW] Grothendieck-Riemann-Roch: Hirzebruch-Riemann-Roch via the Chern character and Todd class, then the relative form for a projective morphism (statement and uses, L2); consequence: Riemann-Roch on surfaces from S05 and Noether's formula. Chow ring of a blow-up (L2).
7. [NEW] Virtual classes and Gromov-Witten invariants of $\mathbb{P}^2$ (L1 to L2): stable maps, the moduli space, the virtual class from a perfect obstruction theory, Kontsevich's formula for rational plane curves through $3d-1$ points $N_d$ (statement, check $N_1=N_2=1$, $N_3=12$, $N_4=620$), mirror symmetry count for the quintic stated (L1).

## Problems
**P1** [forge · prove · tags: DEFORM] @beat-1 — Prove that two points of $\mathbb{P}^1$ are rationally equivalent and deduce that $\deg\colon A_0(\mathbb{P}^n)\to\mathbb{Z}$ is well defined. *Why:* the reader builds the basic equivalence by moving a point in a family.
**P2** [wield · compute · tags: DOUBLE-COUNT] @beat-2 — Compute the degree of the Segre embedding of $\mathbb{P}^m\times\mathbb{P}^n$ as a binomial coefficient by intersecting in $A^*(\mathbb{P}^m\times\mathbb{P}^n)$. *Why:* first computation with the product on a variety that is not projective space.
**P3** [wield · compute · tags: COMPUTE] @beat-3 — Compute $c(T_X)$ and the Euler characteristic of a smooth plane curve of degree $d$ and of a smooth quartic surface by the splitting principle. *Why:* confirms the genus formula and $e=24$ from a new direction.
**P4** [wield · compute · tags: SYMMETRIZE] @beat-4 — Show that four general lines in $\mathbb{P}^3$ have exactly two common transversals, in $A^*(G(2,4))$. *Why:* Schubert's original problem, now justified.
**P5** [connect · prove · tags: DOUBLE-COUNT] @beat-4 — Count the lines on a smooth cubic surface as $c_4$ of $\operatorname{Sym}^3S^*$ on $G(2,4)$ and match $27$. *Why:* the cast returns; the count agrees with the surface-geometry proof of R-AG-01.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-5 — Show that exactly one conic is tangent to five general lines. Then explain why the naive count of conics tangent to five general conics is $6^5=7776$ and not $3264$, and name the excess. *Why:* shows an excess contribution from degenerate (double line) conics.
**P7** [wield · compute · tags: LOCALIZE] @beat-7 — Use the associativity relation (statement given) to derive $N_3=12$ from $N_1=N_2=1$. *Why:* a first recursion that is the seed of Kontsevich's formula.

## Leaves the reader with
- Terms: Chow group and ring; rational equivalence; Chern class and Chern character; Todd class; Schubert variety; excess bundle; virtual class; stable map.
- Results: Chow ring of $\mathbb{P}^n$ and of a Grassmannian; Bezout in general; HRR and GRR (statement); the 27 lines and $3264$ counts; Kontsevich's recursion (statement).
- Moves: DOUBLE-COUNT as a calculation in a ring; OBSTRUCT as an excess bundle.

## Removal test
Without it D-AG readers cannot compute with Chern classes or read the enumerative literature; R-AG-03 loses virtual classes, and R-AG-04 loses Riemann-Roch for singularities and volumes. D-SG, D-MP and D-NTA readers who borrow it lose Gromov-Witten foundations.

## Builder notes
Fulton is the authoritative source; take chapters 1 to 3, 8 and 14 and cite the rest. Eisenbud-Harris chapters on Schubert calculus and on the double point formula carry beats 4 and 5 with examples. Fulton-Pandharipande for beat 7. Pitfall: the $3264$ answer is $3264$ for smooth conics in general position, not $6^5$; the reader must see the contribution of degenerate conics. Check the numbers $N_d$ against Kontsevich's recursion at build time.

---

---
id: R-AG-03
title: 'Deformations, moduli spaces and stacks'
kind: field
hours: 22
requires: [S05, S03, R-AG-02]
destinations: [D-AG]
moves_used: [CHARACTERIZE, DEFORM, OBSTRUCT, LINEARIZE, GLUE, SYMMETRIZE]
cast: [cubics, torus, projective-plane, matrices-2x2]
sources: ['Hartshorne, Deformation Theory, GTM 257, Springer, 2010', 'Sernesi, Deformations of Algebraic Schemes, Grundlehren 334, Springer, 2006', 'Harris and Morrison, Moduli of Curves, GTM 187, Springer, 1998', 'Mumford, Fogarty and Kirwan, Geometric Invariant Theory, 3rd ed., Springer, 1994', 'Olsson, Algebraic Spaces and Stacks, AMS Colloquium Publications 62, 2016', 'Fantechi et al., Fundamental Algebraic Geometry: Grothendieck FGA Explained, Math. Surveys Monogr. 123, AMS, 2005', 'Deligne and Mumford, The irreducibility of the space of curves of given genus, Publ. IHES 36 (1969)']
---
# R-AG-03 Deformations, moduli spaces and stacks

## Purpose
The reader learns what it means for a family of varieties to be parametrized by a space, why many natural moduli problems are not representable by schemes, and how deformation theory computes tangent and obstruction spaces. Afterwards the reader can read papers on moduli of curves, sheaves, surfaces and stable pairs, and knows what "algebraic stack", "virtual class" and "wall-crossing" are doing.

## Reader arrives knowing
- Functor of points, fiber products, flat and proper morphisms, base change (S03).
- Coherent cohomology, semicontinuity, cohomology and base change (S05).
- Chern classes and intersection theory on smooth varieties (R-AG-02).
- Group actions, orbit spaces, and the quotient of affine varieties by finite groups (T05.02, T10.03).

## Narrative arc
- Hook: elliptic curves over $\mathbb{C}$ are classified by $j\in\mathbb{C}$, yet no universal family over the $j$-line exists (the automorphism $-1$ twists every candidate). Where do families live?
- Turn: stop asking for a space and ask for a functor. Study its infinitesimal behavior (deformation theory), its global behavior (Hilbert and Quot schemes, GIT) and, when automorphisms intervene, upgrade the target from sets to groupoids (stacks).
- Payoff: $\overline{\mathcal M}_g$ as a smooth proper Deligne-Mumford stack of dimension $3g-3$, the Hilbert scheme and its tangent space $H^0(N)$, and a tangent-obstruction pair controlling every moduli problem.
- Cliffhanger: obstruction spaces that are nonzero make moduli spaces singular or of the wrong dimension; a virtual class repairs the count (R-AG-02 beat 7), and the moduli of surfaces of general type can only be compactified using the minimal model program (R-AG-04).

## Beats
1. [MOVE:CHARACTERIZE] Moduli problems as functors: fine and coarse moduli spaces; representability; the Grassmannian and the Hilbert scheme as representing objects (existence statement, with the proof of existence for Hilbert schemes sketched, L2). Kernel: a representing object is the unique one with a universal family, so uniqueness is Yoneda.
2. [MOVE:LINEARIZE] Tangent space to the Hilbert scheme at $[Z\subseteq X]$ is $H^0(N_{Z/X})$; obstructions lie in $H^1(N_{Z/X})$ when $Z$ is a local complete intersection; lines on a cubic surface and plane cubics in $\mathbb{P}^2$ computed (L3).
3. [MOVE:OBSTRUCT] First-order deformations of a smooth variety $X$ are $H^1(T_X)$ (Kodaira-Spencer), obstructions in $H^2(T_X)$; deformation functors, Schlessinger's criterion (statement, L2); $T^1,T^2$ for singularities; the Bogomolov-Tian-Todorov theorem for Calabi-Yau manifolds (L1). Example: deformations of a curve, of $\mathbb{P}^n$, of the cone over a rational normal curve.
4. [NEW] Geometric invariant theory (L2): affine quotients, linearized line bundles, Hilbert-Mumford criterion, stable and semistable points; moduli of semistable bundles on a curve as a GIT quotient (statement); the idea that stability is a choice of linearization (the same idea returns for stability conditions in R-AG-05).
5. [MOVE:GLUE] Stacks (L2): groupoids over schemes, descent, algebraic stacks, the classifying stack $BG$, quotient stacks $[X/G]$, the stack $\mathcal M_{1,1}=[\mathbb{H}/SL_2(\mathbb{Z})]$ in analytic terms; inertia and stackiness; coarse moduli space map; Deligne-Mumford versus Artin stacks. The delta from schemes: points have automorphism groups.
6. [NEW] Curves: stable curves, the Deligne-Mumford compactification $\overline{\mathcal M}_{g,n}$, boundary strata and gluing maps; $\dim\mathcal M_g=3g-3$ from $H^1(T_C)$; the Picard group and canonical class of $\overline{\mathcal M}_g$ (statements); Hodge bundle and $\psi$-classes (L2).
7. [MOVE:DEFORM] Moduli beyond curves: moduli of sheaves on a curve and on a K3 surface (smoothness by $\operatorname{Ext}^2$ vanishing, Mukai's symplectic form, L1); compact moduli of surfaces of general type (the KSBA program, L1) and why one must allow slc singularities.

## Problems
**P1** [probe · explain · tags: CHARACTERIZE] @beat-1 — Show that the functor of elliptic curves with a chosen point has no fine moduli scheme, using the automorphism $-1$. *Why:* the motivating failure, made precise.
**P2** [wield · compute · tags: LINEARIZE] @beat-2 — Compute $H^0(N)$ and $H^1(N)$ for a smooth plane cubic in $\mathbb{P}^2$ and for a line on a smooth cubic surface. *Why:* tangent spaces read directly from sheaf cohomology, and an unobstructed case.
**P3** [forge · prove · tags: OBSTRUCT] @beat-3 — Show that first-order deformations of a smooth projective $X$ over $k[\varepsilon]$ are classified by $H^1(X,T_X)$ using Cech cocycles. *Why:* the reader derives the Kodaira-Spencer description rather than taking it.
**P4** [wield · compute · tags: LINEARIZE] @beat-3 — Compute $T^1$ for the node $xy=0$ and the cusp $y^2=x^3$ and show the node has a smoothing but a cusp deformation space of dimension $2$. *Why:* the cast `cubics` returns as the first deformation spaces.
**P5** [wield · compute · tags: SYMMETRIZE] @beat-4 — Apply the Hilbert-Mumford criterion to binary forms of degree $d$ under $SL_2$: a point is semistable iff no root has multiplicity above $d/2$. *Why:* the standard example of stability by one-parameter subgroups.
**P6** [connect · explain · tags: GLUE] @beat-5 — Explain the relation between $[\mathbb{H}/SL_2(\mathbb{Z})]$ and the coarse $j$-line, and say which points have stabilizer larger than $\{\pm1\}$. *Why:* ties the stack to modular forms in T10.11.
**P7** [wield · compute · tags: DEFORM] @beat-6 — Count the dimension of boundary strata of $\overline{\mathcal M}_{2}$ and list the stable curves of genus $2$ with one node. *Why:* handles the compactification by explicit pictures.

## Leaves the reader with
- Terms: moduli functor, fine and coarse space; Hilbert and Quot scheme; Kodaira-Spencer map; obstruction space; GIT, stability; groupoid, algebraic stack, Deligne-Mumford stack; stable curve, $\overline{\mathcal M}_{g,n}$.
- Results: tangent space to the Hilbert scheme; deformations in $H^1(T_X)$ with obstructions in $H^2(T_X)$; Hilbert-Mumford criterion; $\dim\mathcal M_g=3g-3$; $\overline{\mathcal M}_{g}$ is a proper smooth DM stack.
- Moves: CHARACTERIZE via functors and representability; GLUE via descent; OBSTRUCT via $T^2$.

## Removal test
Without it, D-AG readers lose the language of moduli, so F1 cannot discuss Bridgeland stability, curve counting, KSBA or K-stability moduli. D-NTA loses the language needed for Shimura varieties and moduli of abelian varieties.

## Builder notes
Follow Hartshorne's Deformation Theory for beats 2 and 3, Harris-Morrison for beat 6 and Olsson (or the Stacks Project) for beat 5. Vistoli's notes in FGA Explained are the quickest route to stacks. Pitfall: define the stack $\mathcal M_{1,1}$ as a quotient before defining algebraic stacks in general, so that the reader sees the automorphism group before the machinery. Check Deligne-Mumford's smoothness claim at build time.

---

---
id: R-AG-04
title: 'Birational geometry and the minimal model program'
kind: field
hours: 22
requires: [S05, S08, R-AG-01, R-AG-02]
destinations: [D-AG]
moves_used: [EXTREMIZE, DEFORM, LINEARIZE, OBSTRUCT, COMPACTIFY, TRANSFER]
cast: [projective-plane, cubics, sphere]
sources: ['Kollar and Mori, Birational Geometry of Algebraic Varieties, Cambridge Tracts in Math. 134, Cambridge University Press, 1998', 'Lazarsfeld, Positivity in Algebraic Geometry I and II, Springer, 2004', 'Kollar, Singularities of the Minimal Model Program, Cambridge Tracts in Math. 200, Cambridge University Press, 2013', 'Debarre, Higher-Dimensional Algebraic Geometry, Springer Universitext, 2001', 'Birkar, Cascini, Hacon and McKernan, Existence of minimal models for varieties of log general type, J. Amer. Math. Soc. 23 (2010), arXiv:math/0610203', 'Matsuki, Introduction to the Mori Program, Springer Universitext, 2002']
---
# R-AG-04 Birational geometry and the minimal model program

## Purpose
The reader meets the program that extends the surface classification of R-AG-01 to all dimensions: contract curves that have negative intersection with the canonical class, and keep going until the canonical class is nef or the variety is a Fano fibration. Afterwards the reader can read the statements and the strategy of the Birkar-Cascini-Hacon-McKernan theorem, the boundedness of Fano varieties, and current work on K-stability and on positive and mixed characteristic.

## Reader arrives knowing
- Divisors, ample and nef classes, linear systems, blow-ups, canonical class, adjunction (S04).
- Kodaira vanishing and Hodge theory on Kahler manifolds (S08).
- Minimal models of surfaces, $(-1)$-curves, Kodaira dimension (R-AG-01).
- Intersection numbers, Chern classes and Riemann-Roch (R-AG-02).

## Narrative arc
- Hook: in dimension $3$ the contraction of a curve $C$ with $K\cdot C<0$ can produce a variety that is not even $\mathbb{Q}$-factorial; a divisor and its pullback fail to correspond. Surgery on a threefold is not blow-down.
- Turn: allow mild singularities (terminal, canonical, klt) and replace contraction by the flip, a birational surgery that trades a $K$-negative curve for a $K$-positive one. Control the whole process with vanishing theorems and the cone of curves.
- Payoff: the cone and contraction theorems, Kawamata-Viehweg vanishing, the singularities of pairs, and the statement and architecture of the theorem of Birkar-Cascini-Hacon-McKernan: existence of flips and finite generation of the canonical ring for varieties of general type.
- Cliffhanger: abundance, termination of flips in general, boundedness of Fano varieties (Birkar), K-stable Fano varieties and their moduli, and the program in positive and mixed characteristic: these form the field's present.

## Beats
1. [MOVE:EXTREMIZE] The cone of curves $\overline{NE}(X)$ and extremal rays; the cone theorem and contraction theorem for klt pairs (statements, with the proof by Kawamata's base point free theorem sketched, L2); the three kinds of contraction (divisorial, small, fiber type). The delta from surfaces: small contractions occur. Kernel: a ray on which $K$ is negative is cut out by a nef divisor that is positive on the rest of the cone, and its base point freeness comes from vanishing.
2. [NEW] Singularities of pairs: discrepancy, terminal, canonical, klt and log canonical singularities; log resolutions; how blow-ups change the canonical class; examples (cone over a conic, ordinary double point, quotient singularities); inversion of adjunction (statement, L2). Kernel: the discrepancy of an exceptional divisor over a smooth point of codimension $c$ is $c-1$.
3. [MOVE:LINEARIZE] Kawamata-Viehweg vanishing derived from Kodaira vanishing by the covering trick (L3); the base point free and rationality theorems (L2); Nadel and multiplier-ideal vanishing (statement, as in R-AC-04). Kernel: pass to a cyclic cover on which the fractional part of the divisor becomes integral.
4. [MOVE:OBSTRUCT] Flips and flops: the failure of $\mathbb{Q}$-factoriality after a small contraction; the Atiyah flop as the model case; existence of threefold flips (Mori, statement), termination of flips in dimension $3$ (Shokurov, statement) and the problem in higher dimension. Bend-and-break and rational curves on Fano varieties (L2).
5. [NEW] The MMP with scaling, the BCHM theorem (L2): for a klt pair with big boundary, the log canonical ring is finitely generated; the MMP with scaling terminates for pairs of log general type; the architecture of the proof (induction on dimension through special termination and extension of pluricanonical forms, Hacon-McKernan). Birational boundedness and the ACC for log canonical thresholds (Hacon-McKernan-Xu), stated.
6. [MOVE:COMPACTIFY] Fano varieties: rationally connected, boundedness (Birkar: $\epsilon$-lc Fano varieties of fixed dimension form a bounded family, statement and the role of the BAB conjecture); degenerations to the boundary of a moduli space and K-stability as the criterion for a Kahler-Einstein metric (L1 on Chen-Donaldson-Sun; L2 on the algebraic definition by test configurations and $\beta$-invariants).
7. [MOVE:TRANSFER] The program over fields of positive characteristic and in mixed characteristic (L1): Frobenius splitting replaces Kodaira vanishing; perfectoid methods give threefold results; the dictionary with R-AC-01 and R-AC-02.
8. [NEW] Open problems: abundance, termination of flips in dimension $\ge4$, effective birationality, Fano boundedness in positive characteristic (L1).

## Problems
**P1** [wield · compute · tags: LINEARIZE] @beat-2 — Compute the discrepancies of the blow-up of $\mathbb{A}^3$ at the origin and of the cone $x^2+y^2+z^2=0$, and say which are terminal. *Why:* hands-on discrepancies and the definition of mild singularity.
**P2** [wield · classify · tags: EXTREMIZE] @beat-1 — Describe the cone of curves of $\mathbb{P}^1\times\mathbb{P}^1$, of the blow-up of $\mathbb{P}^2$ at one point and of a cubic surface, and name the contractions. *Why:* the cone theorem in cases the reader can see.
**P3** [forge · prove · tags: LINEARIZE] @beat-3 — Prove Kawamata-Viehweg vanishing for a nef and big integral divisor $D$ with $H^i(K_X+D)=0$ for $i>0$ from Kodaira vanishing by the cyclic cover trick, assuming a general member of $|mD|$ is smooth. *Why:* the reader derives the stronger vanishing from the weaker one and sees the covering trick.
**P4** [wield · construct · tags: OBSTRUCT] @beat-4 — Construct the Atiyah flop of the cone over $\mathbb{P}^1\times\mathbb{P}^1$ by two small resolutions and show the two small resolutions are not isomorphic over the cone. *Why:* the simplest instance of surgery that is not a blow-up.
**P5** [probe · explain · tags: OBSTRUCT] @beat-4 — For the small contraction of a curve $C\cong\mathbb{P}^1$ with normal bundle $\mathcal O(-1)\oplus\mathcal O(-1)$ show that $K\cdot C=0$ and that the target is not $\mathbb{Q}$-factorial; then explain why a $K$-negative small contraction would force a flip and not a flop. *Why:* motivates flips by the failure of $\mathbb{Q}$-factoriality.
**P6** [connect · explain · tags: COMPACTIFY] @beat-6 — For smooth del Pezzo surfaces, state which have a Kahler-Einstein metric and say which invariant of the automorphism group an obstruction would involve. *Why:* ties the moduli of Fano varieties to a computable obstruction (Matsushima).
**P7** [probe · explain · tags: TRANSFER] @beat-7 — List exactly which steps of the proof of the base point free theorem use vanishing, and say what replaces them in characteristic $p$. *Why:* shows what a new characteristic has to supply.

## Leaves the reader with
- Terms: nef, big, cone of curves, extremal ray; discrepancy, terminal, canonical, klt, log canonical; flip, flop; log general type; canonical ring; Fano variety; K-stability; log canonical threshold.
- Results: cone and contraction theorem (statement); Kawamata-Viehweg vanishing; base point free theorem; BCHM (statement and architecture); boundedness of Fano varieties (statement).
- Moves: EXTREMIZE on the cone of curves; OBSTRUCT as the failure of a contraction to exist; COMPACTIFY as extension over a boundary.

## Removal test
Without it D-AG has no entry to birational geometry, to Fano varieties and their moduli, nor to the vocabulary of singularities in R-AC-04; D-CV and D-DG readers on Kahler-Einstein metrics lose the algebraic side.

## Builder notes
Follow Kollar-Mori for beats 1 to 4 and Lazarsfeld II for vanishing. For BCHM read the paper's introduction and Hacon and Kovacs, Classification of Higher Dimensional Algebraic Varieties, Oberwolfach Seminars 41, Birkhauser, 2010 [from memory, check at build time]. Check at build time every statement in beat 6 and 7 against current literature: Birkar's theorem, mixed-characteristic MMP progress (Bhatt, Ma, Patakfalvi, Schwede, Tucker, Waldron, Witaszek, arXiv:2012.15801), and the K-stability literature after 2021. Pitfall: terminal singularities are not "mild" in the sense of being quotient singularities; do not blur the hierarchy.

---

---
id: R-AG-05
title: 'Derived categories of coherent sheaves and Hodge structures'
kind: field
hours: 20
requires: [S05, S02, S08, R-AG-01]
destinations: [D-AG]
moves_used: [TRANSLATE, DUALIZE, SPLIT, OBSTRUCT, TRANSFER, CHARACTERIZE]
cast: [projective-plane, torus, cubics, sphere]
sources: ['Huybrechts, Fourier-Mukai Transforms in Algebraic Geometry, Oxford University Press, 2006', 'Macri and Schmidt, Lectures on Bridgeland stability, arXiv:1607.01262', 'Bridgeland, Stability conditions on triangulated categories, Ann. of Math. 166 (2007), arXiv:math/0212237', 'Voisin, Hodge Theory and Complex Algebraic Geometry I and II, Cambridge Studies in Adv. Math. 76 and 77, Cambridge University Press, 2002 and 2003', 'Kuznetsov, Derived categories of cubic fourfolds, in Cohomological and Geometric Approaches to Rationality Problems, Progress in Math. 282, Birkhauser, 2010', 'Huybrechts, Lectures on K3 Surfaces, Cambridge University Press, 2016']
---
# R-AG-05 Derived categories of coherent sheaves and Hodge structures

## Purpose
The reader learns to treat the derived category $D^b(X)$ of coherent sheaves as a geometric invariant and as an object in its own right, and the Hodge structure on cohomology as the invariant that the derived category must respect. Afterwards the reader can read papers on Fourier-Mukai transforms, semiorthogonal decompositions, Bridgeland stability and the rationality of cubic fourfolds.

## Reader arrives knowing
- Derived categories, triangulated categories, derived functors, Ext as Hom in the derived category (S02).
- Coherent sheaves, Ext sheaves, Serre duality, cohomology and base change (S05).
- Hodge decomposition, Lefschetz theorems, the period of a compact Kahler manifold (S08).
- Surfaces: K3 and abelian surfaces, intersection form (R-AG-01).

## Narrative arc
- Hook: two non-isomorphic K3 surfaces can have equivalent derived categories, and so can an abelian variety and its dual. What does $D^b(X)$ remember?
- Turn: Serre duality is a statement about a functor on $D^b(X)$, and the canonical bundle is recoverable from it. If $K_X$ or $-K_X$ is ample, $D^b(X)$ remembers $X$ (Bondal-Orlov); otherwise it need not (Mukai). The cohomology with its Hodge structure is the shadow of $D^b(X)$ that survives.
- Payoff: Fourier-Mukai functors, exceptional collections on projective space, the Mukai lattice of a K3 surface, a Bridgeland stability condition on a curve and on a surface, and the Kuznetsov component of a cubic fourfold, the new object at the center of the rationality question.
- Cliffhanger: the 2025 proof that a very general cubic fourfold is not rational uses invariants built from quantum cohomology and Hodge structures (Katzarkov-Kontsevich-Pantev-Yu, arXiv:2508.05105), not derived categories alone; how it bears on Kuznetsov's conjecture is a question for the frontier map (F1).

## Beats
1. [MOVE:TRANSLATE] $D^b(X)$ as an invariant of $X$; derived functors $Rf_*$, $Lf^*$, $\otimes^L$, $R\mathcal Hom$; the Serre functor $S_X=-\otimes\omega_X[\dim X]$ (L3, from Serre duality in S05); Calabi-Yau categories. Kernel: Serre duality is the statement that $\operatorname{Hom}(A,B)$ and $\operatorname{Hom}(B,A\otimes\omega[n])$ are dual.
2. [MOVE:CHARACTERIZE] Fourier-Mukai functors: kernels on $X\times Y$, composition by convolution; Orlov's representability theorem (statement, L1); Bondal-Orlov reconstruction theorem when $\pm K_X$ is ample (L2, with the point-object argument); derived equivalences of abelian varieties and K3 surfaces: the Mukai lattice and the theorem of Orlov (statement, L2).
3. [MOVE:SPLIT] Semiorthogonal decompositions; exceptional objects and collections; Beilinson's theorem $D^b(\mathbb{P}^n)=\langle\mathcal O,\dots,\mathcal O(n)\rangle$ (L3); Orlov's blow-up and projective bundle formulas (L2); Hirzebruch surfaces, del Pezzo surfaces, the cubic surface.
4. [NEW] Hochschild homology and cohomology; the Hochschild-Kostant-Rosenberg isomorphism (statement, L2); the consequence that a derived equivalence preserves $\sum_{q-p=i}h^{p,q}$ for each $i$ (sums of Hodge numbers along diagonals), and the Hodge structure on the Mukai lattice of a K3 category.
5. [MOVE:OBSTRUCT] Hodge structures: the Hodge structure of weight $k$, polarization, the period domain, variation of Hodge structure and the period map (L2); the Hodge conjecture stated and the known cases (divisors, Lefschetz $(1,1)$, abelian varieties in low dimensions) (L1); the failure of $H^*$ to determine $X$ as the obstruction that the derived category repairs. Mixed Hodge structures and the deformation of singularities (L1).
6. [NEW] Bridgeland stability conditions (L2): central charge $Z$ and heart of a bounded t-structure; stability conditions on a curve and on a K3 surface via tilting; the manifold structure of the stability space (statement of Bridgeland's theorem); wall-crossing for moduli of sheaves (statement of Bayer-Macri on K3, L1).
7. [MOVE:TRANSFER] The Kuznetsov component $\mathcal A_X$ of a cubic fourfold $X\subseteq\mathbb{P}^5$: the decomposition $D^b(X)=\langle\mathcal A_X,\mathcal O,\mathcal O(1),\mathcal O(2)\rangle$; the dictionary with K3 categories (Serre functor $[2]$, Hodge structure of K3 type, the Mukai-type lattice); the conjecture that $X$ is rational iff $\mathcal A_X\simeq D^b(\text{K3})$ (Kuznetsov), and where it stands in light of the recent non-rationality claim (L1).

## Problems
**P1** [wield · compute · tags: DUALIZE] @beat-1 — Compute the Serre functor of $D^b(\mathbb{P}^n)$ and show that $\operatorname{Hom}(\mathcal O,\mathcal O(k)[j])$ is dual to $\operatorname{Hom}(\mathcal O(k),\mathcal O(-n-1)[n-j])$. *Why:* turns Serre duality into the functor that organizes the rung.
**P2** [forge · prove · tags: CHARACTERIZE] @beat-2 — Show that a derived equivalence $D^b(X)\simeq D^b(Y)$ with $X$ Fano forces $\omega_Y^{-1}$ ample, using skyscraper sheaves as point objects. *Why:* the first step of the Bondal-Orlov argument, by hand.
**P3** [wield · prove · tags: SPLIT] @beat-3 — Prove that $\mathcal O,\mathcal O(1),\mathcal O(2)$ is a full exceptional collection on $\mathbb{P}^2$ by computing Ext groups and applying Beilinson's resolution of the diagonal. *Why:* the principal example of a decomposition that is both exceptional and full.
**P4** [wield · compute · tags: TRANSLATE] @beat-4 — Compute the Hochschild homology of $\mathbb{P}^2$ via HKR and compare with the Grothendieck group of the exceptional collection. *Why:* checks that two invariants of the same category agree.
**P5** [probe · explain · tags: TRANSLATE] @beat-4 — Using that Hochschild homology is a derived invariant, show that $\sum_{q-p=i}h^{p,q}$ is a derived invariant, and check this on an abelian surface and its dual. Explain why this does not say that each $h^{p,q}$ is preserved. *Why:* separates what the derived category visibly remembers from what it may forget.
**P6** [wield · compute · tags: DUALIZE] @beat-6 — For a curve of genus $g\ge1$ write down the central charge $Z=-\deg+i\,\mathrm{rk}$ and verify the Harder-Narasimhan property of $\operatorname{Coh}$ with respect to slope stability. *Why:* the smallest example of a stability condition.
**P7** [connect · explain · tags: TRANSFER] @beat-7 — State what a rational cubic fourfold would force on $\mathcal A_X$, using the known examples with a K3 category (Pfaffian cubics), and say what the non-rationality result adds. *Why:* locates the frontier and the logical gap between the two sides.

## Leaves the reader with
- Terms: Fourier-Mukai functor and kernel; Serre functor; exceptional object and collection; semiorthogonal decomposition; Hochschild homology; Hodge structure, period map; stability condition and central charge; Kuznetsov component.
- Results: Serre functor of $D^b(X)$; Bondal-Orlov (statement); Beilinson's collection; HKR (statement); Bridgeland's manifold theorem (statement).
- Moves: TRANSLATE between $X$ and $D^b(X)$; SPLIT as semiorthogonal decomposition; TRANSFER between K3 surfaces and cubic fourfolds.

## Removal test
Without it D-AG readers cannot follow the derived-category and stability literature, nor the Hodge-theoretic and categorical approaches to rationality. D-SG and D-QA readers (Fukaya categories, mirror symmetry) lose the algebro-geometric side.

## Builder notes
Follow Huybrechts, Fourier-Mukai Transforms, chapters 1 to 6 for beats 1 to 4, Voisin for beat 5 and Macri-Schmidt for beat 6. Kuznetsov's paper and Huybrechts's later book on cubic fourfolds (check title and status at build time) for beat 7. At build time check the status of arXiv:2508.05105: it was a preprint when this was written (the arXiv page showed no journal reference), so state its claim as "claimed" until publication is checked. Pitfall: a Fourier-Mukai equivalence preserves Hodge numbers only in the combined sense of beat 4.

---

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

---

---
id: R-AC-01
title: 'Frobenius, tight closure and F-singularities'
kind: field
hours: 22
requires: [S16]
destinations: [D-AC]
moves_used: [LINEARIZE, SPLIT, BOUND, DEFORM, TRANSFER, COMPLETE]
cast: [finite-fields, polynomials, cubics]
sources: ['Ma and Polstra, F-singularities: a commutative algebra approach (book draft), www.math.purdue.edu/~ma326/F-singularitiesBook.pdf', 'Huneke, Tight Closure and Its Applications, CBMS Regional Conf. Ser. 88, AMS, 1996', 'Schwede and Tucker, A survey of test ideals, arXiv:1104.2000', 'Bruns and Herzog, Cohen-Macaulay Rings, rev. ed., Cambridge University Press, 1998', 'Brion and Kumar, Frobenius Splitting Methods in Geometry and Representation Theory, Progress in Math. 231, Birkhauser, 2005', 'Hochster and Huneke, Infinite integral extensions and big Cohen-Macaulay algebras, Ann. of Math. 135 (1992)']
---
# R-AC-01 Frobenius, tight closure and F-singularities

## Purpose
The reader learns the characteristic-$p$ toolkit: Frobenius as a probe of singularities, tight closure and test ideals, and the absolute integral closure $R^+$ as a source of big Cohen-Macaulay algebras. Afterwards the reader can read papers on F-purity, F-regularity, F-signature and Hilbert-Kunz multiplicity, and can follow how these notions are transported to characteristic zero and to mixed characteristic (R-AC-02, R-AC-04).

## Reader arrives knowing
- Depth, Cohen-Macaulay rings, regular sequences, Koszul complexes, local cohomology as defined in S16.
- Regular local rings, completion, the Krull dimension theory of T10.04.
- Finite fields and perfect fields, the Frobenius map $x\mapsto x^p$ as a ring homomorphism in characteristic $p$ (T05.04, T05.06).
- Flatness and Tor (T07.11).

## Narrative arc
- Hook: in characteristic $p$ the $p$-th power map is a ring endomorphism. Does it make $R$ a free module over itself? Kunz: exactly when $R$ is regular. Singularity is a failure of Frobenius to be flat.
- Turn: measure the failure. Ask whether $R\to F_*R$ splits (F-purity), whether every such map splits after twisting (F-regularity), whether tight closure of ideals is trivial. Each is a weakening of regularity, with a geometric meaning in characteristic $0$.
- Payoff: Fedder's criterion for hypersurfaces; F-regular rings are strongly F-regular, Cohen-Macaulay and normal; the F-signature and Hilbert-Kunz multiplicity as numerical invariants; $R^+$ is a big Cohen-Macaulay algebra in characteristic $p$ (Hochster-Huneke), the tool for R-AC-02.
- Cliffhanger: tight closure and test ideals look like multiplier ideals (R-AC-04), but no Frobenius exists in characteristic $0$.

## Beats
1. [MOVE:LINEARIZE] Frobenius functor, $F_*R$, F-finite rings; Kunz's theorem: $R$ is regular iff $F$ is flat (L3). Kernel: if Frobenius is flat, the residue field has finite projective dimension, and Serre's criterion then gives regularity [check Kunz's argument against Ma-Polstra at build time].
2. [MOVE:SPLIT] F-pure and F-split rings; Fedder's criterion for $S/I$ with $S$ regular ($F$-pure iff $(I^{[p]}:I)\not\subseteq\mathfrak m^{[p]}$) (L3); examples: cusp, node, cones over elliptic curves, Stanley-Reisner rings; F-injectivity (L2).
3. [NEW] F-regular, F-rational and F-injective rings and the implications among them; F-regular rings are normal and Cohen-Macaulay (L2); the deformation problem for F-regularity (L1); F-rational rings and rational singularities in characteristic $0$ (L1).
4. [NEW] Tight closure: definition via Frobenius and a test element, colon capturing, Briancon-Skoda (L2); test ideals; $\tau(R)$ as the smallest ideal that behaves like the multiplier ideal. The delta from integral closure: tight closure tests a power of Frobenius.
5. [MOVE:BOUND] Numerical invariants: Hilbert-Kunz multiplicity and its existence (Monsky, statement), F-signature and its characterization of F-regularity (statement, L2); behavior under regular and finite maps. Kernel: both invariants measure how fast the free summands of $F^e_*R$ grow.
6. [MOVE:COMPLETE] The absolute integral closure $R^+$ and the theorem of Hochster-Huneke that $R^+$ is a big Cohen-Macaulay algebra for an excellent local domain of characteristic $p$ (statement, L2; the proof combines colon capturing with the equality of tight closure and plus closure for parameter ideals, due to Smith). Consequences: the direct summand, monomial and canonical element conjectures in characteristic $p$.
7. [NEW] Global side (L1): Frobenius splittings of flag varieties and Schubert varieties (Mehta-Ramanathan); vanishing theorems from splittings; $F$-singularities of the projective cone.

## Problems
**P1** [forge · prove · tags: LINEARIZE] @beat-1 — Prove Kunz's theorem for a regular local ring $R=k[[x_1,\dots,x_d]]$ over a perfect field of characteristic $p$ by showing that $F_*R$ is free over $R$ of rank $p^d$, and show the converse in dimension one. *Why:* the reader forges the equivalence on which the rung stands.
**P2** [wield · compute · tags: SPLIT] @beat-2 — Use Fedder's criterion to decide for which primes $p$ the cusp $y^2=x^3$, the node $xy=0$, and the cone $x^3+y^3+z^3=0$ are F-pure. *Why:* the supersingular versus ordinary dichotomy for an elliptic curve shows up in $p\bmod3$.
**P3** [probe · counterexample · tags: SPLIT] @beat-3 — Show that F-pure rings need not be F-regular, using a cone over an elliptic curve, and find an F-regular ring that is not regular. *Why:* places the three notions at distinct levels.
**P4** [wield · prove · tags: COMPLETE] @beat-4 — Prove that in a regular ring all ideals are tightly closed. Then in $k[x,y,z]/(x^3+y^3+z^3)$ with $p\ne3$ show $z^2\in(x,y)^*$ although $z^2\notin(x,y)$ (the classical example; the hint ladder supplies the test element and the degree argument). *Why:* the first nontrivial computation of tight closure.
**P5** [wield · compute · tags: BOUND] @beat-5 — Compute the F-signature of $k[x,y]^{G}$ for $G=\mathbb{Z}/2$ acting by $-1$ and compare with $1/|G|$. *Why:* shows the invariant detecting the order of the finite group in a quotient singularity.
**P6** [connect · explain · tags: TRANSFER] @beat-6 — State the Hochster-Huneke theorem. Explain why a big Cohen-Macaulay module over a regular local ring is flat, and deduce that $R^+$ is flat over a regular local ring $R$ of characteristic $p$. *Why:* sets up the use of $R^+$ in R-AC-02.

## Leaves the reader with
- Terms: Frobenius functor; F-finite; F-pure, F-split; F-regular, F-rational, F-injective; tight closure; test element, test ideal; Hilbert-Kunz multiplicity; F-signature; absolute integral closure $R^+$; big Cohen-Macaulay algebra.
- Results: Kunz (regular iff Frobenius flat); Fedder's criterion; implications among F-singularities; Briancon-Skoda via tight closure (statement); $R^+$ is big CM in characteristic $p$ (statement and idea).
- Moves: LINEARIZE through $F_*$; BOUND by numerical invariants; COMPLETE as passage to $R^+$.

## Removal test
Without it D-AC loses its entire characteristic-$p$ strand, and R-AC-02 and R-AC-04 cannot start. D-AG readers on the minimal model program in positive characteristic and on Frobenius splittings lose the commutative-algebra side.

## Builder notes
Ma-Polstra's book is the primary text (it is a draft; check the current version). Use Huneke for the classical tight-closure picture and Schwede-Tucker for test ideals. Pitfalls: F-finiteness assumptions differ between sources, and the reduction of strongly F-regular versus weakly F-regular must be stated explicitly. Check at build time the status of the deformation of F-regularity (long open for weak F-regularity, known for strong F-regularity with extra hypotheses).

---

---
id: R-AC-02
title: 'Homological conjectures and perfectoid methods'
kind: field
hours: 24
requires: [S16, R-AC-01]
destinations: [D-AC]
moves_used: [TRANSFER, COMPLETE, OBSTRUCT, LOCALIZE, TRANSLATE, CHARACTERIZE]
cast: [padics, polynomials, integers]
sources: ['Hochster, Homological conjectures, old and new, Illinois J. Math. 51 (2007) [from memory, check]', 'Bruns and Herzog, Cohen-Macaulay Rings, rev. ed., Cambridge University Press, 1998', 'Scholze, Perfectoid spaces, Publ. Math. IHES 116 (2012)', 'Andre, La conjecture du facteur direct, arXiv:1609.00345 (Publ. Math. IHES 127, 2018)', 'Bhatt, Cohen-Macaulayness of absolute integral closures, arXiv:2008.08070', 'Heitmann and Ma, Extended plus closure in complete local rings, arXiv:1708.05761', 'Roberts, Multiplicities and Chern Classes in Local Algebra, Cambridge University Press, 1998']
---
# R-AC-02 Homological conjectures and perfectoid methods

## Purpose
The reader learns the homological conjectures of local algebra, how they were reduced to the existence of big Cohen-Macaulay algebras, and how perfectoid methods established that existence in mixed characteristic. Afterwards the reader can read the current papers on big Cohen-Macaulay algebras, extended plus closure and perfectoid singularities, and knows what remains open.

## Reader arrives knowing
- Depth, Cohen-Macaulay and Gorenstein rings, Auslander-Buchsbaum, local cohomology, Hilbert-Samuel multiplicity (S16).
- Frobenius, tight closure, $R^+$ and the Hochster-Huneke theorem in characteristic $p$ (R-AC-01).
- $p$-adic fields, completion, $\mathbb{Z}_p$ and Witt vectors as inverse limits (T10.02).
- Extensions of valuations, Krull-Akizuki and integral closure (T10.04, T10.05).

## Narrative arc
- Hook: a regular local ring $R$ and a finite extension $S$. Does $R$ split off from $S$ as an $R$-module? In equal characteristic $0$ yes by the trace, in characteristic $p$ yes by Frobenius (Hochster), in mixed characteristic only in low dimension until Andre in 2016. This is the direct summand conjecture.
- Turn: an $R$-algebra $B$, not Noetherian, on which every system of parameters of $R$ is a regular sequence is a big Cohen-Macaulay algebra; one such algebra over $R$ implies the whole cluster of conjectures. In characteristic $p$, $R^+$ provides it. In mixed characteristic, Hochster-Huneke's method fails and perfectoid theory (tilting) must substitute.
- Payoff: André's proof of the direct summand conjecture, big Cohen-Macaulay algebras in all dimensions (André, Heitmann-Ma), Bhatt's theorem that $R^+$ itself is Cohen-Macaulay modulo $p$, and the definitions of singularities by perfectoid big Cohen-Macaulay algebras.
- Cliffhanger: Serre's positivity conjecture on intersection multiplicities, and the construction of canonical (functorial) big Cohen-Macaulay algebras.

## Beats
1. [NEW] The homological conjectures: direct summand, monomial, canonical element, improved new intersection, syzygy, Bass question, Auslander zero-divisor, Serre's vanishing and positivity conjectures (statements with the known implications among them; L2). Kernel: a big CM algebra over $R$ implies the direct summand, monomial, canonical element and syzygy conjectures and several more, by counting depth.
2. [MOVE:TRANSFER] The equicharacteristic case: Hochster-Huneke show that $R^+$ in characteristic $p$ is big CM; reduction mod $p$ gives characteristic $0$ (Artin approximation, L2); Hochster's dimension $\le 3$ in mixed characteristic via Heitmann's theorem (statement, L1). The delta: nothing like Frobenius exists on a mixed characteristic ring.
3. [MOVE:COMPLETE] Perfectoid rings and tilting: perfectoid $\mathbb{Z}_p$-algebras, tilt $R^\flat=\varprojlim_{x\mapsto x^p}R/p$, the tilting equivalence of Scholze (statement, L2), almost mathematics (L2), the cyclotomic tower $\mathbb{Z}_p[p^{1/p^\infty}]$ as the model perfectoid ring. Kernel: in a perfectoid ring Frobenius on $R/p$ is surjective, so the tilt is a characteristic-$p$ perfect ring that records $R$.
4. [MOVE:LOCALIZE] André's perfectoid Abhyankar lemma: a finite cover of a perfectoid ring that is etale after inverting $f$ becomes almost etale after adjoining $f^{1/p^\infty}$ (statement, L2) and the proof of the direct summand conjecture from it: reduce to unramified complete regular local rings $V[[x_2,\dots,x_d]]$ and Kummer covers (L2). Kernel: after adjoining all $p$-power roots of $f$ the ramification along $f$ is almost gone, and almost etale covers of a perfectoid ring correspond to finite etale covers of its tilt.
5. [NEW] Big Cohen-Macaulay algebras in mixed characteristic: André's flatness lemma and the construction of a perfectoid big CM algebra (L2 statement; Bhatt's simplification, L1); the extended plus closure of Heitmann and Ma and colon-capturing in complete local rings (statement, L2); Bhatt's theorem that $R^+/p^n$ is Cohen-Macaulay for an excellent Noetherian domain $R$ (statement, L1: log prismatic cohomology is beyond the ladder).
6. [MOVE:TRANSLATE] Consequences and the dictionary: singularities defined by perfectoid big CM algebras (Ma-Schwede); perfectoid purity (Bhatt-Ma-Patakfalvi-Schwede-Tucker-Waldron-Witaszek); why these definitions reproduce klt singularities and multiplier ideals in characteristic $0$ (statements, L1; check at build time); the link to the minimal model program in mixed characteristic (R-AG-04 beat 7).
7. [MOVE:OBSTRUCT] What remains open: Serre positivity, the full strength of tight-closure-like properties in mixed characteristic, whether big CM algebras can be made canonical (functorial). Roberts's work on vanishing, Gabber's observations. Check at build time (L1).

## Problems
**P1** [forge · prove · tags: OBSTRUCT] @beat-1 — Show that the direct summand conjecture holds for $R\to S$ with $S$ a finite extension when $R$ contains $\mathbb{Q}$ (trace argument) and when $S$ is a domain module-finite over a regular ring of characteristic $p$ via Frobenius. *Why:* the two classical cases that fail to extend.
**P2** [wield · prove · tags: OBSTRUCT] @beat-1 — Show that a big Cohen-Macaulay algebra $B$ over a regular local ring $R$ is faithfully flat over $R$. Deduce that $R\to S$ splits for every module-finite extension $S$ for which a big Cohen-Macaulay $S$-algebra exists. *Why:* the reduction the whole rung relies on.
**P3** [wield · compute · tags: COMPLETE] @beat-3 — Show that $\mathbb{Z}_p[p^{1/p^\infty}]^\wedge$ is perfectoid and compute its tilt as $\mathbb{F}_p[[t^{1/p^\infty}]]$. *Why:* the standard example behind tilting.
**P4** [wield · prove · tags: LOCALIZE] @beat-4 — State and prove the classical Abhyankar lemma for a discrete valuation ring and a Kummer extension, then explain the corresponding statement in the perfectoid setting. *Why:* the reader sees why adjoining $p$-power roots tames ramification.
**P5** [connect · explain · tags: TRANSFER] @beat-2 — List which steps of the Hochster-Huneke proof of big CM algebras use Frobenius and say which perfectoid substitute is used for each. *Why:* locates exactly the break in the dictionary.
**P6** [probe · explain · tags: OBSTRUCT] @beat-7 — For which of the nine conjectures in beat 1 does the existence of a big CM algebra give the result immediately and for which does it not? *Why:* separates what is settled from what is only reduced.

## Leaves the reader with
- Terms: homological conjectures; big Cohen-Macaulay algebra; perfectoid ring; tilt; almost mathematics; Abhyankar lemma; plus closure, extended plus closure; perfectoid purity.
- Results: existence of big Cohen-Macaulay algebras in all characteristics (statement, André and the constructions that followed); direct summand conjecture (statement); Bhatt's theorem (statement).
- Moves: TRANSFER with its dictionary break; COMPLETE through tilting.

## Removal test
Without it D-AC loses its flagship result of the past decade and R-AC-04's mixed-characteristic statements. D-NTA readers lose the entry to perfectoid methods from the algebra side, though their own rung R-NTA covers perfectoid spaces.

## Builder notes
Hochster's survey carries beat 1; Scholze's paper and Bhatt's expository account (check title at build time) carry beat 3; André's paper and Heitmann-Ma carry beats 4 and 5. Pitfalls: the existence theorem has several proofs, and the statement about $R^+$ being Cohen-Macaulay depends on the version (mod $p$ versus integral). Do not state Serre positivity as solved. Keep the perfectoid material at L2 and treat prismatic methods as L1.

---

---
id: R-AC-03
title: 'Combinatorial commutative algebra and free resolutions'
kind: field
hours: 20
requires: [S16]
destinations: [D-AC]
moves_used: [DEFORM, COMPUTE, ENCODE, DOUBLE-COUNT, OBSTRUCT, BOUND]
cast: [polynomials, graphs, solids]
sources: ['Miller and Sturmfels, Combinatorial Commutative Algebra, GTM 227, Springer, 2005', 'Eisenbud, The Geometry of Syzygies, GTM 229, Springer, 2005', 'Peeva, Graded Syzygies, Algebra and Applications 14, Springer, 2011', 'Herzog and Hibi, Monomial Ideals, GTM 260, Springer, 2011', 'Stanley, Combinatorics and Commutative Algebra, 2nd ed., Birkhauser, 1996', 'Eisenbud and Schreyer, Betti numbers of graded modules and cohomology of vector bundles, J. Amer. Math. Soc. 22 (2009), arXiv:0712.1843', 'Ananyan and Hochster, Small subalgebras of polynomial rings and Stillman''s conjecture, arXiv:1610.09268']
---
# R-AC-03 Combinatorial commutative algebra and free resolutions

## Purpose
The reader learns to read a polynomial ideal through its monomial degenerations, and to read its free resolution through numbers. Afterwards the reader can compute with Stanley-Reisner rings, Hilbert series and Betti tables, can use a computer algebra system as an instrument rather than a black box, and can read papers on Boij-Soderberg theory, Stillman's conjecture and the commutative algebra behind the $g$-theorem.

## Reader arrives knowing
- Free resolutions, Betti numbers, projective dimension, Auslander-Buchsbaum, Koszul complex (S16).
- Hilbert functions and the Hilbert series of a graded module, and Grobner bases in the form given in S16.
- Cohen-Macaulay rings and their characterizations by depth (S16).
- Counting with generating functions and Catalan-type bijections (T01.05, T11.01).
- Simplicial complexes and their face numbers (T07.10; Euler characteristic by double counting).

## Narrative arc
- Hook: an ideal of a polynomial ring in many variables is an infinite object, but a finite pattern of exponents, a monomial ideal, is a combinatorial one. A computer can resolve it, and its Betti table reads like a recipe.
- Turn: every ideal degenerates to a monomial ideal with the same Hilbert function and no smaller Betti numbers (upper semicontinuity), so statements about all ideals can be proved or at least bounded on monomial ideals.
- Payoff: Stanley-Reisner rings and Hochster's formula connecting the resolution of a face ring to the topology of the complex; Cohen-Macaulayness of the face ring as a topological condition (Reisner); the face-number counts of spheres packaged in the $h$- and $g$-vectors; the Boij-Soderberg decomposition of Betti tables.
- Cliffhanger: Stillman's question was whether projective dimension is bounded in terms of the degrees of generators alone. The answer, independent of the number of variables, required a new idea (Ananyan-Hochster), and the combinatorial $g$-conjecture was proved only through Kahler-style methods (Adiprasito).

## Beats
1. [MOVE:COMPUTE] Monomial ideals; Hilbert series by inclusion-exclusion; polarization; the Taylor resolution and its minimal subresolutions; the Eliahou-Kervaire resolution for stable ideals (L3); computing a resolution in Macaulay2 or Singular and reading the Betti table (practical). Kernel: the Taylor complex is the simplicial chain complex of the full simplex on the generators, labeled by lcms.
2. [MOVE:DEFORM] Initial ideals and Grobner degenerations: the Hilbert function is preserved; Betti numbers can only go up under degeneration (statement, L2); generic initial ideals and the Bayer-Stillman criterion for regularity (L2); Castelnuovo-Mumford regularity and the Eisenbud-Goto characterization via local cohomology. Kernel: a flat family over $\mathbb{A}^1$ with special fiber the initial ideal, and semicontinuity of Tor. The Eisenbud-Goto regularity conjecture and its refutation (McCullough-Peeva, J. Amer. Math. Soc. 31 (2018)) (L1).
3. [MOVE:ENCODE] Stanley-Reisner rings $k[\Delta]$: face numbers, $f$-vector, $h$-vector, Hilbert series $\sum h_i t^i/(1-t)^d$ (L3); Hochster's formula for Betti numbers in terms of reduced homology of induced subcomplexes (L3 proof); Reisner's criterion for Cohen-Macaulayness; shellable implies CM. Kernel: the multigraded structure turns Tor into simplicial homology of links.
4. [MOVE:DOUBLE-COUNT] The $g$-theorem for simplicial polytopes (Stanley, via the hard Lefschetz theorem on a toric variety, statement and idea, L2) and the $g$-conjecture for spheres, now a theorem of Adiprasito (arXiv:1812.10454), with the Lefschetz property of face rings as the algebraic content (L1 to L2). Delta: Lefschetz without a variety.
5. [NEW] Toric and lattice ideals: binomial ideals from a lattice, normal semigroup rings and Hochster's theorem that normal affine semigroup rings are Cohen-Macaulay (statement); Hilbert polynomial of a lattice polytope (Ehrhart, L2).
6. [MOVE:BOUND] Betti tables as points of a cone: pure resolutions, Boij-Soderberg decomposition and the Eisenbud-Schreyer theorem (statement, L2) with its duality with cohomology tables of vector bundles on projective space (L1); consequences for multiplicity (Huneke-Srinivasan).
7. [MOVE:OBSTRUCT] Stillman's conjecture: bounded projective dimension. The strength of a polynomial and the theorem of Ananyan-Hochster (L1); the later proofs by Erman-Sam-Snowden via big polynomial rings (statement, L1). What it says: the obstruction to a short resolution is a bounded number of "special" generators.

## Problems
**P1** [forge · prove · tags: COMPUTE] @beat-1 — Prove that the Taylor complex of a monomial ideal is exact and compute its Betti numbers for $(x^2,xy,y^2)$ and for $(xy,yz,zx)$, comparing with the minimal resolution. *Why:* the reader builds the first resolution and sees minimality fail.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Using Macaulay2 or Singular, resolve the ideal of the twisted cubic and of the $2\times2$ minors of a generic $2\times3$ matrix, and explain the Betti table. *Why:* the first use of the computer as an instrument, with a table the reader must interpret.
**P3** [wield · compute · tags: ENCODE] @beat-3 — Compute the Hilbert series and Betti numbers of the Stanley-Reisner ring of the boundary of a pentagon and of the 5-cycle with a chord by Hochster's formula. *Why:* topology of induced subcomplexes read off resolutions.
**P4** [forge · prove · tags: ENCODE] @beat-3 — Show that a simplicial complex has Cohen-Macaulay face ring in the case of a $1$-dimensional complex iff it is connected, and show that a triangulated disc has a Cohen-Macaulay face ring that is not Gorenstein. *Why:* the two sides of Reisner's criterion in the easiest cases.
**P5** [wield · compute · tags: DOUBLE-COUNT] @beat-4 — Compute the $h$-vector of the boundary of the octahedron and of the icosahedron and verify the Dehn-Sommerville relations and the $g$-theorem inequalities. *Why:* the solids of the cast return as face numbers.
**P6** [probe · compute · tags: DEFORM] @beat-2 — With Macaulay2 compare the Betti tables of the ideal of $2\times2$ minors of a generic $2\times3$ matrix and of its initial ideals for degrevlex and for lex, and report where the inequality is strict. Explain with semicontinuity. *Why:* shows that degeneration can lose information; the builder must verify the example before use.
**P7** [connect · explain · tags: BOUND] @beat-6 — Write the Betti table of $k[x,y]/(x^2,xy^2,y^3)$ as a positive rational combination of the pure Betti tables with degree sequences $(0,2,4)$ and $(0,3,4)$. *Why:* the first Boij-Soderberg decomposition.

## Leaves the reader with
- Terms: monomial ideal; Taylor and Eliahou-Kervaire resolutions; initial ideal; Castelnuovo-Mumford regularity; Stanley-Reisner ring; $f$-, $h$-, $g$-vector; shellable, Cohen-Macaulay complex; toric ideal; pure resolution; Betti table; Boij-Soderberg cone; strength.
- Results: Hochster's formula; Reisner's criterion; $g$-theorem (statement); semicontinuity of Betti numbers; Boij-Soderberg decomposition (statement); Stillman's conjecture (statement).
- Moves: COMPUTE as an experimental method; DEFORM to monomial ideals; ENCODE through Hilbert series.

## Removal test
Without it D-AC loses the combinatorial and computational strand, and D-CO readers on algebraic combinatorics and matroids (where this rung is optional) lose the algebra of face rings.

## Builder notes
Miller-Sturmfels is the main text for beats 1, 3, 5; Eisenbud's Geometry of Syzygies for beats 2, 6, 7. Beat 4 draws on Stanley's book for the $g$-theorem and cites Adiprasito for the sphere case (check whether any gap or later corrections have been noted). Macaulay2 or Singular is required; the builder should script exercises. Pitfall: Betti numbers depend on the field in the topological examples (the face ring of $\mathbb{RP}^2$ triangulations is the standard case).

---

---
id: R-AC-04
title: 'Local cohomology, D-modules and multiplier ideals'
kind: field
hours: 22
requires: [S16, S03, R-AC-01]
destinations: [D-AC]
moves_used: [DUALIZE, LOCALIZE, TRANSFER, OBSTRUCT, DEFORM, BOUND]
cast: [polynomials, cubics, finite-fields]
sources: ['Iyengar, Leuschke, Leykin, Miller, Miller, Singh and Walther, Twenty-Four Hours of Local Cohomology, GSM 87, AMS, 2007', 'Brodmann and Sharp, Local Cohomology, 2nd ed., Cambridge Studies in Adv. Math. 136, Cambridge University Press, 2013', 'Coutinho, A Primer of Algebraic D-modules, LMS Student Texts 33, Cambridge University Press, 1995', 'Lazarsfeld, Positivity in Algebraic Geometry II, ch. 9 to 11, Springer, 2004', 'Hara and Yoshida, A generalization of tight closure and multiplier ideals, Trans. AMS 355 (2003), arXiv:math/0211008', 'Bhatt, Blickle, Lyubeznik, Singh and Zhang, Stabilization of the cohomology of thickenings, arXiv:1605.09492', 'Ma and Schwede, Singularities in mixed characteristic via perfectoid big Cohen-Macaulay algebras, arXiv:1806.09567']
---
# R-AC-04 Local cohomology, D-modules and multiplier ideals

## Purpose
The reader meets the three places where commutative algebra touches differential operators and analytic singularity theory: local cohomology as a measure of how an ideal fails to be a complete intersection, holonomic D-modules as the finiteness engine in characteristic $0$, and multiplier ideals as the characteristic-$0$ twin of test ideals. Afterwards the reader can read papers on Lyubeznik numbers, Bernstein-Sato polynomials, uniform symbolic powers, and the comparison of singularities across characteristics.

## Reader arrives knowing
- Local cohomology, depth and Cohen-Macaulay modules, Matlis duality (S16).
- Schemes, blow-ups and the language of resolutions of singularities, canonical sheaf (S03).
- Frobenius, F-purity, test ideals, F-regularity (R-AC-01).
- Derivatives and differential operators as operators on polynomial rings (T04.04, T10.03).

## Narrative arc
- Hook: for a prime ideal $I$ in a polynomial ring, how many equations cut out $V(I)$ set-theoretically? Local cohomology $H^i_I(R)$ vanishes above that number, so its nonvanishing is a lower bound. The classical example is a pair of skew lines in $\mathbb{P}^3$, which no two surfaces cut out, detected by $H^3_I\neq0$.
- Turn: $H^i_I(R)$ is not finitely generated, yet in characteristic $0$ it is a holonomic D-module, hence has finite length and finitely many associated primes. In characteristic $p$ the same finiteness comes from Frobenius.
- Payoff: Bernstein-Sato polynomials, multiplier ideals defined by a log resolution, Skoda and Briancon-Skoda, uniform bounds on symbolic powers (Ein-Lazarsfeld-Smith and Hochster-Huneke), and the comparison $\tau(\mathfrak a^t)=\mathcal J(\mathfrak a^t)$ after reduction modulo large $p$ (Hara-Yoshida).
- Cliffhanger: in mixed characteristic neither a log resolution nor Frobenius is available, and perfectoid big Cohen-Macaulay algebras (R-AC-02) supply a candidate definition of a multiplier ideal.

## Beats
1. [MOVE:DUALIZE] Local cohomology as derived functor of $\Gamma_I$, by Cech complexes (L3) and by $\varinjlim\operatorname{Ext}(R/I^n,-)$; Matlis duality and the local duality theorem (L2); Hartshorne-Lichtenbaum vanishing and the cohomological dimension (statement); Hartshorne's example: $H^3_I(R)\neq0$ for the ideal of two skew lines (L2).
2. [NEW] The Weyl algebra $A_n$, D-modules, characteristic variety and holonomic modules (Bernstein inequality, L2); holonomic modules have finite length (L2); $R_f$ and local cohomology are holonomic over a polynomial ring in characteristic $0$, hence have finitely many associated primes (L2: statement, with the case of one equation proved). Lyubeznik numbers as invariants of a singularity (L1).
3. [MOVE:TRANSFER] The characteristic-$p$ counterpart: F-modules and F-finite modules, the theorem that $H^i_I(R)$ has finitely many associated primes and finite Bass numbers over a regular ring (statement, L2); the failure of finiteness in general (Katzman's example, L1); the dictionary between D-modules and F-modules.
4. [NEW] The Bernstein-Sato polynomial $b_f(s)$ of a function: existence, roots negative rational, the relation to the log canonical threshold as the largest root (statement, L2); computing $b_f$ for $f=x^2+y^3$ (L3).
5. [MOVE:LOCALIZE] Multiplier ideals $\mathcal J(\mathfrak a^c)=\pi_*\mathcal O_Y(K_{Y/X}-\lfloor c\cdot F\rfloor)$ via a log resolution (L3 definition); jumping numbers and the log canonical threshold; Nadel vanishing from Kawamata-Viehweg (statement, L2); Skoda and Briancon-Skoda; the subadditivity theorem; uniform symbolic power containment $I^{(hn)}\subseteq I^n$ with $h$ the big height (L2 statement and proof idea).
6. [MOVE:BOUND] Test ideals versus multiplier ideals: Hara-Yoshida's theorem that $\tau(\mathfrak a^c)$ agrees with $\mathcal J(\mathfrak a^c)$ for $p\gg0$, for $\mathbb{Q}$-Gorenstein normal rings (statement, L2); F-pure thresholds and the connection of the log canonical threshold to the limit of F-pure thresholds (L1). The delta from R-AC-01: reduction modulo $p$ and its limits.
7. [MOVE:OBSTRUCT] What is open and what is new (L1): cohomology of thickenings and Kodaira vanishing for them (Bhatt-Blickle-Lyubeznik-Singh-Zhang); Ma-Schwede's perfectoid multiplier and test ideals in mixed characteristic; the relation of the Bernstein-Sato polynomial to Hodge-theoretic invariants. Check the current state at build time.

## Problems
**P1** [forge · prove · tags: DUALIZE] @beat-1 — Show that $H^i_I(R)=0$ for $i>n$ when $I$ is generated up to radical by $n$ elements, using the Cech complex. Then for $I=(x,y)\cap(z,w)\subseteq k[x,y,z,w]$ use Mayer-Vietoris and $H^4_{\mathfrak m}\neq0$ to show $H^3_I(R)\neq0$, so the two skew lines are not a set-theoretic complete intersection. *Why:* the reader uses local cohomology as a lower bound on the number of equations.
**P2** [wield · compute · tags: DUALIZE] @beat-1 — Compute $H^i_{(x,y)}(k[x,y,z])$ for all $i$ and describe it as a module over $k[x,y,z]$. *Why:* the first computation, showing non-finite generation.
**P3** [forge · prove · tags: LOCALIZE] @beat-2 — Show that $R_f$ for $f\in k[x_1,\dots,x_n]$ in characteristic $0$ is a holonomic $A_n$-module when $n=1$, and find its composition series for $f=x$. *Why:* the base case of holonomicity of localization.
**P4** [wield · compute · tags: LOCALIZE] @beat-4 — Compute the Bernstein-Sato polynomial of $x^2+y^3$ and read off the log canonical threshold. *Why:* the standard example of a non-smooth singularity with explicit roots.
**P5** [wield · compute · tags: LOCALIZE] @beat-5 — Compute $\mathcal J(\mathfrak a^c)$ for $\mathfrak a=(x^a,y^b)$ in two variables via a log resolution, and find its jumping numbers. *Why:* the explicit definition used on a case where the answer is a monomial ideal.
**P6** [probe · counterexample · tags: TRANSFER] @beat-6 — Compute the F-pure thresholds of $x^2+y^3$ for small primes $p$ and compare with $5/6$. *Why:* shows the dependence on $p$ and the limit statement.
**P7** [connect · explain · tags: OBSTRUCT] @beat-5 — Show that $I^{(2n)}\subseteq I^n$ for a prime ideal of codimension $2$ in a regular ring using multiplier ideals or test ideals, and say what the proof needs of the ring. *Why:* the Ein-Lazarsfeld-Smith theorem in its simplest case.

## Leaves the reader with
- Terms: local cohomology; cohomological dimension; Weyl algebra, D-module, holonomic; F-module; Lyubeznik number; Bernstein-Sato polynomial; log canonical threshold; multiplier ideal; jumping number; F-pure threshold; symbolic power.
- Results: finiteness of associated primes of local cohomology over regular rings; Bernstein-Sato existence (statement); Nadel vanishing (statement); uniform symbolic powers; test ideal equals multiplier ideal for large $p$ (statement).
- Moves: DUALIZE through local duality; LOCALIZE via resolutions; TRANSFER between characteristics.

## Removal test
Without it D-AC loses its analytic and characteristic-$0$ link and the reader cannot read papers that compare singularity invariants across characteristics. D-AG loses multiplier ideals (R-AG-04 refers to them).

## Builder notes
Follow Iyengar et al. for beats 1 to 3 and Lazarsfeld II for beat 5. For D-modules use Coutinho or the book of Hotta, Takeuchi and Tanisaki (check citation) for the holonomic theory. Pitfalls: the definition of the multiplier ideal depends on $\lfloor\cdot\rfloor$ conventions; test ideals in the non-$\mathbb{Q}$-Gorenstein case need care. Check at build time the Mayer-Vietoris computation in P1 against Iyengar et al.

---

---
id: D-RA
title: 'Rings and algebras'
arxiv: math.RA
msc: ['16', '17A', '16G', '16S', '16K']
ladder: [S02, S36, R-RA-01, R-RA-02, R-RA-03, F1, F2]
optional: [S16, S03]
hours: 176
as_of: '2026-12'
---
# D-RA Rings and algebras

## Scope
Rings and algebras studies associative and nonassociative algebraic structures where multiplication need not commute. Its main branches, as this ladder sees them:
- Noncommutative ring theory: radicals, Noetherian rings, Gelfand-Kirillov dimension, nil rings and growth.
- Division algebras and central simple algebras: Brauer groups and the period-index problem.
- Representation theory of finite-dimensional algebras: quivers, Auslander-Reiten theory, tilting, $\tau$-tilting, cluster categories.
- Noncommutative algebraic geometry: graded rings, noncommutative projective schemes, Calabi-Yau algebras, noncommutative resolutions.
- Nonassociative algebras: Lie algebras (including characteristic $p$), Jordan algebras, composition algebras.
- Hopf algebras and quantum groups (shared with D-QA).

Neighbors: D-RT (representations, Hecke algebras), D-AC (commutative algebra), D-AG (noncommutative geometry and derived categories), D-QA (Hopf algebras), D-GR (group rings, Burnside-type problems), D-NTA (Brauer groups and arithmetic), D-OA (operator algebras).

## The ladder
Trunk prerequisites: T05.07 and T05.11 (modules, semisimple algebras), T05.12 (tensor products), T07.11 (homological algebra), T10.03 (commutative algebra and the Nullstellensatz). Hours are planned reader time.
1. S02 Spectral sequences and derived categories (22 h): the language for derived equivalence and Calabi-Yau structures.
2. S36 Quivers, Hopf algebras and quantum groups (22 h): quiver representations, Gabriel's theorem, Auslander-Reiten theory, Hopf algebras, cluster algebras at L2.
3. R-RA-01 Noncommutative rings, central simple algebras and Brauer groups (24 h): general ring theory, division algebras, nil rings, composition algebras.
4. R-RA-02 Finite-dimensional algebras: tilting, $\tau$-tilting and cluster categories (24 h): quivers with relations, derived equivalence, mutation, Kac polynomials.
5. R-RA-03 Noncommutative projective geometry and Calabi-Yau algebras (24 h): Artin-Zhang Proj, AS-regular algebras, Calabi-Yau algebras, noncommutative resolutions, cancellation problems.
6. F1 Frontier map (20 h), F2 Apprenticeship (40 h).

Optional: S16 Commutative algebra II (20 h), for readers heading to regular rings, Cohen-Macaulay modules and Artin-Schelter regularity in depth; S03 Schemes I (24 h), for readers who want Artin-Zhang's theory beside sheaves on schemes. About 176 hours with F1 and F2, shorter than most ladders because the field's on-ramp is shorter. The ladder is not ordered by difficulty: R-RA-01 can be read after the trunk alone, and a reader headed for the representation theory of algebras can start R-RA-02 after S36 and S02.

## Frontier seed
### Landmark results
Identifiers were looked up on arXiv in December 2026. Journal references marked [from memory] were not opened.
- **$\tau$-tilting theory.** Adachi, Iyama and Reiten introduce $\tau$-tilting theory, completing tilting theory from the viewpoint of mutation: support $\tau$-tilting modules have exactly two complements. Compos. Math. 150 (2014) [from memory], arXiv:1210.1036. Demonet, Iyama and Jasso study $\tau$-tilting finite algebras, bricks and $g$-vectors, IMRN 2019, arXiv:1503.00285. Brustle, Smith and Treffinger develop wall-and-chamber structures, Adv. Math. 354 (2019), arXiv:1805.01880; Kaipel and Treffinger continue, arXiv:2302.12699 (2023).
- **Quivers with potential and cluster categories.** Derksen, Weyman and Zelevinsky (Selecta Math. 14 (2008) [from memory], arXiv:0704.0649); Amiot, generalized cluster categories (arXiv:0805.1035); Iyama and Reiten, Fomin-Zelevinsky mutation and tilting modules over Calabi-Yau algebras, Amer. J. Math. 130 (2008), arXiv:math/0605136.
- **Kac polynomials.** Hausel, Letellier and Rodriguez-Villegas give a cohomological interpretation of Kac polynomials and prove a conjecture of Kac from 1982 (positivity), arXiv:1204.2375. Davison and Meinhardt prove integrality and wall-crossing for Donaldson-Thomas theory of quivers with potential via the cohomological Hall algebra, arXiv:1601.02479.
- **Stability and scattering.** Bridgeland, Scattering diagrams, Hall algebras and stability conditions, arXiv:1603.00416.
- **Noncommutative crepant resolutions.** Van den Bergh, Three-dimensional flops and noncommutative rings, Duke Math. J. 122 (2004), arXiv:math/0207170; Ginzburg, Calabi-Yau algebras, arXiv:math/0612139.
- **Noncommutative surfaces.** Rogalski, Sierra and Stafford classify orders in the Sklyanin algebra. Algebra Number Theory 9 (2015), arXiv:1308.2213.
- **Cancellation and Dixmier.** Bell and Zhang resolve noncommutative Zariski cancellation affirmatively for finitely generated domains of Gelfand-Kirillov dimension two over $\mathbb C$, and for several classes of Artin-Schelter regular algebras, arXiv:1601.04625; survey, Huang, Tang and Wang, arXiv:2304.05914 (2023). Belov-Kanel and Kontsevich prove the Jacobian conjecture is stably equivalent to the Dixmier conjecture, Mosc. Math. J. 7 (2007), arXiv:math/0512171.
- **Nil algebras and growth.** Lenagan and Smoktunowicz construct a nil algebra over a countable field with finite nonzero Gelfand-Kirillov dimension, arXiv:math/0505141 (J. Amer. Math. Soc. 2007 [from memory]).
- **Period-index.** Lieblich on arithmetic surfaces, J. Reine Angew. Math. 659 (2011), arXiv:math/0702240; de Jong and Perry prove, conditional on the Lefschetz standard conjecture in degree 2, that the index of a Brauer class divides a fixed power of its period uniformly in smooth families, arXiv:2212.12971 (2022).
- **Modular Lie algebras.** Premet and Strade announce the classification of finite-dimensional simple Lie algebras over an algebraically closed field of characteristic $p>3$: classical, Cartan type, or Melikian algebras in characteristic 5, arXiv:math/0601380.
- **Symplectic reflection algebras.** Etingof and Ginzburg, arXiv:math/0011114.

### Active programs and open problems
- Koethe's conjecture (a nil ring's matrix ring or polynomial ring is nil): status to be checked at build time [unverified].
- Classifying noncommutative projective surfaces and curves.
- Zariski cancellation in higher Gelfand-Kirillov dimension and for Poisson algebras.
- $\tau$-tilting finiteness criteria and wall-and-chamber structures; relations to stability conditions.
- Period-index conjecture for fields of transcendence degree 2 and for function fields of surfaces (de Jong's theorem for function fields of surfaces over algebraically closed fields [from memory], and later work); the unconditional general case.
- Classification of simple Lie algebras in characteristic 2 and 3 [unverified].
- Jacobian and Dixmier conjectures.

### On-ramps
- Lam, A First Course in Noncommutative Rings (Springer, 2001); McConnell and Robson, Noncommutative Noetherian Rings (AMS, 2001).
- Gille and Szamuely, Central Simple Algebras and Galois Cohomology (CUP, 2017).
- Assem, Simson and Skowronski, Elements of the Representation Theory of Associative Algebras, vol. 1 (CUP, 2006).
- Stafford and Van den Bergh, Noncommutative curves and noncommutative surfaces, Bull. Amer. Math. Soc. 38 (2001).
- Krause and Lenagan, Growth of Algebras and Gelfand-Kirillov Dimension (AMS, 2000).

### Where the field talks
arXiv math.RA with cross-lists to math.RT, math.AG and math.QA; journals Journal of Algebra, Algebra and Number Theory, Advances in Mathematics, Transactions of the AMS; workshops on representation theory of algebras (ICRA, held every two years [from memory]) and on noncommutative algebraic geometry (Oberwolfach, names [unverified]).

## F1 Frontier map: instructions for this field
Search arXiv math.RA and the relevant cross-lists for the last 24 months. Cover at least: (1) $\tau$-tilting, silting and stability; (2) cluster categories and their generalizations; (3) noncommutative projective geometry and Artin-Schelter regular algebras; (4) Calabi-Yau algebras and noncommutative resolutions; (5) nil rings and growth; (6) period-index and the Brauer group; (7) Hopf algebras and tensor categories (with D-QA). Tie each technique to R-RA-01, R-RA-02 or R-RA-03, and say plainly when a technique (derived algebraic geometry, motivic methods) is beyond the ladder. Open every paper, state the date, and check the status of Koethe's conjecture.

## F2 Apprenticeship: candidate papers and starter questions
Candidates, readable from this ladder:
- Adachi-Iyama-Reiten, $\tau$-tilting theory: reproduce the bijection between support $\tau$-tilting modules and two-term silting complexes in the representation-finite hereditary case.
- Demonet-Iyama-Jasso, $\tau$-tilting finite algebras, bricks and $g$-vectors: reproduce the $g$-vector fan for a small algebra.
- Bell-Zhang, Zariski cancellation problem for noncommutative algebras: reproduce the argument in the Gelfand-Kirillov-dimension-two case.
- Lenagan-Smoktunowicz, An infinite dimensional affine nil algebra with finite Gelfand-Kirillov dimension: read as far as the construction allows; this paper may be at the edge of the ladder.

Starter exercises: compute the support $\tau$-tilting poset for a Nakayama algebra of Loewy length 2 and 3 and check against the literature; classify central simple algebras of degree 4 over $\mathbb Q_p$ and check period equals index; compute the Hilbert series and point scheme of a given 3-dimensional Artin-Schelter regular algebra; decide cancellation for a small family. Search before calling any variation open; most low-rank questions are answered.

## Honest notes
- The skeleton listed four field-rung topics; I wrote three. Nonassociative algebras (Lie algebras in characteristic $p$, Jordan algebras) are one beat of R-RA-01, read for statements only, and a reader aiming at Jordan theory or modular Lie algebras needs a further rung. Hopf algebras are only in S36.
- Quiver varieties and the Kac polynomial, Hall algebras, and cohomological Hall algebras are all L1 here; the deeper theory belongs to D-RT and D-AG.
- The ladder reaches the statements of the period-index and nil-ring problems but not their proofs.
- Journals marked [from memory] were not opened. The 2026 arXiv listings showed entries I did not confirm and so do not cite.
- Unverified: the current status of Koethe's conjecture and of characteristic 2 and 3 Lie algebras.

---

---
id: R-RA-01
title: 'Noncommutative rings, central simple algebras and Brauer groups'
kind: field
hours: 24
requires: [T05.11, T05.12, T07.11, T05.07]
destinations: [D-RA]
moves_used: [OBSTRUCT, LOCALIZE, EXTEND, GLUE, CHARACTERIZE, TRANSFER]
cast: [three-sphere, matrices-2x2, polynomials, padics, finite-fields]
sources: ['Lam, A First Course in Noncommutative Rings, 2nd ed., Springer GTM 131 (2001)', 'McConnell and Robson, Noncommutative Noetherian Rings, AMS Graduate Studies in Mathematics 30 (2001)', 'Krause and Lenagan, Growth of Algebras and Gelfand-Kirillov Dimension, rev. ed., AMS Graduate Studies in Mathematics 22 (2000)', 'Gille and Szamuely, Central Simple Algebras and Galois Cohomology, 2nd ed., Cambridge University Press (2017)', 'de Jong and Perry, The period-index problem and Hodge theory, arXiv:2212.12971 (2022)']
---
# R-RA-01 Noncommutative rings, central simple algebras and Brauer groups

## Purpose
The trunk's rings were commutative, with noncommutativity met only in matrix algebras and group algebras. This rung gives the structure theory of general rings: radicals, Noetherian rings and localization without commutativity, growth, and the classification of division algebras by the Brauer group. Afterwards the reader can read papers on rings and algebras and see which questions are classical, solved, or open.

## Reader arrives knowing
- Semisimple rings, Artin-Wedderburn, the Jacobson radical and the group algebra (T05.11).
- Modules over a ring, the structure theorem over a principal ideal domain (T05.07); tensor products of algebras (T05.12).
- Derived functors, Ext and Tor (T07.11).
- Cast: quaternions and the 3-sphere (`three-sphere`), $\mathbb{Q}_p$ (`padics`), $\mathbb F_q$.

## Narrative arc
- Hook: Frobenius showed in 1878 that the only finite-dimensional real division algebras are $\mathbb R$, $\mathbb C$ and the quaternions. Which fields have more, and how many?
- Turn: tensoring two central simple algebras gives a third. The classes form a group, the Brauer group, and the group measures the obstruction to a field being "algebraically complete" for algebras.
- Payoff: division algebras over $\mathbb Q_p$, $\mathbb R$, finite fields and number fields are classified, and the open period-index problem is a precise statement about how far the classification extends.
- Cliffhanger: a ring need not be commutative, semisimple or even Noetherian, and some of the simplest questions about nil rings are still open.

## Beats
1. [NEW] General rings: left versus right modules, prime, primitive and semiprimary rings, the Jacobson density theorem, lifting idempotents, projective covers and Nakayama (L3). Kernel: the radical of an Artinian ring is nilpotent and the quotient is semisimple.
2. [MOVE:LOCALIZE] Noetherian rings: Weyl algebras and enveloping algebras as examples (cast `polynomials`: $[x,\partial]=1$), Ore localization, Goldie's theorem (L2), Gelfand-Kirillov dimension and Bernstein's inequality (L3 for the first Weyl algebra). Delta from the commutative case: one must ask for the Ore condition.
3. [MOVE:CHARACTERIZE] Central simple algebras: Skolem-Noether, the double centralizer theorem, splitting fields, cyclic algebras $(a,b)_\omega$, quaternion algebras (L3). The Brauer group $\mathrm{Br}(k)$ as GLUE of classes under $\otimes$: $\mathrm{Br}(\mathbb R)=\mathbb Z/2$, $\mathrm{Br}(\mathbb F_q)=0$, $\mathrm{Br}(\mathbb Q_p)=\mathbb Q/\mathbb Z$, and the exact sequence of class field theory for $\mathbb Q$ (statements; L2).
4. [MOVE:OBSTRUCT] $\mathrm{Br}(k)=H^2(\mathrm{Gal}(\bar k/k),\bar k^\times)$ stated; crossed products; period divides index and index divides a power of period. The Merkurjev-Suslin theorem that every element of the $n$-torsion is a sum of symbols (L1). The period-index problem for function fields of surfaces: de Jong, Lieblich, de Jong-Perry (L1, from the abstracts).
5. [MOVE:TRANSFER] Nil rings: Jacobson radical against nil radical, Kurosh and Burnside-type problems, Golod-Shafarevich algebras (statement; L2), Koethe's conjecture and its equivalent forms (L1), and the affine nil algebra of finite Gelfand-Kirillov dimension (Lenagan-Smoktunowicz, L1).
6. [MOVE:EXTEND] Nonassociative algebras: composition algebras, the Cayley-Dickson doubling, Hurwitz's theorem that they have dimension 1, 2, 4 or 8 (L2), octonions inside the quaternions' world, and the shape of Jordan and modular Lie algebras (Premet-Strade for characteristic above 3; L1).

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Prove that for an Artinian ring $R$ the radical is nilpotent and $R/\mathrm{rad}(R)$ is semisimple. *Why:* the structure theorem every later algebra uses.
**P2** [wield · compute · tags: LOCALIZE] @beat-2 — Prove the first Weyl algebra $A_1(k)$ is a simple Noetherian domain of Gelfand-Kirillov dimension 2 in characteristic zero, and find a nonzero proper ideal in characteristic $p$. *Why:* the Ore condition and the dependence on characteristic in one example.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-3 — Prove that the quaternion algebra $(a,b)_k$ is a division algebra or $M_2(k)$, and compute for which $(a,b)$ over $\mathbb R$ and over $\mathbb Q_p$ it splits. *Why:* the algebra behind the Brauer group's simplest cases.
**P4** [wield · compute · tags: GLUE] @beat-3 — Compute $\mathrm{Br}(\mathbb F_q)=0$ using Wedderburn's little theorem, and show $\mathrm{Br}(\mathbb R)=\mathbb Z/2$ using Frobenius. *Why:* the base cases of the classification.
**P5** [connect · prove · tags: OBSTRUCT] @beat-4 — For a cyclic algebra $(a,b)_\omega$ of degree $n$ over $k$ show that its class in $\mathrm{Br}(k)$ has order dividing $n$, so the period divides the index and the index divides $n$. *Why:* the first concrete use of the period-index vocabulary.
**P6** [probe · prove · tags: TRANSFER] @beat-5 — Show that $R[x]$ is nil when $R$ is a commutative nil ring, say exactly where commutativity is used, and why the argument fails for a noncommutative nil ring. *Why:* locates the content of Koethe's conjecture, which asks about the noncommutative case.

## Leaves the reader with
- Terms: primitive ring, Ore condition, Goldie ring, Gelfand-Kirillov dimension, central simple algebra, cyclic algebra, Brauer group, period, index, composition algebra.
- Results: Skolem-Noether and the double centralizer theorem; the Brauer groups of $\mathbb R$, finite fields and local fields; Hurwitz's theorem; the statements of Merkurjev-Suslin and of the period-index problem.

## Removal test
Without it D-RA has no general ring theory and no division algebras; the rest of the ladder would assume finite-dimensionality or commutativity throughout.

## Builder notes
Lam for beats 1 and 3, McConnell-Robson for beat 2, Gille-Szamuely for beats 3 and 4; the period-index and nil-ring beats are read from abstracts and must be re-checked at build time. State the current status of Koethe's conjecture only after checking it.

---

---
id: R-RA-02
title: 'Finite-dimensional algebras: tilting, tau-tilting and cluster categories'
kind: field
hours: 24
requires: [R-RA-01, S36, S02]
destinations: [D-RA]
moves_used: [TRANSLATE, OBSTRUCT, DEFORM, ENCODE, CHARACTERIZE, SYMMETRIZE]
cast: [graphs, small-groups, polynomials]
sources: ['Assem, Simson and Skowronski, Elements of the Representation Theory of Associative Algebras, vol. 1, Cambridge University Press (2006)', 'Auslander, Reiten and Smalo, Representation Theory of Artin Algebras, Cambridge University Press (1995)', 'Adachi, Iyama and Reiten, tau-tilting theory, Compos. Math. 150 (2014), arXiv:1210.1036', 'Derksen, Weyman and Zelevinsky, Quivers with potentials and their representations I: Mutations, Selecta Math. 14 (2008), arXiv:0704.0649', 'Amiot, Cluster categories for algebras of global dimension 2 and quivers with potential, arXiv:0805.1035']
---
# R-RA-02 Finite-dimensional algebras: tilting, tau-tilting and cluster categories

## Purpose
S36 showed quiver representations and Gabriel's theorem. This rung treats arbitrary finite-dimensional algebras: their quivers with relations, their derived categories and equivalences between them, and the mutation theories (tilting, $\tau$-tilting, cluster tilting) that organize the field since 2000. The reader can read the papers of the Auslander-Reiten school and the links to cluster algebras and to Lie theory.

## Reader arrives knowing
- Quiver representations, path algebras, Gabriel's theorem and Auslander-Reiten theory to level L2, and cluster algebras at L2 (S36).
- Derived categories, triangulated categories and derived functors (S02).
- Artinian rings, projective covers, the radical, central simple algebras (R-RA-01).
- Cast: `graphs` for quivers and `polynomials` for the algebra $k[x]/(x^n)$.

## Narrative arc
- Hook: two algebras can look different, with different quivers, and have the same derived category. How can one tell, and what remains the same?
- Turn: tilting modules give the equivalences. Dropping the condition on projective dimension gives $\tau$-tilting modules, which mutate perfectly, like clusters.
- Payoff: the combinatorics of cluster algebras (clusters, mutations, $g$-vectors) appears inside module categories, and the lattice of torsion classes is read off from a poset of modules.
- Cliffhanger: for which algebras is the set of $\tau$-tilting modules finite, and what controls the infinite case?

## Beats
1. [NEW] Basic algebras as $kQ/I$ for an admissible ideal $I$; Cartan matrix, global dimension, Ext quiver, Nakayama algebras $kA_n/\mathrm{rad}^m$ with their Auslander-Reiten quiver (L3). Kernel: every basic finite-dimensional algebra over an algebraically closed field is a quotient of a path algebra.
2. [MOVE:TRANSLATE] Tilting: classical tilting modules and the Brenner-Butler theorem; APR tilts as reflection functors; derived equivalence and Rickard's theorem (derived equivalence if and only if a tilting complex exists) (statement, L2); Happel's equivalence for hereditary algebras (L2); what derived equivalence preserves: Cartan determinant, center, Hochschild cohomology.
3. [MOVE:DEFORM] $\tau$-tilting theory: support $\tau$-tilting modules, mutation and the Hasse quiver, the bijection with functorially finite torsion classes and with two-term silting complexes (Adachi-Iyama-Reiten, 2014; statements, L2). The example $k[x]/(x^2)$ and $kA_2$ by hand (L3).
4. [NEW] $g$-vectors, the fan of a $\tau$-tilting finite algebra, and wall-and-chamber structures: Demonet-Iyama-Jasso on $\tau$-tilting finite algebras and bricks, and Bruestle-Smith-Treffinger on stability and walls (L2 statements); Asai's semibricks (L1).
5. [MOVE:ENCODE] Quivers with potential and Jacobian algebras (Derksen-Weyman-Zelevinsky), the generalized cluster category (Amiot), cluster-tilting objects and mutation, categorification of cluster algebras (Fomin-Zelevinsky; Iyama-Reiten, Calabi-Yau tilting). Delta from beat 3: the category is $2$-Calabi-Yau and mutation is exchange.
6. [MOVE:OBSTRUCT] Counting and positivity: Kac's theorem on dimension vectors of indecomposables, Kac polynomials counting absolutely indecomposable representations over $\mathbb F_q$, and the positivity theorem of Hausel-Letellier-Rodriguez-Villegas (statement; L1); Bridgeland's scattering diagrams, Hall algebras and stability (L1). Tie to Ringel-Hall algebras and the quantum groups of R-QA-01 (L1).

## Problems
**P1** [wield · compute · tags: TRANSLATE] @beat-1 — Compute the Auslander-Reiten quiver of the Nakayama algebra $kA_3/\mathrm{rad}^2$ and list indecomposables with their dimension vectors. *Why:* the smallest algebra with relations where the quiver differs from a hereditary one.
**P2** [forge · prove · tags: TRANSLATE] @beat-2 — Show the path algebras of the two orientations $1\to2\leftarrow3$ and $1\to2\to3$ of $A_3$ are derived equivalent by an APR tilt, and that $kA_2$ and $k[x]/(x^2)$ are not derived equivalent. *Why:* a first equivalence and a first derived invariant, the number of simples.
**P3** [wield · classify · tags: DEFORM] @beat-3 — List all support $\tau$-tilting modules for $kA_2$ and for $k[x]/(x^2)$ and draw the mutation graphs: a pentagon for $kA_2$, matching the cluster complex of $A_2$, and a single edge for $k[x]/(x^2)$. *Why:* mutation made visible in the smallest nontrivial cases.
**P4** [wield · compute · tags: DEFORM] @beat-3 — For $kA_2$ check that every almost complete support $\tau$-tilting module has exactly two completions and write the exchange sequence for each mutation. *Why:* the mutation property is the theorem that makes the theory a theory.
**P5** [wield · compute · tags: ENCODE] @beat-5 — For the Kronecker quiver compute the indecomposable representations by dimension vector and match them with real roots and imaginary roots of the affine root system. *Why:* Kac's theorem in its first infinite-type example.
**P6** [connect · compute · tags: OBSTRUCT] @beat-6 — Count the absolutely indecomposable representations of the Kronecker quiver of dimension vector $(1,1)$ and $(2,2)$ over $\mathbb F_q$ and check the polynomial. *Why:* the Kac polynomial at the lowest level, where the positivity statement can be checked by hand.

## Leaves the reader with
- Terms: quiver with relations, Cartan matrix, tilting module, tilting complex, derived equivalence, support $\tau$-tilting module, torsion class, $g$-vector, quiver with potential, Jacobian algebra, cluster category, Kac polynomial.
- Results: Brenner-Butler and Rickard theorems (statements); the bijections of Adachi-Iyama-Reiten; the existence of mutation; categorification of cluster algebras by cluster categories; Kac's theorem.

## Removal test
Without it D-RA is rings only, and the reader cannot read the representation-theory papers of the last twenty years, nor the module-theoretic side of cluster algebras.

## Builder notes
Assem-Simson-Skowronski for beat 1 and tilting in beat 2, the Adachi-Iyama-Reiten paper for beat 3, the cited papers for beats 4 to 6 by statements only. Check at build time that Hausel-Letellier-Rodriguez-Villegas positivity is correctly stated (arXiv:1204.2375) and that no refinement to non-positive cases is missed.

---

---
id: R-RA-03
title: 'Noncommutative projective geometry and Calabi-Yau algebras'
kind: field
hours: 24
requires: [R-RA-01, R-RA-02, S02, T10.03]
destinations: [D-RA]
moves_used: [TRANSFER, DUALIZE, LOCALIZE, DEFORM, OBSTRUCT, CHARACTERIZE]
cast: [cubics, torus, projective-plane, polynomials]
sources: ['Artin and Zhang, Noncommutative projective schemes, Adv. Math. 109 (1994)', 'Artin, Tate and Van den Bergh, Some algebras associated to automorphisms of elliptic curves, in The Grothendieck Festschrift I, Birkhauser (1990)', 'Stafford and Van den Bergh, Noncommutative curves and noncommutative surfaces, Bull. Amer. Math. Soc. 38 (2001)', 'Ginzburg, Calabi-Yau algebras, arXiv:math/0612139', 'Van den Bergh, Three-dimensional flops and noncommutative rings, Duke Math. J. 122 (2004), arXiv:math/0207170']
---
# R-RA-03 Noncommutative projective geometry and Calabi-Yau algebras

## Purpose
By Rosetta stone R6, commutative rings are spaces. This rung carries the dictionary to noncommutative graded rings: the reader sees what a noncommutative projective plane or surface is, how Calabi-Yau and Artin-Schelter regular algebras generalize polynomial rings, and how noncommutative resolutions and the Zariski cancellation and Dixmier problems fit in. It opens the part of D-RA that touches algebraic geometry and mathematical physics.

## Reader arrives knowing
- Rings and spaces: the Nullstellensatz and Proj (T10.03, T10.12 via R6), graded modules over $k[x_0,\dots,x_n]$.
- Noetherian rings, Gelfand-Kirillov dimension, Ore localization, central simple algebras (R-RA-01).
- Derived categories, Ext and Hochschild cohomology; tilting and derived equivalence (S02, R-RA-02).
- Cast: plane cubics, the torus and the projective plane.

## Narrative arc
- Hook: replace $xy=yx$ by $xy=q\,yx$. The polynomial ring becomes a quantum plane, and it still has all the cohomological good behavior of a polynomial ring in two variables.
- Turn: Artin and Zhang define $\mathrm{Proj}$ of a noncommutative graded ring as a quotient category, and then the commutative theorem (Serre) becomes the definition.
- Payoff: the three-dimensional Artin-Schelter regular algebras are classified by geometry, a plane cubic curve with an automorphism, and the Sklyanin algebra is the elliptic example.
- Cliffhanger: the same homological property (Calabi-Yau) governs preprojective algebras, Ginzburg's algebras of potentials and noncommutative crepant resolutions.

## Beats
1. [NEW] Graded algebras, Hilbert series, Artin-Schelter regularity as the noncommutative version of polynomial behavior; quantum planes and the first Weyl algebra again; Ore extensions as the construction machine (L3 for quantum planes, L2 for general AS-regular).
2. [MOVE:TRANSFER] The dictionary R6 for graded rings: $\mathrm{Gr}\,A$, torsion modules, $\mathrm{qgr}\,A=\mathrm{Gr}A/\mathrm{Tors}$, and Serre's theorem $\mathrm{coh}(\mathbb P^n)\simeq\mathrm{qgr}\,k[x_0,\dots,x_n]$ (L2). Artin-Zhang's definition of $\mathrm{Proj}\,A$ as $\mathrm{qgr}A$ with a distinguished object, and the condition $\chi$ giving finite cohomology (L1).
3. [MOVE:DEFORM] Three-dimensional AS-regular algebras as noncommutative projective planes: the point scheme in $\mathbb P^2$ and the automorphism $\sigma$ (Artin-Tate-Van den Bergh); the Sklyanin algebra built from an elliptic curve $E$ and a translation (L2 statement; L3 for the commutative case and for the quantum plane).
4. [NEW] Noncommutative curves and surfaces: noncommutative blowups, orders, and the classification program for noncommutative projective surfaces; the Rogalski-Sierra-Stafford results on orders in the Sklyanin algebra and what it means to classify (L1 from abstracts and the Stafford-Van den Bergh survey).
5. [MOVE:DUALIZE] Calabi-Yau algebras in Ginzburg's definition via bimodule resolutions and Van den Bergh duality; preprojective algebras of non-Dynkin quivers as 2-Calabi-Yau, Jacobian algebras of potentials as 3-Calabi-Yau (L2). The cyclic derivative and the superpotential.
6. [MOVE:LOCALIZE] Noncommutative crepant resolutions: $\mathrm{End}_R(M)$ for a Gorenstein ring $R$, Van den Bergh's description of three-dimensional flops, link to cluster tilting and to cluster categories of R-RA-02 (L2 for the definition, L1 for the flop theorem).
7. [MOVE:OBSTRUCT] Cancellation and Dixmier-type questions: the Zariski cancellation problem for noncommutative algebras (Bell-Zhang), the equivalence of the Jacobian and Dixmier conjectures (Belov-Kanel-Kontsevich), symplectic reflection algebras as deformations of $\mathbb C[V]\rtimes G$ (Etingof-Ginzburg) (L1; read as abstracts).

## Problems
**P1** [wield · compute · tags: CHARACTERIZE] @beat-1 — For the quantum plane $k\langle x,y\rangle/(xy-qyx)$ compute the Hilbert series and a minimal free resolution of the trivial module and compare with $k[x,y]$. *Why:* the polynomial-ring behavior survives; this is what AS-regular means.
**P2** [forge · prove · tags: TRANSFER] @beat-2 — Prove that the functor $M\mapsto\widetilde M$ from graded $k[x_0,\dots,x_n]$-modules to $\mathrm{coh}\,\mathbb P^n$ factors through $\mathrm{qgr}$ and that torsion modules go to zero. *Why:* the commutative half of Serre's theorem, used as the definition of the noncommutative case.
**P3** [wield · compute · tags: DEFORM] @beat-3 — Find the point scheme of the quantum plane in $\mathbb P^1\times\mathbb P^1$ and identify the automorphism $\sigma$ for $q\ne1$. *Why:* the geometry attached to a noncommutative algebra, in its simplest form.
**P4** [connect · explain · tags: DUALIZE] @beat-5 — Show that the preprojective algebra of the Kronecker quiver is 2-Calabi-Yau by writing its bimodule resolution, and say what fails for a Dynkin quiver. *Why:* the Calabi-Yau property as a tool to separate finite from infinite type.
**P5** [forge · compute · tags: LOCALIZE] @beat-6 — For $R=k[x,y]^{\mathbb Z/2}$, with $\mathbb Z/2$ acting by $(x,y)\mapsto(-x,-y)$ and $\operatorname{char}k\ne2$, compute $\mathrm{End}_R(k[x,y])$ and show it is isomorphic to the skew group algebra $k[x,y]\rtimes\mathbb Z/2$. *Why:* the first noncommutative resolution of the simplest singularity, $\mathbb A^2/\pm1$.
**P6** [probe · explain · tags: OBSTRUCT] @beat-7 — State the cancellation problem ($A[t]\cong B[t]$ implies $A\cong B$?) for noncommutative algebras, and read the introduction of the 2023 survey (arXiv:2304.05914) to list two invariants used to prove cancellation and say what each needs. *Why:* trains the reading of a problem's statement and of the tools used on it.

## Leaves the reader with
- Terms: graded algebra, AS-regular, $\mathrm{qgr}$, noncommutative projective scheme, point scheme, Sklyanin algebra, Calabi-Yau algebra, Van den Bergh duality, noncommutative crepant resolution, Zariski cancellation.
- Results: Serre's theorem as a definition; Artin-Tate-Van den Bergh's geometric classification (statement); Ginzburg's and Van den Bergh's duality; the Belov-Kanel-Kontsevich equivalence.

## Removal test
Without it D-RA never meets noncommutative geometry, and the links to algebraic geometry and to physics through Calabi-Yau algebras and resolutions are lost.

## Builder notes
Artin-Zhang for beats 1 and 2, Stafford-Van den Bergh for beats 3 and 4, Ginzburg for beat 5. In P2 take the image of $M$ in $\mathrm{coh}\,\mathbb P^n$ as in Hartshorne. The Zariski-cancellation survey of 2023 (arXiv:2304.05914) gives the current state.

---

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

---

---
id: R-GR-01
title: 'Finite groups: characters, local analysis and fusion'
kind: field
hours: 24
requires: [T05.10, T05.02, T05.03]
destinations: [D-GR, D-RT]
moves_used: [SPLIT, LOCALIZE, SYMMETRIZE, DOUBLE-COUNT, OBSTRUCT, INDUCT]
cast: [small-groups, roots-of-unity, solids]
sources: ['Isaacs, Character Theory of Finite Groups, Academic Press, 1976 (Dover reprint)', 'Isaacs, Finite Group Theory, AMS Graduate Studies in Mathematics 92, 2008', 'Aschbacher, Kessar and Oliver, Fusion Systems in Algebra and Topology, LMS Lecture Note Series 391, Cambridge University Press, 2011', 'Navarro, Character Theory and the McKay Conjecture, Cambridge University Press, 2018', 'Gorenstein, Lyons and Solomon, The Classification of the Finite Simple Groups, AMS Mathematical Surveys and Monographs 40, 1994 onward']
---
# R-GR-01 Finite groups: characters, local analysis and fusion

## Purpose
The reader learns the working toolkit of finite group theory beyond Sylow: characters to count and to prove structure, transfer and fusion to find normal subgroups, the shape of the classification of finite simple groups as a source of theorems, and the modern frame of blocks and fusion systems in which current conjectures (McKay, Alperin, Brauer) are stated. Afterwards the reader can read papers that reduce a statement to simple groups.

## Reader arrives knowing
- Sylow theorems, class equation, solvable and nilpotent groups, composition series (T05.02, T05.03).
- Complex characters, orthogonality, character tables of $S_3,S_4,A_5$, Maschke (T05.10, `small-groups`).
- Roots of unity and cyclotomic fields (T05.08, `roots-of-unity`).
- Tensor products and induced modules (T05.12).

## Narrative arc
- Hook: Burnside's $p^aq^b$ theorem says a group of order $p^aq^b$ is solvable; no proof avoiding characters is known that is short, because the problem is about orders and the proof is about algebraic integers.
- Turn: counting characters of $p'$-degree in a group and in the normalizer of a Sylow subgroup gives the same number, McKay's conjecture, now a theorem; this changes what "local" information is enough.
- Payoff: fusion systems abstract how Sylow subgroups sit inside the group; some exist for no group.
- Cliffhanger: every statement about all finite groups can be tried on simple groups first, but the list is long and the proof of the list is enormous.

## Beats
1. [MOVE:SPLIT] (L3) Characters in depth: induction and restriction, Frobenius reciprocity, Mackey, Clifford theory of normal subgroups. Burnside's $p^aq^b$ theorem; Frobenius's kernel theorem; $\operatorname{Irr}(G)$ and class sums. Kernel: a character value at an element of prime-power order is a sum of roots of unity, and orders force the value to vanish or be small.
2. [MOVE:LOCALIZE] (L3) Transfer and its consequences: Burnside's normal $p$-complement theorem, Frobenius's normal $p$-complement criterion, focal subgroup theorem, Gaschutz's theorem. Fitting subgroup, Schur-Zassenhaus, Hall subgroups of solvable groups (L2).
3. [NEW] (L2) $p$-local structure: $p$-constrained groups, the Thompson subgroup and $J$-lemma, Glauberman's $Z^*$ and ZJ theorems (statements). The idea that centralizers of involutions govern a simple group; the Feit-Thompson theorem as a map of an immense proof (L1).
4. [NEW] (L1 to L2) The classification: the list (cyclic, alternating, groups of Lie type, 26 sporadic), the structure of the proof, the second-generation proof of Gorenstein-Lyons-Solomon and the Aschbacher-Smith volume on quasithin groups. Applications that use only the list: primitive permutation groups, 2-transitive groups, Schreier's conjecture on outer automorphism groups of simple groups.
5. [NEW] (L2) Modular representation theory: $p$-blocks, defect groups, the Brauer correspondence, Brauer's first main theorem, Green correspondence. Brauer's height zero conjecture and the Alperin weight conjecture as statements.
6. [MOVE:SYMMETRIZE] (L2) Fusion systems: Puig's definition, saturation, the fusion system of a block and of a group; the Broto-Levi-Oliver connection to $p$-completed classifying spaces (L1); examples exotic fusion systems, including Solomon's and Ruiz-Viruel's. Kernel: a fusion system records which subgroups of a Sylow $p$-subgroup are conjugate in $G$ and by what maps.
7. [MOVE:OBSTRUCT] (L2) Reduction theorems and the 2022 to 2025 breakthroughs: Isaacs-Malle-Navarro's reduction of McKay's conjecture to an inductive condition on simple groups; proof by Cabanes and Spath (arXiv:2410.20392); completion of one direction of Brauer's height zero conjecture for odd primes by Malle, Navarro, Schaeffer Fry and Tiep (arXiv:2209.04736). What a reduction to simple groups does and what it requires of the classification.

## Problems
**P1** [forge · prove · tags: SPLIT] @beat-1 — Prove that a nonabelian finite simple group has no conjugacy class whose size is a power of a prime greater than one, using column orthogonality and algebraic integers. *Why:* the lemma that feeds Burnside's theorem.
**P2** [wield · prove · tags: LOCALIZE] @beat-2 — Use transfer to show that a group of order $4m$ with $m$ odd and cyclic Sylow 2-subgroup has a normal 2-complement. *Why:* a standard exam use of transfer.
**P3** [wield · compute · tags: COMPUTE] @beat-1 — Compute the character table of $A_5$ from that of $S_5$ using Clifford theory. *Why:* restriction to index 2 done by method.
**P4** [discover · compute · tags: DOUBLE-COUNT] @beat-5 — For $S_4$ and $p=2$, count irreducible characters of odd degree and compare with the odd-degree characters of the normalizer of a Sylow 2-subgroup. *Why:* experience McKay's conjecture before meeting it.
**P5** [wield · classify · tags: SYMMETRIZE] @beat-6 — Determine the saturated fusion systems on $\mathbb{Z}/p\times\mathbb{Z}/p$ and say which come from groups. *Why:* the simplest classification in the theory.
**P6** [probe · critique · tags: OBSTRUCT] @beat-7 — A paper proves a statement for all simple groups and concludes it for all finite groups. List what must be checked about the inductive condition. *Why:* teaches the shape of reduction arguments.
**P7** [connect · compute · tags: LOCALIZE] @beat-3 — For $p=3$ compute the normalizer of a Sylow 3-subgroup in $A_5$ and in $S_5$, and say what each remembers about fusion in the whole group. *Why:* makes "local" concrete by comparing a group with its $p$-local subgroup.

## Leaves the reader with
- Terms: induced character, Clifford theory, transfer, $p$-block, defect group, fusion system, saturated, inductive condition.
- Results: Burnside $p^aq^b$; Frobenius kernel; normal $p$-complement criteria; statement of classification; Brauer's first main theorem; McKay's conjecture is a theorem (statement).

## Removal test
D-GR loses finite group theory proper, the largest part of math.GR by volume, and D-RT loses the modular representation theory that D-GR hands it.

## Builder notes
Isaacs for beats 1 and 2, Aschbacher-Kessar-Oliver for beat 6, Navarro for beats 5 and 7. For 4, state facts without proof and cite Gorenstein-Lyons-Solomon. Check at build time: the proof status of the Alperin weight conjecture and the remaining case of Brauer's height zero conjecture at $p=2$ [unverified].

---

---
id: R-GR-02
title: 'Cube complexes, hyperbolic groups and the virtual Haken theorem'
kind: field
hours: 22
requires: [S19, T05.03, T07.08]
destinations: [D-GR, D-GT]
moves_used: [LOCALIZE, GLUE, EXTREMIZE, OBSTRUCT, ENCODE, TRANSLATE]
cast: [figure-eight, graphs, hyperbolic-plane]
sources: ['Wise, The Structure of Groups with a Quasiconvex Hierarchy, Annals of Mathematics Studies 209, Princeton University Press, 2021', 'Haglund and Wise, Special cube complexes, Geometric and Functional Analysis 17 (2008)', 'Sageev, Ends of group pairs and non-positively curved cube complexes, Proceedings of the London Mathematical Society 71 (1995)', 'Agol (with appendix by Agol, Groves and Manning), The virtual Haken conjecture, arXiv:1204.2810', 'Bridson and Haefliger, Metric Spaces of Non-Positive Curvature, Springer, 1999', 'Lyndon and Schupp, Combinatorial Group Theory, Springer, 1977']
---
# R-GR-02 Cube complexes, hyperbolic groups and the virtual Haken theorem

## Purpose
The reader learns the cubical method that settled the virtual Haken conjecture, and the combinatorial group theory around it: small cancellation, combination theorems and quasiconvex subgroups. Afterwards the reader can read papers on virtual specialness, separability and residual properties of hyperbolic groups, and can say which questions about hyperbolic groups remain open.

## Reader arrives knowing
- Cayley graphs, quasi-isometry, Svarc-Milnor, hyperbolic groups with boundary, Bass-Serre theory (S19).
- Free groups, presentations, free products and amalgams (T05.03).
- Fundamental groups of graphs and 2-complexes, covers (T07.08).
- The 3-manifold decompositions and the idea of a hyperbolic structure (S18, if taken).

## Narrative arc
- Hook: Gromov's hyperbolic groups are tame, yet it is unknown whether each one is residually finite. A cube is a polyhedron on which a group acts with simple combinatorics.
- Turn: hyperplanes in a cube complex are two-sided codimension-one objects; a group with enough of them is cubulated, and cubulated groups are as nice as RAAGs.
- Payoff: Agol proved that cubulated hyperbolic groups are virtually special; combined with Wise's hierarchy, every closed hyperbolic 3-manifold has a finite cover containing an embedded incompressible surface and fibering over the circle.
- Cliffhanger: Gromov's question, whether every one-ended hyperbolic group contains a surface group, is open.

## Beats
1. [MOVE:LOCALIZE] (L3) Small cancellation: the $C'(1/6)$ condition, Greendlinger's lemma, Dehn's algorithm and hyperbolicity; Rips's construction (L2) showing hyperbolic groups can carry arbitrary finitely generated quotients. Kernel: a van Kampen diagram has a region with most of its boundary on one relator, which forces linear isoperimetric inequality.
2. [MOVE:GLUE] (L2) Combination theorems: graphs of hyperbolic groups with quasiconvex edge groups (Bestvina-Feighn, statement); quasiconvex subgroups, their finiteness of height, malnormality; relatively hyperbolic groups and Dehn filling (L1).
3. [NEW] (L3) CAT(0) cube complexes: Gromov's link condition, hyperplanes, the median structure; Sageev's construction: a codimension-one subgroup gives an action on a CAT(0) cube complex. Kernel: a wall dividing the Cayley graph defines a hyperplane dual to the cube structure.
4. [MOVE:EXTREMIZE] (L2) Special cube complexes (Haglund-Wise): hyperplane pathologies forbidden; embedding in a right-angled Artin group; consequences: residual finiteness, separability of quasiconvex subgroups, linearity over $\mathbb{Z}$, and large first Betti numbers after finite cover. Why hyperplanes must be embedded, shown by an example.
5. [MOVE:ENCODE] (L2) Wise's quasiconvex hierarchy theorem and the Malnormal Special Quotient Theorem (L1); Agol's theorem that a cubulated hyperbolic group is virtually special (L2 idea: a hierarchy plus a separation argument). The virtual Haken and virtual fibering conjectures as corollaries (L2), through Bergeron-Wise's boundary criterion for cubulation (L1).
6. [MOVE:OBSTRUCT] (L1) What is left: hyperbolic groups with property (T) are not cubulated; whether all hyperbolic groups are residually finite; one-relator groups and Wise's results for those with torsion; Gromov's surface subgroup question; where $L^2$-methods (Kielak, arXiv:1809.09386; Jaikin-Zapirain and Lopez-Alvarez, arXiv:1810.12135) give virtual fibering and the Atiyah conjecture without cubes.
7. [MOVE:TRANSLATE] (L1) Dictionary between cube complexes and 3-manifolds: surfaces correspond to hyperplanes, a hierarchy to successive cutting; and the kinds of manifold this fails for (non-geometric ones, handled separately).

## Problems
**P1** [forge · prove · tags: LOCALIZE] @beat-1 — Prove that a $C'(1/6)$ presentation has a solvable word problem using Greendlinger's lemma. *Why:* the central application of small cancellation.
**P2** [wield · construct · tags: GLUE] @beat-3 — Show that the product of two figure-eights is a nonpositively curved square complex with fundamental group $F_2\times F_2$, and list its hyperplanes. *Why:* an explicit cubulation to use as reference.
**P3** [wield · prove · tags: ENCODE] @beat-4 — Show that a right-angled Artin group on a graph is the fundamental group of a nonpositively curved cube complex and identify its hyperplanes. *Why:* the target of all special embeddings.
**P4** [probe · counterexample · tags: OBSTRUCT] @beat-4 — Give the Klein bottle a nonpositively curved square structure, show it has a one-sided hyperplane and so is not special, and find a finite cover that is special. *Why:* tells which pathologies the word special removes.
**P5** [connect · explain · tags: GLUE] @beat-5 — Explain how the structure theory in S18 (a hierarchy of the Haken manifold) is mirrored by the quasiconvex hierarchy in the algebra. *Why:* ties 3-manifold topology to group theory.
**P6** [probe · critique · tags: OBSTRUCT] @beat-6 — A proof sketch claims all hyperbolic groups are residually finite because they are cubulated. Identify the false step. *Why:* separates open problems from known results.
**P7** [forge · prove · tags: EXTREMIZE] @beat-3 — Prove that a hyperplane in a CAT(0) cube complex separates it into exactly two components. *Why:* the fact the whole theory uses.

## Leaves the reader with
- Terms: small cancellation, quasiconvex subgroup, malnormal, CAT(0) cube complex, hyperplane, right-angled Artin group, special cube complex, cubulated group, virtually special.
- Results: Greendlinger; Sageev's construction; Haglund-Wise: special groups embed in RAAGs; Wise's hierarchy; Agol: virtual specialness of cubulated hyperbolic groups; virtual Haken and fibering.

## Removal test
D-GR loses the main geometric-group-theory result of the last 15 years and the tools around it; D-GT loses the link from hyperbolic 3-manifolds to groups.

## Builder notes
Wise's book and the Haglund-Wise paper are long; follow Sageev's PCMI notes where available for beat 3, and use Agol's paper with the appendix for beat 5. Do not claim proofs of Wise's theorem; give the structure only.

---

---
id: R-GR-03
title: 'Lattices, rigidity and arithmetic groups'
kind: field
hours: 24
requires: [S10, S19, T08.04]
destinations: [D-GR, D-DS]
moves_used: [SYMMETRIZE, DEFORM, LOCALIZE, COMPLETE, OBSTRUCT, TRANSLATE]
cast: [matrices-2x2, hyperbolic-plane, padics]
sources: ['Margulis, Discrete Subgroups of Semisimple Lie Groups, Springer, 1991', 'Bekka, de la Harpe and Valette, Kazhdan''s Property (T), Cambridge University Press, 2008', 'Witte Morris, Introduction to Arithmetic Groups, Deductive Press, 2015', 'Zimmer, Ergodic Theory and Semisimple Groups, Birkhauser, 1984', 'Fisher, Recent progress in the Zimmer program, arXiv:1711.07089', 'Brown, Fisher and Hurtado, Zimmer''s conjecture: subexponential growth, measure rigidity and strong property (T), arXiv:1608.04995', 'Caprace, Finite and infinite quotients of discrete and indiscrete groups, arXiv:1709.05949']
---
# R-GR-03 Lattices, rigidity and arithmetic groups

## Purpose
The reader learns what a lattice is, why higher-rank lattices are rigid, and how property (T), superrigidity and the congruence subgroup property fit. After it the reader can read papers on the Zimmer program, on expansion and on actions of $SL_n(\mathbb{Z})$, and can say where lattice theory touches hyperbolic 3-manifolds, ergodic theory and profinite groups.

## Reader arrives knowing
- Algebraic groups, arithmetic subgroups, parabolic subgroups (S10).
- Boundary of a hyperbolic space, Bass-Serre trees, amenability (S19).
- Haar measure and homogeneous spaces $G/H$, Lie algebras (T08.04, T06.08).
- $p$-adic numbers (T04.02, T10.02).

## Narrative arc
- Hook: $SL_n(\mathbb{Z})$ is a discrete subgroup of $SL_n(\mathbb{R})$ with a quotient of finite volume. For $n=2$ the group is nearly free; for $n\ge3$ nothing like that is possible.
- Turn: Margulis showed lattices in higher-rank groups are arithmetic, have no non-obvious normal subgroups, and satisfy superrigidity: every homomorphism to an algebraic group extends.
- Payoff: property (T), a representation-theoretic fixed-point property, explains rigidity, gives expanders and underlies the 2016 to 2021 proofs of Zimmer's conjecture.
- Cliffhanger: lattices in rank one (hyperbolic space) are flexible, with non-arithmetic ones and surface groups; so is the profinite world, where Aut($F_n$) now has property (T).

## Beats
1. [NEW] (L3) Lattices: definition via Haar measure and covolume, unimodularity; $SL_2(\mathbb{Z})$ in $SL_2(\mathbb{R})$ through its fundamental domain in $\mathbb{H}$; Mahler compactness and reduction theory (L2); Borel-Harish-Chandra: arithmetic groups are lattices (statement); Margulis arithmeticity (statement).
2. [MOVE:DEFORM] (L2) Rigidity in the order of strength: Weil local rigidity ($H^1(\Gamma,\mathfrak g)=0$ implies no deformation), Mostow rigidity (recalled from S18, with the boundary-map proof idea), Margulis superrigidity and normal subgroup theorem (statements, with the amenability and ergodicity ingredients as the two halves).
3. [MOVE:SYMMETRIZE] (L2) Property (T): definition by fixed vectors, Kazhdan's theorem for $SL_n(\mathbb{Z})$, $n\ge3$ (proof in detail for $n\ge3$ via relative property and bounded generation, L2); consequences: finite abelianization, expanders, finite generation. Aut($F_n$) has property (T) for $n\ge5$ (Kaluba-Kielak-Nowak, arXiv:1812.03456; computer-assisted) as a frontier statement (L1).
4. [MOVE:COMPLETE] (L2) The congruence subgroup property: profinite completion of an arithmetic group versus the congruence completion; $SL_n(\mathbb{Z})$ for $n\ge3$ has it (Bass-Milnor-Serre; statement) and $SL_2(\mathbb{Z})$ fails it because it is virtually free (proof). Kernel: virtually free groups have uncountably many finite-index subgroups indexed by a free quotient.
5. [MOVE:LOCALIZE] (L2) $S$-arithmetic groups and Bruhat-Tits trees: lattices in $SL_2(\mathbb{Q}_p)$; Burger-Mozes construction of simple lattices in products of trees (statement; see Caprace); Gromov-Piatetski-Shapiro non-arithmetic hyperbolic manifolds by interbreeding.
6. [MOVE:TRANSLATE] (L1) Zimmer's program: cocycle superrigidity, and the conjecture that a lattice in a simple Lie group of real rank $r\ge2$ acting on a compact manifold of dimension less than $r$ has finite image (the case of $SL_n(\mathbb{Z})$ proved by Brown, Fisher and Hurtado, arXiv:1608.04995; non-uniform lattices in arXiv:2105.14541). Why the proof needs strong property (T) and measure rigidity, and how it uses S31 if taken.
7. [MOVE:OBSTRUCT] (L1) Thin groups and expansion: Bourgain-Gamburd spectral gap for random walks; relation to the sum-product phenomenon (S32 optional); the open question of whether $SL_n(\mathbb{Z})$ is the only lattice for $n\ge3$ amenable to such arguments.

## Problems
**P1** [discover · compute · tags: SYMMETRIZE] @beat-1 — Show a fundamental domain for $SL_2(\mathbb{Z})$ on $\mathbb{H}$ and compute its hyperbolic area. *Why:* the first lattice, computed by hand.
**P2** [forge · prove · tags: DEFORM] @beat-2 — Prove that $H^1(SL_n(\mathbb{Z}),\mathbb{R}^k)=0$ for the trivial module when $n\ge3$ using finite abelianization. *Why:* the most elementary rigidity statement.
**P3** [wield · prove · tags: SYMMETRIZE] @beat-3 — Prove that a group with property (T) has finite abelianization and is finitely generated. *Why:* the first two uses of the definition.
**P4** [wield · prove · tags: COMPLETE] @beat-4 — Show that $SL_2(\mathbb{Z})$ has non-congruence subgroups of finite index, by projecting to a free subgroup. *Why:* the contrast with $n\ge3$.
**P5** [wield · compute · tags: LOCALIZE] @beat-5 — Describe the quotient of the Bruhat-Tits tree of $SL_2(\mathbb{Q}_p)$ by $SL_2(\mathbb{Z}[1/p])$ and read off its structure as an amalgam. *Why:* the standard $S$-arithmetic example.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-2 — Show Mostow rigidity fails in dimension 2 by a count of parameters of Teichmuller space (see R-GT-01). *Why:* where rigidity stops.
**P7** [connect · explain · tags: TRANSLATE] @beat-6 — State the Brown-Fisher-Hurtado theorem for $SL_n(\mathbb{Z})$ and explain why dimension $n-1$ is sharp, using the action on $\mathbb{RP}^{n-1}$. *Why:* shows exactly what the theorem does and does not claim.

## Leaves the reader with
- Terms: lattice, covolume, arithmetic group, rank, superrigidity, property (T), Kazhdan constant, congruence subgroup property, $S$-arithmetic, thin group.
- Results: Margulis (statements); Kazhdan for $SL_n(\mathbb{Z})$; failure of CSP for $SL_2(\mathbb{Z})$; Zimmer's conjecture for $SL_n(\mathbb{Z})$ (statement).

## Removal test
D-GR loses lattices and rigidity, its link to Lie theory and dynamics; D-DS loses the algebraic side of the Zimmer program.

## Builder notes
Follow Witte Morris for beats 1 to 4, Bekka-de la Harpe-Valette for beat 3, Fisher's survey for 6. Check that the statements about Aut($F_n$) with n=5 and all n at least 5 are matched to the paper's abstract before citing authors for each case [partly from memory]. Verify the current status of the full Zimmer conjecture for all higher-rank lattices.

---

---
id: R-GR-04
title: 'Growth, approximate groups and profinite methods'
kind: field
hours: 22
requires: [S19, T10.06, T05.10]
destinations: [D-GR]
moves_used: [BOUND, COMPLETE, APPROXIMATE, DOUBLE-COUNT, ENCODE, OBSTRUCT]
cast: [figure-eight, padics, integers]
sources: ['de la Harpe, Topics in Geometric Group Theory, University of Chicago Press, 2000', 'Tao, Hilbert''s Fifth Problem and Related Topics, AMS Graduate Studies in Mathematics 153, 2014', 'Breuillard, Green and Tao, The structure of approximate groups, arXiv:1110.5008', 'Helfgott, Growth and generation in SL_2(Z/pZ), arXiv:math/0509024 (Annals of Mathematics 167, 2008)', 'Dixon, du Sautoy, Mann and Segal, Analytic pro-p Groups, Cambridge University Press, 1999', 'Ribes and Zalesskii, Profinite Groups, Springer, 2010', 'Bridson, McReynolds, Reid and Spitler, Absolute profinite rigidity and hyperbolic geometry, arXiv:1811.04394', 'Luck, L2-Invariants: Theory and Applications to Geometry and K-Theory, Springer, 2002']
---
# R-GR-04 Growth, approximate groups and profinite methods

## Purpose
The reader learns the quantitative and profinite viewpoint on infinite groups: how fast balls grow, which sets are almost subgroups, what finite quotients can tell, and how $L^2$-invariants measure infinite groups. After it the reader can read papers on growth, Burnside-type problems, expansion, profinite rigidity and Atiyah-type conjectures.

## Reader arrives knowing
- Cayley graphs, word metric, growth, hyperbolic groups, amenability (S19).
- Profinite Galois groups and inverse limits (T10.06, T04.01).
- Characters of finite groups, Fourier analysis on finite groups (T05.10).
- Sumsets and Fourier transform on $\mathbb{Z}/n$ (T11.04, optionally S32).

## Narrative arc
- Hook: the number of elements of word length at most $n$ is a polynomial for the integers and exponential for free groups. What lies between?
- Turn: Gromov showed polynomial growth forces virtually nilpotent; Grigorchuk built a group of intermediate growth, solving Milnor's problem.
- Payoff: a finite set $A$ with $|A\cdot A|\le K|A|$ is, by Breuillard-Green-Tao, close to a coset of a nilpotent group of bounded step; Helfgott's theorem for $SL_2(\mathbb{F}_p)$ is the model.
- Cliffhanger: a group is encoded by its finite quotients, yet some groups are determined by them (profinite rigid) and some pairs are not.

## Beats
1. [MOVE:BOUND] (L3 then L2) Growth functions; Bass-Guivarc'h formula for nilpotent groups; Gromov's theorem on polynomial growth (L2: statement and the Kleiner and Shalom-Tao proofs in outline); Grigorchuk's group via a self-similar action on the binary tree and its intermediate growth (L2, with the contraction argument). Kernel: length shrinks by a factor under the self-similarity.
2. [NEW] (L2) Burnside problems: the general problem (Golod-Shafarevich, Novikov-Adian, Ol'shanskii), the restricted problem (Zelmanov; statement). Golod-Shafarevich inequality for pro-$p$ groups and its proof by generating functions (L2); infinite finitely generated torsion groups.
3. [MOVE:APPROXIMATE] (L2) Approximate groups: Ruzsa covering and Plunnecke inequalities (L3), Freiman for abelian groups (statement); the Helfgott product theorem for $SL_2(\mathbb{F}_p)$; Breuillard-Green-Tao structure theorem (statement); ultraproduct and model-theoretic strategy in outline; use in expanders and in diameter bounds for Cayley graphs of finite simple groups.
4. [MOVE:COMPLETE] (L2) Profinite groups: inverse limits, Haar measure, Sylow theory, $\hat{\mathbb{Z}}$, pro-$p$ groups, Lazard's analytic pro-$p$ groups and $p$-adic Lie groups (statements), Nikolov-Segal on finitely generated profinite groups (L1).
5. [NEW] (L2) Residual finiteness, LERF, profinite completion of discrete groups; Grothendieck pairs (Platonov-Tavgen's example in $F_2\times F_2$); profinite rigidity: Bridson-McReynolds-Reid-Spitler's absolutely profinitely rigid Kleinian groups (arXiv:1811.04394) as a statement with the main ideas (L1).
6. [MOVE:ENCODE] (L1 to L2) $L^2$-invariants: group von Neumann algebra (S25, light), $L^2$-Betti numbers, Atiyah conjecture, Luck approximation, $L^2$-methods in virtual fibring; Jaikin-Zapirain and Lopez-Alvarez for one-relator groups (arXiv:1810.12135); Kielak's criterion for virtual fibring (arXiv:1809.09386).
7. [MOVE:OBSTRUCT] (L1) Decision problems: the word problem and Novikov-Boone; Higman embedding; why hyperbolic and CAT(0) groups avoid it; Sela and Kharlampovich-Myasnikov on the first-order theory of free groups.

## Problems
**P1** [discover · compute · tags: BOUND] @beat-1 — Compute the growth function of $\mathbb{Z}^2$ and of $F_2$ and show the Heisenberg group has quartic growth. *Why:* the three types of growth side by side.
**P2** [forge · prove · tags: BOUND] @beat-1 — Define Grigorchuk's generators $a,b,c,d$ as automorphisms of the binary tree, verify $a^2=b^2=c^2=d^2=bcd=1$, and compute their action on the second level. *Why:* the group must be held in the hand before its growth is discussed.
**P3** [wield · prove · tags: APPROXIMATE] @beat-3 — Prove the Ruzsa covering lemma and use it to show a set of small tripling is covered by few translates of a subgroup-like set. *Why:* the engine of Freiman-type theorems.
**P4** [wield · prove · tags: COMPLETE] @beat-4 — Show that a profinite group is the inverse limit of its finite quotients and that open subgroups are exactly closed subgroups of finite index. *Why:* basic dictionary for the profinite viewpoint.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — Prove that groups with isomorphic profinite completions have the same finite quotients, and say where finite generation is needed for the converse. Explain why a group with no proper finite quotients cannot be profinitely rigid unless it is trivial. *Why:* fixes what profinite rigidity does and does not say.
**P6** [connect · explain · tags: DOUBLE-COUNT] @beat-3 — Explain why Helfgott's theorem implies that $SL_2(\mathbb{F}_p)$ generated by two elements has diameter polylogarithmic in $p$. *Why:* shows the application.
**P7** [probe · compute · tags: ENCODE] @beat-6 — Compute the $L^2$-Betti numbers of $F_2$ and of $\mathbb{Z}^2$ from their classifying complexes and say what each says about virtual fibering by Kielak's criterion. *Why:* the simplest evaluation of $L^2$-invariants.

## Leaves the reader with
- Terms: growth function, intermediate growth, self-similar group, approximate group, doubling, pro-$p$ group, profinite completion, Grothendieck pair, profinite rigidity, $L^2$-Betti number.
- Results: Gromov's theorem (statement); Golod-Shafarevich inequality; Helfgott; Breuillard-Green-Tao (statement); Platonov-Tavgen; absolute profinite rigidity examples.

## Removal test
D-GR loses its asymptotic and profinite half: growth, approximate groups, profinite rigidity and $L^2$-methods.

## Builder notes
Follow de la Harpe for beats 1 and 2, Tao for beat 3, Ribes-Zalesskii for beat 4. Check whether the Atiyah conjecture and Kielak's criterion have been extended since 2019 [unverified]. The statement of Platonov-Tavgen is from memory; open the source before building beat 5.

---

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

---

---
id: R-RT-01
title: 'Category O, Hecke algebras and Soergel bimodules'
kind: field
hours: 22
requires: [S09, S36, T05.11, T07.11]
destinations: [D-RT]
moves_used: [TRANSLATE, DUALIZE, SPLIT, SYMMETRIZE, BOUND, OBSTRUCT]
cast: [small-groups, matrices-2x2, roots-of-unity]
sources: ['Humphreys, Representations of Semisimple Lie Algebras in the BGG Category O, AMS GSM 94 (2008)', 'Bjorner and Brenti, Combinatorics of Coxeter Groups, Springer GTM 231 (2005), ch. 5 and 6', 'Elias, Makisumi, Thiel and Williamson, Introduction to Soergel Bimodules, Springer (2020)', 'Kazhdan and Lusztig, Representations of Coxeter groups and Hecke algebras, Invent. Math. 53 (1979)', 'Elias and Williamson, The Hodge theory of Soergel bimodules, Ann. of Math. 180 (2014), arXiv:1212.0791']
---
# R-RT-01 Category O, Hecke algebras and Soergel bimodules

## Purpose
The reader meets the central computable object of modern representation theory, the Kazhdan-Lusztig polynomial, from three sides: as a multiplicity in a category of Lie algebra modules, as a coefficient in a Hecke algebra, and as the size of a graded bimodule. Afterwards the reader can compute small cases by hand, state the Kazhdan-Lusztig conjecture and its algebraic proof by Soergel's method, and read the papers on positivity and on characteristic $p$.

## Reader arrives knowing
- Verma modules, highest weights and the Weyl character formula for a semisimple $\mathfrak g$ (S09).
- Hopf algebras and $U_q(\mathfrak{sl}_2)$ at the level of S36; braid group actions on tensor powers.
- Group algebras, semisimplicity and projective modules over finite-dimensional algebras (T05.11).
- Derived functors, Ext and projective resolutions (T07.11).
- Coxeter and Weyl groups as reflection groups (T08.05), and the cast member `small-groups` ($S_3$, $S_4$).

## Narrative arc
- Hook: how many times does each simple module occur inside a Verma module of $\mathfrak{sl}_3$? A table of small integers appears, and the same table turns up in Schubert varieties and in $S_n$.
- Turn: define the numbers inside the Hecke algebra, as a bar-invariant basis with triangular, degree-bounded coefficients; then show they are dimensions of pieces of a bimodule over a polynomial ring.
- Payoff: positivity of the coefficients becomes a Hodge-theoretic statement (hard Lefschetz), proved for every Coxeter group.
- Cliffhanger: in characteristic $p$ the numbers change with $p$, and the changes are large.

## Beats
1. [NEW] The BGG category $\mathcal O$ for $\mathfrak{sl}_2$ in full and for $\mathfrak{sl}_3$ by example: Verma modules, simples, the dot action of the Weyl group, blocks, projective covers, BGG reciprocity (L2 in general, L3 for $\mathfrak{sl}_2$). Kernel: projectives have Verma flags, and the flag multiplicities equal composition multiplicities of Verma modules.
2. [MOVE:TRANSLATE] The Hecke algebra $H(W)$ of a Coxeter group, a $q$-deformation of the group algebra, and the Kazhdan-Lusztig basis $C'_w$ with the polynomials $P_{y,w}$. Delta from the group algebra: the bar involution, which exists only after deforming. Kernel: $C'_w$ is the unique bar-invariant element of $q^{-\ell(w)/2}\sum_y \mathbb{Z}[q]\,T_y$ with leading coefficient 1 and $\deg P_{y,w}\le(\ell(w)-\ell(y)-1)/2$ for $y<w$. Compute for $S_3$ and $S_4$ (L3).
3. [NEW] The Kazhdan-Lusztig conjecture: $[M(w\cdot 0):L(y\cdot 0)]$ is read off $P_{y,w}(1)$, up to inversion; translation and wall-crossing functors as the representation-theoretic images of multiplication by $C'_s$ (L2). The two geometric proofs are named here and taken up in R-RT-02.
4. [MOVE:DUALIZE] Soergel's route: the functor $\mathbb V$ from $\mathcal O_0$ to modules over the coinvariant algebra, the Struktursatz and Endomorphismensatz stated, and the resulting reduction of $\mathcal O_0$ to Soergel bimodules over $R=\operatorname{Sym}(\mathfrak h^*)$. Define $B_s=R\otimes_{R^s}R(1)$, Bott-Samelson bimodules, and the indecomposables $B_w$ (L2).
5. [MOVE:SPLIT] The decomposition of Bott-Samelson bimodules into indecomposables mirrors multiplication in the Hecke algebra: $B_sB_s\cong B_s(1)\oplus B_s(-1)$ and $B_sB_tB_s\cong B_{sts}\oplus B_s$ in $S_3$. The character map identifies the split Grothendieck group with $H(W)$ and $B_w$ with $C'_w$ (Soergel's conjecture).
6. [MOVE:BOUND] Elias-Williamson: Soergel's conjecture for all Coxeter groups through Hodge theory of bimodules, hard Lefschetz and the Hodge-Riemann relations (L2: statement and the shape of the induction on rank); positivity of $P_{y,w}$ and monotonicity as corollaries. The diagrammatic Soergel calculus as a presentation by generators and relations (L1).
7. [MOVE:OBSTRUCT] Characteristic $p$: simple modules $L(\lambda)$ of a reductive group over $\overline{\mathbb F}_p$, the Steinberg tensor product theorem, Lusztig's conjecture for $p\ge h$ and Williamson's counterexamples (torsion explosion), the $p$-canonical basis and the Riche-Williamson tilting character formula (L1). The failure is itself the object to compute.

## Problems
**P1** [forge · compute · tags: TRANSLATE] @beat-2 — Verify the existence and uniqueness of $C'_s=q^{-1/2}(T_s+1)$ in rank one, then find $C'_sC'_tC'_s$ in $H(S_3)$ and express it in the $C'$ basis. *Why:* the first hand-made instance of a structure constant, reused in beat 5.
**P2** [wield · compute · tags: TRANSLATE] @beat-2 — Compute every $P_{y,w}$ for $S_4$ and show that exactly two $w$ give a polynomial other than 1, namely $3412$ and $4231$, each with $P=1+q$ on a lower interval. *Why:* the smallest case where the answer is not trivial.
**P3** [forge · prove · tags: DUALIZE] @beat-1 — For $\mathfrak{sl}_2$, write the projective cover of the simple $L(-2)$ as an extension of two Verma modules and check BGG reciprocity. *Why:* the reciprocity statement in the one case small enough to see whole.
**P4** [wield · compute · tags: SPLIT] @beat-5 — Show $B_s\otimes_RB_s\cong B_s(1)\oplus B_s(-1)$ and $B_s\otimes_R B_t\otimes_R B_s\cong B_{sts}\oplus B_s$ for $S_3$ by computing graded ranks. *Why:* this is the categorified Hecke relation; it makes beat 2 visible as a module statement.
**P5** [probe · explain · tags: BOUND] @beat-6 — State what hard Lefschetz says for a Bott-Samelson bimodule and explain why it would force the coefficients of $P_{y,w}$ to be nonnegative. *Why:* connects positivity to a $\mathfrak{sl}_2$-action, the trunk's weight argument.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-7 — Explain in your own words why a bound of the form "Lusztig's formula holds for $p\ge h$" is a statement about all $p$ at once, and what a family of counterexamples with $p$ growing exponentially in the rank rules out. *Why:* separates what the conjecture asserted from what torsion in Soergel bimodules shows.

## Leaves the reader with
- Terms: category $\mathcal O$, dot action, BGG reciprocity, translation and wall-crossing functors, Hecke algebra, Kazhdan-Lusztig basis and polynomials, Soergel bimodule, Bott-Samelson bimodule, $p$-canonical basis, tilting module.
- Results: the Kazhdan-Lusztig conjecture (multiplicities in $\mathcal O_0$ are values of $P_{y,w}$ at 1); Soergel's conjecture and positivity for all Coxeter groups (Elias-Williamson, 2014); Williamson's torsion explosion (2017) kills any uniform polynomial bound on the characteristic for Lusztig's conjecture.

## Removal test
Without it R-RT-02 has no algebraic target for its proofs, and the Soergel-bimodule and $p$-canonical literature, the center of the field's last fifteen years, cannot be read.

## Builder notes
Humphreys for beat 1, Bjorner-Brenti for beat 2, Elias-Makisumi-Thiel-Williamson for beats 4 to 6 (stop at hard Lefschetz). Texts differ on the normalization of $T_s$ (here $(T_s-q)(T_s+1)=0$) and on the inversion in the Kazhdan-Lusztig conjecture; fix one. Do not prove the Elias-Williamson theorem. For beat 7 use the introduction of Williamson, Schubert calculus and torsion explosion (arXiv:1309.5055), and recheck the status of the $p$-canonical conjectures.

---

---
id: R-RT-02
title: 'Flag varieties, D-modules and perverse sheaves'
kind: field
hours: 24
requires: [S01, S02, S10, S09, R-RT-01]
destinations: [D-RT]
moves_used: [LOCALIZE, TRANSLATE, SPLIT, DEFORM, OBSTRUCT, DOUBLE-COUNT]
cast: [sphere, projective-plane, matrices-2x2, small-groups]
sources: ['Achar, Perverse Sheaves and Applications to Representation Theory, AMS Mathematical Surveys and Monographs 258 (2021)', 'Chriss and Ginzburg, Representation Theory and Complex Geometry, Birkhauser (1997)', 'Hotta, Takeuchi and Tanisaki, D-Modules, Perverse Sheaves, and Representation Theory, Birkhauser (2008)', 'Kazhdan and Lusztig, Schubert varieties and Poincare duality, Proc. Symp. Pure Math. 36 (1980)', 'Beilinson and Bernstein, Localization de g-modules, C. R. Acad. Sci. Paris 292 (1981)']
---
# R-RT-02 Flag varieties, D-modules and perverse sheaves

## Purpose
The reader sees the Kazhdan-Lusztig conjecture proved by geometry: multiplicities in category $\mathcal O$ become stalks of intersection cohomology on Schubert varieties, and category $\mathcal O$ itself becomes a category of $D$-modules or perverse sheaves on a flag variety. This is the language of geometric representation theory, and the rung opens the papers on Springer theory, Koszul duality and noncommutative Springer resolutions.

## Reader arrives knowing
- Sheaves, derived functors and cohomology (S01), derived categories and triangulated functors (S02).
- Algebraic groups, Borel subgroups, flag varieties and the Bruhat decomposition (S10).
- Verma modules, category $\mathcal O$, the Hecke algebra and the polynomials $P_{y,w}$ (R-RT-01, S09).
- $\mathbb P^1=\mathbb{CP}^1$ as the flag variety of $SL_2$, and the Euler characteristic as a cell count (cast `sphere`).

## Narrative arc
- Hook: the polynomial $P_{y,w}$ was defined by an algebraic recursion. Why would it be the Poincare polynomial of a stalk of cohomology on a singular variety?
- Turn: the Hecke algebra is the algebra of $B$-biinvariant functions on $G(\mathbb F_q)$, and a sheaf has a function, its trace of Frobenius. Purity then makes the dictionary work.
- Payoff: a theorem of Beilinson-Bernstein turns modules over $U(\mathfrak g)$ into $D$-modules on $G/B$, and the conjecture becomes a computation of intersection cohomology.
- Cliffhanger: the correspondence works only in characteristic zero. In characteristic $p$ the geometry survives as a noncommutative Springer resolution.

## Beats
1. [NEW] Schubert cells and varieties $X_w\subseteq G/B$, their singularities, and the failure of Poincare duality for $X_w$. Intersection cohomology and the Deligne extension; the intersection complex $IC_w$; perverse sheaves as an abelian category inside the derived category (L2). Kernel: $IC_w$ is the unique extension of the constant sheaf on the open cell with no sub or quotient supported on the boundary.
2. [MOVE:TRANSLATE] The sheaf-function dictionary over $\mathbb F_q$: the Hecke algebra as functions on $B\backslash G(\mathbb F_q)/B$; the stalk traces of $IC_w$ equal the coefficients of $C'_w$, so $P_{y,w}(q)=\sum_i\dim\mathcal H^{2i}(IC_w)_y\,q^i$. Delta from the Hecke-algebra side: purity and parity vanishing give the degree bounds and positivity at once. $\mathbb{CP}^1$ and $\mathbb{CP}^2$ as worked cases; $S_4$ with $X_{3412}$.
3. [MOVE:LOCALIZE] $D$-modules on a smooth variety, holonomic modules, the de Rham functor and the Riemann-Hilbert correspondence stated (L2). Beilinson-Bernstein localization: for dominant regular $\lambda$, $\Gamma\colon D_\lambda\text{-mod}(G/B)\to U(\mathfrak g)$-mod with central character $\chi_\lambda$ is an equivalence (statement and the idea of the proof; L2). Category $\mathcal O$ as $B$-monodromic holonomic modules.
4. [NEW] The proof of the Kazhdan-Lusztig conjecture: simples of $\mathcal O_0$ correspond to the $IC_w$, Vermas to standard objects, and the decomposition numbers are stalk dimensions (Beilinson-Bernstein; Brylinski-Kashiwara). Compare with Soergel's algebraic proof from R-RT-01 and say what each sees: geometry gives positivity of the polynomials, algebra gives a proof valid in more settings.
5. [MOVE:DEFORM] The Springer resolution $T^*(G/B)\to\mathcal N$ and the Grothendieck simultaneous resolution as a deformation. The Springer correspondence: for $GL_n$, nilpotent orbits are partitions, the top cohomology of Springer fibers gives the irreducible representations of $S_n$ (L2; L3 for $n\le 3$). Decomposition theorem stated (L1) and its use: the pushforward of the constant sheaf along a Bott-Samelson resolution splits into shifted $IC_w$.
6. [MOVE:SPLIT] Hecke categories: $B$-equivariant (parity) sheaves on $G/B$ and their Bott-Samelson objects; Soergel's theorem identifying hypercohomology of semisimple objects with Soergel bimodules, closing the loop with R-RT-01. Koszul duality of $\mathcal O_0$ (Beilinson-Ginzburg-Soergel) as a statement (L2).
7. [RETURN:small-groups] Characteristic $p$ as obstruction: localization fails, but Bezrukavnikov-Mirkovic obtain an equivalence with a noncommutative Springer resolution; what the failure measures (L1).

## Problems
**P1** [forge · compute · tags: LOCALIZE] @beat-1 — Compute the stalks of $IC$ for the Schubert variety $X_{3412}\subseteq Fl_4$ at the singular point using a small resolution, and recover $1+q$. *Why:* the first intersection cohomology computation, making beat 2 concrete.
**P2** [wield · compute · tags: TRANSLATE] @beat-2 — Count the $\mathbb F_q$-points of each Schubert variety $X_w$ in the flag variety of $SL_3$ cell by cell and verify that the count is $\sum_{y\le w}q^{\ell(y)}$. *Why:* the function side of the dictionary, with the bounded degrees visible.
**P3** [forge · prove · tags: LOCALIZE] @beat-3 — For $G=SL_2$ describe $D_\lambda$ on $\mathbb P^1$ and show $\Gamma(\mathbb P^1,D_\lambda)=U(\mathfrak{sl}_2)/(\Omega-c_\lambda)$. *Why:* localization in the one case small enough to prove, with $\mathbb{CP}^1$ the flag variety.
**P4** [connect · classify · tags: DEFORM] @beat-5 — For $GL_3$, list the nilpotent orbits, the dimensions of Springer fibers and the resulting irreducible representations of $S_3$; check against the character table from T05.10. *Why:* the Springer correspondence matches the trunk's character table.
**P5** [probe · explain · tags: OBSTRUCT] @beat-4 — Name the step in the Beilinson-Bernstein argument that needs characteristic zero and what changes if $\lambda$ is not dominant. *Why:* locates where the proof stops, to prepare for beat 7.
**P6** [connect · explain · tags: SPLIT] @beat-6 — Use the decomposition theorem for the Bott-Samelson resolution of $X_{sts}$ to recover $C'_sC'_tC'_s=C'_{sts}+C'_s$. *Why:* the same relation reached in R-RT-01 by bimodules, now by geometry.

## Leaves the reader with
- Terms: intersection complex, perverse sheaf, holonomic $D$-module, Riemann-Hilbert correspondence, Springer resolution, Springer fiber, parity sheaf, Hecke category.
- Results: $P_{y,w}$ are stalk Poincare polynomials of $IC_w$; Beilinson-Bernstein localization; the Kazhdan-Lusztig conjecture holds; the Springer correspondence for $GL_n$.

## Removal test
Without it the reader cannot read any paper using perverse sheaves, $D$-modules on flag varieties or Springer theory, which includes geometric Satake in R-RT-03 and the geometric Langlands papers.

## Builder notes
Follow Achar for perverse sheaves and the sheaf-function dictionary, Hotta-Takeuchi-Tanisaki for $D$-modules and localization, Chriss-Ginzburg for Springer theory. Do not prove the decomposition theorem or Riemann-Hilbert. Check conventions for shifts and for $B$-equivariant versus $B$-constructible categories against the source in use.

---

---
id: R-RT-03
title: 'The affine Grassmannian, geometric Satake and the Langlands programs'
kind: field
hours: 24
requires: [S10, S09, S36, R-RT-02, T10.02, T10.09]
destinations: [D-RT]
moves_used: [TRANSFER, TRANSLATE, DUALIZE, CHARACTERIZE, LOCALIZE, COMPUTE]
cast: [padics, circle, matrices-2x2, roots-of-unity]
sources: ['Zhu, An introduction to affine Grassmannians and the geometric Satake equivalence, arXiv:1603.05593 (2016)', 'Mirkovic and Vilonen, Geometric Langlands duality and representations of algebraic groups over commutative rings, Ann. of Math. 166 (2007)', 'Gross, On the Satake isomorphism, in Galois Representations in Arithmetic Algebraic Geometry, LMS Lecture Notes 254 (1998)', 'Frenkel, Lectures on the Langlands Program and Conformal Field Theory, arXiv:hep-th/0512172', 'Fargues and Scholze, Geometrization of the local Langlands correspondence, arXiv:2102.13459 (2021)']
---
# R-RT-03 The affine Grassmannian, geometric Satake and the Langlands programs

## Purpose
The reader meets the dual group as a theorem rather than a definition, and learns the three forms of the Langlands correspondence (arithmetic, geometric, and Fargues-Scholze) well enough to read the statements and the introductions of the current papers. This is where representation theory joins number theory and mathematical physics.

## Reader arrives knowing
- Perverse sheaves, $IC$ sheaves and the sheaf-function dictionary (R-RT-02).
- Reductive groups, root data, and the Weil group and Galois representations of a local field at the level of T10.06 (S10, T10.02).
- Curves over a field and function fields as the analog of number fields, Rosetta stone R10 (T10.09).
- Highest weights and the representation ring of a reductive group (S09).

## Narrative arc
- Hook: a Hecke algebra of a $p$-adic group is, after a change of variables, the representation ring of a different group. Why?
- Turn: replace $\mathbb Q_p$ by $\mathbb C((t))$. The $p$-adic double cosets become orbits on an infinite-dimensional variety, and counting points becomes taking stalks of perverse sheaves.
- Payoff: the category of perverse sheaves on the affine Grassmannian is the category of representations of the dual group, as tensor categories (Mirkovic-Vilonen).
- Cliffhanger: the same pattern, applied to the moduli of bundles on a curve, is the geometric Langlands conjecture. It was proved in 2024, and the local arithmetic version is now a statement about sheaves on a moduli stack of bundles on the Fargues-Fontaine curve.

## Beats
1. [MOVE:TRANSFER] The dictionary R9 and R10: local fields $\mathbb Q_p$ and $\mathbb F_q((t))$. Smooth representations of $G(F)$, parahoric and spherical vectors, the spherical Hecke algebra $\mathcal H(G(F),G(\mathcal O))$ and the Satake isomorphism with $R(\hat G)$ (L2: statement and the case $GL_2$ proved; L3: the Cartan decomposition). The dual group $\hat G$ by exchanging roots and coroots. Delta: no geometry yet, only functions.
2. [NEW] The loop group $G(\mathbb C((t)))$, the affine Grassmannian $\mathrm{Gr}_G=G(\mathbb C((t)))/G(\mathbb C[[t]])$ as an ind-scheme, orbits $\mathrm{Gr}^\lambda$ indexed by dominant coweights, closures and dimensions $\langle2\rho,\lambda\rangle$ (L2). $\mathrm{Gr}_{GL_2}$ and $\mathrm{Gr}_{PGL_2}$ drawn by lattices (cast `circle` for loops, `matrices-2x2`).
3. [MOVE:CHARACTERIZE] Geometric Satake: convolution of spherical perverse sheaves and its commutativity constraint by fusion; the fiber functor $H^*$ and Tannakian reconstruction give $\mathrm{Perv}_{G(\mathcal O)}(\mathrm{Gr}_G)\simeq\mathrm{Rep}(\hat G)$ (statement and the roles of semi-smallness and MV cycles; L2). Kernel: a rigid tensor category with an exact faithful fiber functor is representations of a group.
4. [MOVE:COMPUTE] Stalks of $IC_\lambda$ recover Lusztig's $q$-analog of weight multiplicity; $\mathrm{Gr}$ for $SL_2$ computed by hand (L3 for $SL_2$ and $PGL_2$). Coulomb branches as spectra of equivariant homology of $\mathrm{Gr}$-type spaces (Braverman-Finkelberg-Nakajima; L1).
5. [NEW] Local Langlands for $GL_n$: Weil-Deligne parameters, Bernstein-Zelevinsky classification of irreducible smooth representations by segments (L1), and the statement of the correspondence (Harris-Taylor, Henniart; L1). What the Satake isomorphism says on the unramified part (L2).
6. [MOVE:LOCALIZE] The moduli stack $\mathrm{Bun}_G$ of $G$-bundles on a smooth projective curve and uniformization by $\mathrm{Gr}_G$ (L2). Hecke operators as convolution with Satake sheaves; Hecke eigensheaves; the geometric Langlands conjecture in its categorical form, $D(\mathrm{Bun}_G)$ versus ind-coherent sheaves with nilpotent singular support on $\mathrm{LocSys}_{\hat G}$ (Arinkin-Gaitsgory); the 2024 proof by Gaitsgory, Raskin and coauthors and what each of the five papers does (L1).
7. [NEW] Fargues-Scholze: the Fargues-Fontaine curve, $\mathrm{Bun}_G$ for a $p$-adic group, and the semisimple local Langlands correspondence as a categorical statement (L1); relative Langlands duality (Ben-Zvi, Sakellaridis, Venkatesh, 2024) as the next level of generality (L1).

## Problems
**P1** [forge · prove · tags: TRANSFER] @beat-1 — Prove the Cartan decomposition $GL_2(F)=\bigsqcup_{a\ge b}K\,\mathrm{diag}(\varpi^a,\varpi^b)K$ and show that $\mathcal H(GL_2(F),GL_2(\mathcal O))$ is a ring of the form $\mathbb C[T_1,T_2^{\pm1}]$ and identify it with $R(GL_2)$. *Why:* the arithmetic seed of the whole rung.
**P2** [wield · compute · tags: COMPUTE] @beat-2 — Describe $\mathrm{Gr}_{PGL_2}$ as lattices up to scaling, find the dimensions of $\mathrm{Gr}^\lambda$, and draw the closure order. *Why:* makes the orbit structure concrete before any sheaf is taken.
**P3** [forge · compute · tags: CHARACTERIZE] @beat-3 — For $G=SL_2$, so $\hat G=PGL_2$, show $H^*(IC_{\alpha^\vee})$ has total dimension 3 and the convolution square has total dimension 9, and that it splits into three simple perverse sheaves with total dimensions $5,3,1$. *Why:* geometric Satake in the one case that can be done by hand, matching $V_2\otimes V_2=V_4\oplus V_2\oplus V_0$.
**P4** [wield · compute · tags: COMPUTE] @beat-4 — Show the closure of $\mathrm{Gr}^{\alpha^\vee}$ for $SL_2$ is rationally smooth, so the stalk of $IC_{\alpha^\vee}$ at the base point is one-dimensional, and match this with the zero-weight multiplicity of the adjoint representation. *Why:* connects geometric Satake to the Hecke polynomials of R-RT-01.
**P5** [connect · explain · tags: DUALIZE] @beat-3 — Explain why exchanging roots and coroots cannot be avoided: show $SO_{2n+1}$ and $Sp_{2n}$ have swapped dual groups, and say what that does to the minuscule weights. *Why:* the dual group is forced by the theorem, not chosen.
**P6** [probe · critique · tags: TRANSFER] @beat-6 — A claimed proof of geometric Langlands treats $\mathrm{Bun}_G$ as a smooth variety with only constant sheaves. List three ways $\mathrm{Bun}_G$ differs from a variety and say which one forces nilpotent singular support. *Why:* trains reading of the statement.

## Leaves the reader with
- Terms: spherical Hecke algebra, dual group, loop group, affine Grassmannian, MV cycle, Tannakian category, Hecke eigensheaf, $\mathrm{Bun}_G$, Weil-Deligne representation, Fargues-Fontaine curve.
- Results: the Satake isomorphism; geometric Satake (Mirkovic-Vilonen, 2007); the shape of the geometric Langlands theorem (2024); the shape of the Fargues-Scholze conjecture.

## Removal test
Without it the dual group stays a formal device. The reader cannot read Langlands-type statements in D-NTA, D-AG, D-MP or in representation theory itself.

## Builder notes
Follow Gross and Zhu for beats 1 to 4, Frenkel for beat 6, and only the introductions of the 2024 and Fargues-Scholze papers for beats 6 and 7. Check at build time that the five papers on geometric Langlands (arXiv:2405.03599, 2405.03648, 2409.07051, 2409.08670, 2409.09856) are still correctly described, and whether refereed versions exist.

---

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

---

---
id: R-QA-01
title: 'Quantum groups, crystals and canonical bases'
kind: field
hours: 22
requires: [S36, S09, T05.13]
destinations: [D-QA, D-RT]
moves_used: [DEFORM, TRANSLATE, LINEARIZE, SYMMETRIZE, CHARACTERIZE, ENCODE]
cast: [roots-of-unity, matrices-2x2, three-sphere]
sources: ['Jantzen, Lectures on Quantum Groups, AMS Graduate Studies in Mathematics 6 (1996)', 'Lusztig, Introduction to Quantum Groups, Birkhauser (1993)', 'Chari and Pressley, A Guide to Quantum Groups, Cambridge University Press (1994)', 'Hong and Kang, Introduction to Quantum Groups and Crystal Bases, AMS Graduate Studies in Mathematics 42 (2002)', 'Gross, Hacking, Keel and Kontsevich, Canonical bases for cluster algebras, J. Amer. Math. Soc. 31 (2018), arXiv:1411.1394']
---
# R-QA-01 Quantum groups, crystals and canonical bases

## Purpose
S36 introduced $U_q(\mathfrak{sl}_2)$ and the idea of a crystal. This rung does the general case: the reader can write down $U_q(\mathfrak g)$ for any semisimple $\mathfrak g$, compute with its representations, braid group actions and $R$-matrix, build crystals and canonical bases, and see where the roots-of-unity case leads. It prepares R-QA-02 (fusion and modular categories) and the categorification literature of D-RT.

## Reader arrives knowing
- Hopf algebras, $U_q(\mathfrak{sl}_2)$, $R$-matrices and braid group representations (S36).
- Root systems, Weyl groups, the universal enveloping algebra and highest-weight modules (S09).
- Categories, functors and adjoints (T05.13); Lie algebra $\mathfrak{sl}_2$ weights from T08.04.

## Narrative arc
- Hook: the representation theory of $\mathfrak{sl}_3$ is controlled by a Lie bracket. Replace it by a $q$-bracket and every representation survives, with the same dimensions, while the group algebra stops being cocommutative.
- Turn: letting $q\to0$ breaks each representation into a combinatorial skeleton, the crystal, on which tensor products become a simple rule.
- Payoff: a basis of $U_q^-(\mathfrak g)$ with positive structure constants, the same object seen by quiver geometry and by cluster algebras.
- Cliffhanger: at a root of unity the category stops being semisimple, and its semisimple quotient is the fusion category of R-QA-02.

## Beats
1. [NEW] $U_q(\mathfrak g)$ by Drinfeld-Jimbo generators $E_i,F_i,K_i^{\pm1}$ and the quantum Serre relations, $q$-numbers and $q$-binomials, the Hopf structure; the limit $q\to1$ recovers $U(\mathfrak g)$ (L3 for $\mathfrak{sl}_2$ and $\mathfrak{sl}_3$ relations, L2 general). Kernel: the relations are the Serre relations with each commutator replaced by a $q$-commutator.
2. [MOVE:DEFORM] Finite-dimensional type-1 modules for generic $q$ are classified by dominant weights and have the classical characters (L2); proof idea: a deformation argument and rigidity of a semisimple category. Delta from S36: all root systems, not only $A_1$.
3. [MOVE:TRANSLATE] The quantum Weyl group (Lusztig's braid group action), PBW bases of $U_q^-$, and the $R$-matrix as the image of the canonical element of the Drinfeld double (statements; L2). Yang-Baxter equation as a theorem, and the braid group acting on $V^{\otimes n}$ for $V$ the vector representation of $U_q(\mathfrak{sl}_n)$ (L3 for $n=2$).
4. [NEW] Kashiwara crystal bases at $q=0$ and the crystal graph; tensor product rule; the crystal of the vector representation of $\mathfrak{sl}_n$ and its tensor powers as tableaux, with the RSK correspondence recovered (L2). Lusztig's canonical basis of $U_q^-(\mathfrak g)$: existence by the bar involution and triangularity, and positivity (L2 statement; geometric proof by perverse sheaves on quiver moduli, L1).
5. [MOVE:ENCODE] The quantum coordinate ring $\mathbb C_q[G]$, the quantized algebra of functions, and its dual canonical basis; the cluster algebra structure and the positivity of canonical bases in cluster algebras via scattering diagrams (Gross-Hacking-Keel-Kontsevich; L1).
6. [RETURN:roots-of-unity] $q$ a root of unity: Lusztig's divided powers, big and small quantum groups, quantum Frobenius; tilting modules and the failure of semisimplicity; the semisimple quotient by negligible modules (L2), previewing the fusion rules of R-QA-02.

## Problems
**P1** [forge · prove · tags: DEFORM] @beat-1 — Check that the $\mathfrak{sl}_3$ quantum Serre relation $E_1^2E_2-(q+q^{-1})E_1E_2E_1+E_2E_1^2=0$ specializes to the classical Serre relation at $q=1$ and that $\Delta$ respects it. *Why:* the first real use of the deformation viewpoint in rank 2.
**P2** [wield · compute · tags: TRANSLATE] @beat-3 — Compute the $R$-matrix on $V\otimes V$ for $U_q(\mathfrak{sl}_2)$ and verify the Yang-Baxter equation and the Hecke relation $(\check R-q^{1/2})(\check R+q^{-3/2})=0$ up to normalization. *Why:* ties the quantum group to the Hecke algebra of R-RT-01 through Schur-Weyl duality.
**P3** [wield · compute · tags: SYMMETRIZE] @beat-4 — Draw the crystal graph of the vector representation $B(\varpi_1)$ of $\mathfrak{sl}_3$, tensor it with itself and decompose it into connected components; compare with $3\otimes3=6\oplus\bar3$. *Why:* the tensor product rule in the smallest case with a nontrivial decomposition.
**P4** [forge · compute · tags: DEFORM] @beat-4 — Compute the canonical basis of $U_q^-(\mathfrak{sl}_3)$ in the weight $\alpha_1+\alpha_2$ and check bar-invariance and positivity. *Why:* the first canonical basis computed by hand, to make bar-invariance and triangularity concrete.
**P5** [probe · counterexample · tags: DEFORM] @beat-6 — Let $q=i$ and let $M(\mu)$ be the Verma module of $U_q(\mathfrak{sl}_2)$ on a vector $v$ with $Kv=\mu v$. Show $F^2v$ is killed by $E$ for every $\mu$, so $M(\mu)$ is reducible, though for generic $q$ and generic $\mu$ it is simple. *Why:* the first thing that changes at a root of unity, leading to the negligible modules and divided powers.

## Leaves the reader with
- Terms: quantum Serre relations, quantum Weyl group, universal $R$-matrix, crystal, canonical basis, quantum coordinate ring, divided powers, quantum Frobenius, negligible morphism.
- Results: finite-dimensional $U_q(\mathfrak g)$-modules at generic $q$ behave as classical ones; Kashiwara's crystal tensor rule; Lusztig's canonical basis has positive structure constants; Gross-Hacking-Keel-Kontsevich proved positivity for cluster algebras.

## Removal test
Without it D-QA has no general-$\mathfrak g$ quantum group, so the Kazhdan-Lusztig equivalence, modular categories from $U_q(\mathfrak g)$ and the categorification of canonical bases in D-RT cannot be read.

## Builder notes
Jantzen for beats 1 to 3, Hong-Kang for beat 4, Lusztig's book for canonical bases and roots of unity, and the introduction of GHKK for beat 5. Sign and normalization conventions ($K_i$ versus $q^{h_i}$, the choice of coproduct) differ among books; fix Jantzen's and say so.

---

---
id: R-QA-02
title: 'Tensor, fusion and modular categories'
kind: field
hours: 22
requires: [R-QA-01, S36, T05.13, T05.11]
destinations: [D-QA]
moves_used: [CHARACTERIZE, TRANSLATE, DUALIZE, SPLIT, OBSTRUCT, ENCODE]
cast: [small-groups, fibonacci-catalan, roots-of-unity]
sources: ['Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories, AMS Mathematical Surveys and Monographs 205 (2015)', 'Bakalov and Kirillov, Lectures on Tensor Categories and Modular Functors, AMS University Lecture Series 21 (2001)', 'Etingof, Nikshych and Ostrik, On fusion categories, Ann. of Math. 162 (2005), arXiv:math/0203060', 'Bruillard, Ng, Rowell and Wang, Rank-finiteness for modular categories, J. Amer. Math. Soc. 29 (2016), arXiv:1310.7050', 'Johnson-Freyd and Reutter, Minimal nondegenerate extensions, J. Amer. Math. Soc. (2023), arXiv:2105.15167']
---
# R-QA-02 Tensor, fusion and modular categories

## Purpose
The reader can handle the category-theoretic core of quantum algebra: fusion categories and their Drinfeld centers, braided and modular categories, the Verlinde formula and Reshetikhin-Turaev invariants. Afterwards the reader can read the classification papers (rank-finiteness, Witt groups, minimal modular extensions) and the physics-facing papers on topological order.

## Reader arrives knowing
- Categories, adjoints, Yoneda and abelian categories (T05.13); semisimple algebras and characters of finite groups (T05.11).
- Hopf algebras, $R$-matrices, braided monoidal categories, tensor categories at level L2 (S36), and $U_q(\mathfrak g)$ with its $R$-matrix and roots of unity (R-QA-01).
- Cast `small-groups` (the category $\mathrm{Rep}(S_3)$), `fibonacci-catalan` (the golden ratio), `roots-of-unity`.

## Narrative arc
- Hook: a pentagon of five ways to bracket four objects. Its solutions are the whole subject, and for the golden ratio there is exactly one up to the obvious choices.
- Turn: a fusion category is a finite-dimensional, rigid, semisimple tensor category. Rigidity forces the numbers to be algebraic integers and the category to be rigid under deformation.
- Payoff: a modular category is a 3-dimensional theory in miniature: a matrix $S$ and a matrix $T$ giving a representation of $SL_2(\mathbb Z)$ and counting the Hilbert space of a torus.
- Cliffhanger: there are infinitely many modular categories, but, for a fixed number of simple objects, only finitely many.

## Beats
1. [MOVE:CHARACTERIZE] Monoidal categories, associator and the pentagon equation; rigidity and duals; examples $\mathrm{Vec}_G^\omega$ for $\omega\in H^3(G,\mathbb C^\times)$ and $\mathrm{Rep}(G)$ (L3: the pentagon for $\mathrm{Vec}_G^\omega$ is the cocycle condition). Delta from R-QA-01: categories without a Hopf algebra behind them.
2. [NEW] Fusion categories: fusion rings, Frobenius-Perron dimension, global dimension, pseudo-unitary categories (L2). Fibonacci and Ising categories computed from the pentagon (L3 for Fibonacci). Ocneanu rigidity: finitely many fusion categories with a given fusion ring and no deformations (L2, from Etingof-Nikshych-Ostrik, 2005).
3. [MOVE:DUALIZE] Module categories over a fusion category, Morita equivalence and the Drinfeld center $\mathcal Z(\mathcal C)$; $\mathcal Z(\mathrm{Vec}_G^\omega)$ as modules over the twisted Drinfeld double; Muger's theorem that $\mathcal Z(\mathcal C)$ is modular for spherical $\mathcal C$ (statement and idea; L2).
4. [MOVE:ENCODE] Braided and ribbon categories, twists, the $S$-matrix and $T$-matrix, modularity, the Verlinde formula and $SL_2(\mathbb Z)$-representation (L3 for Fibonacci and Ising); central charge modulo 8 from Gauss sums. Frame: $S$ diagonalizes the fusion rules, which is the character table of T05.10 in new clothes.
5. [NEW] Quantum invariants: the Jones polynomial from $U_q(\mathfrak{sl}_2)$ at a root of unity via the semisimple quotient, Reshetikhin-Turaev invariants of links and 3-manifolds (L2 for links, L1 for 3-manifolds).
6. [MOVE:SPLIT] Structure: Muger centralizers, the Witt group of non-degenerate braided fusion categories (Davydov-Muger-Nikshych-Ostrik, 2010), group-theoretical categories and gauging (L2).
7. [MOVE:OBSTRUCT] Classification and its obstructions: low-rank modular categories (Rowell-Stong-Wang), rank-finiteness (Bruillard-Ng-Rowell-Wang, 2013) via a Cauchy theorem for fusion categories, the obstruction to extending a braided category to a modular one and its vanishing for slightly degenerate categories (Johnson-Freyd and Reutter) (L1 with proof ideas).

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Show that the pentagon equation for $\mathrm{Vec}_G^\omega$ is the 3-cocycle condition and that rescaling the associator by a coboundary gives an equivalent category. *Why:* the first place where cohomology classifies a categorical structure.
**P2** [wield · compute · tags: CHARACTERIZE] @beat-2 — Solve the pentagon for the fusion rule $\tau\otimes\tau=1\oplus\tau$ and show the $F$-matrix is determined up to gauge by the golden ratio. *Why:* the smallest honest computation in the subject, with `fibonacci-catalan` on stage.
**P3** [wield · compute · tags: ENCODE] @beat-4 — For Fibonacci and for Ising, compute $S$ and $T$, check $(ST)^3\propto S^2$ and apply the Verlinde formula to recover the fusion coefficients. *Why:* turns modularity into a calculation.
**P4** [connect · explain · tags: DUALIZE] @beat-3 — Show $\mathcal Z(\mathrm{Vec}_G)$ has simple objects indexed by pairs (conjugacy class, irreducible representation of the centralizer), and compare the count with the dimension of the Drinfeld double of $G$. *Why:* the center as a double, using the class-and-character counting from T05.11.
**P5** [forge · prove · tags: SPLIT] @beat-5 — Prove the skein relation for the Jones polynomial from the $R$-matrix of $U_q(\mathfrak{sl}_2)$ and compute the polynomial of the trefoil. *Why:* the trunk's knot group appears as an invariant now.
**P6** [probe · critique · tags: OBSTRUCT] @beat-7 — A student says rank-finiteness is trivial because a fusion ring of rank 2 has only finitely many possibilities. Show that $x^2=1+nx$ is a fusion ring for every $n\ge0$, find from the literature which $n$ come from a pivotal fusion category, and say what the gap in the student's argument is. *Why:* finiteness comes from categorical constraints, not from the rings.

## Leaves the reader with
- Terms: pentagon, fusion category, Frobenius-Perron dimension, module category, Drinfeld center, modular category, $S$ and $T$ matrices, Verlinde formula, Witt group, minimal modular extension.
- Results: Ocneanu rigidity; the center of a spherical fusion category is modular; Verlinde formula; Reshetikhin-Turaev; rank-finiteness; existence of minimal nondegenerate extensions.

## Removal test
Without it the reader cannot read any paper on topological order, fusion-category classification or vertex-operator-algebra module categories, which is the active center of D-QA.

## Builder notes
Etingof-Gelaki-Nikshych-Ostrik for beats 1 to 3 and 6; Bakalov-Kirillov for beats 4 and 5. The statement of rank-finiteness and its hypotheses must be checked against the source in beat 7. Do not prove the Muger or the Johnson-Freyd-Reutter theorem. Check beat 7 for later classification results at build time.

---

---
id: R-QA-03
title: 'Vertex algebras and topological field theories'
kind: field
hours: 26
requires: [R-QA-02, S35, S09, T07.12]
destinations: [D-QA]
moves_used: [ENCODE, TRANSLATE, CHARACTERIZE, LOCALIZE, TRANSFER, GLUE]
cast: [circle, three-sphere, roots-of-unity, torus]
sources: ['Kac, Vertex Algebras for Beginners, 2nd ed., AMS University Lecture Series 10 (1998)', 'Frenkel and Ben-Zvi, Vertex Algebras and Algebraic Curves, 2nd ed., AMS Mathematical Surveys and Monographs 88 (2004)', 'Kock, Frobenius Algebras and 2D Topological Quantum Field Theories, Cambridge University Press (2004)', 'Huang, Rigidity and modularity of vertex tensor categories, Commun. Contemp. Math. 10 (2008), arXiv:math/0502533', 'Lurie, On the classification of topological field theories, arXiv:0905.0465; Ayala and Francis, The cobordism hypothesis, arXiv:1705.02240']
---
# R-QA-03 Vertex algebras and topological field theories

## Purpose
The reader meets the two algebraic languages of quantum field theory in dimension two and three: vertex algebras, which axiomatize chiral conformal field theory, and extended topological field theories, which axiomatize what depends only on topology. The rung joins them to the modular categories of R-QA-02 and opens the literature on moonshine, vertex algebras from gauge theories, factorization homology and the cobordism hypothesis.

## Reader arrives knowing
- Fusion and modular categories, $S$ and $T$ matrices, Reshetikhin-Turaev (R-QA-02).
- Path integrals, free fields, Atiyah's axioms and Chern-Simons theory at the level of S35.
- Affine Lie algebras and highest-weight modules (S09), the circle and the torus (cast `circle`, `torus`).
- Cohomology and duality (T07.12).

## Narrative arc
- Hook: on a circle, the symmetry algebra of a free boson is an infinite-dimensional Lie algebra, and its characters are modular functions. Algebra of the circle is secretly geometry of the torus.
- Turn: a vertex algebra packs fields and their operator product expansions into one axiom, locality. Under finiteness hypotheses its modules form a modular category.
- Payoff: three theories meet. Chiral conformal field theory, modular tensor categories and 3-dimensional topological field theory give the same data.
- Cliffhanger: the same structures appear from 4-dimensional gauge theories, and categorified link homologies refine the quantum invariants.

## Beats
1. [MOVE:ENCODE] Fields as formal distributions $a(z)=\sum a_{(n)}z^{-n-1}$, locality, the operator product expansion and the vertex algebra axioms (L2: definition, Goddard uniqueness). Heisenberg, lattice vertex algebras, affine vertex algebras $V^k(\mathfrak g)$ and Virasoro (L2); the Heisenberg algebra and lattice case computed (L3).
2. [MOVE:TRANSLATE] Modules, characters and modularity: Zhu's algebra and Zhu's theorem on the modular invariance of characters (statement; L2); rationality and $C_2$-cofiniteness. Delta from beat 1: finiteness hypotheses make the representation theory finite and the characters modular functions on the torus.
3. [NEW] The category of modules and Huang's theorem: for a simple, self-dual, rational, $C_2$-cofinite vertex operator algebra of CFT type, the modules form a modular tensor category (Huang, 2008). Examples: Kazhdan-Lusztig and Finkelberg equivalence between $U_q(\mathfrak g)$ at a root of unity and affine modules (L1). Monstrous moonshine as the first major application (L1).
4. [MOVE:CHARACTERIZE] Topological field theories: a symmetric monoidal functor from a cobordism category; the 2-dimensional case, where theories are exactly commutative Frobenius algebras (L3, using the pair of pants, the cap and the cup). Extended theories and the cobordism hypothesis, as stated by Baez-Dolan and proved by Lurie and by Ayala-Francis (L2 statement, L1 proof; $\infty$-categories as in S12, which is optional).
5. [MOVE:LOCALIZE] Factorization algebras and factorization homology (Ayala-Francis): locally constant factorization algebras on a manifold from $E_n$-algebras, integration over manifolds (L2). Vertex algebras as chiral algebras on a curve, and Costello-Gwilliam factorization algebras for quantum field theory (L1).
6. [MOVE:TRANSFER] Reshetikhin-Turaev as a 3-dimensional theory built from a modular category: surfaces go to Hilbert spaces, $S$ and $T$ give the mapping class group action on the torus (L2); the Rosetta pattern R12 (classical to quantum) gives Chern-Simons as the quantization of flat connections. Quantum groups over surfaces (Ben-Zvi-Brochier-Jordan) and invertible braided categories (Brochier-Jordan-Safronov-Snyder) as the categorical frontier (L1).
7. [MOVE:GLUE] Where the subject goes: vertex algebras attached to 4-dimensional $\mathcal N=2$ superconformal field theories (Beem, Lemos, Liendo, Peelaers, Rastelli, van Rees, 2013), to 3d $\mathcal N=4$ theories (Costello-Gaiotto), the Creutzig-Gaiotto vertex algebras for S-duality; Khovanov homology as the categorification of the Jones polynomial (L1). These are read for statements, and F1 selects the threads.

## Problems
**P1** [forge · compute · tags: ENCODE] @beat-1 — For the Heisenberg vertex algebra compute the OPE $a(z)a(w)\sim 1/(z-w)^2$, find the Virasoro element $\omega=\tfrac12 a_{(-1)}a$ and verify central charge 1. *Why:* the first vertex algebra computed from scratch, and the source of the lattice examples.
**P2** [wield · compute · tags: ENCODE] @beat-2 — Compute the character $\operatorname{tr}q^{L_0-1/24}$ of the Heisenberg vertex algebra and show it is $1/\eta(\tau)$ up to a power of $q$; compute the character of the lattice algebra for $\sqrt2\,\mathbb Z$ and see theta functions. *Why:* makes modularity of characters visible by hand.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-4 — Prove that a 2-dimensional TFT assigns a commutative Frobenius algebra to the circle, using the pair of pants and the cup. Compute the partition function of a genus-$g$ surface. *Why:* the classification theorem at the level of a proof, the model for the cobordism hypothesis.
**P4** [wield · compute · tags: GLUE] @beat-4 — For the group algebra $\mathbb C[G]$ viewed as a Frobenius algebra, compute the genus-$g$ partition function and recover the Frobenius-Mednykh count of homomorphisms from the surface group to $G$. *Why:* the class-and-character counting of T05.11 reappears as a 2d TFT.
**P5** [connect · explain · tags: TRANSFER] @beat-6 — Use the modular category of R-QA-02 to say what a Reshetikhin-Turaev theory assigns to the torus, the sphere with punctures, and why $S$ and $T$ give the mapping class group action. *Why:* ties the matrices to the surface.
**P6** [probe · critique · tags: LOCALIZE] @beat-3 — A proof claims every vertex operator algebra has a modular tensor category of modules. List the hypotheses of Huang's theorem it omits and find an example of a vertex algebra failing each. *Why:* locates the finiteness hypotheses doing the work.

## Leaves the reader with
- Terms: vertex algebra, OPE, locality, Zhu algebra, rational, $C_2$-cofinite, Frobenius algebra, extended TFT, cobordism hypothesis, factorization algebra, factorization homology.
- Results: Zhu's modular invariance of characters; Huang's modularity of the module category; 2d TFTs are commutative Frobenius algebras; the cobordism hypothesis (Lurie, Ayala-Francis).

## Removal test
Without it D-QA stops at algebra, and nothing connects the algebra to conformal field theory, topological field theory or the physics-inspired papers that now drive the field.

## Builder notes
Kac for beats 1 and 2, Frenkel-Ben-Zvi for geometry of vertex algebras, Kock for beat 4, the introductions of Lurie and Ayala-Francis for the rest of beat 4 and beat 5. Never prove Huang's theorem. Check at build time whether the hypotheses of Huang's theorem have been weakened, and read the named 2013 to 2018 papers by abstract only.

---

---
id: D-NTA
title: 'Number theory: algebraic and arithmetic geometry'
arxiv: math.NT
msc: ['11', '14G', '11F', '11G', '11R', '14F']
ladder: [S01, S03, S04, S05, S13, R-NTA-01, S14, S09, S10, S15, R-NTA-02, R-NTA-03, R-NTA-04, F1, F2]
optional: [S02, S31]
hours: 376
as_of: '2026-12'
---
# D-NTA Number theory: algebraic and arithmetic geometry

## Scope
This field studies whole-number and rational solutions of polynomial equations by turning them into geometry and symmetry. Its main subfields: the arithmetic of elliptic curves and abelian varieties (ranks, Selmer groups, the Birch and Swinnerton-Dyer conjecture); Diophantine geometry (when are there finitely many rational points?); Galois representations and modularity (is every such representation attached to a modular or automorphic form?); $p$-adic Hodge theory and perfectoid geometry (how does a $p$-adic Galois representation remember the space it came from?); Shimura varieties and the Langlands program (a vast dictionary between automorphic forms and Galois representations). Neighbors: D-AG (varieties, moduli), D-RT (representations of groups), D-NTB (the analytic side of $L$-functions), D-KT (motivic cohomology, $K$-theory), D-AC (perfectoid methods in commutative algebra).

## The ladder
Trunk units a reader must have: T10.01 to T10.12 (Book 10 in full, in particular T10.06 Galois theory of primes, T10.10 elliptic curves, T10.11 modular forms, T10.12 schemes), T07.11 (homological algebra), T08.03 and T08.05 (differential forms; Lie algebras).
1. S01 Sheaf theory and cohomology (20 h): the language of everything that follows.
2. S03 Schemes I (24 h): morphisms, proper and separated, coherent sheaves.
3. S04 Schemes II (22 h): divisors, line bundles, differentials, smooth and etale morphisms.
4. S05 Cohomology of schemes (24 h): Serre duality, base change, Riemann-Roch.
5. S13 Galois cohomology and class field theory (26 h): the local and global arithmetic input.
6. R-NTA-01 Elliptic curves, abelian varieties and Diophantine geometry (26 h): Selmer groups, heights, Faltings, Chabauty, BSD.
7. S14 Etale cohomology and the Weil conjectures (24 h): $\ell$-adic cohomology and weights.
8. S09 Semisimple Lie algebras and compact Lie groups (24 h): roots, weights, characters.
9. S10 Algebraic groups (22 h): reductive groups, parabolics, the dual group's source.
10. S15 Automorphic forms and representations (26 h): adelic forms, Hecke algebras, $L$-functions.
11. R-NTA-02 Galois representations and modularity (24 h): deformation theory, Taylor-Wiles, potential automorphy.
12. R-NTA-03 $p$-adic Hodge theory and perfectoid methods (28 h): period rings, tilting, the Fargues-Fontaine curve, prisms.
13. R-NTA-04 Shimura varieties and the Langlands program (26 h): Shimura data, Hecke correspondences, $L$-groups, geometrization.
14. F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).
Optional: S02 (derived categories, for those who want to read perverse-sheaf and geometric Langlands papers) and S31 (homogeneous dynamics, for equidistribution applications).

Total about 376 hours. This is the heaviest ladder in the canopy together with algebraic geometry; the machinery is long and there is no short route.

## Frontier seed
All items below were checked against an arXiv abstract page or API record opened in December 2026 unless marked.

### Landmark results
- **Geometrization of local Langlands.** Fargues and Scholze (arXiv:2102.13459, 2021) build the stack $\mathrm{Bun}_G$ of $G$-bundles on the Fargues-Fontaine curve, set up sheaf theory on it, prove a geometric Satake equivalence there, and attach $L$-parameters to irreducible smooth representations of $G(E)$. Surveys: Fargues, arXiv:1602.00999 (an overview of the conjecture) and Imai, arXiv:2408.16571.
- **Prismatic cohomology.** Bhatt and Scholze (arXiv:1905.08229, 2019) introduce prisms and a cohomology refining most known integral $p$-adic cohomology theories, with an improved almost purity theorem and a proof of a vanishing conjecture for $p$-adic Tate twists.
- **Symmetric power functoriality.** Newton and Thorne (arXiv:1912.11261 and 2009.07180) prove automorphy of symmetric powers of holomorphic modular forms; part I covers level one eigenforms and a wider class including those tied to semistable elliptic curves over $\mathbb{Q}$ (checked on abstract); part II extends it [scope of part II: title checked only].
- **Modularity of abelian surfaces.** Boxer, Calegari, Gee and Pilloni (arXiv:2502.20645, 2025): a positive proportion of abelian surfaces over $\mathbb{Q}$ are modular, by a 2-3 switch and a classicality theorem for ordinary $p$-adic Siegel forms.
- **Potential automorphy over CM fields.** Allen, Calegari, Caraiani, Gee, Helm, Le Hung, Newton, Scholze, Taylor and Thorne (arXiv:1812.09999, 2018; ten authors).
- **Geometric Langlands.** Gaitsgory and Raskin and coauthors, "Proof of the geometric Langlands conjecture" I to V (arXiv:2405.03599, 2405.03648, 2409.07051, 2409.08670, 2409.09856; 2024). Paper I constructs the functor in one direction and shows variant forms of the conjecture are equivalent; the full proof is the series.
- **Uniform Mordell-Lang.** Dimitrov, Gao and Habegger (arXiv:2001.10276): the number of rational points on a genus $g\ge2$ curve over a number field of degree $d$ is bounded in terms of $g$, $d$ and the Mordell-Weil rank alone.
- **A new proof of Faltings's theorem.** Lawrence and Venkatesh (arXiv:1807.02721, 2018), by $p$-adic period maps and Ax-Schanuel.
- **Unbounded denominators.** Calegari, Dimitrov and Tang (arXiv:2109.09040, 2021): a modular form on a finite-index subgroup of $SL_2(\mathbb{Z})$ with bounded denominators is a congruence form.
- **Andre-Oort.** Pila, Shankar, Tsimerman, with Esnault and Groechenig (arXiv:2109.08788, 2021). Tsimerman was awarded a 2026 Fields Medal for extending o-minimal techniques in arithmetic and complex algebraic geometry (Simons Foundation announcement, 23 July 2026).
- **Ranks.** Bhargava and Shankar (arXiv:1006.1002) bound the average rank; Smith (arXiv:1702.02325) on $2^\infty$-Selmer groups and Goldfeld's conjecture; Alpoge, Bhargava and Shnidman (arXiv:2210.10730): a positive proportion of integers are sums of two rational cubes and a positive proportion are not.
- **Hilbert's tenth problem.** Koymans and Pagano (arXiv:2412.01768): undecidable over every infinite ring finitely generated over $\mathbb{Z}$.

### Active programs and open problems
- The Birch and Swinnerton-Dyer conjecture and the Bloch-Kato conjecture; ranks of elliptic curves (are they bounded?).
- Full local Langlands for all reductive groups, and the categorical form of Fargues's conjecture.
- Fontaine-Mazur, and automorphy in higher rank and over more fields.
- Serre-type modularity for $GSp_4$ and $GL_n$; the Ramanujan-Petersson conjecture for $GL_n$.
- Uniformity in Mordell-Lang and the Zilber-Pink conjecture.
- The Hodge conjecture over number fields and Tate conjecture in positive characteristic.
- Effective Mordell: bounding the height of rational points on curves of genus at least 2.
- Condensed and prismatic methods for $K$-theory and cohomology of rigid spaces.

### On-ramps
- Milne's course notes (jmilne.org) on elliptic curves, algebraic number theory, class field theory, abelian varieties, etale cohomology and Shimura varieties.
- Darmon, Diamond, Taylor, "Fermat's Last Theorem," Current Developments in Mathematics 1995.
- Scholze and Weinstein, Berkeley Lectures on $p$-adic Geometry, Annals of Math. Studies 207 (2020).
- Imai's survey arXiv:2408.16571 and Fargues's overview arXiv:1602.00999 for geometrization.
- Bhatt's lecture notes on prismatic cohomology (search the author's page) [not opened].
- Hindry and Silverman, Diophantine Geometry: An Introduction (GTM 201).

### Where the field talks
arXiv math.NT and math.AG (cross-lists); journals Annals, Inventiones, JAMS, Duke, Publications IHES, Forum of Math Pi, Algebra and Number Theory; Seminaire Bourbaki; Current Developments in Mathematics; Arithmetic Geometry programs at MSRI/SLMath, IAS, IHES, Oberwolfach; Number Theory Web, Clay Research Conference.

## F1 Frontier map: instructions for this field
Search math.NT and the Langlands-related parts of math.AG, math.RT for the last 24 months. Cover at least: geometrization and categorical local Langlands (Fargues-Scholze follow-ups); automorphy lifting and potential automorphy in higher rank; modularity of abelian varieties; Shimura varieties' cohomology; prismatic and $p$-adic cohomology theories; Diophantine finiteness and uniformity (Mordell-Lang, Zilber-Pink, o-minimality and period maps); distribution of ranks and Selmer groups; the status of geometric Langlands (journal publication and companion papers). Recheck every seed item. For each thread cite the two or three papers that define it and open them. Tie techniques to rungs: Selmer groups to R-NTA-01, deformation rings to R-NTA-02, period rings and tilting to R-NTA-03, Shimura varieties to R-NTA-04.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (refresh at build time):
- Lawrence and Venkatesh, arXiv:1807.02721: reproduce the structure of the proof for a Fermat-type or hyperelliptic family; the reader should restate the three inputs (comparison theorem, monodromy, Ax-Schanuel).
- Dimitrov, Gao and Habegger, arXiv:2001.10276: reproduce the reduction from point counts to a height inequality for the case of an elliptic curve in $E^2$.
- Calegari, Dimitrov and Tang, arXiv:2109.09040: reproduce the congruence-subgroup step and an example with a noncongruence form of small level.
- Alpoge, Bhargava and Shnidman, arXiv:2210.10730: reproduce the 2-Selmer average computation for the cubic twist family.
Starter exercises:
1. Compute 2-Selmer groups for the family $y^2=x^3-n^2x$ for $n\le100$ and compare with Tunnell's criterion (known).
2. Compute $\bar\rho_{E,3}$ images for elliptic curves of small conductor and decide which are "3-distinguished" in the sense of Boxer-Calegari-Gee-Pilloni (probably known case by case).
3. Using Chabauty-Coleman, determine all rational points on a genus 2 curve of your choice with Jacobian rank 1 and check against a database (known).
4. For a noncongruence form of level 5, compute the denominators of its $q$-expansion and watch them grow (known in principle; the data are an exercise).

## Honest notes
- The ladder does not reach the proofs of the main results above. It reaches their statements, definitions and the techniques' first steps. Reading Fargues-Scholze, Gaitsgory-Raskin or the Taylor-Wiles-Kisin machinery in full will take a further year or more.
- No rung teaches $\infty$-categories or derived algebraic geometry, which geometric Langlands uses heavily; S12 is a possible addition for readers aiming at that thread. Condensed mathematics is not taught.
- The skeleton's field-rung topic "Diophantine geometry" was merged into R-NTA-01 because heights and Selmer groups share their tools and a separate rung would repeat them. The skeleton's list also had S09 and S10 as shared rungs; here they are forced by S15 and R-NTA-04.
- Not opened: Bhatt's lecture notes; abstract of Newton-Thorne II (title only); arXiv:1812.09999 author list was checked in the API record, not the abstract.
- The Tsimerman Fields Medal citation was read on the Simons Foundation announcement page only.

---

---
id: R-NTA-01
title: 'Elliptic curves, abelian varieties and Diophantine geometry'
kind: field
hours: 26
requires: [S05, S13, T10.10]
destinations: [D-NTA]
moves_used: [OBSTRUCT, LOCALIZE, APPROXIMATE, TRANSFER, COMPUTE]
cast: [cubics, torus, finite-fields, integers]
sources: ['Silverman, The Arithmetic of Elliptic Curves, 2nd ed., GTM 106, Springer 2009, ch. VIII-X', 'Hindry and Silverman, Diophantine Geometry: An Introduction, GTM 201, Springer 2000', 'Milne, Abelian Varieties (course notes, jmilne.org)', 'McCallum and Poonen, The method of Chabauty and Coleman, in Explicit Methods in Number Theory, Panoramas et Syntheses 36, SMF 2012', 'Bhargava and Shankar, arXiv:1006.1002']
---
# R-NTA-01 Elliptic curves, abelian varieties and Diophantine geometry

## Purpose
The reader can run a descent by Galois cohomology, define and use heights, state what Faltings proved and what the rank conjectures say, and read current papers on ranks of elliptic curves and on uniform bounds for rational points. This is the first of the field rungs: it turns the trunk's elliptic curve (T10.10) into the general theory of abelian varieties over number fields.

## Reader arrives knowing
- Group cohomology, Kummer theory and the cohomology of profinite groups (S13).
- Cohomology of coherent sheaves, Riemann-Roch on curves, divisors and line bundles on schemes (S04, S05).
- Elliptic curves over $\mathbb{Q}$: group law, reduction modulo $p$, Mordell-Weil by full 2-descent, the Birch and Swinnerton-Dyer conjecture as a statement (T10.10).
- Number fields, class groups and the finiteness of $S$-unit groups (T10.05, T10.06).

## Narrative arc
- Hook: the old descent counted solutions of quartics. In the language of $H^1$ it becomes one exact sequence, and the failure of descent to finish is a group named after Shafarevich and Tate.
- Turn: points of an abelian variety can be given a size (a height) that makes the group of rational points a lattice. The same size, used on curves of genus at least 2, turns finiteness of rational points into a question about how rational points can cluster.
- Payoff: Faltings's theorem, the Chabauty-Coleman method, and the 2018-2020 results that make Mordell's conjecture effective in examples and uniform in families.

## Beats
1. [MOVE:OBSTRUCT] The Kummer sequence $0\to E(K)/mE(K)\to H^1(K,E[m])\to H^1(K,E)[m]\to0$ from $0\to E[m]\to E\to E\to0$. Selmer group and Shafarevich-Tate group: the Selmer group is what local conditions cannot rule out. Kernel: descent fails exactly where a global class is everywhere locally a point but not globally.
2. [MOVE:LOCALIZE] Local images, the Selmer group as a subgroup cut out by local conditions at every place, finiteness from finiteness of the unramified-outside-$S$ extensions (L3). Cassels-Tate pairing and parity (L1).
3. [NEW] Abelian varieties: Jacobians, the dual abelian variety, polarizations, the Weil pairing, the Tate module (L2). Good reduction and the Neron-Ogg-Shafarevich criterion (L2); Neron models and semistable reduction (L1).
4. [MOVE:APPROXIMATE] Heights: Weil height on projective space, Northcott finiteness, the canonical height as a limit $\hat h(P)=\lim 4^{-n}h(x(2^nP))$, positive definite quadratic form; the Mordell-Weil theorem for abelian varieties (L2).
5. [NEW] Faltings's theorem (Mordell conjecture): curves of genus at least 2 have finitely many rational points. Statement of the Shafarevich and Tate conjectures that Faltings proved; the strategy via Vojta and Bombieri (L1). Chabauty-Coleman: if the rank is less than the genus, $|C(\mathbb{Q})|\le|C(\mathbb{F}_p)|+2g-2$ for $p>2g$ (L2). Lawrence-Venkatesh: $p$-adic period maps give a new proof (L1).
6. [TRANSFER:R10] Function fields over number fields: Manin-Mumford, Mordell-Lang, the uniform Mordell-Lang theorem of Dimitrov-Gao-Habegger (L1), and where the number field case needs heights that the function field case gets from geometry.
7. [NEW] Ranks and the BSD conjecture: Gross-Zagier and Kolyvagin in rank 0 and 1 (L1); Bhargava-Shankar average Selmer size by geometry of numbers (L2 on the idea); Smith's work on Goldfeld's conjecture and Alpoge-Bhargava-Shnidman on sums of two rational cubes (L1).
8. [RETURN:cubics] The congruent number problem through Tunnell's criterion and BSD.

## Problems
**P1** [discover · compute · tags: OBSTRUCT, COMPUTE] @beat-1 — For $y^2=x^3-x$ show the 2-Selmer group has $\mathbb{F}_2$-dimension 2 and conclude rank 0. For $y^2=x^3-25x$ exhibit three independent classes in $E(\mathbb{Q})/2E(\mathbb{Q})$ using the point $(-4,6)$. *Why:* the trunk's descent is rerun in the new language and its inconclusive cases are seen.
**P2** [forge · prove · tags: OBSTRUCT] @beat-1 — Derive the Kummer sequence from the long exact sequence of $0\to E[m]\to E\xrightarrow{m}E\to0$. *Why:* the reader builds the tool that every later descent uses.
**P3** [forge · prove · tags: APPROXIMATE, BOUND] @beat-4 — Assuming $h(x(2P))=4h(x(P))+O(1)$, prove that $4^{-n}h(x(2^nP))$ converges and that the limit differs from $h(x(P))$ by a bounded amount. *Why:* the canonical height is a telescoping limit, the pattern of APPROXIMATE.
**P4** [wield · prove · tags: LOCALIZE, BOUND] @beat-2 — Using finiteness of $K(S,m)$ (the classes in $K^\times/K^{\times m}$ unramified outside $S$), prove that the $m$-Selmer group is finite when $E[m]\subseteq E(K)$. *Why:* the weak Mordell-Weil theorem as the finite output of local conditions.
**P5** [wield · compute · tags: COMPUTE] @beat-5 — Count points of $y^2=x^5-x$ modulo 7 and apply the Chabauty-Coleman bound, assuming the Jacobian has rank at most 1; compare with the rational points you can find. *Why:* the bound is concrete and the reader sees how much room it leaves.
**P6** [probe · explain · tags: TRANSFER] @beat-5 — Compute the genus of the Fermat curve $x^n+y^n=z^n$. Explain why Faltings's theorem gives finitely many primitive solutions for each $n\ge4$ and why it does not prove Fermat's last theorem. *Why:* the theorem's reach and its limit.
**P7** [wield · compute · tags: COMPUTE] @beat-8 — Tunnell's criterion says that if odd squarefree $n$ is congruent then $\#\{2x^2+y^2+8z^2=n\}=\tfrac12\#\{2x^2+y^2+32z^2=n\}$, with the converse under BSD. Test $n=1,3,5,7$. *Why:* a computable shadow of an $L$-value.

## Leaves the reader with
- Terms: Selmer group, Shafarevich-Tate group, abelian variety, dual, Weil pairing, Neron model, Weil height, canonical (Neron-Tate) height, Chabauty-Coleman, Mordell-Lang.
- Results: Kummer sequence (the failure of descent is $\text{Sha}[m]$); Mordell-Weil for abelian varieties (heights make the group a lattice); Faltings's theorem (genus at least 2 gives finitely many rational points); Coleman's point bound (a rank below the genus bounds points by a count modulo $p$); Bhargava-Shankar (average 2-Selmer size is 3, so average rank is bounded).

## Removal test
Without it, D-NTA readers have no route from elliptic curves to the heights, Selmer arguments and Diophantine finiteness that carry papers on ranks, Mordell-Lang and $p$-adic methods in rational points.

## Builder notes
Follow Silverman for beats 1 to 4 and Hindry-Silverman for beats 4 to 6. Use McCallum-Poonen for Chabauty. For beat 7 read the abstracts and introductions of arXiv:1006.1002 and arXiv:2210.10730. Check at build time whether the Dimitrov-Gao-Habegger uniformity statement (arXiv:2001.10276) has been extended. Pitfall: keep Selmer and Sha separate; do not call the Selmer group finite-generation data of the curve itself.

---

---
id: R-NTA-02
title: 'Galois representations and modularity'
kind: field
hours: 24
requires: [S15, S14, S13, T10.11]
destinations: [D-NTA]
moves_used: [DEFORM, OBSTRUCT, LOCALIZE, TRANSLATE, SYMMETRIZE]
cast: [roots-of-unity, matrices-2x2, cubics, zeta]
sources: ['Darmon, Diamond and Taylor, Fermat’s Last Theorem, in Current Developments in Mathematics 1995, International Press 1997', 'Cornell, Silverman and Stevens (eds.), Modular Forms and Fermat’s Last Theorem, Springer 1997', 'Diamond and Shurman, A First Course in Modular Forms, GTM 228, Springer 2005', 'Wiles, Modular elliptic curves and Fermat’s Last Theorem, Annals of Math. 141 (1995) 443-551', 'Taylor and Wiles, Ring-theoretic properties of certain Hecke algebras, Annals of Math. 141 (1995) 553-572', 'Allen et al., Potential automorphy over CM fields, arXiv:1812.09999']
---
# R-NTA-02 Galois representations and modularity

## Purpose
The reader can say what a modularity lifting theorem is, run the deformation-theoretic skeleton of the Taylor-Wiles method, and read the statements of the potential automorphy, symmetric power and abelian surface results that define the current state of the Langlands program for $GL_n$ and $GSp_4$ over number fields.

## Reader arrives knowing
- Continuous $\ell$-adic representations of Galois groups, Frobenius elements and Chebotarev (S13, S14, T10.06).
- Modular forms, Hecke algebras and their Galois representations as statements (T10.11, S15).
- Galois cohomology of $G_{\mathbb{Q},S}$ and local and global duality as statements (S13).
- Etale cohomology and the idea of weights (S14).

## Narrative arc
- Hook: a Galois representation is determined by its traces on Frobenius elements, which are infinitely many numbers, so it can be identified with a list of Hecke eigenvalues. When is the list that of a modular form?
- Turn: deform. The space of all lifts of a mod-$p$ representation is itself a ring $R$; Hecke eigenvalues give a ring $T$. Showing $R=T$ is a numerical coincidence of two measurements of the same finite group.
- Payoff: modularity of elliptic curves, Fermat's last theorem, and the 2019-2025 theorems that extend the method to symmetric powers and abelian surfaces.

## Beats
1. [NEW] Representations attached to modular forms and elliptic curves; compatible systems; odd, irreducible, two-dimensional representations; Serre's conjecture as a statement (L1). Brauer-Nesbitt and Chebotarev: traces of Frobenius determine a semisimple representation (L3).
2. [MOVE:LOCALIZE] Local conditions: unramified, flat, ordinary, crystalline (statement; defined properly in R-NTA-03). The global group $G_{\mathbb{Q},S}$. Local-global compatibility as a statement.
3. [MOVE:DEFORM] Deformation functors of a residual representation, representability (Mazur), tangent space $H^1(G_S,\operatorname{ad}\bar\rho)$, obstructions in $H^2$ (OBSTRUCT). Selmer and dual Selmer groups and the Greenberg-Wiles formula (L2). Kernel: a lift to $A[\epsilon]$ differs from the trivial one by a cocycle.
4. [NEW] Hecke algebras and the Taylor-Wiles-Kisin method: patching, Taylor-Wiles primes that cut down the dual Selmer group, the numerical criterion $R\to T$ is an isomorphism (L2 on proof, L3 on statement of the criterion). The 3-5 switch (L1).
5. [NEW] Modularity of elliptic curves over $\mathbb{Q}$ and Fermat's last theorem from the Frey curve (L2). Khare-Wintenberger on Serre's conjecture (L1).
6. [MOVE:TRANSLATE] Potential automorphy: the Taylor trick of moving to an extension where an automorphic point exists, then descending by Brauer's theorem; the results of Allen-Calegari-Caraiani-Gee-Helm-Le Hung-Newton-Scholze-Taylor-Thorne for CM fields (L1).
7. [NEW] Case studies (L1): Newton-Thorne, symmetric powers of modular forms are automorphic; Boxer-Calegari-Gee-Pilloni, modularity of a positive proportion of abelian surfaces over $\mathbb{Q}$, with the new ingredient of a classicality theorem for $p$-adic Siegel forms.
8. [RETURN:reciprocity] Artin reciprocity as the $GL_1$ case of everything above.

## Problems
**P1** [discover · compute · tags: ENCODE, SPLIT] @beat-1 — Check that $\tau(2)=-24$ and $\tau(3)=252$ are congruent to $\sigma_{11}(2)$ and $\sigma_{11}(3)$ modulo 691. What does this say about the mod-691 representation of $\Delta$? *Why:* a visible reducible representation, the case where the method does not apply.
**P2** [forge · prove · tags: LOCALIZE] @beat-1 — Show that two continuous semisimple representations of a profinite group into $GL_n(\overline{\mathbb{Q}}_\ell)$ with the same characteristic polynomials on a dense set of elements are isomorphic. Deduce the role of Chebotarev. *Why:* it is why Hecke eigenvalues can stand for Galois representations.
**P3** [forge · prove · tags: DEFORM, LINEARIZE] @beat-3 — Show that deformations of $\bar\rho\colon G\to GL_n(k)$ to $k[\epsilon]$ correspond to $Z^1(G,\operatorname{ad}\bar\rho)$ modulo coboundaries. *Why:* the tangent space of the deformation ring.
**P4** [wield · compute · tags: LOCALIZE, COMPUTE] @beat-5 — For the Frey curve $y^2=x(x-A)(x+B)$ with $A+B=C$ show $\Delta=16(ABC)^2$. Take $A=a^p$, $B=b^p$, $C=c^p$ and describe the minimal discriminant away from 2. *Why:* it shows why a counterexample to Fermat would give a semistable curve with a strange mod-$p$ representation.
**P5** [probe · explain · tags: DEFORM] @beat-4 — Explain why the Taylor-Wiles method needs the residual representation restricted to $\mathbb{Q}(\zeta_p)$ to be absolutely irreducible, and where in the existence of Taylor-Wiles primes it is used. *Why:* hypotheses on the image mark the edge of the method.
**P6** [connect · explain · tags: TRANSLATE] @beat-8 — For a finite-order character $\chi$ of $G_{\mathbb{Q}}$ show the Euler factor of the Artin $L$-function at an unramified $p$ is $(1-\chi(\mathrm{Frob}_p)p^{-s})^{-1}$, and identify $\chi$ with a Dirichlet character by Kronecker-Weber. *Why:* reciprocity for $GL_1$, the template.
**P7** [probe · critique · tags: SYMMETRIZE] @beat-7 — A student argues that $\operatorname{Sym}^3$ is automorphic because $\operatorname{Sym}^2\otimes\mathrm{Std}=\operatorname{Sym}^3\oplus\mathrm{Std}$. Find the gap. *Why:* tensor products are not known to be automorphic; this is why functoriality is hard.

## Leaves the reader with
- Terms: residual representation, deformation ring, universal deformation, Hecke algebra $T$, Taylor-Wiles prime, patching, modularity lifting, potential automorphy.
- Results: the numerical criterion ($R=T$ from an equality of sizes); modularity of semistable elliptic curves (so Fermat); potential automorphy and its descent argument; symmetric power functoriality and modularity of abelian surfaces as the current frontier.

## Removal test
Without it, D-NTA readers cannot read any paper on automorphy of Galois representations; the shared rungs give the objects but not the method.

## Builder notes
Follow Darmon-Diamond-Taylor for beats 3 to 5. Beats 6 and 7 are overviews of arXiv:1812.09999, arXiv:1912.11261, arXiv:2009.07180 and arXiv:2502.20645; read the introductions at build time and recheck hypotheses. Pitfall: keep "automorphic" and "modular" distinct from beat 6 on.

---

---
id: R-NTA-03
title: 'p-adic Hodge theory and perfectoid methods'
kind: field
hours: 28
requires: [S13, S14, T10.02, T10.04]
destinations: [D-NTA]
moves_used: [COMPLETE, TRANSLATE, TRANSFER, LOCALIZE, ENCODE]
cast: [padics, roots-of-unity, cubics, torus]
sources: ['Brinon and Conrad, CMI Summer School notes on p-adic Hodge theory (2009)', 'Fontaine and Ouyang, Theory of p-adic Galois representations (book draft, Ouyang’s page)', 'Scholze, Perfectoid spaces, Publ. Math. IHES 116 (2012) 245-313', 'Fargues and Fontaine, Courbes et fibers vectoriels en theorie de Hodge p-adique, Asterisque 406 (2018)', 'Bhatt and Scholze, Prisms and prismatic cohomology, arXiv:1905.08229', 'Scholze and Weinstein, Berkeley Lectures on p-adic Geometry, Annals of Math. Studies 207, Princeton 2020']
---
# R-NTA-03 p-adic Hodge theory and perfectoid methods

## Purpose
The reader learns how a $p$-adic Galois representation remembers the geometry it came from, learns tilting (the replacement of a mixed-characteristic field by one of characteristic $p$), and can read the first chapters of work on the Fargues-Fontaine curve and prismatic cohomology.

## Reader arrives knowing
- $\mathbb{Q}_p$, $\mathbb{Z}_p$, Hensel's lemma, completion of local rings (T10.02, T10.04).
- Galois cohomology of local fields, the cyclotomic character, local class field theory (S13).
- Etale cohomology with $\mathbb{Z}_p$ coefficients and the comparison with de Rham cohomology over $\mathbb{C}$ (S14, S01).

## Narrative arc
- Hook: over $\mathbb{C}$ the Hodge decomposition splits $H^n(X,\mathbb{C})$ into pieces $H^q(X,\Omega^p)$. Over $\mathbb{Q}_p$ the same decomposition appears in the Galois action on $p$-adic cohomology, once one tensors with a big enough ring.
- Turn: the big ring is built by completing, and its Frobenius-fixed points form a curve. And $p$-adic fields with all $p$-power roots of $p$ look exactly like fields of characteristic $p$.
- Payoff: tilting, the Fargues-Fontaine curve and the prisms of Bhatt-Scholze: the tools behind the geometrization of local Langlands and new proofs in commutative algebra.

## Beats
1. [NEW] The field $\mathbb{C}_p$; Tate's theorem that $\mathbb{C}_p^{G_{\mathbb{Q}_p}}=\mathbb{Q}_p$ and $H^0(G,\mathbb{C}_p(n))=0$ for $n\ne0$ (L3); the Hodge-Tate decomposition for abelian varieties (L2); Sen theory (L1).
2. [MOVE:COMPLETE] Period rings $B_{\mathrm{dR}}$, $B_{\mathrm{cris}}$, $B_{\mathrm{st}}$ built by completing and adjoining; de Rham, crystalline and semistable representations; the comparison isomorphisms of $p$-adic cohomology (statements, L2); the Fontaine-Mazur conjecture (L1).
3. [TRANSFER:R9] The dictionary between Hodge theory over $\mathbb{C}$ and over $\mathbb{Q}_p$: filtration to Hodge-Tate weights, Frobenius to the $\varphi$ of crystalline cohomology, monodromy to $N$. Where it breaks: there is no positivity and no polarization argument.
4. [NEW] Perfectoid fields; the tilt $K^\flat=\varprojlim_{x\mapsto x^p}K$; the Fontaine-Wintenberger equality $G_{K}\cong G_{K^\flat}$ for $K=\widehat{\mathbb{Q}_p(p^{1/p^\infty})}$ (L3 for the example, L2 in general). Perfectoid spaces and almost purity as statements (L2).
5. [MOVE:TRANSLATE] Tilting as a dictionary between characteristic 0 and characteristic $p$; applications as statements (L1): Scholze's weight-monodromy theorem for complete intersections, and the proof of Hochster's direct summand conjecture by Andre.
6. [NEW] The Fargues-Fontaine curve as a scheme built from $B^{\varphi=p^n}$; vector bundles on it classified by slopes; $p$-adic Galois representations as bundles with extra structure (L2 on statements); diamonds and $\mathrm{Bun}_G$ (L1).
7. [NEW] Prisms and prismatic cohomology: $\delta$-rings, a prism $(A,I)$, the prismatic site, comparison with etale, crystalline and de Rham cohomology (L1-L2 on statements).
8. [RETURN:padics] The 2-adic and $p$-adic numbers revisited: $\mathbb{Z}_p$ is the first prism.

## Problems
**P1** [discover · prove · tags: LOCALIZE] @beat-1 — The cyclotomic character $\chi\colon G_{\mathbb{Q}_p}\to\mathbb{Z}_p^\times$ has open image. Deduce $H^0(G_{\mathbb{Q}_p},\mathbb{Q}_p(n))=0$ for $n\ne0$. *Why:* the cheap half of Tate's theorem, and the source of Hodge-Tate weights.
**P2** [forge · prove · tags: COMPLETE] @beat-4 — For $K$ perfectoid with ring of integers $\mathcal{O}$, show $\varprojlim_{x\mapsto x^p}\mathcal{O}\to\varprojlim_{x\mapsto x^p}\mathcal{O}/p$ is a bijection of sets. *Why:* the construction that makes the tilt a ring.
**P3** [wield · compute · tags: COMPLETE] @beat-4 — Let $\varepsilon=(1,\zeta_p,\zeta_{p^2},\dots)\in\mathcal{O}_{\mathbb{C}_p}^\flat$. Compute $v^\flat(\varepsilon-1)$ and show it equals $p/(p-1)$. *Why:* a first calculation in the tilt, and the origin of Fontaine's element $t=\log[\varepsilon]$.
**P4** [forge · prove · tags: COMPLETE] @beat-4 — Show Frobenius on $\mathcal{O}_{\mathbb{C}_p}/p$ is surjective with kernel generated by $p^{1/p}$. *Why:* the defining property of a perfectoid ring.
**P5** [wield · compute · tags: TRANSLATE] @beat-6 — The isocrystal with basis $e_1,e_2$ and $\varphi e_1=e_2$, $\varphi e_2=pe_1$ has slope $1/2$. Show it is simple, so it corresponds to a stable bundle of rank 2 on the curve. *Why:* the classification by slope, seen once by hand.
**P6** [connect · explain · tags: TRANSFER] @beat-3 — For an elliptic curve with good reduction over $\mathbb{Q}_p$, compare $H^1(E,\mathbb{C})=H^0(\Omega)\oplus H^1(\mathcal{O})$ with the Hodge-Tate decomposition and list the weights. *Why:* the dictionary applied to the simplest case.
**P7** [forge · prove · tags: ENCODE] @beat-7 — Prove that $\delta(a)=(a-a^p)/p$ on $\mathbb{Z}_p$ satisfies $\delta(xy)=x^p\delta(y)+y^p\delta(x)+p\delta(x)\delta(y)$. *Why:* the first $\delta$-ring axiom checked by hand.

## Leaves the reader with
- Terms: $\mathbb{C}_p$, Hodge-Tate weight, de Rham and crystalline representation, period ring, perfectoid field, tilt, almost purity, Fargues-Fontaine curve, $\delta$-ring, prism.
- Results: Tate's theorem on $\mathbb{C}_p$-invariants; the Hodge-Tate decomposition; Fontaine-Wintenberger (Galois groups of the cyclotomic-tower field and $\mathbb{F}_p((t))$ agree); classification of bundles on the curve by slopes (statement).

## Removal test
Without it, D-NTA readers cannot read the geometrization of local Langlands or any paper using perfectoid or prismatic methods; Galois representations remain abstract objects with no geometric origin.

## Builder notes
Use Brinon-Conrad for beats 1 to 3 and Scholze-Weinstein for 4 to 6. Prisms are an active area; for beat 7 follow arXiv:1905.08229 and check for newer lecture notes. Pitfall: avoid heavy adic-space foundations; state what is needed and say where the proofs live.

---

---
id: R-NTA-04
title: 'Shimura varieties and the Langlands program'
kind: field
hours: 26
requires: [S10, S15, S14, R-NTA-01, R-NTA-02, R-NTA-03]
destinations: [D-NTA]
moves_used: [SYMMETRIZE, TRANSLATE, TRANSFER, ENCODE, DUALIZE]
cast: [hyperbolic-plane, matrices-2x2, cubics, torus]
sources: ['Milne, Introduction to Shimura varieties, in Harmonic Analysis, the Trace Formula and Shimura Varieties, Clay Math. Proc. 4, AMS 2005', 'Bump, Automorphic Forms and Representations, Cambridge 1997', 'Harris and Taylor, The Geometry and Cohomology of Some Simple Shimura Varieties, Annals of Math. Studies 151, Princeton 2001', 'Fargues and Scholze, Geometrization of the local Langlands correspondence, arXiv:2102.13459', 'Imai, On the geometrization of the local Langlands correspondence, arXiv:2408.16571 (survey)', 'Gaitsgory and Raskin, Proof of the geometric Langlands conjecture I, arXiv:2405.03599']
---
# R-NTA-04 Shimura varieties and the Langlands program

## Purpose
The reader meets the geometric objects that carry Galois representations of automorphic forms, states the local and global Langlands conjectures and the principle of functoriality, and can describe in a paragraph each what the Fargues-Scholze and geometric Langlands programs achieve.

## Reader arrives knowing
- Reductive groups, root data and Borel-Weil as a statement (S09, S10).
- Adelic automorphic forms for $GL_2$ and Hecke algebras (S15).
- Etale cohomology and Frobenius traces (S14).
- Abelian varieties and their moduli as a motivating family (R-NTA-01); Galois representations and modularity (R-NTA-02); the Fargues-Fontaine curve and diamonds as vocabulary (R-NTA-03).

## Narrative arc
- Hook: modular curves parametrize elliptic curves, and their cohomology carries a Galois action and a Hecke action that match (Eichler-Shimura). Replace $GL_2$ by a larger group and the same match is the heart of Langlands.
- Turn: Langlands phrases it as a dictionary between representations of a reductive group and homomorphisms into its dual. Over function fields the dictionary became a theorem; over $p$-adic fields it is becoming one by geometry on the Fargues-Fontaine curve.
- Payoff: reading the statements of the Langlands correspondences, the Kottwitz conjecture, the Fargues-Scholze construction and the proof of the geometric Langlands conjecture.

## Beats
1. [NEW] Hermitian symmetric domains (the upper half-plane and Siegel space), Shimura data $(G,X)$, the double coset space $G(\mathbb{Q})\backslash X\times G(\mathbb{A}_f)/K$; modular curves, Siegel modular varieties, Shimura curves; canonical models and reflex fields (L2 on statements).
2. [MOVE:SYMMETRIZE] Hecke correspondences as double cosets; Hecke algebras acting on cohomology; Eichler-Shimura relation $T_p=F+p\,F^{-1}$ on reduction (L2); Matsushima's formula connecting cohomology and automorphic forms (L1).
3. [NEW] The dual group and $L$-group; unramified representations and the Satake isomorphism (L2); the Langlands reciprocity conjecture, functoriality, and where each is known: $GL_n$ local (Harris-Taylor, Henniart), Arthur's endoscopic classification (L1).
4. [MOVE:TRANSLATE] The Langlands-Kottwitz method: count points of a Shimura variety modulo $p$, compare with the trace formula; stabilization (L1). The Kottwitz conjecture as a statement.
5. [TRANSFER:R10] Function fields: Drinfeld's shtukas and Lafforgue's theorem for $GL_n$ (L1); geometry as the substitute for the missing trace formula.
6. [NEW] Fargues-Scholze: the stack $\mathrm{Bun}_G$ of $G$-bundles on the Fargues-Fontaine curve; a semisimple $L$-parameter attached to each irreducible smooth representation of $G(F)$ by excursion operators; the categorical conjecture (L1-L2 on statements).
7. [NEW] Geometric Langlands: the conjecture as an equivalence between $D$-modules on $\mathrm{Bun}_G$ and sheaves on the stack of local systems on the dual group; the 2024 proof by Gaitsgory, Raskin and coauthors (L1; verify the series of papers).
8. [RETURN:reciprocity] Artin reciprocity, quadratic reciprocity and Tate's thesis as $GL_1$.

## Problems
**P1** [forge · prove · tags: SYMMETRIZE] @beat-2 — Show $\Gamma\operatorname{diag}(1,p)\Gamma$, $\Gamma=SL_2(\mathbb{Z})$, is a disjoint union of $p+1$ single cosets, with representatives $\begin{pmatrix}1&j\\0&p\end{pmatrix}$ and $\begin{pmatrix}p&0\\0&1\end{pmatrix}$. *Why:* the Hecke operator $T_p$ as a double coset.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Compute the genus of $X_0(11)$ and $X_0(37)$ from index, elliptic points and cusps, with answers 1 and 2. *Why:* the modular curve that carries the first elliptic curve of conductor 11.
**P3** [forge · prove · tags: SYMMETRIZE] @beat-3 — Prove that the spherical Hecke algebra of $GL_2(\mathbb{Q}_p)$ with respect to $GL_2(\mathbb{Z}_p)$ is commutative, using transpose as an anti-involution fixing double cosets. *Why:* the Gelfand trick, and the first step to Satake.
**P4** [wield · classify · tags: DUALIZE] @beat-3 — Write the dual groups of $GL_n$, $SL_2$, $PGL_2$ and $Sp_4$. Explain how $\mathrm{Sym}^n$ arises as a representation of the dual of $GL_2$. *Why:* the dual group is how functoriality is formulated.
**P5** [wield · compute · tags: COMPUTE] @beat-2 — For $E\colon y^2+y=x^3-x^2$ count points modulo 2 and 3 and read off $a_2=-2$, $a_3=-1$, matching $\eta(z)^2\eta(11z)^2=q-2q^2-q^3+\cdots$. *Why:* modularity checked on the smallest conductor.
**P6** [connect · explain · tags: TRANSLATE] @beat-8 — Show that automorphic representations of $GL_1$ over $\mathbb{Q}$ are Hecke characters of $\mathbb{A}^\times/\mathbb{Q}^\times$ and recover Dirichlet characters. *Why:* the dictionary at its simplest.

## Leaves the reader with
- Terms: Shimura datum, canonical model, reflex field, Hecke correspondence, $L$-group, $L$-parameter, functoriality, $\mathrm{Bun}_G$.
- Results: Eichler-Shimura relation; Satake isomorphism (unramified Hecke algebra is the representation ring of the dual group); local Langlands for $GL_n$ (statement); the Fargues-Scholze parameter (statement); geometric Langlands as a theorem (statement).

## Removal test
Without it, D-NTA readers have the pieces but no map of the Langlands program: no reason for the shared automorphic and algebraic-group rungs, and no way to place a new paper in it.

## Builder notes
Follow Milne for beats 1 to 4 and Imai's survey (arXiv:2408.16571) before Fargues-Scholze for beat 6. The geometric Langlands series is by Gaitsgory-Raskin and coauthors, papers I to V on arXiv; confirm the final list and journal status at build time. Pitfall: the local Langlands correspondence for general $G$ is not a theorem; state what is known.

---

---
id: D-NTB
title: 'Number theory: analytic and additive'
arxiv: math.NT
msc: ['11N', '11L', '11M', '11P', '11J', '11B']
ladder: [R-NTB-01, R-NTB-02, S22, R-NTB-03, R-NTB-04, S32, R-NTB-05, F1, F2]
optional: [S31, S15]
hours: 226
as_of: '2026-12'
---
# D-NTB Number theory: analytic and additive

## Scope
This field uses analysis, probability and combinatorics to count arithmetic objects. Subfields: the distribution of primes and the zeros of $L$-functions; sieve methods and small and large gaps between primes; the circle method and exponential sums (Waring's problem, Goldbach-type problems); the analytic theory of automorphic $L$-functions (subconvexity, moments, nonvanishing); multiplicative functions and their correlations (Chowla and Sarnak conjectures); additive combinatorics and its arithmetic uses (progressions in the primes, sum-product phenomena); Diophantine approximation and transcendence. Neighbors: D-NTA (the algebraic side of $L$-functions), D-CO (additive combinatorics), D-CA (harmonic analysis, restriction and decoupling), D-DS (homogeneous dynamics), D-PR (probabilistic models of primes).

## The ladder
Trunk units a reader must have: T10.01 to T10.07 and T10.11; T06.06 and T06.07 (Fourier analysis); T07.04 (residues); T11.04 (probabilistic method).
1. R-NTB-01 Multiplicative number theory and zeros of $L$-functions (24 h): explicit formula, large sieve, Bombieri-Vinogradov, zero density.
2. R-NTB-02 Sieves and gaps between primes (24 h): Selberg sieve, parity, GPY, Maynard-Tao, Zhang, large gaps.
3. S22 Harmonic analysis: the real-variable toolkit (24 h): oscillatory integrals and stationary phase, maximal functions, interpolation, decoupling statements.
4. R-NTB-03 The circle method and exponential sums (24 h): Hardy-Littlewood, Weyl, van der Corput, Vinogradov mean value.
5. R-NTB-04 Analytic theory of $L$-functions (26 h): convexity, Petersson and Kuznetsov, Rankin-Selberg, subconvexity.
6. S32 Additive combinatorics and higher-order Fourier analysis (20 h): Freiman, Balog-Szemeredi-Gowers, Gowers norms, transference.
7. R-NTB-05 Multiplicative functions, Diophantine approximation and transcendence (24 h): pretentious methods, Chowla, Khintchine and Duffin-Schaeffer, Baker.
8. F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).
Optional: S31 (ergodic theory and homogeneous dynamics, for Ratner-type and metric Diophantine applications) and S15 (automorphic forms, for a fuller treatment of GL_n $L$-functions and for D-NTA overlap).

Total about 226 hours; with the optional rungs about 274.

## Frontier seed
All items were checked on arXiv abstract pages or API records opened in December 2026 unless marked.

### Landmark results
- **Bounded gaps between primes.** Zhang (Annals of Math. 179 (2014) 1121-1174; journal page opened): $\liminf(p_{n+1}-p_n)<7\times10^7$. Maynard (arXiv:1311.4600): bounded gaps with every number $m$ of primes in some bounded interval, and consecutive gaps at most 600; independent work of Tao. Polymath (arXiv:1407.4897): gaps at most 246 unconditionally.
- **Large gaps.** Ford, Green, Konyagin, Maynard and Tao (arXiv:1408.4505) and Maynard (arXiv:1408.5110): improvement over Rankin's lower bound on the largest gap between primes up to $x$ [exact form not opened].
- **Multiplicative functions in short intervals.** Matomaki and Radziwill (arXiv:1501.04585): the Mobius function has cancellation in almost all intervals $[x,x+\psi(x)]$, $\psi\to\infty$ arbitrarily slowly; the Liouville correlation $\lambda(n)\lambda(n+1)$ has mean at most $1-\delta$ in absolute value.
- **Erdos discrepancy.** Tao (arXiv:1509.05363): every $\pm1$ sequence has unbounded discrepancy, using a logarithmically averaged Elliott conjecture; Tao (arXiv:1605.04628) on equivalence of log-averaged Chowla and Sarnak.
- **Duffin-Schaeffer.** Koukoulopoulos and Maynard (arXiv:1907.04593): the Duffin-Schaeffer conjecture is true; also Catlin's conjecture.
- **Large values of Dirichlet polynomials.** Guth and Maynard (arXiv:2405.20552, 2024): $N(\sigma,T)\le T^{30(1-\sigma)/13+o(1)}$ and primes in intervals of length $x^{17/30+o(1)}$. Follow-ups: Tao, Trudgian and Yang (arXiv:2501.16779), new exponent pairs and a public exponent database ANTEDB.
- **Vinogradov mean value theorem.** Wooley for degree 3 (arXiv:1401.3150); Bourgain, Demeter and Guth (arXiv:1512.01565): the main conjecture for degrees above three.
- **Subconvexity.** Nelson (arXiv:2109.15230): a subconvex bound for the standard $L$-function of a cuspidal representation of $GL_n$ over $\mathbb{Q}$ in the $t$-aspect, and in the spectral aspect when parameter growth is uniform.
- **Primes with restricted digits.** Maynard (arXiv:1604.01041): infinitely many primes with any chosen decimal digit missing.
- **Primes in a quadratic form pattern.** Green and Sawhney (arXiv:2410.04189): infinitely many primes $p^2+nq^2$ with $p,q$ prime for $n\equiv0,4\pmod6$, including Friedlander and Iwaniec's Gaussian primes conjecture ($n=4$), using Type I and II sums over $\mathbb{Q}(\sqrt{-n})$ and Gowers norm results.
- **Additive combinatorics bridge.** Kelley and Meka (arXiv:2302.05537): strong bounds for sets with no three-term progression. Green, Tao and Ziegler (arXiv:1009.3998): the inverse theorem for Gowers $U^{s+1}$ norms, used in counting primes in linear patterns.
- **Fields Medal 2026** to Hong Wang for work on harmonic analysis and geometric measure theory including Kakeya in three dimensions, adjacent to the restriction and decoupling tools of S22 (Simons Foundation page).

### Active programs and open problems
- The Riemann hypothesis; the density hypothesis; the Lindelof hypothesis; zero-free regions beyond Vinogradov-Korobov.
- Twin primes and Goldbach; the parity problem; Elliott-Halberstam and its generalizations.
- The Chowla and Sarnak conjectures and the Hardy-Littlewood prime tuples conjecture.
- Subconvexity for $GL_n$ in all aspects; the Ramanujan-Petersson conjecture for $GL_n$.
- Moments of $L$-functions beyond the Keating-Snaith conjectures; Montgomery's pair correlation conjecture.
- The Hasse principle and Manin's conjecture for rational points of bounded height.
- The Littlewood conjecture; transcendence of $\pi+e$.
- Sum-product and additive energy bounds; strong bounds in Szemeredi's theorem for the primes.

### On-ramps
- Montgomery and Vaughan, Multiplicative Number Theory I (Cambridge 2007); Iwaniec and Kowalski, Analytic Number Theory (AMS 2004); Friedlander and Iwaniec, Opera de Cribro (AMS 2010).
- Soundararajan, "Small gaps between prime numbers: the work of Goldston-Pintz-Yildirim," Bull. AMS 44 (2007); Granville, "Primes in intervals of bounded length," Bull. AMS 52 (2015).
- Tao's expository blog posts on Zhang, Maynard, Chowla and entropy decrement (terrytao.wordpress.com) [not opened].
- The exponent database ANTEDB accompanying arXiv:2501.16779.

### Where the field talks
arXiv math.NT (and math.CA, math.CO cross-lists); journals Annals, Inventiones, Acta, Duke, JAMS, Forum of Math Pi and Sigma, Mathematika, Acta Arithmetica; the Analytic Number Theory seminars at Oxford, Stanford, Montreal and Princeton/IAS; Oberwolfach and AIM workshops; problem lists such as Ben Green's 100 open problems [not opened].

## F1 Frontier map: instructions for this field
Search math.NT for the last 24 months, filtered to analytic and additive topics. Cover: zero density and large values after Guth-Maynard (further exponent improvements, ANTEDB updates); primes in sparse sets and short intervals; sieves (bounded gaps, almost-primes, parity-breaking arguments); multiplicative functions (Chowla, Sarnak, Elliott, MRT); subconvexity and moments for $GL_n$; circle method and decoupling applications; additive combinatorics consequences (Kelley-Meka and successors). Recheck all seed items. Tie every technique to R-NTB-01 to R-NTB-05 or S22 and S32 and say when it is beyond the ladder (for example, Nelson's methods and Gowers norm inverse theorems).

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (refresh at build time):
- Maynard, arXiv:1311.4600: reproduce the sieve weights, the ratio of quadratic forms and the bound for the first value of $k$ with bounded gaps.
- Koukoulopoulos and Maynard, arXiv:1907.04593: reproduce the reduction of Duffin-Schaeffer to a combinatorial overlap estimate on a graph.
- Guth and Maynard, arXiv:2405.20552: reproduce one large-value estimate in a range and read the new input.
- Matomaki and Radziwill, arXiv:1501.04585: reproduce the reduction of short-interval averages to large values of Dirichlet polynomials.
Starter exercises:
1. Compute Selberg sieve weights for $k=2,3,4$ and the maximum of the Maynard ratio numerically (known; the data check the reading).
2. Using ANTEDB, trace which exponent pairs and large-value estimates give the zero-density exponent at a chosen $\sigma$; find where Guth-Maynard improves (known for the paper; extending to a different problem such as primes in progressions to large moduli may be open).
3. Test numerically how $\sum_{n\le x}\lambda(n)\lambda(n+h)$ behaves for $h\le20$ (Chowla, open; the experiment is the point).
4. Find the simplest case of the Duffin-Schaeffer theorem in higher dimensions or for restricted denominators and see what survives (some known, some probably known).
5. Variation: change the digit problem to base 3 or to missing two digits and see what fails (known cases and open ones; search before claiming).

## Honest notes
- The ladder gives the statements and first proofs but not the full proofs of Zhang, Matomaki-Radziwill, Guth-Maynard or Nelson. Those take a further year of reading; the unit teaches one key lemma of each.
- The skeleton's S15 (light) is made optional here because it needs S13 and S09, about 50 hours; R-NTB-04 teaches $GL_2$ classically instead. The skeleton's S31 is also optional. The five field-rung topics from the skeleton are kept unchanged; the fifth (multiplicative functions, Diophantine approximation, transcendence) is a wide rung and might be split by a builder.
- Not opened: Ford-Green-Konyagin-Maynard-Tao and Maynard large-gaps abstracts (titles and authors only); Tao's blog posts; Green's problem list. Helfgott's weak Goldbach theorem is mentioned in R-NTB-03 without a source being opened.
- The Fields Medal note is from the Simons Foundation announcement; check the official IMU citation at build time.

---

---
id: R-NTB-01
title: 'Multiplicative number theory and zeros of L-functions'
kind: field
hours: 24
requires: [T10.07, T07.04, T06.07]
destinations: [D-NTB]
moves_used: [ENCODE, BOUND, DUALIZE, APPROXIMATE, LOCALIZE]
cast: [zeta, harmonic-log, roots-of-unity, integers]
sources: ['Montgomery and Vaughan, Multiplicative Number Theory I: Classical Theory, Cambridge 2007', 'Davenport, Multiplicative Number Theory, 3rd ed., GTM 74, Springer 2000', 'Iwaniec and Kowalski, Analytic Number Theory, AMS Colloquium Publications 53, 2004, ch. 5, 10 and 11', 'Guth and Maynard, New large value estimates for Dirichlet polynomials, arXiv:2405.20552', 'Tao, Trudgian and Yang, New exponent pairs, zero density estimates, and zero additive energy estimates, arXiv:2501.16779']
---
# R-NTB-01 Multiplicative number theory and zeros of L-functions

## Purpose
The reader can turn a statement about primes into a statement about zeros, prove zero-free regions and the large sieve, state Bombieri-Vinogradov and zero-density estimates, and read the 2024 improvement of Guth and Maynard. It is the base for all the other analytic rungs.

## Reader arrives knowing
- Dirichlet series, Euler products, Dirichlet characters and $L$-functions, the zeta function with its continuation and functional equation, the prime number theorem by Newman's argument (T10.07).
- Contour integration, residues and the argument principle (T07.04).
- Fourier analysis on the circle and the line, Plancherel (T06.07).

## Narrative arc
- Hook: the prime number theorem says $\psi(x)\sim x$. Its error term is, to the letter, a sum over the zeros of $\zeta$. What we can say about primes is what we can say about where the zeros are not.
- Turn: we cannot yet locate the zeros as the Riemann hypothesis predicts. But we can count how many are far from the line, and in averages over moduli that is enough.
- Payoff: Bombieri-Vinogradov (the Riemann hypothesis on average) and zero-density estimates, with the 2024 result that moved a fifty-year-old exponent.

## Beats
1. [NEW] Perron's formula and the explicit formula $\psi(x)=x-\sum_\rho x^\rho/\rho-\log2\pi-\tfrac12\log(1-x^{-2})$; the Hadamard product (L2); the zero-free region from the 3-4-1 inequality (L3) and the Vinogradov-Korobov region (statement). The Riemann hypothesis gives $\psi(x)=x+O(x^{1/2}\log^2x)$ (L3).
2. [MOVE:ENCODE] Primitive characters; $L(s,\chi)$ and the explicit formula for $\psi(x;q,a)$ (the zeros of all $L(s,\chi)$ package the primes in a progression); the exceptional zero and Siegel's theorem (L2); the Siegel-Walfisz theorem (L2).
3. [MOVE:DUALIZE] The large sieve inequality $\sum_{q\le Q}\sum^*_{a\bmod q}\left|\sum_{n\le N}a_ne(an/q)\right|^2\le(N+Q^2)\|a\|_2^2$; proof by duality and the Gallagher inequality (L3 up to constants).
4. [NEW] Bombieri-Vinogradov: for any $A$, $\sum_{q\le x^{1/2}/\log^Bx}\max_a|\psi(x;q,a)-x/\varphi(q)|\ll x/\log^Ax$; the proof by Vaughan's identity and the large sieve (L2); the Elliott-Halberstam conjecture.
5. [MOVE:BOUND] Zero-density estimates $N(\sigma,T)$, the number of zeros with real part at least $\sigma$ and height at most $T$; Ingham and Huxley ($12/5$); the density hypothesis $N\ll T^{2(1-\sigma)+\varepsilon}$; consequences for primes in short intervals; Guth-Maynard $N(\sigma,T)\le T^{30(1-\sigma)/13+o(1)}$ and the ensuing interval length $x^{17/30+o(1)}$ (L1).
6. [NEW] Moments of zeta: $\int_0^T|\zeta(\tfrac12+it)|^{2k}dt$; the fourth moment (L2); Harper's conditional sharp upper bound (L1); the random-matrix prediction (L1).
7. [NEW] The Lindelof hypothesis and its consequences; convexity and the Weyl exponent as a preview of R-NTB-03 and R-NTB-04.

## Problems
**P1** [discover · compute · tags: COMPUTE, ENCODE] @beat-1 — Compute $\psi(100)$ directly. Using the first ten zeros (imaginary parts $14.13$, $21.02$, $25.01$, $30.42$, $32.94$, $37.59$, $40.92$, $43.33$, $48.01$, $49.77$) compute $2\operatorname{Re}\sum x^\rho/\rho$ at $x=100$ and compare with $\psi(100)-100$. *Why:* the explicit formula is believed when it is seen.
**P2** [forge · prove · tags: BOUND] @beat-1 — From $3+4\cos\theta+\cos2\theta\ge0$ prove $\zeta(1+it)\ne0$. *Why:* the first zero-free region, by a positive quantity.
**P3** [forge · prove · tags: DUALIZE, BOUND] @beat-3 — Prove Gallagher's inequality $|f(\alpha)|^2\le\delta^{-1}\int_{\alpha-\delta/2}^{\alpha+\delta/2}|f|^2+\int|ff'|$ and deduce the large sieve for $\delta$-spaced points with constant $\delta^{-1}+2\pi N$. *Why:* the large sieve in its simplest rigorous form.
**P4** [wield · compute · tags: COMPUTE] @beat-5 — If $N(\sigma,T)\ll T^{A(1-\sigma)+\varepsilon}$ holds for all $\sigma\in[\tfrac12,1]$, the standard argument gives primes in intervals of length $x^\theta$ for $\theta>1-1/A$. Check $A=12/5$ gives $7/12$ and $A=30/13$ gives $17/30$. *Why:* it ties the zero-density exponent to the prime result.
**P5** [probe · counterexample · tags: BOUND] @beat-4 — Show no statement like Bombieri-Vinogradov can hold with moduli up to $q\le x$: take $a=1$ and look at $\pi(x;q,1)$ for $q$ near $x$. *Why:* the level of distribution has a real ceiling.
**P6** [wield · estimate · tags: BOUND] @beat-6 — Using the mean value theorem $\int_0^T|\sum a_nn^{-it}|^2=\sum|a_n|^2(T+O(n))$ and a length-$\sqrt{T}$ approximation to $\zeta$, derive $\int_0^T|\zeta(\tfrac12+it)|^2dt\ll T\log T$. *Why:* the second moment, and the template for the large value estimates.

## Leaves the reader with
- Terms: explicit formula, zero-free region, exceptional zero, large sieve, level of distribution, zero-density estimate, density hypothesis, Lindelof hypothesis.
- Results: $\psi(x)-x$ is a sum over zeros; the large sieve (duality plus Gallagher); Bombieri-Vinogradov; $N(\sigma,T)\le T^{30(1-\sigma)/13+o(1)}$ (Guth-Maynard); the second moment of zeta.

## Removal test
Without it, no D-NTB reader can read an analytic paper on primes: the explicit formula, the large sieve and Bombieri-Vinogradov are the standing tools of R-NTB-02 to R-NTB-05.

## Builder notes
Follow Montgomery-Vaughan for beats 1 to 4 and Iwaniec-Kowalski ch. 10 for zero density. For beat 5 read the abstract and introduction of arXiv:2405.20552 and the exponent tables in arXiv:2501.16779. Check the best known density exponents at build time; this is a moving target. Pitfall: define $\psi$ with the Chebyshev convention and keep it.

---

---
id: R-NTB-02
title: 'Sieves and gaps between primes'
kind: field
hours: 24
requires: [R-NTB-01, T11.04, T10.07]
destinations: [D-NTB]
moves_used: [EXTREMIZE, DOUBLE-COUNT, RANDOMIZE, OBSTRUCT, BOUND]
cast: [integers, harmonic-log, roots-of-unity]
sources: ['Friedlander and Iwaniec, Opera de Cribro, AMS Colloquium Publications 57, 2010', 'Soundararajan, Small gaps between prime numbers: the work of Goldston-Pintz-Yildirim, Bull. AMS 44 (2007) 1-18', 'Granville, Primes in intervals of bounded length, Bull. AMS 52 (2015) 171-222', 'Zhang, Bounded gaps between primes, Annals of Math. 179 (2014) 1121-1174', 'Maynard, Small gaps between primes, arXiv:1311.4600', 'D. H. J. Polymath, Variants of the Selberg sieve, and bounded intervals containing many primes, arXiv:1407.4897', 'Maynard, Large gaps between primes, arXiv:1408.5110; Ford, Green, Konyagin, Maynard and Tao, arXiv:1408.4505']
---
# R-NTB-02 Sieves and gaps between primes

## Purpose
The reader can run the Selberg sieve, explain the parity problem, and follow the line from Goldston-Pintz-Yildirim through Zhang and Maynard-Tao to bounded gaps, and the opposite problem of large gaps.

## Reader arrives knowing
- Zero-free regions, the large sieve and Bombieri-Vinogradov as statements and uses (R-NTB-01).
- Linearity of expectation and the probabilistic method (T11.04).
- Euler products, Chebyshev's estimates and Mertens-type sums (T10.07).

## Narrative arc
- Hook: do primes come in packs? Twin primes would say infinitely often at distance 2. Nobody can show that. Yet in 2013 someone showed some fixed distance occurs infinitely often.
- Turn: a sieve cannot detect primes (the parity problem), but it can detect numbers with few prime factors. If many of the numbers $n+h_i$ must be almost-primes at once, one of them is prime.
- Payoff: weights built by an optimization problem that are good enough to push the argument through, and the equally recent theorem that gaps can also be very large.

## Beats
1. [MOVE:DOUBLE-COUNT] Legendre sieve by inclusion-exclusion; Brun's pure sieve and the fundamental lemma (L2); the convergence of $\sum1/p$ over twin primes (L2).
2. [MOVE:EXTREMIZE] Selberg's $\Lambda^2$ sieve: choose weights $\lambda_d$ to minimize the quadratic form $\sum\lambda_d\lambda_e/[d,e]$ subject to $\lambda_1=1$; diagonalize; the minimum is $\bigl(\sum_{k\le z}\mu^2(k)/\varphi(k)\bigr)^{-1}$ (L3). The Brun-Titchmarsh inequality (L2).
3. [MOVE:OBSTRUCT] The parity problem: why sifting cannot separate integers with an even number of prime factors from those with an odd number; Selberg's example. Chen's theorem $p+2=P_2$ (L1) and Friedlander-Iwaniec (L1).
4. [NEW] Type I and Type II sums and bilinear forms; Vaughan's identity and the Heath-Brown identity; Vinogradov's method for primes in progressions and the ternary Goldbach theorem (L2 on outline).
5. [NEW] Goldston-Pintz-Yildirim: weights $\bigl(\sum_{d\mid P(n)}\lambda_d\bigr)^2$ for an admissible tuple $\{h_1,\dots,h_k\}$; bounded gaps under the Elliott-Halberstam conjecture, and $\liminf(p_{n+1}-p_n)/\log p_n=0$ unconditionally (L2).
6. [MOVE:RANDOMIZE] Maynard-Tao: multidimensional weights $\lambda_{d_1,\dots,d_k}$ chosen to maximize a ratio of quadratic forms; if the weighted average count of primes among $n+h_i$ exceeds $m$, some $n$ has $m+1$ primes (averaging, L3); bounded gaps from Bombieri-Vinogradov alone, and for any $m$ bounded intervals with $m$ primes. Polymath8b optimization (L1).
7. [NEW] Zhang's theorem: Bombieri-Vinogradov beyond level $1/2$ for smooth moduli by Kloosterman sum and Weil-type bounds; the bound $7\times10^7$ (L1 on architecture).
8. [NEW] Large gaps: Rankin's construction; Ford-Green-Konyagin-Maynard-Tao and Maynard (arXiv:1408.4505 and 1408.5110); the long-standing Erdos question on gaps (L1-L2).

## Problems
**P1** [discover · compute · tags: DOUBLE-COUNT] @beat-1 — Evaluate by inclusion-exclusion the number of $n\le1000$ divisible by none of 2, 3, 5, 7. Compare with $1000\prod(1-1/p)$ and explain the size of the discrepancy. *Why:* the error term that stops the Legendre sieve at small $z$.
**P2** [forge · prove · tags: EXTREMIZE] @beat-2 — Using $1/[d,e]=(de)^{-1}\sum_{k\mid d,e}\varphi(k)$, diagonalize the quadratic form and find the minimum under $\lambda_1=1$ for $d,e\le z$. *Why:* the central optimization of the sieve, with an exact answer.
**P3** [wield · estimate · tags: BOUND] @beat-2 — From problem P2 with sifting range $z=y^{1/2-\varepsilon}$ show the number of primes in $(x,x+y]$ is at most $(2+o(1))y/\log y$. *Why:* Brun-Titchmarsh from the sieve.
**P4** [probe · explain · tags: OBSTRUCT] @beat-3 — Using the Liouville function $\lambda$, explain why sieve weights cannot tell primes from products of two primes: $\sum_{n\le x,\,d\mid n}\lambda(n)$ is tiny for small $d$. *Why:* the parity barrier, seen as a calculation.
**P5** [wield · construct · tags: COMPUTE] @beat-5 — Find an admissible 6-tuple of diameter at most 16 and check admissibility prime by prime; explain why only primes up to $k$ need checking. *Why:* admissibility is the one hypothesis the sieve needs.
**P6** [forge · prove · tags: RANDOMIZE] @beat-6 — Suppose $w_n\ge0$ and $\sum_nw_n\bigl(\#\{i\le k:n+h_i\text{ prime}\}-m\bigr)>0$. Show some $n$ with $w_n>0$ has at least $m+1$ primes among its shifts. *Why:* the pigeonhole step that turns a good average into a prime pattern.

## Leaves the reader with
- Terms: sieve weights, level of distribution, parity problem, admissible tuple, Type I and II sums, bilinear form, almost prime.
- Results: Selberg sieve minimum; Brun-Titchmarsh; the Maynard-Tao theorem that for each $m$ some bounded interval contains $m$ primes infinitely often; Zhang's $7\times10^7$; large gaps exceed $\log x$ by an unbounded factor.

## Removal test
Without it, D-NTB readers cannot read any paper using sieve weights, level-of-distribution arguments or Type I and II estimates, including most work on primes in sparse sets.

## Builder notes
Use Soundararajan's survey, then Maynard's paper arXiv:1311.4600. The best unconditional gap bound is a Polymath8b figure (246, verified in the abstract of arXiv:1407.4897); check at build time for improvements. Pitfall: do not claim $\liminf(p_{n+1}-p_n)=2$; say that twin primes remain open.

---

---
id: R-NTB-03
title: 'The circle method and exponential sums'
kind: field
hours: 24
requires: [R-NTB-01, S22]
destinations: [D-NTB]
moves_used: [SPLIT, LOCALIZE, APPROXIMATE, BOUND, ENCODE]
cast: [circle, roots-of-unity, integers, harmonic-log]
sources: ['Vaughan, The Hardy-Littlewood Method, 2nd ed., Cambridge Tracts in Math. 125, 1997', 'Iwaniec and Kowalski, Analytic Number Theory, AMS Colloquium Publications 53, 2004, ch. 8 and 11', 'Davenport, Analytic Methods for Diophantine Equations and Diophantine Inequalities, 2nd ed., Cambridge 2005', 'Titchmarsh, The Theory of the Riemann Zeta-Function, 2nd ed., Oxford 1986, ch. 5', 'Wooley, The cubic case of the main conjecture in Vinogradov’s mean value theorem, arXiv:1401.3150', 'Bourgain, Demeter and Guth, arXiv:1512.01565']
---
# R-NTB-03 The circle method and exponential sums

## Purpose
The reader can set up the circle method for Waring's problem, bound exponential sums by Weyl differencing and van der Corput, state the Vinogradov mean value theorem with its decoupling proof, and read papers that use these on primes and Diophantine equations.

## Reader arrives knowing
- Fourier series on the circle (characters $e_n$) (T06.06).
- The oscillatory-integral and stationary-phase toolkit (S22).
- Zero-free regions and the Siegel-Walfisz theorem (R-NTB-01).
- Gauss sums and quadratic reciprocity (T10.01).

## Narrative arc
- Hook: to count solutions of $x_1^k+\dots+x_s^k=n$, write the count as an integral over the circle of $f(\alpha)^se(-n\alpha)$, $f(\alpha)=\sum e(\alpha x^k)$. The integral is large near rationals with small denominators and tiny elsewhere.
- Turn: the main term is a product of local densities, one per prime and one for the real place; its vanishing is exactly a local obstruction.
- Payoff: Vinogradov's mean value theorem, proven in 2015, and the three-primes theorem; the same toolkit that appears in the analytic theory of $L$-functions.

## Beats
1. [MOVE:ENCODE] Hardy-Littlewood: the number of representations as an integral over $\mathbb{R}/\mathbb{Z}$ of a product of exponential sums; major and minor arcs; the singular integral. Dirichlet's approximation theorem as the dividing line (L3).
2. [MOVE:SPLIT] The singular series is a product over primes of local densities; positivity from local solubility; Jacobi's formula for four squares reproduced by the method (L2).
3. [MOVE:BOUND] Quadratic Gauss sums exactly (L3); Weyl differencing and Weyl's inequality (L3 for squares, L2 for general $k$); Kloosterman sums and the Weil bound (statement, L2).
4. [MOVE:APPROXIMATE] van der Corput: Kusmin-Landau, the second-derivative test, the $A$ and $B$ processes and exponent pairs (L2); the Weyl bound $\zeta(1/2+it)\ll t^{1/6+\varepsilon}$ as the first non-convex estimate (L2 with the exponent pair).
5. [NEW] The Vinogradov mean value theorem: $J_{s,k}(X)=\int|\sum_{x\le X}e(\alpha_1x+\dots+\alpha_kx^k)|^{2s}d\alpha$ counts solutions to a system; the main conjecture $J_{s,k}\ll X^{s+\varepsilon}+X^{2s-k(k+1)/2+\varepsilon}$; efficient congruencing (Wooley) and decoupling (Bourgain-Demeter-Guth) (L1-L2 on the structure of the proof).
6. [NEW] Vinogradov's three primes theorem: major arcs by Siegel-Walfisz, minor arcs by Vaughan's identity; Helfgott's theorem for all odd $n>5$ (L1 for the status).
7. [NEW] Heath-Brown's delta method and Birch's theorem on forms in many variables; Hasse principle for diagonal forms (L1-L2).
8. [RETURN:circle] The circle again: inverse theorems say that a large exponential sum is near a rational, anticipating the Gowers inverse theorems of R-NTB-05.

## Problems
**P1** [discover · compute · tags: SPLIT, LOCALIZE] @beat-2 — The singular integral for $r_4(n)$ is $\pi^2n$. Compute the density at odd $p$ of solutions to $x^2+y^2+z^2+w^2\equiv n$ and show the product is $8/\pi^2$ for $n=1$; compare $r_4(1)=8$. *Why:* the singular series seen as a product of local factors.
**P2** [forge · prove · tags: BOUND] @beat-3 — For odd $q$ and $\gcd(a,q)=1$ prove $|\sum_{x\bmod q}e(ax^2/q)|^2=q$ for squarefree $q$ by squaring the sum. *Why:* the exact bound that Weyl's inequality approximates.
**P3** [forge · prove · tags: BOUND] @beat-3 — Carry out one Weyl differencing step for $\sum_{n\le N}e(\alpha n^2)$ and bound the resulting geometric sums when $|\alpha-a/q|\le q^{-2}$. *Why:* the engine of every minor arc estimate.
**P4** [forge · prove · tags: APPROXIMATE] @beat-4 — Prove the Kusmin-Landau inequality: if $f'$ is monotone and $\|f'(x)\|\ge\lambda>0$ then $\sum_{a<n\le b}e(f(n))\ll\lambda^{-1}$. *Why:* the first of the van der Corput tests.
**P5** [probe · explain · tags: LOCALIZE] @beat-2 — For sums of three squares show the singular series vanishes for $n=4^a(8b+7)$ and explain why the singular integral does not rescue it. *Why:* a local obstruction is the only way for the method's main term to vanish.
**P6** [wield · estimate · tags: BOUND] @beat-5 — Prove $J_{s,k}(X)\gg X^s+X^{2s-k(k+1)/2}$ by taking diagonal solutions and by Cauchy-Schwarz over the number of possible power sums. *Why:* the two terms of the main conjecture.
**P7** [probe · prove · tags: COMPUTE] @beat-1 — Show that 23 is not a sum of fewer than 9 positive cubes, and generalize to the lower bound $g(k)\ge2^k+\lfloor(3/2)^k\rfloor-2$. *Why:* an elementary lower bound for Waring's problem that the circle method must match.

## Leaves the reader with
- Terms: major arc, minor arc, singular series, singular integral, Weyl sum, exponent pair, Vinogradov mean value, delta method.
- Results: Weyl's inequality; van der Corput's tests; Weyl's $t^{1/6}$ bound; the Vinogradov mean value theorem (decoupling proof, statement); the three primes theorem.

## Removal test
Without it, D-NTB readers cannot read papers on equations in many variables, on prime patterns by exponential sums, or the subconvexity arguments in R-NTB-04.

## Builder notes
Follow Vaughan for beats 1 to 3 and 6 and Titchmarsh ch. 5 for beat 4. For beat 5 read the introductions of arXiv:1401.3150 and arXiv:1512.01565. The trunk's S22 supplies decoupling statements; do not reprove them. Pitfall: the exponent in Weyl's bound depends on $k$; keep the $k=2$ computation explicit.

---

---
id: R-NTB-04
title: 'Analytic theory of L-functions: subconvexity and moments'
kind: field
hours: 26
requires: [R-NTB-01, S22, T10.11]
destinations: [D-NTB]
moves_used: [ENCODE, SPLIT, SYMMETRIZE, BOUND, DUALIZE]
cast: [zeta, hyperbolic-plane, matrices-2x2, roots-of-unity]
sources: ['Iwaniec and Kowalski, Analytic Number Theory, AMS Colloquium Publications 53, 2004, ch. 5, 14, 15 and 16', 'Iwaniec, Topics in Classical Automorphic Forms, GSM 17, AMS 1997', 'Iwaniec, Spectral Methods of Automorphic Forms, 2nd ed., GSM 53, AMS 2002', 'Duke, Friedlander and Iwaniec, Bounds for automorphic L-functions, Invent. Math. 112 (1993) 1-8', 'Nelson, Bounds for standard L-functions, arXiv:2109.15230']
---
# R-NTB-04 Analytic theory of $L$-functions: subconvexity and moments

## Purpose
The reader can state and use the approximate functional equation, convexity and subconvexity, work with Petersson and Kuznetsov formulas, and place recent subconvexity results for $GL_n$ and moment conjectures on a map.

## Reader arrives knowing
- Dirichlet series, functional equations, Hecke operators and $q$-expansions of modular forms (T10.07, T10.11).
- The large sieve, the explicit formula and zero density (R-NTB-01).
- Exponential sums and Kloosterman sums (R-NTB-03).
- Real-variable harmonic analysis: stationary phase and oscillatory integrals (S22).

## Narrative arc
- Hook: at the center of its critical strip an $L$-function is believed to be small (Lindelof). What is easy to prove is a power too large, the convexity bound.
- Turn: shave the exponent by finding a family where the function is large only rarely: amplify the value you care about inside the family, then bound the family by a mean value theorem.
- Payoff: Burgess, Duke-Friedlander-Iwaniec, and a subconvexity theorem for standard $L$-functions of $GL_n$ in the $t$-aspect; and the random-matrix prediction for moments.

## Beats
1. [MOVE:ENCODE] Degree, conductor and analytic conductor; approximate functional equation; convexity bound by Phragmen-Lindelof (L3). The Selberg class (L1).
2. [MOVE:SPLIT] Spectral decomposition of $L^2(\Gamma\backslash\mathbb{H})$: Maass forms and Eisenstein series, Fourier-Whittaker expansions, Hecke eigenforms; Weyl's law (statement, L2).
3. [MOVE:SYMMETRIZE] Poincare series and the Petersson formula (L3); Kloosterman sums and the Weil bound; Kuznetsov formula (statement, L2); the spectral large sieve (statement).
4. [NEW] Rankin-Selberg convolutions by unfolding (L3); non-vanishing on $\operatorname{Re}s=1$ and Ramanujan on average; Deligne's bound as input from etale cohomology; the Kim-Sarnak exponent $7/64$ toward Ramanujan for Maass forms (L1).
5. [MOVE:BOUND] Subconvexity: Weyl for $\zeta$; Burgess for Dirichlet $L$-functions; the amplification method of Duke-Friedlander-Iwaniec (L2); Nelson's subconvexity for standard $L$-functions of $GL_n$ over $\mathbb{Q}$ in the $t$-aspect, and in the spectral aspect with uniform parameter growth (L1).
6. [NEW] Moments and non-vanishing: Lindelof on average, cubic moment of Conrey-Iwaniec (L1), random-matrix conjectures for moments (L1), Katz-Sarnak symmetry types for low-lying zeros (L1).
7. [MOVE:DUALIZE] The relation to the adelic setting of S15 and to Rankin-Selberg for $GL_n\times GL_m$ (statement); optional.

## Problems
**P1** [forge · prove · tags: BOUND, TRANSLATE] @beat-1 — From the functional equation and bounds on $\operatorname{Re}s=1+\varepsilon$ and $-\varepsilon$ derive $L(\tfrac12+it,\chi)\ll(q(1+|t|))^{1/4+\varepsilon}$ for primitive $\chi$ mod $q$. *Why:* the convexity bound, the baseline for every improvement.
**P2** [forge · prove · tags: DOUBLE-COUNT] @beat-4 — Unfold $\int_{\Gamma\backslash\mathbb{H}}|f|^2y^kE(z,s)\,d\mu$ for a cusp form $f$ of weight $k$ and obtain the Rankin-Selberg Dirichlet series $\sum|a(n)|^2n^{-s-k+1}$. *Why:* the standard unfolding, used throughout.
**P3** [wield · compute · tags: COMPUTE] @beat-3 — Compute the Kloosterman sum $S(1,1;5)=\sum_{x\bmod5}^*e((x+\bar x)/5)$ and compare with the Weil bound $d(5)\sqrt5$. *Why:* the arithmetic input of Petersson and Kuznetsov in a case small enough to do by hand.
**P4** [forge · prove · tags: BOUND] @beat-2 — For a cusp form $f$ of weight $k$ show $y^{k/2}|f(z)|$ is bounded on $\mathbb{H}$ and deduce Hecke's bound $a(n)\ll n^{k/2}$. *Why:* the trivial bound that Deligne's theorem improves.
**P5** [connect · explain · tags: TRANSLATE] @beat-1 — By modularity, $L(E,s)$ for $E=11a$ has a functional equation with conductor 11 and sign $+1$. Write the completed $L$-function and state what the sign says about the parity of the rank. *Why:* the bridge from R-NTA-02.
**P6** [wield · compute · tags: ENCODE, SPLIT] @beat-4 — Using multiplicativity and $\tau(p^2)=\tau(p)^2-p^{11}$ compute $\tau(4)$ and $\tau(6)$ from $\tau(2)=-24$, $\tau(3)=252$. *Why:* the Euler product of $L(s,\Delta)$ in use.

## Leaves the reader with
- Terms: analytic conductor, convexity bound, subconvexity, Maass form, Petersson formula, Kuznetsov formula, amplification, spectral large sieve, low-lying zeros.
- Results: convexity from Phragmen-Lindelof; Petersson formula; Rankin-Selberg unfolding; Burgess and DFI as statements; the shape of Nelson's theorem (arXiv:2109.15230).

## Removal test
Without it, readers cannot follow papers on subconvexity, moments or equidistribution of automorphic objects, which make up a large part of recent analytic number theory.

## Builder notes
Iwaniec-Kowalski is the main source; use Iwaniec's two books for the spectral material. S15 is optional here. Pitfall: normalizations of $a(n)$ differ (weight-normalized or arithmetic); fix one.

---

---
id: R-NTB-05
title: 'Multiplicative functions, Diophantine approximation and transcendence'
kind: field
hours: 24
requires: [R-NTB-01, R-NTB-02, S32, S22]
destinations: [D-NTB]
moves_used: [BOUND, TRANSLATE, RANDOMIZE, APPROXIMATE, SPLIT]
cast: [maps-of-circle, cantor-set, zeta, integers]
sources: ['Tenenbaum, Introduction to Analytic and Probabilistic Number Theory, 3rd ed., GSM 163, AMS 2015', 'Harman, Metric Number Theory, Oxford 1998', 'Baker, Transcendental Number Theory, Cambridge 1975', 'Matomaki and Radziwill, Multiplicative functions in short intervals, arXiv:1501.04585', 'Tao, Equivalence of the logarithmically averaged Chowla and Sarnak conjectures, arXiv:1605.04628; The Erdos discrepancy problem, arXiv:1509.05363', 'Koukoulopoulos and Maynard, On the Duffin-Schaeffer conjecture, arXiv:1907.04593', 'Green and Sawhney, Primes of the form p^2+nq^2, arXiv:2410.04189']
---
# R-NTB-05 Multiplicative functions, Diophantine approximation and transcendence

## Purpose
The reader meets the mean value theory of multiplicative functions, the Chowla and Sarnak conjectures and what is known, the metric theory of Diophantine approximation, and transcendence methods. It reaches several recent landmarks that the earlier rungs do not.

## Reader arrives knowing
- Zero-free regions, large sieve and Bombieri-Vinogradov (R-NTB-01); sieve weights and Type I and II sums (R-NTB-02).
- Additive combinatorics basics: Fourier analysis on $\mathbb{Z}/N$, sumsets, Gowers norms as statements (S32).
- Maximal functions, Littlewood-Paley and singular integrals as tools (S22).
- Continued fractions, Liouville numbers, Dirichlet's approximation theorem (T10.01).

## Narrative arc
- Hook: the Liouville function $\lambda(n)=(-1)^{\Omega(n)}$ should look like a random sign. Chowla predicts that $\lambda(n)\lambda(n+1)$ averages to zero. Nobody has proved it, but there are proofs about averages over almost all short intervals and over logarithmic averages.
- Turn: a multiplicative function either correlates with a character times a power $n^{it}$ ("pretends") or has mean zero; the same dichotomy governs primes and Diophantine questions.
- Payoff: Matomaki-Radziwill, Tao on the Erdos discrepancy problem, the Duffin-Schaeffer theorem, and the result that primes $p^2+nq^2$ are infinite in number.

## Beats
1. [MOVE:BOUND] Mean values of multiplicative functions $|f|\le1$; Turan-Kubilius by a second-moment computation (L3); Erdos-Wintner (L2); Halasz-Delange (statement) and the distance $\mathbb{D}(f,g;x)^2=\sum_{p\le x}(1-\operatorname{Re}f(p)\bar g(p))/p$; pretentious multiplicative functions (L2).
2. [NEW] Short intervals: Matomaki-Radziwill, averages of multiplicative functions over $[x,x+h]$ for almost all $x$ with $h\to\infty$ slowly; the proof idea via large values of Dirichlet polynomials (L1).
3. [MOVE:TRANSLATE] Chowla and Sarnak conjectures, Tao's equivalence for logarithmic averages, entropy decrement, and the Erdos discrepancy theorem (L1 on proofs, L2 on statements).
4. [MOVE:SPLIT] Fourier uniformity and Gowers norms: $\|f\|_{U^2}^4=\sum_\xi|\hat f(\xi)|^4$ (L3); the inverse theorem of Green-Tao-Ziegler as a statement (L1); primes in arithmetic progressions and transference (statement); Green-Sawhney (L1).
5. [MOVE:RANDOMIZE] Metric Diophantine approximation: Borel-Cantelli, Khintchine's theorem, the Duffin-Schaeffer conjecture and the Koukoulopoulos-Maynard theorem (L2 on statement, L1 on proof); Jarnik-Besicovitch and Hausdorff dimension (L2).
6. [NEW] Dynamics enters: badly approximable numbers, the Littlewood conjecture and flows on $SL_2(\mathbb{R})/SL_2(\mathbb{Z})$ (L1; S31 is the optional prerequisite).
7. [MOVE:APPROXIMATE] Transcendence: Liouville, Hermite-Lindemann, Gelfond-Schneider (L2); Baker's theorem on linear forms in logarithms and its effective consequences for Diophantine equations (L2 on statements); Roth and the Schmidt subspace theorem (L1).
8. [RETURN:irrational] The irrationality of $\zeta(3)$ (Apery) and what the methods share with Roth and Baker (L1).

## Problems
**P1** [forge · prove · tags: BOUND, DOUBLE-COUNT] @beat-1 — Prove the Turan-Kubilius inequality $\sum_{n\le x}(\omega(n)-\log\log x)^2\ll x\log\log x$ by expanding the square over primes. *Why:* the first probabilistic statement about prime factors.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Compute the mean value $\prod_p(1-1/p)\bigl(1+\sum_kf(p^k)p^{-k}\bigr)$ for $f=\mu^2$ and for the function that is $1$ except $f(2^k)=0$ for $k\ge1$. *Why:* what the answer is when the function pretends to be 1.
**P3** [forge · prove · tags: RANDOMIZE] @beat-5 — If $\sum\psi(q)<\infty$, prove by Borel-Cantelli that almost every $\alpha$ has only finitely many $q$ with $\|q\alpha\|<\psi(q)$. *Why:* the convergence half of Khintchine.
**P4** [forge · prove · tags: RANDOMIZE] @beat-5 — Show the set of $\alpha\in[0,1)$ with $|\alpha-a/q|<\psi(q)/q$ for some reduced $a/q$ has measure at most $2\varphi(q)\psi(q)/q$. For monotone $\psi$ show $\sum\psi(q)\varphi(q)/q$ and $\sum\psi(q)$ diverge together. *Why:* the correction that makes the Duffin-Schaeffer conjecture the right statement.
**P5** [wield · prove · tags: APPROXIMATE] @beat-7 — Assume $|x\log2-y\log3|>\max(x,y)^{-C}$ for $\max(x,y)\ge2$. Deduce $|2^x-3^y|\gg2^x/x^{C'}$ and explain why $2^x-3^y=n$ has finitely many solutions. *Why:* how Baker's theorem yields effective finiteness.
**P6** [probe · critique · tags: RANDOMIZE] @beat-3 — A student says Chowla's conjecture implies the twin prime conjecture because $\lambda(n)\lambda(n+2)$ averages to zero. Find the gap. *Why:* the parity problem again; sign correlations are not prime correlations.
**P7** [forge · prove · tags: SPLIT, DUALIZE] @beat-4 — For $f\colon\mathbb{Z}/N\to\mathbb{C}$ prove $\|f\|_{U^2}^4=\sum_\xi|\hat f(\xi)|^4$ and deduce that $U^2$-uniform functions have small Fourier coefficients. *Why:* the level at which Gowers norms are Fourier analysis.

## Leaves the reader with
- Terms: pretentious function, distance $\mathbb{D}$, Chowla and Sarnak conjectures, Gowers norm, Khintchine, Duffin-Schaeffer, Hausdorff dimension of a limit set, linear form in logarithms.
- Results: Turan-Kubilius; Khintchine (monotone case) and Duffin-Schaeffer as a theorem; Matomaki-Radziwill as a statement; Baker's theorem as a statement and the finiteness it yields.

## Removal test
Without it, D-NTB readers cannot read papers on multiplicative function correlations, metric Diophantine approximation or transcendence, a third of the field's recent landmarks.

## Builder notes
Use Tenenbaum for beat 1 and Harman for beat 5. The papers in beats 2 to 5 have long proofs; the unit teaches statements and one key lemma each. S31 is optional for beat 6. Pitfall: logarithmic and ordinary averages are different hypotheses; keep them apart.
