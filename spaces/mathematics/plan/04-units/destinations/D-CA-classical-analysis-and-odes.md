---
id: D-CA
title: 'Classical analysis and ODEs'
arxiv: math.CA
msc: ['26', '33', '34', '42']
ladder: [S22, R-CA-01, R-CA-02, S21, R-CA-03, R-CA-04, R-CA-05, F1, F2]
optional: [S26]
hours: 210
as_of: '2026-12'
---
# D-CA Classical analysis and ODEs

## Scope
The arXiv category math.CA is a meeting place for two kinds of work. One is harmonic analysis in the real-variable tradition: Fourier transforms and their restriction to curved sets, maximal functions, singular integrals, weighted inequalities, and the geometry of lines and tubes (the Kakeya problem), together with the study of fractal sets under projection. The other is the classical theory of functions and equations: special functions, orthogonal polynomials, ordinary differential equations in real and complex domains, asymptotics, and Riemann-Hilbert methods. The two halves are connected by Fourier analysis and by shared habits of estimation, and they are served by a single toolbox of explicit calculation.

Neighbors: D-AP (the harmonic analysis in PDE), D-NTB (exponential sums and circle method), D-MG (geometry of sets and convexity), D-CV (complex-variable methods), D-DS (ODE and dynamics), D-SP and D-MP (orthogonal polynomials, random matrices, integrable systems), D-FA (function spaces).

## The ladder
The reader should have T06.06 and T06.07 (Fourier series and transform), T06.08 (differentiation and Hausdorff measure), T07.04 to T07.06 (residues, entire functions, continuation) and T09.14 (asymptotics) from the trunk.

1. **S22 Harmonic analysis: the real-variable toolkit** (24 h). Maximal functions, Calderón-Zygmund theory, interpolation, Littlewood-Paley, oscillatory integrals, first look at restriction and Kakeya.
2. **R-CA-01 Weights, sparse domination and time-frequency analysis** (20 h). Muckenhoupt weights, the $A_2$ theorem by sparse domination, Carleson's theorem by wave packets.
3. **R-CA-02 Restriction, Kakeya and decoupling** (22 h). The polynomial method, decoupling, and the Kakeya and restriction problems up to 2025.
4. **S21 Geometric measure theory** (20 h; light reading allowed for the first beats). Hausdorff dimension, covering theorems, rectifiable sets.
5. **R-CA-03 Fractal geometry: projections, distance sets and Furstenberg sets** (20 h).
6. **R-CA-04 Differential equations in the complex domain and special functions** (20 h).
7. **R-CA-05 Orthogonal polynomials, Riemann-Hilbert problems and asymptotics** (20 h).
8. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

The ladder has two arms (R-CA-01 to 03 on harmonic analysis and fractals; R-CA-04 and 05 on special functions) that can be read in either order after S22. A reader interested only in the classical side may skip S21, R-CA-01, R-CA-02 and R-CA-03 and read S22 lightly. Optional: S26 (spectral theory and microlocal analysis), for Jacobi operators and scattering. Total about 210 hours.

## Frontier seed
Dated December 2026. Every item was checked against its arXiv abstract page unless marked.

### Landmark results
- **Kakeya set conjecture in three dimensions.** Wang and Zahl proved that every Kakeya set in $\mathbb R^3$ has Minkowski and Hausdorff dimension 3, via a volume estimate for unions of tubes that do not cluster in convex sets (arXiv:2502.17655, February 2025). Hong Wang received the 2026 Fields Medal, cited for harmonic analysis and geometric measure theory, including this result (Simons Foundation announcement, 23 July 2026). The problem remains open in dimension four and above.
- **Furstenberg set conjecture in the plane.** Ren and Wang proved the lower bound for the Hausdorff dimension of $(s,t)$ Furstenberg sets, and drew consequences for discretized sum-product and an orthogonal-projection question of Oberlin (arXiv:2308.08819). It builds on the first improvement over Wolff by Orponen and Shmerkin (arXiv:2106.03338).
- **Decoupling.** Bourgain and Demeter proved the $\ell^2$ decoupling conjecture for hypersurfaces with positive curvature and for the cone, with consequences for Strichartz estimates on tori and discrete restriction (arXiv:1403.5335).
- **Restriction via polynomial partitioning and beyond.** Guth proved the restriction estimate for the paraboloid in $\mathbb R^3$ for $p>3.25$ (arXiv:1407.1916). Wang and Wu obtained $p>22/7$ in $\mathbb R^3$ using decoupling and a two-ends Furstenberg inequality, which also gives Wolff's $5/2$ hairbrush bound for Kakeya sets (arXiv:2411.08871).
- **Falconer distance problem in the plane.** Guth, Iosevich, Ou and Wang: a planar compact set of dimension above $5/4$ has a distance set of positive measure (arXiv:1808.09346).
- **Furstenberg's intersection conjecture.** Shmerkin proved it by extending Hochman's entropy methods to $L^q$ norms (arXiv:1609.07802).
- **The $A_2$ theorem and sparse domination.** Hytönen proved the sharp linear dependence on $[w]_{A_2}$ for general Calderón-Zygmund operators (arXiv:1007.4330); Lerner gave a simpler proof (arXiv:1202.2824); Lacey's elementary proof introduced the sparse domination method (arXiv:1501.05818).
- **Painlevé functions and conformal blocks.** Gamayun, Iorgov and Lisovyy expressed the generic Painlevé VI tau function as a four-point correlator of a $c=1$ conformal field theory (arXiv:1207.0787).

### Active programs and open problems
- Kakeya and restriction conjectures in dimension four and above (restriction is known to imply Kakeya).
- The Falconer distance conjecture (threshold $d/2$) and the sharp Furstenberg set problem in higher dimensions.
- Sharp decoupling for further surfaces (hyperbolic paraboloid, finite-type curves), and applications to exponential sums.
- Weighted theory for operators outside the Calderón-Zygmund class (two-weight problems, bilinear and multilinear operators, higher-dimensional analogues of Carleson).
- Connection problems and tau-function expansions for Painlevé equations; Riemann-Hilbert asymptotics in non-generic cases.
- Orthogonal polynomials on the unit circle, Szegő-type theorems, and universality at singular points.

### On-ramps
- Demeter, *Fourier Restriction, Decoupling and Applications*, Cambridge University Press, 2020 [from memory].
- Guth, *Polynomial Methods in Combinatorics*, AMS University Lecture Series 64, 2016 [from memory].
- Mattila, *Fourier Analysis and Hausdorff Dimension*, Cambridge University Press, 2015 [from memory].
- Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Expositiones Mathematicae 37 (2019) [from memory].
- Muscalu and Schlag, *Classical and Multilinear Harmonic Analysis*, vols. I and II, Cambridge University Press, 2013 [from memory].
- Deift, *Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach*, Courant Lecture Notes 3, 2000 [from memory].
- Iwasaki, Kimura, Shimomura and Yoshida, *From Gauss to Painlevé*, Vieweg, 1991 [from memory]; NIST Digital Library of Mathematical Functions (dlmf.nist.gov).

### Where the field talks
arXiv math.CA (with cross-lists to math.AP, math.MG, math.NT, math.CO); journals Analysis & PDE, Duke, Inventiones, Annals, GAFA, Revista Matemática Iberoamericana, Journal of Functional Analysis, Constructive Approximation; Oberwolfach harmonic analysis workshops; ICM 2026 proceedings (analysis sections); research-institute programs on harmonic analysis and on integrable systems.

## F1 Frontier map: instructions for this field
Search the arXiv math.CA listing for 24 months, with cross-lists to math.AP, math.MG, math.NT, math.CO and math.DS; the ICM 2026 harmonic analysis talks and the Fields citation for Hong Wang; recent Bourbaki exposés. Cover: (1) Kakeya, restriction and decoupling after Wang-Zahl (follow-ups in dimension four and above, sticky and multi-scale methods); (2) Furstenberg sets, projections, distance sets and the sum-product connection; (3) sparse and weighted theory and time-frequency analysis (bilinear and multilinear Carleson-type operators); (4) decoupling in number theory and PDE; (5) special functions and orthogonal polynomials: Painlevé equations, tau functions, Riemann-Hilbert asymptotics and their links to random matrices and conformal field theory; (6) ODE and dynamics questions the reader chooses. For each thread give question, state of the art, defining papers, technique, what is open. Check that Wang-Zahl has been refereed or corrected; confirm the exact statements in Ren-Wang and Wang-Wu. Tie every technique to a rung.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (check at build time):
- Lacey, arXiv:1501.05818, short and self-contained: reproduce the sparse domination and the $A_2$ bound for martingale transforms.
- Orponen and Shmerkin, arXiv:2106.03338: reproduce the discretized incidence bound and the high-low method on a toy case.
- Guth, arXiv:1407.1916 (long): reproduce the partitioning step on a model incidence problem, and the cell/wall dichotomy.
- Shmerkin, arXiv:1609.07802 only the first sections: reproduce the $L^q$-dimension formula for a simple self-similar measure.
- Gamayun, Iorgov and Lisovyy, arXiv:1207.0787 for readers on the special-function arm: reproduce the first terms of the tau-function expansion for a degenerate (Picard or algebraic) case.

Starter exercises (search before presenting any as open):
1. Compute numerically the union volume of $\delta$-tubes for an explicit Besicovitch construction and compare with $\delta^{n-1}\cdot\#\text{tubes}$ and with the Kakeya maximal function bound.
2. Using the planar Furstenberg bound, derive a lower bound for dimension of a set containing $s$-dimensional pieces of lines in a $t$-dimensional family in a specific case, and compare with the trivial bounds.
3. Find a sparse family dominating a given explicit operator (a dyadic Haar shift) and compute the sparse form on indicator functions.
4. Compute numerically the zeros of Hermite polynomials and check the rescaled density against the semicircle, then the first correction at the edge (Airy scale).
5. Examine the monodromy group of a specific hypergeometric equation and identify when it is finite (Schwarz's list).

## Honest notes
- The ladder reaches the statements, tools and architecture of the recent harmonic-analysis breakthroughs; it does not give complete proofs of Wang-Zahl (a long argument built on many pieces), of Bourgain-Demeter in full, or of Ren-Wang. The special-function arm reaches Painlevé equations at the level of statements.
- The skeleton's five topics were kept, with the ODE-in-complex-domain topic and the Riemann-Hilbert topic made two rungs, so the ladder has two arms. The topic "singular integrals II, weights and time-frequency analysis" gained a proof of sparse domination; harmonic analysis on groups is not covered.
- Unverified or from memory: the formula of the Furstenberg bound (stated in R-CA-03 from memory), the independent proof of Furstenberg's intersection conjecture by Wu (no identifier), the publication status of Wang-Zahl and Wang-Wu, and all book citations marked from memory. Preprints seen in search but not opened (for instance a 2025 paper on restriction and Kakeya maximal estimates in $\mathbb R^4$) are left out.
- Fourier analysis on groups, approximation theory, inequalities and real analysis of functions of one variable (also math.CA topics) are only touched.
