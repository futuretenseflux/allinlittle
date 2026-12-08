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
