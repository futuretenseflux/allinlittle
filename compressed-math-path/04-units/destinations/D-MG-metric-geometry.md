---
id: D-MG
title: 'Metric geometry'
arxiv: math.MG
msc: ['52', '51', '53C23']
ladder: [S34, S21, R-MG-01, R-MG-02, R-MG-03, R-MG-04, F1, F2]
optional: [S19]
hours: 170
as_of: '2026-12'
---
# D-MG Metric geometry

## Scope
Metric geometry studies shape through distance, volume and convexity, with as little else as possible. It has two faces. The discrete and convex face asks about balls, polytopes and lattices: how densely can spheres be packed, which shapes tile the plane and how, how large is a slice of a convex body, how many distinct distances must $n$ points determine. The synthetic face asks how much of Riemannian geometry survives when only a distance (and perhaps a measure) is left: curvature bounds by comparison, limits of manifolds, calculus on metric spaces, spaces built from bracket-generating directions, and the embedding of finite metric spaces in Hilbert space.

Neighbors: D-DG (Riemannian geometry and Ricci limits), D-FA (Banach space geometry, the source of asymptotic geometric analysis), D-CO (discrete geometry and extremal problems), D-GR (geometric group theory), D-CA (Kakeya and fractal geometry), D-CS (embeddings and approximation algorithms), D-ML and D-PR (concentration).

## The ladder
Trunk units a reader must have, if the trunk was skipped: T09.13 (convexity), T11.05 (Brunn-Minkowski, polytopes, incidences), T08.07 (curvature), T06.08 (Hausdorff measure), T06.09 (limit laws), T09.01 (Banach spaces), T06.07 (Fourier transform) and T10.11 (modular forms), the last two for the sphere-packing part of R-MG-02.

- S34 Optimal transport and metric measure spaces (20 h): Wasserstein spaces, functional inequalities, Gromov-Hausdorff convergence; the base of both faces.
- S21 Geometric measure theory (20 h): Hausdorff measure, rectifiability, perimeter, the isoperimetric inequality in full.
- R-MG-01 Convex geometry and asymptotic geometric analysis (22 h): mixed volumes, concentration, Dvoretzky, log-concave measures, slicing and KLS.
- R-MG-02 Discrete geometry (22 h): packing and the LP bound, tilings, incidences and the polynomial method, rigidity.
- R-MG-03 Metric spaces with curvature bounds and analysis on metric spaces (22 h): CAT and Alexandrov spaces, CD and RCD, Sobolev calculus.
- R-MG-04 Sub-Riemannian geometry and metric embeddings (20 h): Heisenberg and Carnot groups, Bourgain, expanders, non-embedding.
- F1 Frontier map (20 h) and F2 Apprenticeship (40 h or more).

Optional: S19 (geometric group theory: quasi-isometry, hyperbolic groups, CAT(0) cube complexes), recommended before R-MG-04 beat 7 and for the group-theoretic side of curvature.

## Frontier seed
All identifiers below were opened on arXiv in December 2026 unless marked.

### Landmark results
- Sphere packing in dimensions 8 and 24: Viazovska, 2016, arXiv:1603.04246; Cohn, Kumar, Miller, Radchenko, Viazovska, arXiv:1603.06518. Later work on upper bounds: Cohn, de Laat, Salmon, Three-point bounds for sphere packing, 2022, arXiv:2206.15373 [only title opened].
- New lower bounds for packing density in high dimension: Campos, Jenssen, Michelen, Sahasrabudhe, 2023, arXiv:2312.10026; Klartag, lattice packing of density at least $c\,n^2 2^{-n}$ by a stochastically evolving ellipsoid, 2025, arXiv:2504.05042.
- Bourgain's slicing problem resolved: every volume-one convex body in $\mathbb R^n$ has a hyperplane section of area at least a universal constant. Guan, 2024, arXiv:2412.09075 (a bound at the heart of the proof); Klartag and Lehec, 2024, arXiv:2412.15044. Preceding: Chen, almost constant KLS lower bound, 2020, arXiv:2011.13661; Klartag, logarithmic bounds for isoperimetry and slices, 2023, arXiv:2303.14938.
- The aperiodic monotile ("hat" tile): Smith, Myers, Kaplan, Goodman-Strauss, 2023, arXiv:2303.10798.
- Formal proof of the Kepler conjecture: Hales and 21 coauthors, 2015, arXiv:1501.02155.
- Erdos distinct distances: at least $\Omega(n/\log n)$ distances for $n$ points in the plane. Guth and Katz, 2010, arXiv:1011.4105.
- Kakeya sets in $\mathbb R^3$ have Hausdorff and Minkowski dimension 3. Wang and Zahl, 2025, arXiv:2502.17655; Hong Wang received a 2026 Fields Medal for her work on the Kakeya conjecture (Simons Foundation report on ICM 2026).
- Structure of nonsmooth spaces with lower Ricci bounds: Mondino and Naber, arXiv:1405.2222 (rectifiability and structure of $\mathrm{RCD}(K,N)$ spaces); Bruè and Semola, constancy of dimension, arXiv:1804.07128; Bruè, Pasqualetto, Semola, rectifiability via delta-splitting maps, 2020, arXiv:2001.07911.
- Equality cases of the Alexandrov-Fenchel inequality for polytopes: Shenfeld and van Handel, arXiv:2011.04059. Gaussian multi-bubble conjecture: Milman and Neeman, arXiv:1805.10961.
- Non-embedding of the Heisenberg group and sparsest cut: Cheeger, Kleiner, Naor, arXiv:0910.2026; Naor and Young, vertical versus horizontal perimeter, arXiv:1701.00620.

### Active programs and open problems
- The KLS (Kannan-Lovasz-Simonovits) conjecture: a dimension-free isoperimetric constant for log-concave measures; known up to a polylogarithmic factor. [state not re-checked after the arXiv papers above]
- Sphere packing density is known in dimensions 1, 2, 3, 8 and 24 only; kissing numbers are known in dimensions 1 to 4, 8 and 24 [from memory].
- The Hadwiger-Nelson problem (the chromatic number of the plane is at least 5 and at most 7) and the Erdos unit-distance conjecture [from memory].
- Equality in Alexandrov-Fenchel for general convex bodies; the Mahler conjecture on volume product.
- Structure of boundaries and singular sets of $\mathrm{RCD}(K,N)$ spaces; nonsmooth Ricci flow.
- Distortion of embeddings of Carnot groups into $L^1$ and $\ell^2$; Lipschitz extension problems.
- Higher-dimensional Kakeya and restriction problems, in the harmonic analysis destination.

### On-ramps
- Matousek, Lectures on Discrete Geometry (Springer GTM 212); Pach and Agarwal, Combinatorial Geometry (Wiley 1995).
- Schneider, Convex Bodies: The Brunn-Minkowski Theory (Cambridge, 2nd ed.); Artstein-Avidan, Giannopoulos, Milman, Asymptotic Geometric Analysis I (AMS 2015).
- Cohn, A conceptual breakthrough in sphere packing, Notices of the AMS 64 (2017).
- Burago, Burago, Ivanov, A Course in Metric Geometry (AMS 2001); Bridson and Haefliger; Gigli and Pasqualetto, Lectures on Nonsmooth Differential Geometry (Springer 2020).
- Agrachev, Barilari, Boscain, A Comprehensive Introduction to Sub-Riemannian Geometry (Cambridge 2020); Naor, An introduction to the Ribe program, Jpn. J. Math. 7 (2012).
- Guth, Polynomial Methods in Combinatorics (AMS 2016).

### Where the field talks
arXiv math.MG (cross-lists math.FA, math.DG, math.CO, math.CA). Journals: Discrete and Computational Geometry, Geometric and Functional Analysis, Inventiones, Annals, Journal of Functional Analysis, Advances in Mathematics, Israel Journal of Mathematics. Meetings: the Symposium on Computational Geometry, the Oberwolfach workshops on convex geometry and on metric geometry, the seminar series "Geometric Aspects of Functional Analysis" (Springer Lecture Notes). Problem lists: Brass, Moser and Pach, Research Problems in Discrete Geometry [from memory].

## F1 Frontier map: instructions for this field
Search the arXiv math.MG listing for the last 24 months, with cross-lists in math.FA, math.DG and math.CO; the ICM 2026 sections on geometry and on combinatorics; Bourbaki talks on sphere packing, slicing, RCD spaces. Select six to ten threads from: sphere packing and kissing (including computer-assisted search); slicing, KLS and stochastic localization; Alexandrov-Fenchel and mixed volumes; aperiodic tilings; incidence and distance problems; RCD and Alexandrov spaces; analysis on metric spaces; Carnot groups and embeddings. For each: question, best known results, defining papers, technique, what is open. Re-verify all of the seed, especially the status of KLS and the dimensions in which packing problems are solved; check for corrections to computer-assisted results.

## F2 Apprenticeship: candidate papers and starter questions
Papers:
- Viazovska, arXiv:1603.04246: reproduce the Cohn-Elkies reduction and the construction of the magic function's eigenfunctions, checking numerically in dimension 8.
- Klartag, arXiv:2504.05042: reproduce the main lemma on a random lattice and the ellipsoid evolution in a toy setting.
- Klartag and Lehec, arXiv:2412.15044, reading Guan's bound as a black box: reproduce the reduction to a statement about covariance.
- Bourgain, On Lipschitz embedding of finite metric spaces in Hilbert space, Israel J. Math. 52 (1985): reproduce and test the construction on small graphs.
- Cohn and Elkies, New upper bounds on sphere packings I, Annals of Mathematics 157 (2003): reproduce the numerics.

Starter exercises (status unchecked unless stated; search before claiming novelty):
1. Compute the slicing constant for explicit bodies (simplex, cross-polytope, $\ell^p$ balls) and compare with the bound (probably known).
2. Find the best Cohn-Elkies function in dimension 2 by a linear program and compare with the hexagonal packing (known to be sharp in principle).
3. Compute the Gromov-Hausdorff distance between small finite metric spaces by computer; characterize when it is attained (probably known in part).
4. Compute the distortion of embedding small graphs into $\ell^1$ by linear programming and compare with $\ell^2$.
5. Test whether specific cube complexes or tree-graded spaces are CAT(0) or satisfy RCD conditions.

## Honest notes
- Not reached in 170 hours: the proofs of Viazovska's theorem (in full), the slicing resolution, the structure theory of RCD spaces, Guth-Katz in full, the hat tile's proof (computer assisted), and the Hales proof. The reader reaches statements, architectures and the key lemmas.
- The skeleton lists convex geometry, discrete geometry, curvature-bounded spaces and sub-Riemannian geometry with embeddings; this ladder keeps those four, lets R-MG-03 revisit Gromov-Hausdorff convergence with proofs (S34 introduces it, so the builder should keep that beat short if S34 is thorough), and adds Fourier analysis and modular forms as prerequisites to the discrete geometry rung.
- Not verified: dates and statuses of the open problems marked from memory; the Cohn-de Laat-Salmon abstract; whether the slicing papers have been refereed or revised; the status of KLS.
- Metric geometry is wide; this ladder is weakest on metric geometry of groups (see S19 and D-GR), on computational geometry, and on Lipschitz analysis in Banach spaces (see D-FA).
