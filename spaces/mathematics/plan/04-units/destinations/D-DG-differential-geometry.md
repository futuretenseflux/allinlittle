---
id: D-DG
title: 'Differential geometry'
arxiv: math.DG
msc: ['53', '58']
ladder: [S07, S20, S06, R-DG-01, R-DG-02, R-DG-03, F1, F2]
optional: [S08, S21, S34, S09, S18]
hours: 200
as_of: '2026-12'
---
# D-DG Differential geometry

## Scope
Differential geometry studies the shape of smooth spaces through curvature and the equations that curvature satisfies. The reader leaves the trunk knowing geodesics, curvature, bundles and connections (T08.06 to T08.08). Research in the field takes four main directions.
- **Metric geometry of Riemannian manifolds**: which curvature bounds control topology, and what limits of manifolds look like.
- **Geometric flows**: Ricci flow and mean curvature flow, which deform a metric or a surface toward a nicer one and must be continued through singularities.
- **Minimal submanifolds and scalar curvature**: area-minimizing and min-max surfaces, and the way positive scalar curvature restricts topology and underlies the positive mass theorem and the study of black holes.
- **Special metrics and gauge theory**: Einstein and Kahler-Einstein metrics, special holonomy ($G_2$, Calabi-Yau), Yang-Mills connections, tied to algebraic geometry through K-stability.

The ladder follows the first three directions in depth. The fourth is reached through the optional Kahler rung S08 and is only met at F1 level; see the Honest notes. Neighbors: D-AP (the partial differential equations behind every flow), D-GT (geometrization, gauge theory in dimension four), D-SG (Kahler and symplectic geometry), D-MG (metric spaces with curvature bounds), D-MP (general relativity, string geometry), D-AG (K-stability).

## The ladder
Trunk units the reader needs if some were skipped: T08.01 to T08.08 (manifolds, forms, Lie groups, Riemannian metrics, curvature, bundles and Hodge theory), T09.05 and T09.07 and T09.08 (Laplace, Sobolev spaces, regularity), T07.12 (cohomology and duality).

1. **S07 Elliptic operators on manifolds and Hodge theory** (22 h). Fredholm theory and regularity on compact manifolds; needed by every analytic argument below.
2. **S20 Geometric analysis toolkit** (22 h). Maximum principles, Bishop-Gromov, minimal surfaces, first look at flows. The common toolbox of the three field rungs.
3. **S06 Characteristic classes and K-theory** (22 h). Index theorem and the topological input for scalar curvature obstructions.
4. **R-DG-01 Riemannian geometry II: comparison, convergence and collapse** (22 h). Toponogov, Gromov-Hausdorff, Cheeger-Gromov compactness, Cheeger-Colding. The language of limits.
5. **R-DG-02 Ricci flow and its singularities** (24 h). Hamilton, Perelman, singularity models, and the shape of Bamler's theory.
6. **R-DG-03 Minimal hypersurfaces, min-max and scalar curvature** (22 h). Schoen-Yau descent, positive mass, min-max, Allen-Cahn.
7. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: S08 Kahler geometry (for Kahler-Einstein, Calabi-Yau, special holonomy); S21 geometric measure theory (to make the regularity statements in R-DG-03 rigorous); S34 optimal transport and Ricci curvature bounds without smoothness; S09 and S18 for symmetric spaces, three-manifolds and geometrization.

## Frontier seed
All identifiers below were opened on the arXiv API in December 2026 (title, authors and year checked) unless marked.

### Landmark results
1. **Willmore conjecture** (Marques and Neves, 2012, Annals 2014). Among embedded tori in $\mathbb R^3$ the Willmore energy is minimized by the Clifford torus, proved by min-max over a family of surfaces. arXiv:1202.6036.
2. **Many minimal hypersurfaces** (Irie, Marques, Neves, 2017; Song, 2018). For generic metrics on closed manifolds of dimension 3 to 7, minimal hypersurfaces are dense; Song then proved every closed manifold of those dimensions contains infinitely many (Yau's conjecture). arXiv:1710.10752, arXiv:1806.08816.
3. **Kahler-Einstein metrics on Fano manifolds** (Chen, Donaldson, Sun, 2012 to 2013). K-stability implies existence of a Kahler-Einstein metric on a Fano manifold; the proof studies metrics with cone singularities along a divisor. arXiv:1211.4566, arXiv:1212.4714, arXiv:1302.0282. Algebraic completion of the moduli picture: Liu, Xu, Zhuang, arXiv:2102.09405 (this description of its content is from memory; the abstract was not re-read).
4. **Ricci flow and spaces of metrics** (Bamler and Kleiner, 2017 and 2019). The generalized Smale conjecture for three-manifolds of constant positive curvature, and contractibility results for spaces of metrics of positive scalar curvature on three-manifolds. arXiv:1712.06197, arXiv:1909.08710. Bamler's own structure theory of non-collapsed limits, arXiv:2009.03243, and entropy and heat-kernel bounds, arXiv:2008.07093.
5. **Stable minimal hypersurfaces in $\mathbb R^4$** (Chodosh and Li, 2021). A complete two-sided stable minimal hypersurface in $\mathbb R^4$ is flat. arXiv:2108.11462. Related: generalized soap bubbles and the topology of manifolds with positive scalar curvature, arXiv:2008.11888.
6. **Allen-Cahn and minimal surfaces in three-manifolds** (Chodosh and Mantoulidis, 2018). Index, multiplicity and curvature estimates for the limits of phase-transition solutions. arXiv:1803.02716.
7. **Stability of black holes** (Klainerman and Szeftel, 2021; Giorgi, Klainerman, Szeftel, 2022; Dafermos, Holzegel, Rodnianski, Taylor, 2021). Nonlinear stability of slowly rotating Kerr black holes and of the Schwarzschild family. arXiv:2104.11857, arXiv:2205.14808, arXiv:2104.08222.
8. **Multiplicity one for mean curvature flow of surfaces** (Bamler and Kleiner, 2023). arXiv:2312.02106.
9. **Complete $G_2$ manifolds** (Foscolo, Haskins, Nordstrom, 2017 and 2018). New complete noncompact $G_2$ metrics from asymptotically conical Calabi-Yau threefolds, and many cohomogeneity-one families. arXiv:1709.04904, arXiv:1805.02612.

### Active programs and open problems
- Ricci flow through singularities in dimensions above three; classification of ancient solutions; Ricci flow on four-manifolds.
- Existence of minimal hypersurfaces in higher dimension where singularities appear; the Weyl law and structure of the volume spectrum; Morse theory for the area functional.
- Scalar curvature: Gromov's programme (spectral and band-width inequalities, dihedral rigidity), the positive mass theorem and Penrose inequality in all dimensions, and the topology of the space of positive-scalar-curvature metrics.
- Mean curvature flow with surgery and generic singularities (Bamler-Kleiner multiplicity one is a step).
- The Kahler-Einstein and K-stability programme, the Yau-Tian-Donaldson correspondence for constant scalar curvature, and special holonomy: existence of compact $G_2$ and Spin(7) manifolds with new topology.
- Nonlinear stability of Kerr for the full subextremal range, and the cosmic censorship conjectures.
- The Hopf conjecture for $S^2\times S^2$ and the quarter-pinched problems: [unverified; not searched].

### On-ramps
- Petersen, *Riemannian Geometry*, 3rd ed., Springer GTM 171 (2016).
- Topping, *Lectures on the Ricci Flow*, LMS Lecture Note Series 325 (2006); Chow and Knopf, *The Ricci Flow: An Introduction*, AMS (2004); Kleiner and Lott, Notes on Perelman's papers, Geom. Topol. 12 (2008), arXiv:math/0605667.
- Colding and Minicozzi, *A Course in Minimal Surfaces*, AMS GSM 121 (2011); Gromov, Four Lectures on Scalar Curvature, arXiv:1908.10612.
- Lawson and Michelsohn, *Spin Geometry* (Princeton, 1989).

### Where the field talks
arXiv math.DG (with math.AP, math.MG cross-lists); journals: J. Differential Geom., Geom. Topol., Comm. Anal. Geom., Annals, Invent. Math.; the Current Developments in Mathematics and Bourbaki talks on Ricci flow and min-max; the Geometric Analysis and Surveys in Differential Geometry volumes; Gromov's lectures and Yau's problem list (Problem Section, Seminar on Differential Geometry) [not opened].

## F1 Frontier map: instructions for this field
Search the arXiv math.DG listing for the last 24 months and cross-lists from math.AP and math.MG. Threads to cover and verify: (1) Ricci flow beyond singularities and Bamler's theory; (2) mean curvature flow and generic singularities; (3) min-max and the volume spectrum, Allen-Cahn and Yau's conjecture; (4) scalar curvature (Gromov, Schoen-Yau, Chodosh-Li and successors) and positive mass; (5) K-stability, constant scalar curvature Kahler and Calabi-Yau metrics; (6) special holonomy; (7) general relativity (stability, censorship); (8) metric limits and Ricci curvature bounds (RCD). Check ICM 2026 proceedings and Bourbaki seminars. Check that each seed result still stands, and whether any landmark has been extended to higher dimensions.

## F2 Apprenticeship: candidate papers and starter questions
Papers (refresh at build time):
- Chodosh and Li, Stable minimal hypersurfaces in $\mathbb R^4$ (arXiv:2108.11462). Reproduce the key stability and volume-growth argument in one weighted setting.
- Chodosh and Mantoulidis (arXiv:1803.02716): reproduce the multiplicity estimates in the one-dimensional model.
- Bamler, Entropy and heat kernel bounds on a Ricci flow background (arXiv:2008.07093): reproduce the Gaussian bound on the round sphere flow.
- Marques and Neves (arXiv:1202.6036): reproduce the Hopf-fiber family and the width calculation.
Starter exercises:
1. Compute the Gromov-Hausdorff limits of Berger spheres, Heisenberg nilmanifolds and lens spaces with shrinking fibers, and state their local fundamental groups (known).
2. For Ricci flow on warped products $S^1\times_fS^2$, find explicit neckpinch profiles numerically and compare with the asymptotics in the literature (computation; probably known).
3. Classify stable minimal hypersurfaces in a warped product of $\mathbb R$ with a round sphere (possibly known; search first).
4. Test the conformal-Laplacian descent in the presence of boundary and find where the dimension bound enters (variation; status unknown).

## Honest notes
- Special holonomy, Yang-Mills theory in higher dimension and K-stability are not given a rung; the field's analytic core (S08 optional) is only a start. A reader targeting Kahler-Einstein metrics should take S08 and follow D-CV (R-CV-02) for complex Monge-Ampere. General relativity is covered only through the positive mass theorem; mathematical GR is a separate ladder under D-MP.
- Geometric measure theory (S21) is optional; without it the regularity statements are used as black boxes.
- Skeleton topics "minimal surfaces and mean curvature flow" and "scalar curvature and general relativity" were merged into one rung (R-DG-03) because three rungs were assigned; mean curvature flow itself is only at S20 and F1 level.
- The ladder is about 200 hours and reaches the introductions of current papers, not their proofs. Full proofs of Perelman's theorems, Cheeger-Colding theory, Almgren-Pitts theory and CDS are out of reach.
- Not verified: Yau's problem list, the Hopf conjecture status, ICM 2026 talks. Descriptions of papers other than their titles and authors come from memory, except where stated.
