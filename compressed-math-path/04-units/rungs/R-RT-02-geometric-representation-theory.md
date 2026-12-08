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
