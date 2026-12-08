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
