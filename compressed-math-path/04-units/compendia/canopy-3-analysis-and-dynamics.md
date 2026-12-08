# canopy-3-analysis-and-dynamics: destinations and their field rungs

Reading copy; originals are in `04-units/destinations/` and `04-units/rungs/`.


---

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

---

---
id: R-CA-01
title: 'Weights, sparse domination and time-frequency analysis'
kind: field
hours: 20
requires: [S22]
destinations: [D-CA]
moves_used: [BOUND, DENSIFY, LOCALIZE, SPLIT, INDUCT, DUALIZE]
cast: [circle, monsters, delta-and-bump]
sources: ['Lerner and Nazarov, Intuitive dyadic calculus: the basics, Expositiones Mathematicae 37 (2019)', 'Hytonen, The sharp weighted bound for general Calderon-Zygmund operators, arXiv:1007.4330', 'Lerner, A simple proof of the A_2 conjecture, arXiv:1202.2824', 'Lacey, An elementary proof of the A_2 bound, arXiv:1501.05818', 'Lacey and Thiele, A proof of boundedness of the Carleson operator, Mathematical Research Letters 7 (2000)', 'Muscalu and Schlag, Classical and Multilinear Harmonic Analysis, vol. II, Cambridge University Press, 2013', 'Grafakos, Classical Fourier Analysis, 3rd ed., Graduate Texts in Mathematics 249, Springer, 2014']
---
# R-CA-01 Weights, sparse domination and time-frequency analysis

## Purpose
S22 proves that singular integrals are bounded on $L^p$. This rung asks for sharp quantitative forms: on $L^p$ with a weight, with the best dependence on the weight, and for the operators that are not Calderón-Zygmund at all (Carleson's maximal operator, the bilinear Hilbert transform). It teaches the dyadic and sparse viewpoint that replaced earlier proofs, and the time-frequency method for Carleson's theorem.

## Reader arrives knowing
- Maximal functions, Calderón-Zygmund decomposition, singular integral bounds, interpolation, Littlewood-Paley theory (S22).
- Convergence of Fourier series, the Dirichlet kernel, Carleson's theorem as a statement (T06.06).
- Duality of $L^p$ and $L^q$ (T06.04).

## Narrative arc
- Hook: Replace Lebesgue measure by $w\,dx$. For which $w$ is the Hilbert transform still bounded on $L^2(w)$, and how does its norm grow with $w$?
- Turn: Every Calderón-Zygmund operator is, in a precise sense, an average of dyadic model operators, and each is pointwise (or in the bilinear form) dominated by a sparse operator, an operator built from a Carleson family of cubes.
- Payoff: the $A_2$ theorem (norm $\lesssim[w]_{A_2}$, sharp) with a short proof; then a different decomposition, into wave packets, proves Carleson's theorem.

## Beats
1. [NEW] Muckenhoupt weights. The $A_p$ condition $\sup_Q\langle w\rangle_Q\langle w^{-1/(p-1)}\rangle_Q^{p-1}<\infty$; the maximal operator is bounded on $L^p(w)$ iff $w\in A_p$; reverse Hölder, openness. Kernel of necessity: test on $f=\mathbf 1_Q$. (L3 necessity, L2 sufficiency.)
2. [MOVE:LOCALIZE] Dyadic grids and the one-third trick; the Haar basis; dyadic maximal function; Haar shifts and the dyadic square function as model operators. Kernel: averaging a translated pair of grids captures every cube. (L2.)
3. [MOVE:BOUND] Sparse domination. A family $\mathcal S$ of cubes is sparse if each $Q$ has a subset $E_Q$ with $|E_Q|\ge\tfrac12|Q|$, pairwise disjoint. Then $\langle|Tf|,g\rangle\lesssim\sum_{Q\in\mathcal S}\langle|f|\rangle_Q\langle|g|\rangle_Q|Q|$. The sharp bound for the sparse form on $L^2(w)$. Proofs of Lerner and Lacey. (L2.)
4. [NEW] The $A_2$ theorem and its history: Petermichl for the Hilbert transform, Hytönen for general operators, then the simplifications by Lerner and Lacey; why linear dependence on $[w]_{A_2}$ is optimal. (L2.)
5. [MOVE:SPLIT] Carleson's theorem by time-frequency analysis. The Carleson operator as a supremum of modulated Hilbert transforms; tiles in phase space, wave packets, organizing tiles into trees; size and density estimates; the combinatorial selection of trees. Kernel: sort the phase-space tiles by energy, extract trees of large energy, and show the remaining tiles contribute little by orthogonality. (L2, architecture only.)
6. [NEW] The bilinear Hilbert transform (Lacey-Thiele) and the family of operators with modulation symmetry; what is open (two-weight problems, bounds on $L^1$-type endpoints, higher-dimensional Carleson). (L1.)

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Show that if the Hardy-Littlewood maximal function is bounded on $L^p(w)$ then $w\in A_p$, by testing on $f=\mathbf 1_Q$. *Why:* the reader proves the necessity half, which explains the exact shape of the $A_p$ condition.
**P2** [wield · compute · tags: LOCALIZE] @beat-1 — Show $|x|^a\in A_p(\mathbb R)$ if and only if $-1<a<p-1$. *Why:* gives the model weights and shows that an $A_p$ weight may vanish or blow up.
**P3** [forge · prove · tags: INDUCT] @beat-3 — If $\mathcal S$ is a sparse family with the disjoint sets $E_Q\subseteq Q$ of measure at least $\tfrac12|Q|$, prove $\sum_{Q\in\mathcal S,\,Q\subseteq R}|Q|\le2|R|$ for every $R\in\mathcal S$. *Why:* sparse equals Carleson, which makes the next problem work.
**P4** [wield · prove · tags: BOUND, DUALIZE] @beat-3 — For a sparse family and $A_{\mathcal S}f=\sum_{Q\in\mathcal S}\langle f\rangle_Q\mathbf 1_Q$, show $\langle A_{\mathcal S}f,g\rangle\le2\int Mf\,Mg$ and deduce $L^2$ boundedness. *Why:* the first sparse estimate, with duality and the maximal function doing all the work.
**P5** [connect · explain · tags: DENSIFY] @beat-4 — Read the abstracts of arXiv:1007.4330, arXiv:1202.2824 and arXiv:1501.05818. For each, say what class of operators is treated and what tool replaces the earlier one. *Why:* places the three proofs of one theorem on a map.
**P6** [wield · prove · tags: SPLIT] @beat-5 — Write the partial sum $S_Nf(x)$ of a Fourier series as a combination of two modulated Hilbert transforms, and conclude that $\sup_N|S_Nf|$ is controlled by a supremum of modulated Hilbert transforms. *Why:* reduces Carleson's theorem to a time-frequency statement.
**P7** [probe · explain · tags: BOUND] @beat-5 — Recall the example of an $L^1$ function with an almost everywhere divergent Fourier series. Why does the time-frequency proof not contradict it? *Why:* locates the role of $p>1$.

## Leaves the reader with
- Terms: $A_p$ weight, dyadic grid, Haar shift, sparse family, sparse form, tile, tree, wave packet, modulation invariance.
- Results: characterization of weights for the maximal operator (L3 necessity, L2); sparse domination and the $A_2$ theorem (L2); Carleson's theorem and its time-frequency architecture (L2).

## Removal test
Without it D-CA readers cannot read the modern weighted theory, and D-NTB loses the maximal-function and sparse-bound technology used in arithmetic harmonic analysis.

## Builder notes
Use Lerner-Nazarov for beats 1 to 4 (self-contained and short) and Muscalu-Schlag II or the Lacey-Thiele paper for beat 5. Check the current statement of the weak endpoint and mixed-norm sparse results at build time. Do not attempt a full proof of Carleson here; the reader should understand tiles, trees and the role of orthogonality.

---

---
id: R-CA-02
title: 'Restriction, Kakeya and decoupling'
kind: field
hours: 22
requires: [S22]
destinations: [D-CA]
moves_used: [COMPACTIFY, INDUCT, LOCALIZE, DOUBLE-COUNT, BOUND, RANDOMIZE]
cast: [polynomials, finite-fields, cantor-set, gaussian-bell]
sources: ['Demeter, Fourier Restriction, Decoupling and Applications, Cambridge Studies in Advanced Mathematics 184, Cambridge University Press, 2020', 'Guth, Polynomial Methods in Combinatorics, University Lecture Series 64, AMS, 2016', 'Bourgain and Demeter, The proof of the l^2 decoupling conjecture, arXiv:1403.5335', 'Guth, A restriction estimate using polynomial partitioning, arXiv:1407.1916', 'Wang and Zahl, Volume estimates for unions of convex sets, and the Kakeya set conjecture in three dimensions, arXiv:2502.17655', 'Wang and Wu, Restriction estimates using decoupling theorems and two-ends Furstenberg inequalities, arXiv:2411.08871', 'Wolff, Recent work connected with the Kakeya problem, in Prospects in Mathematics, AMS, 1999']
---
# R-CA-02 Restriction, Kakeya and decoupling

## Purpose
Three problems about the Fourier transform and geometry of lines: which Lebesgue norms control the Fourier transform of a measure on a curved surface (restriction), how small can a set containing a unit line segment in every direction be (Kakeya), and how much do waves with frequencies on a curved surface interact (decoupling). They are linked, and the 2010s brought a new set of tools. Afterwards the reader can read current papers, including those behind the 2025 proof of the Kakeya set conjecture in three dimensions.

## Reader arrives knowing
- Stationary phase and the decay of the Fourier transform of surface measure (S22).
- Maximal functions, interpolation, Littlewood-Paley theory (S22).
- Hausdorff dimension and Minkowski dimension (T06.08; more in S21).
- Polynomials over fields and the Schwartz-Zippel viewpoint (T01.09, T05.04).

## Narrative arc
- Hook: A set in the plane containing a unit segment in every direction can have measure zero (Besicovitch). Is the same true of its dimension, in $\mathbb R^3$?
- Turn: Polynomials, long assumed to be useless for continuum geometry, vanish on finite sets and cut space into cells (Dvir, then Guth-Katz). Parallel to this, decoupling replaces orthogonality, which fails, by an inequality that loses only $\varepsilon$ powers.
- Payoff: Bourgain-Demeter decoupling (2014); Guth's polynomial partitioning restriction estimate; and Wang-Zahl's proof (2025) that Kakeya sets in $\mathbb R^3$ have dimension 3.

## Beats
1. [NEW] The restriction problem: $\|\widehat{f\,d\sigma}\|_{L^p(\mathbb R^d)}\lesssim\|f\|_{L^q(\sigma)}$ on the sphere or paraboloid; Stein's conjecture; the Knapp example for necessity; the Tomas-Stein theorem by the $TT^*$ method. Kernel: $TT^*$ is convolution with $\widehat\sigma$, which decays like $|x|^{-(d-1)/2}$. (L3 for Tomas-Stein.)
2. [MOVE:COMPACTIFY] The Kakeya problem: Besicovitch sets, the Kakeya maximal function conjecture, Bourgain's link from restriction to Kakeya. Wolff's hairbrush and the bound $(d+2)/2$; the bush argument. (L2.)
3. [MOVE:DOUBLE-COUNT] The polynomial method. Dvir's theorem for Kakeya in $\mathbb F_q^n$ by counting dimensions of polynomials of degree below $q$. Polynomial partitioning (Guth-Katz): divide a finite point set by the zero set of a polynomial so that each cell has few points. Kernel: a polynomial of degree $D$ vanishes at any $\binom{D+n}{n}-1$ prescribed points, and the ham-sandwich theorem makes the cells balanced. (L3 for Dvir, L2 for partitioning.)
4. [MOVE:INDUCT] Induction on scales: Bourgain-Guth broad-narrow method, multilinear Kakeya of Bennett-Carbery-Tao, and Guth's restriction estimate in $\mathbb R^3$ by partitioning (range $p>3.25$). (L2.)
5. [MOVE:LOCALIZE] Decoupling for the parabola and paraboloid, $\ell^2$ and $\ell^p$ forms; parabolic rescaling; Bourgain-Demeter's iteration using multilinear Kakeya and rescaling. Consequences: Strichartz estimates on tori, discrete restriction, Vinogradov mean value bounds. (L2.)
6. [NEW] Kakeya in $\mathbb R^3$: statement of Wang-Zahl (every Kakeya set has Minkowski and Hausdorff dimension 3), the reformulation as a volume estimate for unions of $\delta$-tubes, the two-ends Furstenberg estimate and its role in the new restriction bound of Wang-Wu. What remains open: Kakeya and restriction in dimension $\ge4$. (L1-L2.)

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Show $|\widehat\sigma(x)|\lesssim|x|^{-1/2}$ for arc length on the circle by stationary phase, and deduce $\widehat\sigma\in L^q(\mathbb R^2)$ exactly for $q>4$. *Why:* the decay that powers the $TT^*$ argument, with the first necessary exponent.
**P2** [forge · prove · tags: DOUBLE-COUNT] @beat-3 — Prove Dvir's theorem: if $K\subseteq\mathbb F_q^n$ contains a line in every direction, then $|K|\ge\binom{q+n-1}{n}$. Method: if $|K|$ is smaller, find a nonzero polynomial of degree at most $q-1$ vanishing on $K$, then look at its top-degree part. *Why:* a three-line proof of Kakeya over finite fields that opens the polynomial method.
**P3** [wield · compute · tags: COMPACTIFY] @beat-1 — Test the extension operator $f\mapsto\widehat{f\,d\sigma}$ on the sphere in $\mathbb R^d$ against $f=\mathbf 1$ of a cap of radius $\rho$ (the Knapp example). Show it forces $p\ge\frac{(d+1)q'}{d-1}$, and that $q=2$ gives the Tomas-Stein exponent $\frac{2(d+1)}{d-1}$. *Why:* shows how the conjectured range is forced and why Tomas-Stein is sharp at $q=2$.
**P4** [wield · compute · tags: BOUND] @beat-4 — Compare the exponents $p>3.25$ (Guth), $p>22/7$ (Wang-Wu) and the conjecture $p>3$ for the paraboloid in $\mathbb R^3$: express each as a fraction of the gap from the Tomas-Stein exponent $p=4$. *Why:* sees how much each paper closes.
**P5** [connect · prove · tags: INDUCT] @beat-5 — Assuming the $\ell^2$ decoupling inequality for the parabola, deduce $\int_{\mathbb T^2}\big|\sum_{n\le N}e^{2\pi i(nx+n^2t)}\big|^6\lesssim_\varepsilon N^{3+\varepsilon}$. *Why:* the standard use of decoupling in number theory.
**P6** [probe · explain · tags: RANDOMIZE] @beat-6 — Explain why the Besicovitch construction (measure zero) does not contradict the Kakeya conjecture (dimension full). *Why:* separates measure from dimension, the central distinction of the field.

## Leaves the reader with
- Terms: restriction, extension operator, Knapp example, Besicovitch set, Kakeya maximal function, polynomial partitioning, decoupling, $\delta$-tube.
- Results: Tomas-Stein (L3); Dvir's theorem (L3); Bourgain-Demeter decoupling statement and architecture (L2); Guth's restriction estimate (L2); Wang-Zahl theorem statement (L1-L2).

## Removal test
D-CA loses its flagship thread; D-AP loses the tools of Strichartz and decoupling; D-NTB loses the mean value theorems; D-MG and D-CO lose the polynomial method.

## Builder notes
Follow Demeter's book for beats 1, 4 and 5 and Guth's lecture notes for beat 3. Beat 6 is the research end: open arXiv:2502.17655 and arXiv:2411.08871 and check the later status (publication, follow-ups in four dimensions).

---

---
id: R-CA-03
title: 'Fractal geometry: projections, distance sets and Furstenberg sets'
kind: field
hours: 20
requires: [S21, R-CA-02]
destinations: [D-CA]
moves_used: [BOUND, LOCALIZE, DUALIZE, RANDOMIZE, INDUCT, DOUBLE-COUNT]
cast: [cantor-set, maps-of-circle, gaussian-bell]
sources: ['Mattila, Fourier Analysis and Hausdorff Dimension, Cambridge Studies in Advanced Mathematics 150, Cambridge University Press, 2015', 'Falconer, Fractal Geometry: Mathematical Foundations and Applications, 3rd ed., Wiley, 2014', 'Orponen and Shmerkin, On the Hausdorff dimension of Furstenberg sets and orthogonal projections in the plane, arXiv:2106.03338', 'Ren and Wang, Furstenberg sets estimate in the plane, arXiv:2308.08819', 'Guth, Iosevich, Ou and Wang, On Falconer''s distance set problem in the plane, arXiv:1808.09346', 'Shmerkin, On Furstenberg''s intersection conjecture, self-similar measures, and the L^q norms of convolutions, arXiv:1609.07802']
---
# R-CA-03 Fractal geometry: projections, distance sets and Furstenberg sets

## Purpose
What does a set of fractional dimension look like when you project it, take its distance set, or require it to contain pieces of lines in many directions? These questions, rooted in Marstrand (1954), Falconer (1985) and Furstenberg, have been transformed since 2020 by the discretized, multiscale method. The rung brings the reader from Frostman measures to the full planar Furstenberg set theorem.

## Reader arrives knowing
- Hausdorff measure and dimension; the Cantor set (T06.08, S21).
- Fourier transform of measures and decay of $\widehat\sigma$ (S22).
- The Kakeya problem and the language of $\delta$-tubes (R-CA-02).

## Narrative arc
- Hook: Project the Cantor set $C\times C$ onto a line. In most directions the shadow has positive length; in the axis direction it does not. What can be said of every direction at once?
- Turn: Pass from sets to measures (Frostman), from dimension to energy, and then to a discretized model: scale-$\delta$ tubes and balls, counted by incidences.
- Payoff: Marstrand's theorem; the Falconer distance threshold $5/4$ of Guth-Iosevich-Ou-Wang; and the resolution of the planar Furstenberg set conjecture by Ren-Wang.

## Beats
1. [NEW] Frostman's lemma and the energy method: a Borel set has dimension $\ge s$ iff it supports a measure with $\mu(B(x,r))\lesssim r^s$ for some uniform constant; energy $I_s(\mu)=\iint|x-y|^{-s}d\mu\,d\mu$ and its Fourier form $\int|\widehat\mu(\xi)|^2|\xi|^{s-d}d\xi$. Kernel: Fourier inversion of the Riesz kernel. (L3 for the mass distribution principle, L2 for Frostman.)
2. [MOVE:DUALIZE] Marstrand's projection theorem: for a Borel set $A\subseteq\mathbb R^2$, $\dim\pi_\theta A=\min\{\dim A,1\}$ for almost every direction $\theta$. Kernel: the energy of $\pi_\theta\mu$ averaged over $\theta$ is comparable to the energy of $\mu$, since $\int|\cos|^{-s}<\infty$ for $s<1$. Kaufman's exceptional set estimate. (L3.)
3. [MOVE:LOCALIZE] Distance sets: Falconer's problem (for $\dim A>d/2$, is the distance set of positive length?), Mattila's Fourier formulation via spherical averages, and the planar threshold $5/4$ of Guth-Iosevich-Ou-Wang. The conjectured threshold in the plane is 1. (L2.)
4. [MOVE:DOUBLE-COUNT] Furstenberg sets: an $(s,t)$ Furstenberg set contains an $s$-dimensional piece of a line from each member of a $t$-dimensional family of lines. Incidence counting for discretized sets; Wolff's bounds; the conjectured bound $\min\{s+t,\,(3s+t)/2,\,s+1\}$ stated in Ren-Wang [from memory; the abstract page does not give the formula]; Orponen-Shmerkin's first improvement by the high-low method; the Ren-Wang theorem that settles the planar case. Consequences for projections and for the discretized sum-product problem. (L2.)
5. [MOVE:INDUCT] Multiscale decomposition: split $[0,1]$ into scales, write the dimension of a measure as an average of branching numbers at each scale, and use induction on scales to combine single-scale incidence bounds. (L1-L2.)
6. [MOVE:RANDOMIZE] Dynamical fractals: self-similar measures, Bernoulli convolutions, the $\times2,\times3$ problem of Furstenberg and Shmerkin's solution of the intersection conjecture by $L^q$-norm methods and additive combinatorics. Link back to R-CA-02: the two-ends Furstenberg estimate is an ingredient in the new restriction bound of Wang-Wu. (L1.)

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Prove the mass distribution principle: if $\mu$ is a nonzero finite Borel measure on $A$ with $\mu(B(x,r))\le Cr^s$ for all $x$ and small $r$, then $\dim_HA\ge s$. *Why:* the easy half of Frostman, and the way to compute dimension from below in every example.
**P2** [wield · compute · tags: LOCALIZE] @beat-2 — Let $C$ be the middle-third Cantor set. Compute $\dim(C\times C)$, the dimension of its projection to the first axis, and its projection in the direction $(1,1)$ (use $C+C=[0,2]$). Which of these directions is exceptional for Marstrand's theorem? *Why:* a hands-on look at the theorem and its exceptions.
**P3** [forge · prove · tags: DUALIZE] @beat-2 — For $0<s<1$ show $\int_0^{\pi}|\cos(\theta-\varphi)|^{-s}d\theta<\infty$, and use it to prove that for a measure $\mu$ with $I_s(\mu)<\infty$, $\int_0^\pi I_s(\pi_{\theta\#}\mu)\,d\theta\lesssim I_s(\mu)$. *Why:* the whole content of Marstrand's theorem for $\dim A<1$.
**P4** [probe · explain · tags: DOUBLE-COUNT] @beat-4 — Test the conjectured Furstenberg bound at $t=0$, at $s=t=1$ and at $s=1,t=1/2$. In which case do you recover the trivial bound, and in which the planar Kakeya result? *Why:* checks that the formula behaves sensibly at the corners and shows how Furstenberg sets contain Kakeya sets.
**P5** [wield · explain · tags: LOCALIZE] @beat-3 — State the Falconer distance conjecture in the plane, and say what the exponent $5/4$ in arXiv:1808.09346 means compared with the trivial exponent 1 and the conjectured exponent $d/2$. *Why:* places a result between the trivial bound and the conjecture.
**P6** [connect · explain · tags: INDUCT] @beat-4 — Compare the abstracts of arXiv:2106.03338 and arXiv:2308.08819. What does the first prove for $s>1/2$, $t=1$, and what does the second add? *Why:* practice reading two abstracts in sequence and seeing the improvement.

## Leaves the reader with
- Terms: Frostman measure, energy, projection, exceptional set, distance set, Furstenberg set, discretized estimate, high-low method.
- Results: mass distribution principle (L3); Marstrand's projection theorem (L3); distance set threshold $5/4$ (L2); planar Furstenberg set theorem (L2 statement); Shmerkin's intersection theorem (L1).

## Removal test
Without it D-CA loses the fractal wing, D-DS loses the geometric measure side of $\times p$, $\times q$, and D-MG and D-CO lose the incidence-geometric viewpoint.

## Builder notes
Follow Mattila (2015) for beats 1 to 3 and the original papers for beats 4 and 5. Open arXiv:2308.08819 and read the introduction for the exact formula and the dependence on the sets' regularity. For beat 6 the Furstenberg intersection conjecture was also settled independently by Meng Wu; open that paper and add its citation at build time (not verified here).

---

---
id: R-CA-04
title: 'Differential equations in the complex domain and special functions'
kind: field
hours: 20
requires: [T07.06, T09.14, T09.03]
destinations: [D-CA]
moves_used: [LOCALIZE, SYMMETRIZE, ENCODE, TRANSLATE, EXTEND, OBSTRUCT]
cast: [exponential, harmonic-log, oscillator, string-drum-rod]
sources: ['Hille, Ordinary Differential Equations in the Complex Domain, Wiley 1976 (Dover reprint 1997)', 'Ince, Ordinary Differential Equations, Longmans 1927 (Dover reprint 1956)', 'Iwasaki, Kimura, Shimomura and Yoshida, From Gauss to Painleve: A Modern Theory of Special Functions, Vieweg, 1991', 'Andrews, Askey and Roy, Special Functions, Cambridge University Press, 1999', 'NIST Digital Library of Mathematical Functions, https://dlmf.nist.gov']
---
# R-CA-04 Differential equations in the complex domain and special functions

## Purpose
The classical special functions (Gamma, Bessel, Airy, hypergeometric, Legendre) are the solutions of linear differential equations with analytic coefficients, and their behavior is governed by singular points. This rung teaches the local theory at regular and irregular singular points, monodromy and the Stokes phenomenon, and the nonlinear Painlevé equations as the next layer. Afterwards the reader can read papers using special functions as structured objects, not as formulas.

## Reader arrives knowing
- Analytic continuation, monodromy, the Weierstrass product and the Gamma function (T07.06, T07.04).
- Asymptotic expansions, Laplace's method, steepest descent, WKB (T09.14).
- Sturm-Liouville problems and Green's functions (T09.03).

## Narrative arc
- Hook: Every named special function is a solution of an equation, and every equation hides a few points where its coefficients fail to be analytic. These points decide everything: the exponents of the solutions, how they continue, and how they grow.
- Turn: Regular singular points give convergent Frobenius series and finite-dimensional monodromy; irregular singular points give divergent series and the Stokes phenomenon.
- Payoff: the hypergeometric equation as the full theory in miniature (Riemann's three singular points), Airy functions as the first irregular example, and the Painlevé equations as nonlinear analogues with isomonodromic deformation.

## Beats
1. [NEW] Linear systems $y'=A(z)y$ on a domain; existence and uniqueness of analytic solutions by Picard iteration; continuation along paths; monodromy representation of $\pi_1$ of the punctured domain. Kernel: solutions continue along every path avoiding singularities, and their change after a loop is a constant matrix. (L3.)
2. [MOVE:LOCALIZE] Regular singular points: indicial equation, the Frobenius method, Fuchs's theorem; local exponents and logarithms when they differ by an integer. (L3 for second-order equations.)
3. [MOVE:SYMMETRIZE] The hypergeometric equation: Riemann's $P$-symbol with three regular singular points, the Fuchs relation, the Gauss series ${}_2F_1$, Euler's integral, the Gauss summation formula and Kummer's solutions; every second-order Fuchsian equation with three singular points reduces to it. (L3 for definitions and the Gauss sum, L2 for the classification.)
4. [MOVE:EXTEND] Confluence and irregular singular points: Bessel and Airy equations; formal solutions and Borel-type summation; asymptotics along rays and the Stokes phenomenon (the formula changes across Stokes rays although the function does not). Airy functions via the integral representation and steepest descent. (L2.)
5. [MOVE:OBSTRUCT] The Riemann-Hilbert correspondence: from a representation of $\pi_1$ to a Fuchsian system (Hilbert's 21st problem), and the obstruction found by Bolibruch. Why monodromy alone does not suffice at irregular points (Stokes data enter). (L1-L2.)
6. [NEW] The Painlevé property and the six Painlevé equations: movable singularities, isomonodromic deformation as a Lax pair, special function solutions and the tau function. First look at connection problems. (L1-L2.)

## Problems
**P1** [forge · compute · tags: LOCALIZE] @beat-2 — Find the indicial equation and two Frobenius solutions for Bessel's equation $z^2y''+zy'+(z^2-\nu^2)y=0$ when $2\nu$ is not an integer, and show a logarithm appears when $\nu=0$. *Why:* the reader runs the full Frobenius method once.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-3 — Show that for a second-order equation with regular singular points $0,1,\infty$ the exponents $\alpha,\alpha';\beta,\beta';\gamma,\gamma'$ satisfy $\alpha+\alpha'+\beta+\beta'+\gamma+\gamma'=1$. *Why:* the Fuchs relation forces the hypergeometric family to have three free parameters.
**P3** [wield · prove · tags: ENCODE] @beat-3 — Use Euler's integral for ${}_2F_1(a,b;c;1)$ to prove $\frac{\Gamma(c)\Gamma(c-a-b)}{\Gamma(c-a)\Gamma(c-b)}$ for $\operatorname{Re}(c-a-b)>0$. *Why:* the series is packaged as an integral and then evaluated at the boundary.
**P4** [wield · compute · tags: EXTEND] @beat-4 — Derive $\mathrm{Ai}(x)\sim\frac{e^{-\frac23x^{3/2}}}{2\sqrt\pi\,x^{1/4}}$ as $x\to+\infty$ from the integral $\frac1{2\pi i}\int e^{t^3/3-xt}dt$ by steepest descent, and explain why $\mathrm{Ai}(-x)$ oscillates. *Why:* the standard worked example of the Stokes phenomenon.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-6 — Show that $y'=y^2$ has only movable simple poles, while $y'=y^3$ has a movable branch point. Which satisfies the Painlevé property? *Why:* the property is a nonlinear analog of monodromy-triviality for moving singularities.
**P6** [connect · explain · tags: TRANSLATE] @beat-5 — Explain how Riemann's three-singular-point result is a Riemann-Hilbert statement: a rank-2 representation of $\pi_1(\hat{\mathbb C}\setminus\{0,1,\infty\})$ is determined by what data? *Why:* shows how monodromy replaces explicit formulas.

## Leaves the reader with
- Terms: regular and irregular singular point, indicial equation, Fuchsian equation, Riemann scheme, Stokes phenomenon, isomonodromy, Painlevé property.
- Results: Frobenius and Fuchs theorems (L3); the hypergeometric function and Gauss summation (L3); Airy asymptotics (L2); Riemann-Hilbert correspondence and Painlevé equations (L1).

## Removal test
Without it D-CA loses the ODE half of its name, and D-MP, D-AM and D-CV lose a working knowledge of the special functions that appear in integrable models.

## Builder notes
Follow Iwasaki et al. or Hille for beats 1 to 3 and Andrews-Askey-Roy and DLMF for formulas; for beat 4 the Airy treatment of Olver's Asymptotics and Special Functions is the standard route. Check the signs in the Airy exponent formulas against DLMF chapter 9 at build time. Keep Painlevé at the level of statements.

---

---
id: R-CA-05
title: 'Orthogonal polynomials, Riemann-Hilbert problems and asymptotics'
kind: field
hours: 20
requires: [R-CA-04, T09.14, T09.04]
destinations: [D-CA]
moves_used: [ENCODE, TRANSLATE, LOCALIZE, DEFORM, SPLIT, EXTREMIZE]
cast: [gaussian-bell, oscillator, function-spaces]
sources: ['Szego, Orthogonal Polynomials, AMS Colloquium Publications 23, 1939', 'Deift, Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach, Courant Lecture Notes 3, AMS, 2000', 'Deift and Zhou, A steepest descent method for oscillatory Riemann-Hilbert problems, Annals of Mathematics 137 (1993)', 'Fokas, Its and Kitaev, The isomonodromy approach to matrix models in 2D quantum gravity, Communications in Mathematical Physics 147 (1992)', 'Fokas, Its, Kapaev and Novokshenov, Painleve Transcendents: The Riemann-Hilbert Approach, AMS Mathematical Surveys and Monographs 128, 2006', 'Gamayun, Iorgov and Lisovyy, Conformal field theory of Painleve VI, arXiv:1207.0787']
---
# R-CA-05 Orthogonal polynomials, Riemann-Hilbert problems and asymptotics

## Purpose
Orthogonal polynomials connect special functions, spectral theory and random matrices. This rung brings the reader from the three-term recurrence to the Riemann-Hilbert method: encode the polynomials as the solution of a matrix boundary-value problem, then deform it by steepest descent until it becomes explicit. Afterwards the reader can read asymptotic analysis of polynomials, universality results and the recent connection of Painlevé functions with conformal blocks.

## Reader arrives knowing
- Special functions as solutions of ODE, Stokes phenomenon, Airy function (R-CA-04).
- Steepest descent and WKB for integrals and ODE (T09.14).
- The spectral theorem and Jacobi (tridiagonal) operators as examples (T09.04).
- Cauchy integrals, Plemelj formulas and Liouville's theorem (T07.02, T07.05).

## Narrative arc
- Hook: The zeros of Hermite polynomials $H_n$, scaled by $\sqrt{n}$, fill an interval with a semicircle density. Why that law, and how does one prove it with error bounds?
- Turn: Treat the polynomial as a unknown vector function, analytic off the real line and with a prescribed jump across it. Uniqueness comes from Liouville's theorem; asymptotics come from deforming contours as in steepest descent, with a local model near each endpoint.
- Payoff: Plancherel-Rotach asymptotics, universality of the sine and Airy kernels, and the connection formulas for Painlevé II.

## Beats
1. [NEW] Orthogonal polynomials for a measure on $\mathbb R$: Gram-Schmidt, three-term recurrence, Jacobi matrices, Favard's theorem, Christoffel-Darboux formula, zeros real and simple, Gauss quadrature. Kernel: $xp_n$ is orthogonal to all polynomials of degree $<n-1$. (L3.)
2. [MOVE:ENCODE] Classical families: Hermite, Laguerre, Jacobi by Rodrigues' formula and generating functions; the second-order differential equation; the link to R-CA-04 (hypergeometric). (L2.)
3. [MOVE:TRANSLATE] The Riemann-Hilbert problem of Fokas-Its-Kitaev: find a $2\times2$ matrix $Y(z)$, analytic off $\mathbb R$, with $Y_+=Y_-\begin{pmatrix}1&w\\0&1\end{pmatrix}$ on $\mathbb R$ and $Y(z)\,z^{-n\sigma_3}\to I$; its solution is built from $p_n$ and the Cauchy transform of $p_nw$. Uniqueness by Liouville. Kernel: the determinant has no jump, so it is entire and tends to 1. (L3 for uniqueness, L2 for existence.)
4. [MOVE:DEFORM] Deift-Zhou steepest descent: normalize with a $g$-function, open lenses where jumps oscillate, solve the outer model problem, glue in local parametrices (Airy at soft edges), and control the error by a small-norm argument. Result for Hermite: Plancherel-Rotach asymptotics. (L2.)
5. [MOVE:SPLIT] Universality: the Christoffel-Darboux kernel as correlation kernel of a unitary ensemble; sine kernel in the bulk and Airy kernel at the edge; Tracy-Widom law as a Fredholm determinant; its Painlevé II formula. (L1-L2.)
6. [NEW] Frontier view: Painlevé tau functions and Fredholm determinants, the expansion of $\tau_{VI}$ in conformal blocks (Gamayun-Iorgov-Lisovyy), connection constants by Riemann-Hilbert methods; Toeplitz determinants and Fisher-Hartwig singularities. (L1.)

## Problems
**P1** [forge · prove · tags: EXTREMIZE] @beat-1 — Show the monic orthogonal polynomial $p_n$ minimizes $\int q^2\,d\mu$ over monic $q$ of degree $n$, and that its zeros are real and simple and lie in the convex hull of the support. *Why:* the extremal characterization is the bridge to random matrices.
**P2** [wield · compute · tags: ENCODE] @beat-2 — From the generating function $e^{2xt-t^2}=\sum H_n(x)t^n/n!$ derive the recurrence $H_{n+1}=2xH_n-2nH_{n-1}$ and the ODE $H_n''-2xH_n'+2nH_n=0$. *Why:* shows the polynomial and differential-equation viewpoints coincide.
**P3** [forge · prove · tags: TRANSLATE] @beat-3 — Prove uniqueness for the Riemann-Hilbert problem for $Y$ above: show $\det Y\equiv1$, then that $Y_1Y_2^{-1}$ is entire and equal to $I$. *Why:* the first of the two ideas behind the method.
**P4** [wield · estimate · tags: DEFORM] @beat-4 — Apply WKB to $\psi''+(2n+1-x^2)\psi=0$ (Hermite functions) to show the oscillatory region is $|x|<\sqrt{2n+1}$ and that the zeros of $H_n$, rescaled by $\sqrt{2n}$, have the semicircle density $\frac2\pi\sqrt{1-x^2}$. *Why:* the heuristic that the Riemann-Hilbert analysis makes rigorous.
**P5** [wield · compute · tags: SPLIT] @beat-5 — Show that the Airy kernel $K(x,y)=\frac{\mathrm{Ai}(x)\mathrm{Ai}'(y)-\mathrm{Ai}'(x)\mathrm{Ai}(y)}{x-y}$ has diagonal $K(x,x)=\mathrm{Ai}'(x)^2-x\,\mathrm{Ai}(x)^2$. *Why:* the density of the edge process, using only the Airy equation.
**P6** [connect · explain · tags: LOCALIZE] @beat-6 — Read the abstract of arXiv:1207.0787 and say in two sentences what object (a Painlevé tau function) is expressed through what other object (conformal blocks). *Why:* shows how a classical special-function problem acquires a new description.

## Leaves the reader with
- Terms: Jacobi matrix, Christoffel-Darboux kernel, Riemann-Hilbert problem, $g$-function, lens opening, parametrix, sine and Airy kernel, tau function.
- Results: recurrence, Favard, Christoffel-Darboux (L3); uniqueness for the Riemann-Hilbert problem (L3); Plancherel-Rotach asymptotics by steepest descent (L2); universality and Tracy-Widom statements (L1-L2).

## Removal test
D-CA loses the Riemann-Hilbert wing; D-PR and D-MP lose the toolkit for exact asymptotics in random matrices and integrable models; D-SP loses Jacobi operator technique.

## Builder notes
Follow Deift's Courant notes for beats 1, 3 and 4, with Szegő for the classical facts. Beat 5 requires only a statement of the Tracy-Widom law; its derivation is outside the rung. Check the formula for the semicircle density against Deift's normalization. In P4 verify the turning-point value $\sqrt{2n+1}$ at build time.

---

---
id: D-FA
title: 'Functional analysis'
arxiv: math.FA
msc: ['46', '47', '41']
ladder: [S25, S26, S22, S29, R-FA-01, R-FA-02, R-FA-03, F1, F2]
optional: [S27, S34]
hours: 220
as_of: '2026-12'
---
# D-FA Functional analysis

## Scope
Functional analysis studies spaces of functions, or of sequences, as geometric objects, and the linear maps between them. Its subfields, as arXiv math.FA organizes them, are the structure theory of Banach spaces (what subspaces, bases and operators a space can have), the local theory and asymptotic geometric analysis (how finite-dimensional normed spaces behave as dimension grows, tied to convex geometry and probability), operator theory and semigroups (the linear tools behind evolution equations), function spaces and interpolation, topological vector spaces and distributions, and nonlinear functional analysis. Its neighbors in this canopy are D-OA (algebras of operators), D-SP (spectral theory of single operators), D-AP (PDE), D-MG (convex and metric geometry), D-PR and D-CS (high-dimensional probability and computation).

## The ladder
Trunk prerequisites: T09.01 to T09.04, T06.05, T06.07 and T06.08. A reader who skipped Book 9 must read T09.01 to T09.03 first.
1. S25 Operator algebras (22 h). Gelfand-Naimark and $C^*$-algebras are the commutative-algebra side of the field and give the spectral language for the rest.
2. S26 Spectral theory and microlocal analysis (24 h). Unbounded operators, quadratic forms and perturbation; used in the semigroup rung.
3. S22 Harmonic analysis: the real-variable toolkit (24 h, light use). Interpolation, singular integrals and multipliers; needed for vector-valued analysis.
4. S29 High-dimensional probability and learning theory (22 h, light use). Concentration and nets; needed for the local theory.
5. R-FA-01 Banach space structure (22 h). Bases, weak compactness, approximation property, exotic spaces, Lipschitz-free spaces.
6. R-FA-02 Local theory and convex geometry (22 h). Dvoretzky-Milman, type and cotype, Grothendieck, slicing and KLS.
7. R-FA-03 Semigroups, interpolation and vector-valued analysis (22 h). Hille-Yosida, analytic semigroups, $K$-method, UMD, fixed-point methods.
8. F1 Frontier map (20 h).
9. F2 Apprenticeship (40 h or more).
Total about 220 hours. The optional shared rungs are S27 (stochastic localization and Brownian methods appear in current convex-geometry proofs) and S34 (optimal transport and metric measure spaces, for the nonlinear-geometry strand).

## Frontier seed
Dated 2026-12; each item below was opened on arXiv during the search unless marked.

### Landmark results
- **Kadison-Singer problem solved.** Marcus, Spielman and Srivastava prove Weaver's conjecture $KS_2$ and an explicit form of Anderson's paving conjecture, hence a positive answer to the Kadison-Singer problem, by the method of interlacing families of real-rooted polynomials. "Interlacing families II: mixed characteristic polynomials and the Kadison-Singer problem", arXiv:1306.3969 (2013; Annals of Mathematics 2015 [from memory]).
- **Scalar-plus-compact.** Argyros and Haydon construct a hereditarily indecomposable $\mathcal L_\infty$ space whose dual is $\ell^1$ and on which every bounded operator is a scalar multiple of the identity plus a compact operator, answering a question of Lindenstrauss. arXiv:0903.3921 (2009; Acta Mathematica 2011 [from memory]).
- **Slicing and KLS up to $\sqrt{\log n}$.** Klartag shows Bourgain's slicing conjecture and the KLS isoperimetric conjecture hold up to a factor $\sqrt{\log n}$, via an improved log-concave Lichnerowicz inequality. arXiv:2303.14938 (2023).
- **Slicing problem resolved.** Guan bounds the slicing constant by a universal constant times $\log\log n$ (arXiv:2412.09075, December 2024); Klartag and Lehec then prove that every convex body of volume one in $\mathbb R^n$ has a hyperplane section of $(n-1)$-volume bounded below by a universal constant, using Guan's bound, Milman's $M$-ellipsoids, stochastic localization and stability of the Shannon-Stam inequality. arXiv:2412.15044 (2024).
- **Extreme points of Lipschitz-free spaces.** Aliaga, Pernecka and Smith show every element of a Lipschitz-free space is a convex series of compactly supported elements, which settles that extreme points of the unit ball are elementary molecules, using Choquet theory. arXiv:2412.04312 (2024).
- **Descriptive complexity and Lipschitz-free spaces.** R. J. Smith, using Bossard's reduction argument, shows that some Lipschitz-free spaces over countable complete discrete metric spaces lack the bounded approximation property and computes descriptive complexities of related classes. arXiv:2509.00722 (2025).
- **Invariant subspace problem.** Still open for Hilbert space as far as the sources opened here say; Chalendar and Partington survey the last fifteen years, covering almost-invariant subspaces, universal operators and Banach-space results. arXiv:2507.21834 (2025). Several claimed solutions have circulated; none opened here has been accepted. [Status of the Hilbert space problem not verified beyond the survey.]

### Active programs and open problems
- Hilbert-space invariant subspace problem (above); the corresponding Banach space problem has counterexamples (Enflo, Read) [from memory].
- KLS isoperimetric conjecture beyond $\sqrt{\log n}$: status after the slicing resolution to be checked at build time.
- The distortion and unconditional basic sequence questions for Banach spaces (Gowers-Maurey and successors) [from memory, not opened].
- Quantitative structure of Lipschitz-free spaces: approximation properties, isomorphism types, descriptive set theory (Smith, Aliaga-Pernecka).
- Dvoretzky-type and Grothendieck-type constants: exact values of the Grothendieck constant remain open [from memory].
- Maximal regularity and vector-valued harmonic analysis on UMD spaces [from memory].

### On-ramps
Albiac and Kalton, *Topics in Banach Space Theory*, 2nd ed., GTM 233 (2016). Artstein-Avidan, Giannopoulos and Milman, *Asymptotic Geometric Analysis, Part I*, AMS 2015. Pisier, "Grothendieck's theorem, past and present", Bull. AMS 49 (2012). Engel and Nagel, *One-Parameter Semigroups for Linear Evolution Equations*, GTM 194. Hytonen, van Neerven, Veraar and Weis, *Analysis in Banach Spaces*, vols. I and II, Springer. Benyamini and Lindenstrauss, *Geometric Nonlinear Functional Analysis I*, AMS Colloquium Publications 48 (2000). The survey of Chalendar and Partington above.

### Where the field talks
arXiv math.FA (and math.MG, math.PR cross-lists); journals Studia Mathematica, Journal of Functional Analysis, Israel Journal of Mathematics, GAFA, Advances in Mathematics, Annals of Probability for the high-dimensional side. Recurring meetings: the Banach spaces conferences (Conference on Banach space theory, Texas A&M Workshop in Analysis and Probability), the Geometric Aspects of Functional Analysis seminar (Tel Aviv; its Lecture Notes in Mathematics volumes) [from memory].

## F1 Frontier map: instructions for this field
Search the last 24 months of arXiv math.FA, with cross-lists in math.MG, math.OA and math.PR. Check first: whether the slicing resolution (arXiv:2412.15044 with Guan 2412.09075) has been accepted, whether the KLS conjecture has moved, and any new claims on the invariant subspace problem; read reports before accepting a claim. Ensure coverage of: structure theory (Lipschitz-free spaces, exotic constructions of Argyros-Haydon type), asymptotic geometric analysis (stochastic localization, isotropic constants), operator theory (semigroups, invariant subspaces, Kadison-Singer consequences and follow-ups), and nonlinear functional analysis. Tie each thread to R-FA-01 through R-FA-03; say where stochastic analysis (S27) is needed and the ladder stops.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (refresh at build time):
1. Marcus-Spielman-Srivastava, arXiv:1306.3969. Reproduce the real-rootedness and interlacing argument for mixed characteristic polynomials in the simplest case, and the passage to the paving bound.
2. Aliaga-Pernecka-Smith, arXiv:2412.04312. Reproduce the convex-series decomposition for a simple metric space and check the extreme-point claim by hand.
3. Klartag, arXiv:2303.14938 (or the Klartag-Lehec paper for a reader with S27). Reproduce the reduction from isoperimetry to a spectral-gap inequality.
4. Introduction and Section 1 of Argyros-Haydon, arXiv:0903.3921. Reproduce the verification that a toy version of the construction kills one given operator.
Starter exercises:
- Compute numerically the sharp constant in Dvoretzky for $\ell_\infty^n$ for small $n$ and compare to $\log n$. Probably known; a computation.
- Write the Bourgain embedding on a given finite metric space and measure the distortion for graphs. Known.
- Find which Banach spaces have the property that every Lipschitz-free space over a given metric class has the approximation property, for a family you can define. Possibly open in some cases.
- Run the interlacing-family construction on random small matrices and see how tight the paving bound is. Computation; probably known to experts.
- Extend a result in the Lipschitz-free literature to a weaker hypothesis on the metric space. Check the literature first.

## Honest notes
- The ladder reaches the language of Banach space theory, asymptotic geometric analysis and semigroups. It does not reach the heavy set-theoretic constructions (Gowers-Maurey, Argyros-Haydon proofs), stochastic localization proofs, or deep nonlinear geometry (Ribe program); each is named and left to F1.
- The skeleton lists topological vector spaces and distribution theory in depth as a field-rung topic. I dropped it as a separate rung because T06.07, T09.02 and S26 cover most of what the frontier uses; the remainder is optional reading. Operator theory beyond semigroups (Toeplitz, Hankel, invariant subspaces) is in R-FA-03 only as pointers.
- Unverified: journal data for MSS and Argyros-Haydon; the Hilbert-space invariant subspace problem's status beyond the survey; the "from memory" items above.

---

---
id: R-FA-01
title: 'Banach space structure: bases, weak compactness and exotic spaces'
kind: field
hours: 22
requires: [T09.01, T09.02, T09.03]
destinations: [D-FA]
moves_used: [COMPLETE, COMPACTIFY, DUALIZE, OBSTRUCT, CHARACTERIZE]
cast: [function-spaces, monsters]
sources: ['Albiac and Kalton, Topics in Banach Space Theory, 2nd ed., GTM 233, Springer 2016', 'Lindenstrauss and Tzafriri, Classical Banach Spaces I: Sequence Spaces, Springer 1977', 'Diestel, Sequences and Series in Banach Spaces, GTM 92, Springer 1984', 'Godefroy and Kalton, Lipschitz-free Banach spaces, Studia Math. 159 (2003)', 'Argyros and Haydon, arXiv:0903.3921 (Acta Math. 2011)']
---
# R-FA-01 Banach space structure: bases, weak compactness and exotic spaces

## Purpose
The reader learns to take a Banach space apart: find a basis, find copies of $\ell^p$ or $c_0$ inside it, decide what is weakly compact, and see where infinite-dimensional pathologies live. This is the vocabulary of every paper in the structure theory of Banach spaces, and it makes the Argyros-Haydon solution of the scalar-plus-compact problem readable in outline.

## Reader arrives knowing
- Banach spaces, duals, Hahn-Banach, the three Baire consequences, reflexivity (T09.01).
- Weak and weak-star topologies, Banach-Alaoglu, Krein-Milman, weak lower semicontinuity (T09.02).
- Compact operators, finite-rank approximation, spectrum (T09.03).
- The failures of the monster list: a norm-bounded sequence with no convergent subsequence (monsters).

## Narrative arc
- Hook: in $\ell^2$ every vector is a sum of its coordinates. Which Banach spaces allow this, and what does a space without it look like?
- Turn: coordinates exist (Schauder bases) but can behave conditionally; weak compactness, not norm compactness, is the right notion of smallness, and it is detected by sequences inside $\ell^1$ and $c_0$.
- Payoff: a space whose only operators are scalars plus compacts exists.
- Cliffhanger: how far can a space be from Hilbert space locally? That is the next rung.

## Beats
1. [NEW] Schauder bases and basic sequences (L3). Coordinate functionals are continuous and partial-sum projections are uniformly bounded (basis constant). Bases of $\ell^p$, $c_0$; the Schauder system in $C[0,1]$; the Haar basis in $L^p$, $1<p<\infty$ (L2). Kernel: renorm by $\sup_n\|P_nx\|$ and apply the closed graph theorem.
2. [MOVE:COMPLETE] Perturbation and selection (L3): small perturbations of basic sequences stay basic; Mazur's theorem that every infinite-dimensional Banach space has an infinite basic sequence; the Bessaga-Pelczynski selection principle (L2). Unconditional bases, the summing basis of $c_0$ as a conditional one.
3. [MOVE:COMPACTIFY] Weak compactness (L3 for Eberlein-Smulian, L2 for James): a set is weakly compact exactly when weakly sequentially compact; James's theorem that a space is reflexive iff every functional attains its norm. Schur property of $\ell^1$; Rosenthal's $\ell^1$ theorem (L2): a bounded sequence has a weakly Cauchy subsequence or a subsequence equivalent to the $\ell^1$ basis. Kernel of the dichotomy: Ramsey theory on subsequences.
4. [MOVE:DUALIZE] Universality (L3): every separable Banach space embeds isometrically in $C[0,1]$ and is a quotient of $\ell^1$. Complemented subspaces, Pelczynski decomposition, $\ell^p$ and $c_0$ are prime (L2); Sobczyk's theorem and the failure of complementation of $c_0$ in $\ell^\infty$ (L2).
5. [MOVE:OBSTRUCT] The approximation property: when compact operators are limits of finite-rank ones. Grothendieck's reformulation; Enflo's counterexample and Szankowski's for $\mathcal B(H)$ (L1). The obstruction is a failure of finite-dimensional structure to assemble.
6. [NEW] Exotic spaces (L1-L2): Tsirelson's space (no $\ell^p$ or $c_0$ inside), hereditarily indecomposable spaces, Gowers's dichotomy, and the Argyros-Haydon space on which every operator is scalar plus compact. Say plainly what is built (a tree-indexed norm by iterated constraints) and why it kills operators.
7. [MOVE:CHARACTERIZE] Lipschitz-free spaces (L2): the universal Banach space $F(M)$ linearizing Lipschitz maps out of a pointed metric space $M$; Mazur-Ulam; the dictionary between metric and Banach structure, and the extreme point and approximation questions that are live now.

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — If $(e_n)$ is a Schauder basis, show that $\sup_n\|P_n\|<\infty$ by showing that $X$ is complete under the larger norm $|||x|||=\sup_n\|P_nx\|$ and applying the open mapping theorem to the identity map. *Why:* this is the proof that coordinates are continuous, used in every later basis argument.
**P2** [probe · counterexample · tags: OBSTRUCT] @beat-2 — Show that the vectors $s_n=e_1+\dots+e_n$ form a basis of $c_0$ that is not unconditional, using that $\|\sum a_ns_n\|=\sup_k|\sum_{n\ge k}a_n|$ and comparing the coefficients $a_n=(-1)^n$ with $a_n=1$ for $n\le N$. *Why:* shows a basis can exist and coordinates still not be summable in any order.
**P3** [wield · prove · tags: COMPACTIFY] @beat-3 — Prove that $\ell^1$ has the Schur property: weakly convergent sequences converge in norm. *Why:* a first gliding-hump argument, and the reason weak compactness in $\ell^1$ is subtle.
**P4** [wield · prove · tags: DUALIZE] @beat-4 — Show that every separable Banach space is a quotient of $\ell^1$ and embeds in $\ell^\infty$. *Why:* the two universality statements, with their dual pair of proofs.
**P5** [connect · explain · tags: COMPACTIFY] @beat-3 — Explain why the unit ball of a reflexive space is weakly sequentially compact, why the unit ball of $\ell^1$ is not, and what Rosenthal's theorem says it must contain instead. *Why:* ties the new theorem to the direct method of T09.02.
**P6** [probe · prove · tags: OBSTRUCT] @beat-5 — If $X$ has the approximation property and $T\colon Y\to X$ is compact, show $T$ is a norm limit of finite-rank operators. *Why:* the reason the property matters for compact operators.
**P7** [forge · prove · tags: CHARACTERIZE] @beat-7 — Show that the pair $(F(M),\delta)$ with the universal property for Lipschitz maps vanishing at the base point is unique up to isometric isomorphism. *Why:* practice CHARACTERIZE in a new setting before constructing anything.

## Leaves the reader with
- Terms: Schauder basis, basis constant, basic sequence, unconditional, weakly compact, Schur property, approximation property, hereditarily indecomposable, Lipschitz-free space.
- Results: Eberlein-Smulian; James (L2); Rosenthal's $\ell^1$ theorem (L2); every separable space is a quotient of $\ell^1$; Enflo's example exists (L1); scalar-plus-compact spaces exist (L1).

## Removal test
Without this rung the reader cannot read the structure-theory half of math.FA, and F2 candidates on Banach-space constructions are closed.

## Builder notes
Follow Albiac-Kalton chapters 1, 2, 3 and 5 for beats 1 to 4, Diestel for weak compactness, Godefroy-Kalton for beat 7. For beat 6 give the construction idea from the introduction to Argyros-Haydon; do not attempt the proof. Check the current status of the Lipschitz-free extreme point problem (Aliaga-Pernecka-Smith, arXiv:2412.04312) before writing it.

---

---
id: R-FA-02
title: 'Local theory of Banach spaces and high-dimensional convex geometry'
kind: field
hours: 22
requires: [R-FA-01, S29, T09.02]
destinations: [D-FA]
moves_used: [RANDOMIZE, DUALIZE, BOUND, EXTREMIZE, SYMMETRIZE]
cast: [function-spaces, gaussian-bell]
sources: ['Milman and Schechtman, Asymptotic Theory of Finite Dimensional Normed Spaces, LNM 1200, Springer 1986', 'Artstein-Avidan, Giannopoulos and Milman, Asymptotic Geometric Analysis, Part I, AMS 2015', 'Pisier, Grothendieck theorem, past and present, Bull. AMS 49 (2012)', 'Brazitikos, Giannopoulos, Valettas and Vritsiou, Geometry of Isotropic Convex Bodies, AMS 2014', 'Klartag and Lehec, arXiv:2412.15044']
---
# R-FA-02 Local theory of Banach spaces and high-dimensional convex geometry

## Purpose
The reader learns to study an infinite-dimensional space through its finite-dimensional subspaces, with dimension as a parameter and constants that do not depend on it. This is where functional analysis meets probability and convexity, and it opens the Bourgain slicing and KLS literature.

## Reader arrives knowing
- Structure of Banach spaces, weak compactness, bases (R-FA-01).
- Concentration of Lipschitz functions, sub-Gaussian bounds, nets, Johnson-Lindenstrauss (S29).
- Duality and convexity in Banach spaces (T09.02).

## Narrative arc
- Hook: every $n$-dimensional normed space is within distance $\sqrt n$ of Euclidean space, yet contains nearly Euclidean sections of dimension growing with $n$.
- Turn: randomness does the work; a random section of a convex body is round.
- Payoff: Dvoretzky-Milman, Grothendieck's inequality, and the statement that every convex body of volume one has a hyperplane section of volume bounded below by a universal constant (Klartag-Lehec 2024).
- Cliffhanger: a proof of slicing uses stochastic localization, which sits in stochastic analysis (S27).

## Beats
1. [NEW] Banach-Mazur distance and the John ellipsoid (L2): the maximal-volume ellipsoid in a symmetric convex body, $d(X,\ell_2^n)\le\sqrt n$. Kernel: a contact-point decomposition of the identity.
2. [MOVE:RANDOMIZE] Dvoretzky-Milman theorem (L3): the Gaussian concentration of a norm on the sphere plus a net argument gives a section of dimension about $\log n$ (times an accuracy factor) that is nearly Euclidean. Kernel: a Lipschitz function on the sphere is almost constant; almost constant on a net means almost constant everywhere.
3. [NEW] Type, cotype, Kahane's inequality (L3 for Hilbert and $L^p$ spaces); Maurey-Pisier: finite representability of $\ell^p$ (L2); what type and cotype say about averages of signs.
4. [MOVE:DUALIZE] Grothendieck's inequality (L3 for one proof, e.g. Krivine's): a bounded bilinear form on $\ell^\infty\times\ell^\infty$ is dominated by a Hilbert-space form up to a universal constant. Consequences: operators from $\ell^1$ to $\ell^2$ are absolutely summing; Pietsch factorization (L2); the cut norm in computer science (L1).
5. [MOVE:SYMMETRIZE] Volume ratio, Brunn-Minkowski via Prekopa-Leindler (L3), Santalo and the reverse Santalo inequality (statement, L1), Milman's $M$-ellipsoid and quotient-of-subspace theorem (L1). Kernel for Prekopa-Leindler: induction on dimension from one dimension.
6. [MOVE:BOUND] Isotropic position and the slicing problem (L2): the slicing constant $L_n$; Bourgain's $O(n^{1/4}\log n)$-type early bounds (L1), Klartag's $\sqrt{\log n}$ (2023), Guan's $\log\log n$ (2024) and the Klartag-Lehec resolution (2024), with the KLS isoperimetric conjecture as the sibling. Idea only: stochastic localization (L1).
7. [NEW] Metric embeddings (L2): Bourgain's embedding of an $n$-point metric space into $\ell_2$ with distortion $O(\log n)$; why $\ell_1$ and $\ell_2$ differ in embeddability, connecting to computer science and to nonlinear FA.

## Problems
**P1** [forge · prove · tags: EXTREMIZE] @beat-1 — Find the John ellipsoid of the cube $[-1,1]^n$ and of the cross-polytope, and show that the Banach-Mazur distance from $\ell_\infty^n$ to $\ell_2^n$ is exactly $\sqrt n$. *Why:* a worked case of John's theorem to see the $\sqrt n$ extremes.
**P2** [wield · prove · tags: RANDOMIZE] @beat-2 — Using concentration, show that a random $k$-dimensional section of $\ell_\infty^n$ is $2$-Euclidean for $k\le c\log n$. *Why:* the cleanest instance of Dvoretzky's theorem with explicit dimension.
**P3** [probe · prove · tags: BOUND] @beat-2 — Show that a $2$-Euclidean $k$-dimensional section of $\ell_\infty^n$ forces $n\ge e^{ck}$ (compare volumes of caps), and state Kashin's theorem that $\ell_1^n$ has Euclidean sections of dimension proportional to $n$. *Why:* shows the dimension in Dvoretzky is sharp for some bodies and not for others.
**P4** [wield · prove · tags: DUALIZE] @beat-3 — Use Khinchin's inequality to show that $L^p$ with $2\le p<\infty$ has type 2. *Why:* the standard computation behind type and cotype.
**P5** [forge · prove · tags: DUALIZE] @beat-4 — Derive from Grothendieck's inequality that every bounded operator $\ell^1\to\ell^2$ is $1$-summing. *Why:* the main structural consequence, and a template for factorization arguments.
**P6** [connect · explain · tags: SYMMETRIZE] @beat-5 — Deduce the isoperimetric inequality in $\mathbb R^n$ (volume against Minkowski content) from the Brunn-Minkowski inequality for compact sets. *Why:* returns the isoperimetric keystone in a Banach setting.
**P7** [probe · estimate · tags: BOUND] @beat-6 — Estimate the volume of central hyperplane sections of the volume-one cube (between $1$ and $\sqrt2$) and of the volume-one Euclidean ball (of order $\sqrt n$), and explain why the slicing problem asks for a lower bound. *Why:* calibrates what a universal constant means.

## Leaves the reader with
- Terms: Banach-Mazur distance, John position, Dvoretzky section, type, cotype, Grothendieck constant, isotropic position, slicing constant.
- Results: Dvoretzky-Milman (L3); Grothendieck's inequality (L3); Brunn-Minkowski; slicing holds with a universal constant (Klartag-Lehec, L1).

## Removal test
Without this rung the reader cannot enter the asymptotic-geometric-analysis half of the field, nor the high-dimensional convexity literature that D-MG and D-CS also use.

## Builder notes
Follow Milman-Schechtman for beats 1 to 3, Pisier's survey for beat 4, Artstein-Avidan et al. for beats 5 and 6. The slicing resolution is recent: re-check the status and any published version of arXiv:2412.15044 and 2412.09075 at build time, and state exactly which constants are known. Do not claim the KLS conjecture is solved; verify.

---

---
id: R-FA-03
title: 'Semigroups, interpolation and vector-valued analysis'
kind: field
hours: 22
requires: [S26, S22, T09.03]
destinations: [D-FA]
moves_used: [LINEARIZE, CHARACTERIZE, APPROXIMATE, FIX, TRANSFER]
cast: [exponential, string-drum-rod]
sources: ['Engel and Nagel, One-Parameter Semigroups for Linear Evolution Equations, GTM 194, Springer 2000', 'Pazy, Semigroups of Linear Operators and Applications to Partial Differential Equations, Springer 1983', 'Bergh and Lofstrom, Interpolation Spaces: An Introduction, Springer 1976', 'Hytonen, van Neerven, Veraar and Weis, Analysis in Banach Spaces, Vol. I, Springer 2016', 'Deimling, Nonlinear Functional Analysis, Springer 1985']
---
# R-FA-03 Semigroups, interpolation and vector-valued analysis

## Purpose
The reader learns the operator-side tools: how an evolution equation becomes a one-parameter family of operators, how norms are interpolated, how singular integrals act on Banach-space-valued functions, and how fixed-point methods enter. These tools carry most of the applied reach of functional analysis, and are the bridge to PDE.

## Reader arrives knowing
- Unbounded self-adjoint operators, quadratic forms, perturbation theory (S26).
- Interpolation by Riesz-Thorin and Marcinkiewicz, singular integrals, Fourier multipliers (S22).
- Spectrum, resolvent, compact operators, $e^{tA}$ for matrices (T09.03, exponential).

## Narrative arc
- Hook: the heat equation is $u'=\Delta u$. In what sense is $u(t)=e^{t\Delta}u_0$ a solution when $\Delta$ is unbounded?
- Turn: the right objects are semigroups and their generators, characterized by resolvent bounds.
- Payoff: well-posedness of linear evolution equations; interpolation to get optimal regularity; maximal regularity and vector-valued singular integrals.
- Cliffhanger: the Hilbert transform is bounded on $L^p(X)$ for a Banach space $X$ exactly when $X$ is UMD, a property that is structural, not technical.

## Beats
1. [MOVE:CHARACTERIZE] $C_0$-semigroups and generators (L3): exponential growth bound, generator closed and densely defined, the Hille-Yosida theorem for contraction semigroups, Lumer-Phillips. Kernel: the Yosida approximation $A_\lambda=\lambda A(\lambda-A)^{-1}$ is a bounded operator whose exponentials converge.
2. [MOVE:LINEARIZE] The abstract Cauchy problem (L2): mild and classical solutions, inhomogeneous equations, perturbation by bounded and relatively bounded operators, the Trotter-Kato approximation theorem. Examples: translation, heat and wave semigroups on $L^p$.
3. [NEW] Analytic semigroups (L2): sectorial generators, smoothing, fractional powers; the gap between spectral bound and growth bound; the Gearhart-Pruss theorem on Hilbert space (L1). The heat semigroup on $L^p$ as the model.
4. [MOVE:APPROXIMATE] Interpolation (L3 for the real $K$-method, L2 for the complex method): the $K$-functional, the spaces $(X_0,X_1)_{\theta,q}$, Lions-Peetre; Besov spaces as interpolation spaces of Sobolev spaces; Calderon's complex method and Stein interpolation. Kernel: $K(t,x)=\inf(\|x_0\|_{X_0}+t\|x_1\|_{X_1})$ reduces interpolation of operators to a pointwise inequality.
5. [MOVE:TRANSFER] Vector-valued analysis (L2): Bochner integral and $L^p(X)$, the Radon-Nikodym property, martingale type; UMD spaces and the boundedness of the Hilbert transform on $L^p(X)$ (Burkholder, Bourgain); maximal $L^p$-regularity and operator-valued Fourier multipliers (L1). Say what carries over from scalars and what does not.
6. [MOVE:FIX] Nonlinear functional analysis (L2): Banach and Schauder fixed-point theorems, Leray-Schauder degree, monotone operators (Minty-Browder), semilinear evolution equations by fixed point in $C([0,T];X)$. Pointer to Kadison-Singer and operator-theoretic problems that stay in F1.

## Problems
**P1** [forge · prove · tags: CHARACTERIZE] @beat-1 — Show that a bounded operator $A$ generates $e^{tA}$ and that $e^{tA}$ determines $A$ by $\lim_{t\to0}(e^{tA}x-x)/t$. *Why:* the trivial case of the generator correspondence, to be generalized.
**P2** [wield · compute · tags: LINEARIZE] @beat-2 — Write the heat semigroup on $L^2(\mathbb R)$ as a Fourier multiplier, verify the semigroup law and strong continuity, and identify the domain of its generator. *Why:* a worked $C_0$-semigroup with unbounded generator.
**P3** [probe · counterexample · tags: LINEARIZE] @beat-3 — Exhibit a semigroup on a Hilbert space whose spectral bound is smaller than its growth bound. *Why:* shows spectral conditions alone do not give stability.
**P4** [wield · prove · tags: APPROXIMATE] @beat-4 — Show that $(L^1,L^\infty)_{\theta,p}=L^{q}$ (Lorentz) with $1/q=1-\theta$ and $p=q$ by computing the $K$-functional. *Why:* recovers Marcinkiewicz interpolation as a special case.
**P5** [connect · explain · tags: TRANSFER] @beat-5 — Using that UMD spaces are reflexive (Maurey), explain why $L^1$ and $c_0$ are not UMD, and say which martingale-difference inequality fails. *Why:* the example behind the structural statement.
**P6** [wield · prove · tags: FIX] @beat-6 — Use the Banach fixed point theorem to show local well-posedness of $u_t=\Delta u+f(u)$ on the space of bounded uniformly continuous functions for $f$ Lipschitz. *Why:* a template for semilinear evolution problems.
**P7** [probe · explain · tags: FIX] @beat-6 — State where Schauder's theorem needs compactness and give a continuous self-map of the closed unit ball of $\ell^2$ with no fixed point (Kakutani's example). *Why:* shows what changes without finite dimension.

## Leaves the reader with
- Terms: $C_0$-semigroup, generator, mild solution, analytic semigroup, $K$-functional, interpolation space, Bochner space, UMD, fixed-point degree.
- Results: Hille-Yosida (L3); Trotter-Kato (L2); the $K$-method; Hilbert transform bounded on $L^p(X)$ iff $X$ is UMD (L1); Schauder fixed point.

## Removal test
Without this rung the reader cannot connect the abstract theory to PDE or probability, and the operator-theory half of F1 is closed.

## Builder notes
Engel-Nagel for beats 1 to 3, Bergh-Lofstrom for beat 4, Hytonen et al. for beat 5, Deimling for beat 6. The reader's invariant-subspace curiosity is served by the survey arXiv:2507.21834 (Chalendar and Partington). Distributions in depth (the skeleton's topological vector space topic) are deferred to the optional list and to S26; say so.

---

---
id: D-OA
title: 'Operator algebras'
arxiv: math.OA
msc: ['46L', '47L']
ladder: [S25, S19, R-OA-01, R-OA-02, R-OA-03, F1, F2]
optional: [S06, S36]
hours: 170
as_of: '2026-12'
---
# D-OA Operator algebras

## Scope
Operator algebras are algebras of bounded operators on Hilbert space that are closed in a topology, with the adjoint operation. There are two families. $C^*$-algebras (norm closed) are noncommutative topological spaces: by Gelfand, commutative ones are algebras of continuous functions. Von Neumann algebras (weakly closed) are noncommutative measure spaces. The field's major threads are the classification of simple nuclear $C^*$-algebras by $K$-theory and traces; the structure and rigidity of von Neumann algebras associated with groups and actions; free probability and its links with random matrices; noncommutative geometry and $KK$-theory; quantum groups and subfactors; and the links with quantum information through the Connes embedding problem. Neighbors: D-FA, D-GR (group $C^*$-algebras, amenability, property (T)), D-KT (operator $K$-theory), D-QA (quantum groups), D-PR (random matrices), D-MP, D-IT.

## The ladder
Trunk prerequisites: T09.01 to T09.04, T06.05.
1. S25 Operator algebras (22 h). $C^*$-algebras and von Neumann algebras, GNS, factors and types, group algebras.
2. S19 Geometric group theory (20 h). Amenability and property (T) are the group-theoretic inputs of the rigidity and classification theory.
3. R-OA-01 Nuclear $C^*$-algebras and classification (22 h). Completely positive maps, nuclearity, AF and Cuntz algebras, Elliott invariant, classification.
4. R-OA-02 Von Neumann algebras (22 h). Modular theory, Connes's injectivity theorem, Cartan subalgebras, Popa's deformation/rigidity, subfactors.
5. R-OA-03 Free probability and the Connes embedding problem (22 h). Freeness, random matrices, ultraproducts, MIP*=RE, strong convergence.
6. F1 Frontier map (20 h).
7. F2 Apprenticeship (40 h or more).
Total about 170 hours: the field's ladder is shorter than average because the shared rung S25 carries most of the breadth. The optional rungs S06 (for index theory and $K$-theory of operator algebras, the noncommutative geometry strand) and S36 (quantum groups and tensor categories, the subfactor strand) add about 44 hours. The skeleton's "noncommutative geometry, KK-theory and quantum groups" and "subfactors and quantum information" topics are therefore carried partly by optional rungs and partly by R-OA-02 and R-OA-03.

## Frontier seed
Dated 2026-12; items opened on arXiv unless marked.

### Landmark results
- **MIP* = RE and the refutation of Connes's embedding conjecture.** Ji, Natarajan, Vidick, Wright and Yuen show that the class of problems verifiable by a classical verifier interacting with multiple entangled provers equals the recursively enumerable languages; consequences include a negative answer to Tsirelson's problem and a refutation of Connes's embedding conjecture. arXiv:2001.04383 (2020).
- **Quasidiagonality of traces and the end of the classification programme for $\mathcal Z$-stable algebras.** Tikuisis, White and Winter show faithful traces on separable nuclear $C^*$-algebras in the UCT class are quasidiagonal, completing the classification of certain unital simple nuclear $C^*$-algebras and confirming Rosenberg's conjecture for discrete amenable groups. arXiv:1509.08318 (2015; Annals of Mathematics 185, 2017, from the DOI).
- **A new proof of the classification via homomorphisms.** Carrion, Gabe, Schafhauser, Tikuisis and White classify unital embeddings of separable nuclear algebras into unital simple nuclear algebras that absorb the Jiang-Su algebra, giving a new, essentially self-contained proof of the stably finite case of the unital classification theorem. arXiv:2307.06480 (2023).
- **Peterson-Thom conjecture resolved.** Hayes, Jekel and Kunnawalkam Elayavalli write that the conjecture was recently resolved by Belinschi-Capitaine and Bordenave-Collins independently, and use this to resolve the coarseness conjecture and to obtain structure results for free group factors. arXiv:2308.14109 (2023). The Bordenave-Collins paper on norms of matrix-valued polynomials in random unitaries and permutations is arXiv:2304.05714 (2023). [Belinschi-Capitaine id not opened.]
- **Strong convergence survey.** van Handel's survey of strong convergence of random matrices, applications to random graphs, hyperbolic surfaces and operator algebras. arXiv:2507.00346 (2025).
- **Popa's deformation/rigidity theory.** Popa's "Strong rigidity of $II_1$ factors arising from malleable actions of w-rigid groups I" proves a rigidity result for the position of $L(G)$ in cross-product factors and uses it to realize prescribed countable subgroups of $\mathbb R_+$ as fundamental groups. arXiv:math/0305306 (2003). Earlier than the fifteen-year window but the base of the field.
- **Classification of simple nuclear $C^*$-algebras by Elliott, Gong, Lin, Niu** and **nuclear dimension of simple algebras (Castillejos, Evington, Tikuisis, White, Winter)**: named in the sources above; not individually opened. [unverified]

### Active programs and open problems
- Whether $L(\mathbb F_2)\cong L(\mathbb F_3)$ (the free group factor problem) [from memory].
- Classification beyond the $\mathcal Z$-stable case, and the Toms-Winter conjecture's status in general (see R-OA-01) [not re-verified].
- Explicit non-embeddable factors after MIP*=RE; consequences for tensor-norm questions and for the Kirchberg conjecture.
- Consequences of strong convergence for free group factors and for amenable subalgebras of hyperbolic-group factors [from the search listing; not opened].
- Rigidity and $W^*$-superrigidity for further families of groups and actions; type III classification (Popa, Ioana, Houdayer, Vaes and others) [from memory].

### On-ramps
Brown and Ozawa, *$C^*$-Algebras and Finite-Dimensional Approximations*, GSM 88. Rordam, Larsen and Laustsen, *An Introduction to $K$-Theory for $C^*$-Algebras*. Anantharaman and Popa, *An Introduction to $II_1$ Factors* (draft). Nica and Speicher, *Lectures on the Combinatorics of Free Probability*. Mingo and Speicher, *Free Probability and Random Matrices*. Jones and Sunder, *Introduction to Subfactors*. Van Handel's survey above.

### Where the field talks
arXiv math.OA (cross-lists math.FA, math.GR, math.PR, quant-ph); journals Journal of Functional Analysis, Communications in Mathematical Physics, Advances in Mathematics, Inventiones and Annals for the major results; the Oberwolfach operator-algebra meetings and the annual Great Plains Operator Theory Symposium [from memory].

## F1 Frontier map: instructions for this field
Search arXiv math.OA over the last 24 months, with cross-lists. Verify first the Peterson-Thom attributions by opening Belinschi-Capitaine, and check whether the list of consequences has grown. Track the classification programme (post-classification structure, non-$\mathcal Z$-stable cases), the status of the Connes embedding aftermath (MIP*=RE journal version and follow-ups), free probability and strong convergence, and rigidity in type II and III. Tie each thread to R-OA-01 to R-OA-03; flag $KK$-theory, quantum groups and subfactor planar-algebra work as needing the optional rungs.

## F2 Apprenticeship: candidate papers and starter questions
Candidates (refresh at build time):
1. Tikuisis-White-Winter, arXiv:1509.08318. Reproduce the step from traces to quasidiagonality in a simple case.
2. Hayes-Jekel-Kunnawalkam Elayavalli, arXiv:2308.14109, with the Bordenave-Collins paper for the input. Reproduce the derivation of one consequence from the Peterson-Thom statement.
3. Section 1 of Popa, arXiv:math/0305306. Reproduce the spectral gap rigidity step.
4. Haagerup-Thorbjornsen (Annals 162, 2005) for strong convergence for a reader with R-OA-03.
Starter exercises:
- Simulate GUE matrices and measure the operator norm of a polynomial against its limit in $L(\mathbb F_2)$; fit the rate. Computation; the theory gives the limit.
- Compute the Elliott invariant of a family of explicit crossed products. Known for many; check.
- Compute free cumulants of a polynomial in two free semicirculars. Known.
- Compute quantum correlation values for small games (Tsirelson bounds). Known; good computational work.
- State and test a variation of Popa's spectral gap criterion for a family of actions you can define. Possibly open; search first.

## Honest notes
- The ladder does not reach the proofs of the classification theorem, the full proof of MIP*=RE, or Popa's most technical results. It does reach the statements, the vocabulary, and one or two arguments per thread.
- I merged "free probability" and "subfactors and quantum information" differently from the skeleton: subfactors sit inside R-OA-02 as one beat; quantum information sits inside R-OA-03 via the Connes problem. $KK$-theory and noncommutative geometry are not given a rung; they are optional via S06 and left to F1.
- The total of 170 hours is under the 200 to 300 hour planning range because S25 carries breadth; a reader who wants noncommutative geometry should add S06 and a later rung.
- Unverified: Elliott-Gong-Lin-Niu and Castillejos et al. details; the Belinschi-Capitaine identifier; the free group factor problem's status.

---

---
id: R-OA-01
title: 'Nuclear C*-algebras and their classification'
kind: field
hours: 22
requires: [S25, T09.04]
destinations: [D-OA]
moves_used: [APPROXIMATE, ENCODE, CHARACTERIZE, DENSIFY, OBSTRUCT]
cast: [function-spaces, circle]
sources: ['Brown and Ozawa, C*-Algebras and Finite-Dimensional Approximations, GSM 88, AMS 2008', 'Rordam, Larsen and Laustsen, An Introduction to K-Theory for C*-Algebras, LMS Student Texts 49, 2000', 'Rordam and Stormer, Classification of Nuclear C*-Algebras: Entropy in Operator Algebras, Springer 2002', 'Tikuisis, White and Winter, Quasidiagonality of nuclear C*-algebras, arXiv:1509.08318 (Ann. Math. 2017)', 'Carrion, Gabe, Schafhauser, Tikuisis and White, Classifying *-homomorphisms I, arXiv:2307.06480']
---
# R-OA-01 Nuclear C*-algebras and their classification

## Purpose
The reader learns the working core of the Elliott programme: which C*-algebras are well approximated by finite-dimensional ones, how K-theory and traces separate them, and what the classification theorem for simple nuclear algebras says and who proved which part. This opens the classification literature and the $C^*$ side of noncommutative geometry.

## Reader arrives knowing
- Gelfand-Naimark, states, GNS, group and crossed-product $C^*$-algebras, K-theory at level L2 (S25).
- Spectral theorem and functional calculus (T09.04).
- Direct limits as COMPLETE applied to algebras (T06.05 spirit).

## Narrative arc
- Hook: a commutative $C^*$-algebra is a space. A noncommutative one is a space with no points. Can we still tell two of them apart by computable invariants?
- Turn: when the algebra is approximable by matrix algebras, K-theory and traces already remember everything (Elliott).
- Payoff: the classification of unital simple separable nuclear $\mathcal Z$-stable $C^*$-algebras satisfying the UCT by their Elliott invariant.
- Cliffhanger: why $\mathcal Z$-stability is needed: algebras exist that are not distinguished by this invariant.

## Beats
1. [NEW] Completely positive maps (L3): Stinespring dilation, Arveson extension, Choi-Effros; the min and max tensor products. Kernel of Stinespring: a GNS construction for a completely positive map.
2. [MOVE:APPROXIMATE] Nuclearity (L2): the completely positive approximation property (maps through matrix algebras that tend to the identity pointwise); $C^*_r(G)$ nuclear for amenable $G$; the equivalence of nuclear, CPAP and injective bidual (Choi-Effros, Kirchberg); exactness (L1).
3. [MOVE:ENCODE] AF algebras (L3): Bratteli diagrams; the dimension group $(K_0,K_0^+,[1])$ is a complete invariant (Elliott). Kernel: an intertwining argument shuffles two inductive sequences until they interleave.
4. [NEW] Cuntz algebras $\mathcal O_n$ and purely infinite simple algebras (L2); computation of their $K$-theory; the Kirchberg-Phillips theorem classifying simple separable nuclear purely infinite algebras by KK-equivalence (statement). The universal coefficient theorem (UCT) as the bridge from KK to K-theory.
5. [MOVE:OBSTRUCT] The Elliott invariant (K-theory, traces, and their pairing) and what can go wrong (L2): the Jiang-Su algebra $\mathcal Z$ and $\mathcal Z$-stability; Villadsen's examples with rising dimension drop; nuclear dimension; Toms-Winter conjecture (statement). Dimension growth is the obstruction.
6. [MOVE:CHARACTERIZE] The classification theorem and its proof architecture (L1-L2): Elliott, Gong, Lin, Niu for the finite case; Tikuisis-White-Winter for quasidiagonality of traces; Castillejos, Evington, Tikuisis, White and Winter for nuclear dimension; Carrion-Gabe-Schafhauser-Tikuisis-White for a new self-contained approach via classifying $*$-homomorphisms. Read the introductions to place each step.

## Problems
**P1** [forge · prove · tags: APPROXIMATE] @beat-1 — A completely positive map $\varphi\colon A\to B(H)$ factors as $V^*\pi(\cdot)V$ with $\pi$ a representation. Prove it for $A=M_n$ by constructing the Hilbert space from $\varphi$. *Why:* the finite-dimensional instance of Stinespring.
**P2** [wield · prove · tags: APPROXIMATE] @beat-2 — Show that $C(X)$ for $X$ compact Hausdorff is nuclear by constructing the approximating maps from a partition of unity. *Why:* the first nuclear algebra and the template for the CPAP.
**P3** [wield · compute · tags: ENCODE] @beat-3 — Compute $(K_0,K_0^+,[1])$ for the UHF algebra $M_{2^\infty}$ and show it is not isomorphic to $M_{3^\infty}$. *Why:* the classical rigidity example for the AF invariant.
**P4** [wield · compute · tags: ENCODE] @beat-4 — Compute $K_0(\mathcal O_n)$ and $K_1(\mathcal O_n)$ from the Cuntz relations and the exact sequence for the Toeplitz extension. *Why:* a worked K-theory computation in a purely infinite algebra.
**P5** [probe · explain · tags: OBSTRUCT] @beat-5 — Say what in the Elliott invariant fails to separate algebras without $\mathcal Z$-stability, using the description of Villadsen's construction in the sources. *Why:* shows why a hypothesis is needed, not decorative.
**P6** [connect · critique · tags: CHARACTERIZE] @beat-6 — From the abstracts of the cited papers, say what each of the four papers adds to the classification theorem and which hypothesis each removes or proves. *Why:* practice placing a new paper on the map from its abstract.

## Leaves the reader with
- Terms: completely positive, Stinespring, nuclear, CPAP, AF algebra, dimension group, Cuntz algebra, UCT, Jiang-Su algebra, $\mathcal Z$-stable, nuclear dimension, Elliott invariant.
- Results: Stinespring (L3); amenable groups give nuclear reduced algebras (L2); Elliott's classification of AF algebras (L3); Kirchberg-Phillips (L2 statement); classification of simple nuclear $\mathcal Z$-stable UCT algebras (L1-L2).

## Removal test
Without this rung the reader cannot read the classification literature, the largest sustained programme in the field in the last twenty years.

## Builder notes
Follow Brown-Ozawa chapters 1 to 3 and Rordam-Larsen-Laustsen for K-theory; Rordam-Stormer for the programme as of 2002. For beat 6 read the introductions of the cited papers rather than reproducing proofs; confirm the current statement and any published versions of arXiv:2307.06480 at build time. Attributions of the classification theorem are spread over many authors; cite from the introductions, not from memory.

---

---
id: R-OA-02
title: 'Von Neumann algebras: modular theory, injectivity, subfactors and rigidity'
kind: field
hours: 22
requires: [S25, T09.04]
destinations: [D-OA]
moves_used: [SYMMETRIZE, CHARACTERIZE, DEFORM, OBSTRUCT, TRANSLATE]
cast: [figure-eight, function-spaces]
sources: ['Takesaki, Theory of Operator Algebras II, Springer 2003', 'Anantharaman and Popa, An Introduction to II_1 Factors, draft available from the authors', 'Jones and Sunder, Introduction to Subfactors, LMS Lecture Notes 234, 1997', 'Connes, Classification of injective factors, Ann. Math. 104 (1976)', 'Popa, Strong rigidity of II_1 factors arising from malleable actions of w-rigid groups I, arXiv:math/0305306']
---
# R-OA-02 Von Neumann algebras: modular theory, injectivity, subfactors and rigidity

## Purpose
The reader learns the structural core of von Neumann algebras beyond S25: modular theory, which controls type III; Connes's theorem that injective factors are hyperfinite; Jones's index theory; and Popa's deformation/rigidity method, in which group-theoretic properties of $G$ are read from the factor $L(G)$. This opens the rigidity literature and, with S19, the link to geometric group theory.

## Reader arrives knowing
- Double commutant theorem, factors and types, traces, group von Neumann algebras $L(G)$ (S25).
- Amenability and property (T) of groups at the level of statements (S25, S19 light).
- Unbounded operators and the spectral theorem (T09.04).

## Narrative arc
- Hook: a group $G$ gives a factor $L(G)$. When $G$ is the free group on two generators, what does $L(G)$ remember about $G$?
- Turn: for most types of group the factor remembers little (Connes: amenable ones all give the same factor), but for groups with property (T) or with an action, deformation techniques recover remarkable information.
- Payoff: strong rigidity; a first look at classification by invariants of II$_1$ factors.
- Cliffhanger: whether $L(\mathbb F_2)$ and $L(\mathbb F_3)$ are isomorphic is still open, and free probability (R-OA-03) is the main approach.

## Beats
1. [NEW] Comparison of projections and the type classification (L3 for II$_1$; L2 for II$_\infty$ and III): dimension functions, the trace, the fundamental group of a II$_1$ factor. Kernel: a finite factor admits a unique trace because projections are comparable.
2. [MOVE:SYMMETRIZE] Modular theory (L2): a faithful normal state, the operator $S$, polar decomposition $S=J\Delta^{1/2}$, the Tomita-Takesaki theorem $\Delta^{it}M\Delta^{-it}=M$, the KMS condition, Connes's cocycle theorem; types III$_\lambda$ (L1). Idea: the modular flow is the time evolution that makes the state an equilibrium state.
3. [MOVE:CHARACTERIZE] Amenability and injectivity (L2): Connes's theorem that injective factors with separable predual are hyperfinite, so $L(G)\cong R$ for every amenable ICC group. Proof ideas only (L1): reduction to the II$_1$ case, then approximation by finite-dimensional subalgebras using the injectivity.
4. [NEW] Group measure space construction and Cartan subalgebras (L2): crossed products by free ergodic probability-measure-preserving actions; the Feldman-Moore correspondence with orbit equivalence relations; Connes's correspondences (bimodules).
5. [MOVE:DEFORM] Popa's deformation/rigidity (L2): malleable deformations of Bernoulli shifts, spectral gap and relative property (T), intertwining by bimodules; Popa's results on $L(G)$ for $G$ with infinite normal subgroup having relative property (T), including prescribing fundamental groups. State precisely what the deformation is, what the rigidity is, and how they are played against each other.
6. [MOVE:OBSTRUCT] Free group factors (L2): $L(\mathbb F_n)$ is a prime (Ge), solid (Ozawa), strongly solid (Ozawa-Popa, L1); no Cartan subalgebra (Voiculescu, L1). The obstruction is a failure of approximation that cannot be removed by passing to subalgebras.
7. [MOVE:TRANSLATE] Subfactors and the Jones index (L2): the basic construction, the index $[N\subseteq M]$ is in $\{4\cos^2(\pi/n)\}\cup[4,\infty]$; Temperley-Lieb and the Jones polynomial (L1); the dictionary to tensor categories and planar algebras (S36).

## Problems
**P1** [forge · prove · tags: SYMMETRIZE] @beat-1 — Show that a II$_1$ factor has a unique tracial state, using comparison of projections. *Why:* the structural input for every later analysis.
**P2** [wield · compute · tags: SYMMETRIZE] @beat-2 — For $M=M_n(\mathbb C)$ with the state $\varphi=\operatorname{tr}(h\,\cdot)$, compute $\Delta$, $J$ and the modular flow, and check KMS. *Why:* the finite-dimensional case of Tomita-Takesaki.
**P3** [wield · prove · tags: CHARACTERIZE] @beat-3 — Show that $L(\mathbb Z)$ is abelian and that $L(S_\infty^{\mathrm{fin}})$, for the finitely supported permutations of $\mathbb N$, is hyperfinite. *Why:* first instances of amenable-to-hyperfinite.
**P4** [forge · prove · tags: OBSTRUCT] @beat-6 — Show that $L(\mathbb F_2)$ does not have property $\Gamma$, and deduce that it is not isomorphic to $R$. *Why:* Murray and von Neumann's first non-hyperfinite factor argument.
**P5** [wield · compute · tags: TRANSLATE] @beat-7 — Compute the index of $M_n\subseteq M_{nk}$ and of $N\subseteq N\rtimes G$ for a finite outer action. *Why:* examples of the index.
**P6** [probe · explain · tags: DEFORM] @beat-5 — Explain, from the introduction of Popa's paper, what a deformation is, what it deforms, and which property of the group makes it rigid. *Why:* the kernel of the method before reading the technical sections.

## Leaves the reader with
- Terms: modular operator, modular flow, KMS state, injective, hyperfinite, Cartan subalgebra, orbit equivalence, malleable deformation, intertwining, Jones index, basic construction.
- Results: Tomita-Takesaki (L2); Connes's injective classification (L2); Popa's rigidity (L2); the index spectrum below 4 (L2).

## Removal test
Without this rung the reader cannot read the rigidity and subfactor strands, or the type III and ergodic-theory links.

## Builder notes
Follow Anantharaman-Popa for beats 1, 3 to 6, Takesaki for modular theory, Jones-Sunder for beat 7. The statements attributed in beat 6 are classical and should be confirmed against Anantharaman-Popa before writing. The Popa paper cited is part I; its abstract is the source for the prescribed-fundamental-group statement.

---

---
id: R-OA-03
title: 'Free probability, random matrices and the Connes embedding problem'
kind: field
hours: 22
requires: [S25, R-OA-02, T06.09]
destinations: [D-OA]
moves_used: [RANDOMIZE, ENCODE, TRANSLATE, OBSTRUCT, BOUND]
cast: [gaussian-bell, random-walk]
sources: ['Nica and Speicher, Lectures on the Combinatorics of Free Probability, LMS Lecture Notes 335, 2006', 'Mingo and Speicher, Free Probability and Random Matrices, Fields Institute Monographs 35, Springer 2017', 'Haagerup and Thorbjorensen, A new application of random matrices, Ann. Math. 162 (2005)', 'Ji, Natarajan, Vidick, Wright and Yuen, MIP*=RE, arXiv:2001.04383', 'Bordenave and Collins, arXiv:2304.05714, and van Handel, The strong convergence phenomenon, arXiv:2507.00346']
---
# R-OA-03 Free probability, random matrices and the Connes embedding problem

## Purpose
The reader learns free independence as a second kind of independence, its identification with large random matrices, and how that circle of ideas ties operator algebras to quantum information through the Connes embedding problem. This opens the free-probability literature, the strong-convergence results of the last few years, and the 2020 refutation of Connes's conjecture.

## Reader arrives knowing
- Group von Neumann algebras, traces, factors, ultraproducts at the level needed (S25, R-OA-02).
- The central limit theorem by moments and Gaussians (T06.09, gaussian-bell).
- Random walks and counting paths (random-walk).

## Narrative arc
- Hook: two large independent random matrices have eigenvalue distributions that combine by a rule other than convolution.
- Turn: the rule is free convolution; the limit objects are operators in $L(\mathbb F_n)$.
- Payoff: strong convergence, and the statement that the Connes embedding conjecture is false.
- Cliffhanger: the refutation comes through complexity theory, not through operator algebras, and the proof gives no explicit counterexample, as far as the author knows; check at build time.

## Beats
1. [NEW] Free independence (L3): noncommutative probability spaces; free products; the free central limit theorem and the semicircle law by non-crossing partitions; free cumulants (L2). Kernel: moments of a free pair are determined by moments of each by a universal polynomial recursion.
2. [MOVE:RANDOMIZE] Random matrices (L3 for two Gaussian matrices): Wigner's law by moments; Voiculescu's asymptotic freeness of independent GUE matrices; free convolution, Cauchy transform and $R$-transform (L2). Kernel: the genus expansion shows only planar pairings contribute at leading order.
3. [NEW] Free group factors (L2): $L(\mathbb F_n)$ as generated by free semicircular or Haar unitary elements; Dykema's free-product formulas and the interpolated free group factors; free entropy and its use (L1); the isomorphism problem $L(\mathbb F_2)$ versus $L(\mathbb F_3)$ (open).
4. [MOVE:ENCODE] Ultraproducts and the Connes embedding conjecture (L2): $R^\omega$; every separable II$_1$ factor embeds in $R^\omega$ (Connes's question); equivalences with Kirchberg's QWEP conjecture and with Tsirelson's problem on quantum correlations (L1-L2).
5. [MOVE:OBSTRUCT] Quantum correlations and MIP*=RE (L1-L2): the sets $C_q\subseteq C_{qa}\subseteq C_{qc}$; nonlocal games; the theorem that entangled provers capture all recursively enumerable languages; consequence: the conjecture is false. Describe the proof architecture (compression of games, self-reference by Turing machines) and the part that is operator-algebraic.
6. [MOVE:BOUND] Strong convergence (L2): Haagerup-Thorbjornsen's norm convergence for independent GUE matrices; the extension to random unitaries and permutations by Bordenave-Collins; the Peterson-Thom conjecture and its resolution (Belinschi-Capitaine and Bordenave-Collins), with consequences for free group factors (Hayes-Jekel-Kunnawalkam Elayavalli). Place each result by its abstract.

## Problems
**P1** [forge · prove · tags: ENCODE] @beat-1 — Show from the definition of freeness that if $a,b$ are free and centered then $\varphi(abab)=0$ while $\varphi(aabb)=\varphi(a^2)\varphi(b^2)$. *Why:* exhibits the non-commutative moment rule.
**P2** [wield · compute · tags: RANDOMIZE] @beat-2 — Compute the moments of the semicircle law by counting non-crossing pairings and match with the Catalan numbers. *Why:* ties free CLT to a cast character.
**P3** [forge · prove · tags: RANDOMIZE] @beat-2 — For GUE matrices, show that the expectation of the normalized trace of $X^{2k}$ converges to the Catalan number $C_k$. *Why:* Wigner's law in its moment form, the base case of asymptotic freeness.
**P4** [connect · explain · tags: TRANSLATE] @beat-4 — Translate the statement "$M$ embeds in $R^\omega$" into a statement about approximating moments of finite families of elements in $M$ by moments of matrices. *Why:* the reformulation that makes the link to random matrices and to correlations.
**P5** [probe · counterexample · tags: OBSTRUCT] @beat-5 — Find a quantum correlation (a Bell-type game) with a gap between the classical and the entangled value and compute it. *Why:* the simplest object in the MIP* story.
**P6** [probe · critique · tags: BOUND] @beat-6 — State what the Peterson-Thom conjecture says about subalgebras of $L(\mathbb F_n)$ and say, from the abstract of Hayes-Jekel-Kunnawalkam Elayavalli, what the resolution is used for. *Why:* reading a recent abstract and extracting the statement.

## Leaves the reader with
- Terms: free independence, semicircular, free cumulant, free convolution, asymptotic freeness, ultraproduct, QWEP, quantum correlation set, strong convergence.
- Results: free CLT (L3); Wigner's law and asymptotic freeness of GUEs (L3 for pairs); the Connes embedding conjecture is false (L1); strong convergence of GUEs and its extensions (L1).

## Removal test
Without this rung the reader cannot read the free-probability and quantum-information strands of the field, nor connect D-OA with D-PR and D-IT.

## Builder notes
Follow Nica-Speicher for beat 1 and Mingo-Speicher for beat 2. For beat 5 use the introduction of arXiv:2001.04383 and a survey of the Tsirelson and Connes connections; check at build time whether a journal version has appeared. For beat 6, van Handel's survey is the guide; verify the Peterson-Thom resolution attributions against the cited abstracts.

---

---
id: D-SP
title: 'Spectral theory'
arxiv: math.SP
msc: ['35P', '47A10', '81Q10', '58J50']
ladder: [S07, S26, R-SP-01, R-SP-02, R-SP-03, F1, F2]
optional: [S25, S22]
hours: 175
as_of: '2026-12'
---
# D-SP Spectral theory

## Scope
Spectral theory asks what the spectrum of a linear operator, usually a differential or difference operator, says about it, and conversely which operators have which spectra. Its main subfields are Schrodinger operators (bound states, essential spectrum, quasi-periodic and random potentials, localization), spectral geometry (eigenvalues and eigenfunctions of the Laplacian on manifolds and graphs, the Weyl law, nodal sets, quantum chaos), scattering theory and resonances, and random operators and universality. Neighbors: D-FA (abstract operator theory), D-MP (quantum mechanics, many-body systems), D-AP (PDE), D-DG (Riemannian geometry), D-DS (dynamics), D-PR (random matrices) and D-NTB (arithmetic quantum chaos).

## The ladder
Trunk prerequisites: T09.03, T09.04, T09.08, T08.08, T09.10. A reader who skipped Book 9 must read T09.03, T09.04 and T09.08 first.
1. S07 Elliptic operators on manifolds and Hodge theory (22 h). Sobolev spaces, parametrices, Fredholm property, the heat kernel and its expansion on a manifold.
2. S26 Spectral theory and microlocal analysis (24 h). The spectral theorem in full, perturbation theory, Schrodinger operators, pseudodifferential and semiclassical tools, Weyl's law.
3. R-SP-01 One-dimensional Schrodinger operators and quasi-periodic spectra (22 h). Weyl theory, Floquet-Bloch, Lyapunov exponents, almost Mathieu, Avila's global theory.
4. R-SP-02 Random operators: Anderson localization and universality (22 h). Wegner and Combes-Thomas, fractional moments, multiscale analysis, Bernoulli models, band matrices.
5. R-SP-03 Eigenfunctions, quantum chaos and resonances (22 h). Weyl and wave trace, nodal sets, quantum ergodicity, resonances and the fractal uncertainty principle.
6. F1 Frontier map (20 h).
7. F2 Apprenticeship (40 h or more).
Total about 175 hours, below the typical range. The optional shared rungs S25 (operator algebras: $C^*$-algebras of operators, used for the algebraic approach to spectra) and S22 (harmonic analysis: used for restriction estimates and eigenfunction bounds) add about 46 hours, and a reader headed for eigenfunction $L^p$ bounds or Strichartz-style analysis should take S22.

## Frontier seed
Dated 2026-12; items opened on arXiv unless marked.

### Landmark results
- **Global theory of one-frequency Schrodinger operators.** Avila studies one-frequency operators with analytic potential, proving stratified analyticity of the Lyapunov exponent and that the boundary of nonuniform hyperbolicity is of codimension at most one, hence typically countable. arXiv:0905.3902 (2009).
- **The Ten Martini Problem.** Avila and Jitomirskaya prove that the spectrum of the almost Mathieu operator is a Cantor set for every nonzero coupling and every irrational frequency. arXiv:math/0503363 (2005).
- **Nodal sets of Laplace eigenfunctions.** Logunov proves a polynomial upper bound $C\lambda^\alpha$, $\alpha>1/2$, on the Hausdorff measure of the nodal set on a smooth compact manifold of dimension at least three (arXiv:1605.02587), and the lower bound $c\sqrt\lambda$ in Yau's conjecture and Nadirashvili's conjecture (arXiv:1605.02589), 2016.
- **Spectral gaps without the pressure condition.** Bourgain and Dyatlov prove that every convex co-compact hyperbolic surface has an essential spectral gap, by a new fractal uncertainty principle for $\delta$-regular sets with $\delta<1$. arXiv:1612.09040 (2016; Annals of Mathematics 187, 2018, from the DOI).
- **Semiclassical measures on hyperbolic surfaces have full support.** Dyatlov and Jin show every semiclassical measure of Laplace eigenfunctions on a compact hyperbolic surface covers the whole cosphere bundle, using the fractal uncertainty principle. arXiv:1705.05019 (2017; Acta Mathematica 220, 2018, from the DOI).
- **Localization for the Bernoulli Anderson model.** Ding and Smart prove that near the spectral edge the resolvent decays exponentially for the two-dimensional Bernoulli model, hence almost-sure Anderson localization there. arXiv:1809.09041 (2018). Follow-ups in other dimensions appeared in search results but were not opened.
- **Near optimal spectral gaps for hyperbolic surfaces.** Hide and Magee show that random high-degree covers of a finite-area non-compact hyperbolic surface add almost surely no new small eigenvalues, hence closed hyperbolic surfaces of growing genus with first eigenvalue approaching $1/4$. arXiv:2107.05292 (2021; Annals 198, 2023, from the page address).
- **Delocalization of 1D random band matrices.** Yau and Yin prove delocalization, quantum unique ergodicity and GUE local statistics in the bulk for band width $W>N^{1/2+c}$. arXiv:2501.01718 (2025). Drogin proves localization for $W^2$ small compared to $N$ at exponential scale $W^2$, which together confirms the localization-delocalization transition for a broad class. arXiv:2508.05802 (2025).

### Active programs and open problems
- Delocalization in the Anderson model on $\mathbb Z^d$, $d\ge3$ [from memory].
- Quantum unique ergodicity on general negatively curved manifolds; Rudnick-Sarnak conjecture [from memory; Dyatlov's survey arXiv:2103.08093 is the guide].
- Selberg-type spectral gap conjecture $1/4$ for random and arithmetic surfaces; optimal essential gap for resonances.
- Sharp nodal-set bounds: Yau's conjecture in the smooth case (the gap between Logunov's upper and lower exponents) [from the abstracts].
- Spectral type for quasi-periodic operators beyond the analytic one-frequency case [from memory].
- Universality of local eigenvalue statistics for sparse and structured random operators.

### On-ramps
Reed and Simon IV. Teschl, *Mathematical Methods in Quantum Mechanics*, GSM 157. Damanik and Fillman, *One-Dimensional Ergodic Schrodinger Operators I*, GSM 221. Aizenman and Warzel, *Random Operators*, GSM 168. Dyatlov and Zworski, *Mathematical Theory of Scattering Resonances*, GSM 200. Zworski, *Semiclassical Analysis*, GSM 138. Sogge, *Hangzhou Lectures on Eigenfunctions of the Laplacian*. Dyatlov, "Around quantum ergodicity", arXiv:2103.08093.

### Where the field talks
arXiv math.SP (cross-lists math.AP, math.MP, math.DS, math.PR); journals Communications in Mathematical Physics, Duke, Inventiones, Annals, Annales Henri Poincare, Journal of Spectral Theory; the Spectral Theory and Mathematical Physics meetings and the QMath conferences [from memory].

## F1 Frontier map: instructions for this field
Search arXiv math.SP and cross-lists for the last 24 months. Check the status of QUE, of the Bernoulli Anderson model beyond two dimensions, of random-band-matrix transition results, of spectral gaps for random and arithmetic surfaces and of Logunov-type nodal-set results; open each paper before stating it. Cover the four strands (Schrodinger and quasi-periodic, random, geometric, resonances) and tie each to R-SP-01 to R-SP-03; say where the ladder stops (for instance fractal uncertainty needs S26 plus extra dynamics).

## F2 Apprenticeship: candidate papers and starter questions
Candidates (refresh at build time):
1. Logunov, arXiv:1605.02589 (lower bound). Reproduce the reduction to a harmonic-function statement and the ingredients of the proof.
2. Ding-Smart, arXiv:1809.09041. Reproduce the structure of the argument: scale induction and the Bernoulli substitute for Wegner.
3. Avila, arXiv:0905.3902. Reproduce the quantization of acceleration and the convexity of $L$ in the imaginary phase.
4. Section 1 of Dyatlov's survey as a guide, then the intro of Dyatlov-Jin.
Starter exercises:
- Compute the spectrum of almost Mathieu for rational approximants and plot the butterfly; estimate gap widths. Known; computation.
- Measure localization length of 1D band matrices numerically against $W^2$. Known heuristically; compare with Drogin.
- Compute the lowest resonances of a hyperbolic cylinder or funnel surface numerically. Probably known; check.
- Compute nodal-set lengths of random eigenfunctions on the torus and compare to $\sqrt\lambda$. Known.
- Test a variation of the Wegner estimate for a correlated potential. Possibly open for specific families; search first.

## Honest notes
- The ladder reaches the language and main arguments of each strand but not the technical machinery of fractal uncertainty, Avila's global theory proofs or multiscale analysis proofs in full; they are given at L1 to L2.
- The skeleton's topic "scattering theory and resonances" is placed as one beat of R-SP-03 and in S26's scattering content, not as its own rung; the research on that strand is large.
- The 175-hour total is under the 200 to 300 hour range.
- Unverified: journal data for Ten Martini and Avila; the status of Bernoulli localization in higher dimensions; "from memory" items.

---

---
id: R-SP-01
title: 'One-dimensional Schrodinger operators and quasi-periodic spectra'
kind: field
hours: 22
requires: [S26, T09.03, T09.04]
destinations: [D-SP]
moves_used: [SPLIT, SYMMETRIZE, LINEARIZE, EXTEND, OBSTRUCT]
cast: [circle, oscillator, maps-of-circle]
sources: ['Damanik and Fillman, One-Dimensional Ergodic Schrodinger Operators I: General Theory, GSM 221, AMS 2022', 'Teschl, Mathematical Methods in Quantum Mechanics, 2nd ed., GSM 157, AMS 2014', 'Avila and Jitomirskaya, The Ten Martini Problem, arXiv:math/0503363 (Ann. Math. 2009)', 'Avila, Global theory of one-frequency Schrodinger operators I, arXiv:0905.3902 (Acta Math. 2015)', 'Reed and Simon, Methods of Modern Mathematical Physics IV: Analysis of Operators, Academic Press 1978']
---
# R-SP-01 One-dimensional Schrodinger operators and quasi-periodic spectra

## Purpose
The reader learns the one-dimensional theory completely: spectral measures through transfer matrices and Weyl functions, periodic and quasi-periodic potentials, Lyapunov exponents, and Avila's global theory. It is the part of spectral theory where sharp, complete answers exist, and it supplies the vocabulary of the random-operator and quasi-periodic literature.

## Reader arrives knowing
- Self-adjointness, the spectral theorem and spectral measures for unbounded operators, quadratic forms, perturbation theory (S26).
- Compact and Sturm-Liouville operators, resolvent (T09.03, T09.04).
- Rotations of the circle as dynamics (maps-of-circle).

## Narrative arc
- Hook: electrons in a crystal fill energy bands; with a second incommensurate period the spectrum becomes a Cantor set (Hofstadter's butterfly).
- Turn: the spectrum is controlled by one number, the Lyapunov exponent of a product of random-looking $2\times2$ matrices.
- Payoff: the Ten Martini problem, and the trichotomy subcritical, critical, supercritical from Avila's global theory.
- Cliffhanger: in dimension two everything above breaks, because transfer matrices disappear.

## Beats
1. [NEW] Jacobi matrices and Weyl theory (L3): $H=\Delta+V$ on $\ell^2(\mathbb Z)$ and $\ell^2(\mathbb N)$; the spectral measure of $\delta_0$, the $m$-function as a Herglotz function; limit point and limit circle for the continuum case (L2). Kernel: the resolvent matrix element is a Stieltjes transform of the spectral measure.
2. [MOVE:SYMMETRIZE] Periodic potentials (L3): Floquet-Bloch theory, the discriminant $\operatorname{tr}M(E)$, spectrum $=\{|{\operatorname{tr}M}|\le2\}$ as bands, a.c. spectrum only, gaps open at crossings; the group action of translation is diagonalized by Bloch waves.
3. [MOVE:LINEARIZE] Transfer matrices and Lyapunov exponent (L2): the cocycle $(\alpha,A_E)$; Furstenberg's theorem and the Thouless formula linking $L(E)$ and the integrated density of states; Johnson's theorem: $E$ is outside the spectrum iff the cocycle is uniformly hyperbolic; Kotani theory: a.c. spectrum lives on $\{L=0\}$ (L1).
4. [NEW] The almost Mathieu operator (L2): the potential $2\lambda\cos 2\pi(\theta+n\alpha)$; Aubry-Andre duality exchanging $\lambda$ and $1/\lambda$; Herman's subharmonicity argument for $L\ge\log\lambda$; $L(E)=\max(0,\log\lambda)$ on the spectrum; the Ten Martini theorem (spectrum is a Cantor set for $\alpha$ irrational, $\lambda\ne0$) with the idea of the proof (L1).
5. [MOVE:EXTEND] Avila's global theory (L2): complexify the phase $\theta\to\theta+i\varepsilon$; $\varepsilon\mapsto L(E,\varepsilon)$ is convex and piecewise affine with quantized slope (the acceleration); subcritical, critical and supercritical energies; the critical set is typically countable and lies at the boundary of nonuniform hyperbolicity. Kernel: $L(\varepsilon)$ is a limit of averages of subharmonic functions.
6. [MOVE:OBSTRUCT] Spectral type and dynamics (L2): pure point, singular continuous, absolutely continuous; the RAGE theorem; Gordon's criterion excluding eigenvalues for approximately periodic potentials; what the spectral type does to wave-packet spreading. The obstruction to clean answers is that the three types coexist in one family.

## Problems
**P1** [forge · prove · tags: SPLIT] @beat-1 — Show that for a Jacobi matrix $J$ with bounded coefficients the $m$-function $m(z)=\langle\delta_0,(J-z)^{-1}\delta_0\rangle$ is Herglotz and satisfies $m(z)=(b_0-z-a_0^2m_1(z))^{-1}$ with $m_1$ the $m$-function of the shifted operator. *Why:* the recursion that drives all of Weyl theory.
**P2** [wield · compute · tags: SYMMETRIZE] @beat-2 — For the discrete Laplacian with period-two potential $\pm v$, compute the discriminant and the spectrum as two bands with a gap. *Why:* the smallest example of gap opening.
**P3** [wield · compute · tags: LINEARIZE] @beat-3 — Compute the Lyapunov exponent of the free Laplacian for $E\notin[-2,2]$ and show it vanishes on $(-2,2)$. *Why:* the baseline against which positive exponents are measured.
**P4** [forge · prove · tags: SYMMETRIZE] @beat-4 — Show that the Fourier transform on $\ell^2(\mathbb Z)$ sends the almost Mathieu operator with coupling $\lambda$ to $\lambda$ times the one with coupling $1/\lambda$. *Why:* proves the duality that organizes the whole model.
**P5** [wield · prove · tags: OBSTRUCT] @beat-6 — Use Gordon's lemma to show that a potential approximated by periodic ones to superexponential accuracy over growing windows has no $\ell^2$ eigenvalues. *Why:* the standard way to rule out point spectrum.
**P6** [forge · prove · tags: EXTEND] @beat-5 — Show that $\varepsilon\mapsto L(E,\varepsilon)$ is convex and even for a cocycle analytic in a strip. *Why:* the structural step that makes global theory possible.
**P7** [connect · explain · tags: EXTEND] @beat-5 — From the abstract of Avila's paper, say what "boundary of nonuniform hyperbolicity" and "stratified analyticity" mean for the almost Mathieu family. *Why:* practice in reading a major abstract with a new vocabulary.

## Leaves the reader with
- Terms: Jacobi matrix, $m$-function, Floquet-Bloch, transfer matrix, Lyapunov exponent, cocycle, uniform hyperbolicity, integrated density of states, almost Mathieu, acceleration.
- Results: Weyl's alternative (L2); band structure of periodic operators (L3); Thouless formula (L2); Johnson's theorem (L2); Ten Martini (L1).

## Removal test
Without this rung the reader cannot read the quasi-periodic or the random one-dimensional literature, both core to D-SP and D-MP.

## Builder notes
Follow Damanik-Fillman chapters on Weyl theory, Lyapunov exponents and Johnson's theorem; Teschl for Weyl theory in the continuum. Check the value $L(E)=\max(0,\log\lambda)$ against the normalization $2\lambda\cos$ at build time; sources use different normalizations. For Ten Martini, give the proof idea only (Avila-Jitomirskaya).

---

---
id: R-SP-02
title: 'Random operators: Anderson localization and universality'
kind: field
hours: 22
requires: [S26, R-SP-01, T09.10]
destinations: [D-SP]
moves_used: [RANDOMIZE, LOCALIZE, BOUND, INDUCT, DOUBLE-COUNT]
cast: [random-walk, graphs]
sources: ['Aizenman and Warzel, Random Operators: Disorder Effects on Quantum Spectra and Dynamics, GSM 168, AMS 2015', 'Kirsch, An Invitation to Random Schrodinger Operators, Panoramas et Syntheses 25 (2008)', 'Carmona and Lacroix, Spectral Theory of Random Schrodinger Operators, Birkhauser 1990', 'Ding and Smart, arXiv:1809.09041 (Invent. Math. 2020)', 'Yau and Yin, arXiv:2501.01718; Drogin, arXiv:2508.05802']
---
# R-SP-02 Random operators: Anderson localization and universality

## Purpose
The reader learns why a random potential traps waves, how that is proved (fractional moments, multiscale analysis), where it is open, and how it meets random matrix universality. This is the entry to the Anderson-localization literature and to the delocalization frontier.

## Reader arrives knowing
- Spectral theory of Schrodinger operators and spectral types (S26, R-SP-01).
- The Birkhoff ergodic theorem (T09.10).
- Random walks and counting paths on graphs (random-walk, graphs).

## Narrative arc
- Hook: put a quantum particle on the lattice $\mathbb Z^d$ with an independent random energy at each site. In one and two dimensions waves do not spread; in three dimensions, they sometimes do.
- Turn: randomness makes the Green function decay exponentially, and decay of the Green function is the object that can be proved.
- Payoff: localization at strong disorder by the fractional moment method, and by multiscale analysis for the whole band edge; the Bernoulli case needs a new idea.
- Cliffhanger: delocalization is still not proved for the Anderson model; the only rigorous delocalization transitions are for random band matrices and tree models.

## Beats
1. [NEW] The Anderson model (L3): $H=\Delta+\lambda V$ with iid $V$; ergodicity, the almost-sure spectrum, the integrated density of states, Pastur's theorem that spectral type is a.s. constant. Lifshitz tails by Dirichlet-Neumann bracketing (L2).
2. [MOVE:BOUND] Two basic estimates (L3): the Combes-Thomas bound, exponential decay of the resolvent at distance from the spectrum; and the Wegner estimate, $\mathbb E\operatorname{tr}\mathbf 1_{[E-\varepsilon,E+\varepsilon]}(H_\Lambda)\le C\varepsilon|\Lambda|$ for bounded density. Kernel of Wegner: spectral averaging of a rank-one perturbation.
3. [MOVE:RANDOMIZE] Fractional moments (L3 at large disorder): $\mathbb E|G(x,y;z)|^s$ for $0<s<1$ is finite uniformly because the resolvent is a Mobius function of one potential value; the resulting exponential decay implies dynamical localization and a.s. pure point spectrum with exponentially decaying eigenfunctions (L2 for the implication).
4. [MOVE:INDUCT] Multiscale analysis (L2): good boxes, the geometric resolvent identity, induction on scales using Wegner and independence to show that bad pairs of boxes are rare. The same idea gives localization near band edges and in one dimension at all energies (L1: Kunz-Souillard, Goldsheid-Molchanov-Pastur).
5. [MOVE:LOCALIZE] The Bernoulli potential (L1-L2): no density, no Wegner estimate; Bourgain-Kenig and unique continuation; the two-dimensional edge result of Ding-Smart; known results in other dimensions are follow-ups to be checked against the literature.
6. [MOVE:DOUBLE-COUNT] Delocalization and universality (L1): the Anderson transition conjecture; Bethe lattice results; random band matrices of width $W$ and size $N$ (localization length about $W^2$; transition near $W\sim\sqrt N$), with the delocalization result of Yau-Yin for $W>N^{1/2+c}$ and the localization result of Drogin; Wigner-Dyson statistics.

## Problems
**P1** [forge · prove · tags: BOUND] @beat-2 — Prove the Combes-Thomas bound for a finite-range self-adjoint operator: $|G(x,y;z)|\le\frac2\delta e^{-c\delta|x-y|}$ when $\operatorname{dist}(z,\sigma(H))\ge\delta$. *Why:* the engine behind every localization proof.
**P2** [forge · prove · tags: BOUND] @beat-2 — Prove the Wegner estimate for the Anderson model on a finite box with potential density bounded by $\|\rho\|_\infty$, using monotonicity of the spectrum in each site's coupling. *Why:* the first of the two inputs of multiscale analysis.
**P3** [probe · counterexample · tags: BOUND] @beat-5 — For $V\in\{0,1\}$ Bernoulli on a single site, show the expected number of eigenvalues in $[-\varepsilon,\varepsilon]$ is not $O(\varepsilon)$. *Why:* the failure of Wegner for Bernoulli potentials.
**P4** [forge · prove · tags: RANDOMIZE] @beat-3 — For $s\in(0,1)$ and a bounded density $\rho$, prove $\sup_{w\in\mathbb C}\int|v-w|^{-s}\rho(v)\,dv<\infty$. *Why:* the fractional-moment lemma.
**P5** [wield · estimate · tags: INDUCT] @beat-1 — Estimate by bracketing the density of states of the Anderson model near the bottom of the spectrum and explain the stretched exponential $e^{-c(E-E_0)^{-d/2}}$. *Why:* the Lifshitz tail, the starting point of band-edge localization.
**P6** [connect · critique · tags: LOCALIZE] @beat-5 — From the abstract of Ding-Smart, say which statement is proved, in which dimension and where in the spectrum, and what would be needed to extend it. *Why:* reading a precise recent statement.
**P7** [probe · estimate · tags: DOUBLE-COUNT] @beat-6 — With localization length $W^2$ for a band matrix of bandwidth $W$, explain why $W\sim\sqrt N$ is the conjectured transition and compare with Yau-Yin and Drogin. *Why:* a scaling argument that frames current work.

## Leaves the reader with
- Terms: Anderson model, integrated density of states, Lifshitz tail, Wegner estimate, Combes-Thomas, fractional moment, multiscale analysis, dynamical localization, random band matrix.
- Results: Pastur; Combes-Thomas and Wegner (L3); localization at strong disorder (L3 by fractional moments); Ding-Smart edge localization (L1); delocalization for wide bands (L1).

## Removal test
Without this rung the reader cannot read the random-operator literature, which is the largest strand of current spectral theory.

## Builder notes
Follow Aizenman-Warzel for beats 1 to 4 and Kirsch's invitation for beats 1 to 2. Statements about the Bernoulli model in dimensions other than two should be checked against the recent literature at build time; the search results showed several follow-ups on arXiv that this spec has not opened.

---

---
id: R-SP-03
title: 'Eigenfunctions, quantum chaos and resonances'
kind: field
hours: 22
requires: [S26, S07, T09.10]
destinations: [D-SP]
moves_used: [LOCALIZE, APPROXIMATE, SYMMETRIZE, BOUND, OBSTRUCT]
cast: [hyperbolic-plane, maps-of-circle, torus]
sources: ['Dyatlov, Around quantum ergodicity, arXiv:2103.08093', 'Dyatlov and Zworski, Mathematical Theory of Scattering Resonances, GSM 200, AMS 2019', 'Zworski, Semiclassical Analysis, GSM 138, AMS 2012', 'Sogge, Hangzhou Lectures on Eigenfunctions of the Laplacian, Annals of Math. Studies 188, 2014', 'Logunov, arXiv:1605.02587 and arXiv:1605.02589 (Ann. Math. 2018)']
---
# R-SP-03 Eigenfunctions, quantum chaos and resonances

## Purpose
The reader learns what is known about the shape of high-energy eigenfunctions of the Laplacian on a manifold, how chaotic geodesic flow forces equidistribution, how zero sets behave, and how scattering resonances replace eigenvalues on noncompact surfaces. It prepares the reader for the fractal uncertainty principle literature and for the nodal-set results of the last decade.

## Reader arrives knowing
- Elliptic operators, Sobolev spaces, heat kernel and the Weyl law on a manifold (S07).
- Unbounded self-adjoint operators, pseudodifferential operators, wavefront sets, propagation of singularities, semiclassical basics (S26).
- Ergodicity and mixing of geodesic flow at the level of definitions (T09.10).

## Narrative arc
- Hook: hear the shape of a drum? Eigenvalues cannot determine the shape; but what do the eigenfunctions look like at high energy?
- Turn: on a surface with ergodic geodesic flow, almost all eigenfunctions equidistribute (Shnirelman, Zelditch, Colin de Verdiere). Whether all do is open.
- Payoff: nodal sets and the Yau conjecture; the essential spectral gap of hyperbolic surfaces from a fractal uncertainty principle.
- Cliffhanger: the exponents in most of these results are not known to be sharp.

## Beats
1. [NEW] Weyl's law and the wave trace (L2): the remainder, the Duistermaat-Guillemin trace formula relating eigenvalues to closed geodesics (statement); isospectral non-isometric manifolds (L1). Check the flat torus by hand.
2. [MOVE:BOUND] Eigenfunction bounds (L2): Sogge's $L^p$ bounds via spectral clusters, sharp on the sphere by zonal and highest-weight spherical harmonics; Courant's nodal domain theorem (L3). Kernel: an eigenfunction with too many nodal domains yields a test function below the $k$-th eigenvalue.
3. [MOVE:APPROXIMATE] Quantum ergodicity (L3 for the proof outline): semiclassical measures; Egorov's theorem (propagation of pseudodifferential operators by the geodesic flow); ergodicity of the flow gives a density-one sequence of eigenfunctions equidistributing. Kernel: average over the flow and the variance vanishes by the ergodic theorem.
4. [NEW] Quantum unique ergodicity (L1-L2): the Rudnick-Sarnak conjecture; arithmetic cases; entropy bounds of Anantharaman-Nonnenmacher; Dyatlov-Jin on full support of semiclassical measures on hyperbolic surfaces, using the fractal uncertainty principle.
5. [MOVE:LOCALIZE] Nodal sets (L2): Yau's conjecture that the nodal set of an eigenfunction has $(n-1)$-dimensional measure comparable to $\sqrt\lambda$; Donnelly-Fefferman in the analytic case; the frequency function and three-ball inequality (L2); Logunov's lower bound and polynomial upper bound in the smooth case (L1).
6. [MOVE:OBSTRUCT] Resonances (L2): scattering on a convex co-compact hyperbolic surface; resonances as poles of the continued resolvent; the Patterson-Sullivan exponent $\delta$; essential spectral gap; the fractal uncertainty principle and the Bourgain-Dyatlov gap for all $\delta$; random covers and near-optimal gaps (Hide-Magee). The obstruction is that scattering destroys self-adjointness; microlocal analysis replaces it.

## Problems
**P1** [wield · compute · tags: APPROXIMATE] @beat-1 — Verify Weyl's law on the flat torus $\mathbb R^2/\mathbb Z^2$ by counting lattice points in a disc and estimate the remainder. *Why:* the simplest case; also shows how number theory enters.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-2 — Prove Courant's nodal domain theorem for the Dirichlet Laplacian. *Why:* the first rigorous statement about the zero set of eigenfunctions.
**P3** [probe · explain · tags: BOUND] @beat-2 — Show that zonal spherical harmonics on $S^2$ have sup norm of size $\lambda^{1/4}$ and explain why this makes Sogge's bound sharp. *Why:* a sharpness example that shapes later conjectures.
**P4** [forge · prove · tags: APPROXIMATE] @beat-3 — From a local Weyl law and Egorov, show that the average over eigenvalues below $\lambda$ of $\langle A\varphi_j,\varphi_j\rangle$ tends to the Liouville average of the symbol of $A$. *Why:* the first half of the quantum ergodicity proof.
**P5** [wield · prove · tags: OBSTRUCT] @beat-6 — Show that the $L^2$ spectrum of the Laplacian on $\mathbb H$ is $[1/4,\infty)$ using test functions $y^{1/2+ir}$ truncated suitably. *Why:* explains the $1/4$ threshold seen in every spectral gap statement.
**P6** [connect · critique · tags: LOCALIZE] @beat-4 — From the abstracts of Bourgain-Dyatlov and Dyatlov-Jin, say what the fractal uncertainty principle is used for in each. *Why:* locating one tool in two different results.
**P7** [probe · explain · tags: LOCALIZE] @beat-5 — Explain why nodal sets of $\sin(mx)\sin(ny)$ on the torus have length proportional to $\sqrt\lambda$, and why the lower bound is not easier for smooth metrics. *Why:* the example behind Yau's conjecture and what Logunov's theorem addresses.

## Leaves the reader with
- Terms: Weyl law, wave trace, spectral cluster, nodal domain, semiclassical measure, quantum ergodicity, quantum unique ergodicity, resonance, essential spectral gap, fractal uncertainty principle.
- Results: Courant (L3); quantum ergodicity (L3 outline); Yau's lower bound (L1) and polynomial upper bound (L1); Bourgain-Dyatlov gap (L1).

## Removal test
Without this rung the reader cannot read the quantum-chaos and nodal-set literature, nor connect spectral theory with dynamics (D-DS) and PDE (D-AP).

## Builder notes
Follow Dyatlov's survey for beats 3 and 4, Sogge for beat 2, Dyatlov-Zworski for beat 6. At build time check later developments on QUE and nodal sets; the sources cited here are the verified ones, not the full literature. Logunov's upper bound is arXiv:1605.02587 and the lower bound is arXiv:1605.02589.

---

---
id: D-AP
title: 'Analysis of PDEs'
arxiv: math.AP
msc: ['35']
ladder: [S07, S22, S23, S24, R-AP-04, S27, R-AP-05, R-AP-01, R-AP-02, R-AP-03, F1, F2]
optional: [S21, S34, S26]
hours: 280
as_of: '2026-12'
---
# D-AP Analysis of PDEs

## Scope
Analysis of PDEs asks whether an equation has solutions, whether they are unique, how smooth they are, how they behave for long times, and in what sense simpler equations arise from more complicated ones. The field splits roughly by the kind of equation. Elliptic and parabolic equations (regularity, free boundaries, homogenization) are governed by maximum principles and compactness. Dispersive and wave equations (nonlinear Schrödinger, wave maps, water waves) are governed by oscillation and Fourier analysis. Fluid equations (Euler, Navier-Stokes) sit between the two and carry the best-known open problem of the field. Kinetic equations connect particle systems to fluids. Stochastic PDE treat equations driven by rough random forcing.

Neighbors: D-DG (geometric flows and elliptic equations on manifolds), D-MP (equations from physics, relativity, many-body quantum mechanics), D-SP and D-FA (spectral and operator side), D-PR (stochastic analysis), D-NA and D-AM (numerics and modeling), D-CA (harmonic analysis tools).

## The ladder
The reader should have T09.05 to T09.08 (Laplace, heat, waves, Sobolev spaces, regularity) and T06.07, T06.12 from the trunk.

1. **S07 Elliptic operators on manifolds and Hodge theory** (22 h). Parametrices, Fredholm property and elliptic regularity as a clean model of "a priori estimate plus compactness".
2. **S22 Harmonic analysis: the real-variable toolkit** (24 h). Maximal functions, Calderón-Zygmund theory, Littlewood-Paley, stationary phase: the vocabulary of every dispersive and fluid paper.
3. **S23 Nonlinear elliptic and parabolic equations** (22 h). De Giorgi-Nash-Moser, Schauder, viscosity solutions, variational methods.
4. **S24 Dispersive equations and fluids** (24 h). Strichartz estimates, well-posedness, Euler and Navier-Stokes basics.
5. **R-AP-04 Free boundaries, calculus of variations and regularity** (20 h). The obstacle problem, blow-ups, monotonicity, generic regularity.
6. **S27 Stochastic analysis** (24 h). Needed for the last field rung; skip it with a lighter reading only if the reader will not study stochastic PDE.
7. **R-AP-05 Homogenization and singular stochastic PDE** (20 h). Corrector theory, renormalization, regularity structures.
8. **R-AP-01 Fluids at the frontier: convex integration and singularity formation** (20 h).
9. **R-AP-02 Dispersive and wave equations at the frontier** (20 h). Concentration-compactness, soliton resolution, wave turbulence.
10. **R-AP-03 Kinetic theory and hydrodynamic limits** (20 h). Boltzmann, Landau, Vlasov, Hilbert's sixth problem.
11. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: S21 (geometric measure theory, for varifold-based regularity and sets of finite perimeter), S34 (optimal transport and gradient flows, for the Wasserstein viewpoint of kinetic and parabolic equations), S26 (spectral theory and microlocal analysis, for scattering and semiclassical methods). The total is about 280 hours.

## Frontier seed
Dated December 2026. Every item below was checked against its arXiv abstract page unless marked.

### Landmark results
- **Onsager's conjecture.** Isett constructed Euler weak solutions in $C^\alpha$ for every $\alpha<1/3$ that do not conserve energy, completing the conjecture (arXiv:1608.08301); Buckmaster, De Lellis, Székelyhidi and Vicol proved the version with prescribed energy profile and an h-principle (arXiv:1701.08678).
- **Non-uniqueness for Navier-Stokes.** Buckmaster and Vicol (2017) showed finite-energy weak solutions are non-unique (arXiv:1709.10033). Albritton, Brué and Colombo (2021) built two distinct Leray solutions with the same initial datum and force (arXiv:2112.03116).
- **Singularities for Euler.** Elgindi (2019) proved finite-time blow-up for $C^{1,\alpha}$ solutions on $\mathbb R^3$ (arXiv:1904.04795). Chen and Hou (2022) proved stable, nearly self-similar blow-up for 2D Boussinesq and 3D axisymmetric Euler with smooth finite-energy data (arXiv:2210.07191; revised in 2026, check the current version).
- **Computer-assisted non-uniqueness.** Hou, Wang and Yang claim the first rigorous computer-assisted proof that Leray-Hopf solutions of the unforced 3D Navier-Stokes equations are non-unique (arXiv:2509.25116, v3 November 2026). This is a preprint and the status of refereeing is not stated on its page. In a separate line, a DeepMind-led team found new unstable self-similar solutions numerically (arXiv:2509.14185), not as proofs.
- **Wave kinetic equation.** Deng and Hani derived it from nonlinear Schrödinger on a periodic box up to a small multiple of the kinetic time (arXiv:2301.07063).
- **Boltzmann from hard spheres, and Hilbert's sixth problem.** Deng, Hani and Ma proved the Boltzmann equation for a rarefied hard-sphere gas for as long as its solution exists (arXiv:2408.07818), then derived compressible Euler and incompressible Navier-Stokes-Fourier from the particle system (arXiv:2503.01800). Yu Deng received the 2026 Fields Medal, cited for the derivation of the Boltzmann equation from hard-sphere dynamics and related PDE work (Simons Foundation announcement, 23 July 2026).
- **Regularity structures.** Hairer's theory gives a solution theory for subcritical singular SPDE such as $\Phi^4_3$ (arXiv:1303.5113).
- **Landau equation.** Guillen and Silvestre showed that solutions of the space-homogeneous Landau equation, including the Coulomb case, do not blow up, via decay of Fisher information (arXiv:2311.09420).
- **Generic regularity of free boundaries.** Figalli, Ros-Oton and Serra: for the obstacle problem, generically the free boundary is smooth for $n\le4$ and the singular set is small beyond (arXiv:1912.00714).
- **Soliton resolution.** Jendrej and Lawrie, for energy-critical equivariant wave maps (arXiv:2106.10738); Duyckaerts, Kenig and Merle, for the radial critical wave equation (arXiv:1912.07664, identifier from a title search, abstract page not opened).
- **Nonlinear Landau damping.** Mouhot and Villani (arXiv:0904.2760); a shorter treatment near the critical Gevrey regularity by Bedrossian, Masmoudi and Mouhot (arXiv:1311.2870).

### Active programs and open problems
- Global regularity of 3D Navier-Stokes (Millennium problem) and smooth finite-energy blow-up for 3D Euler without boundary: both open. Claims of blow-up for Navier-Stokes with smooth forcing circulated in 2025 and 2026; an arXiv listing surfaced in search (arXiv:2609.35406) [unverified: not opened].
- Onsager at the critical exponent and the borderline of anomalous dissipation; the structure of turbulent solutions in Navier-Stokes limit as viscosity vanishes.
- Boltzmann beyond hard spheres, other scalings, and the quantum and long-range cases; the inhomogeneous Landau equation globally.
- Wave kinetic theory beyond the kinetic time; quasilinear dispersive problems such as water waves and long-time stability.
- Soliton resolution without symmetry or in other dimensions.
- Optimal regularity and structure of singular sets in free boundary and minimizer problems; fully nonlinear and nonlocal versions.
- Quantitative homogenization and large-scale regularity in random media; global well-posedness and invariant measures for singular SPDE in critical and supercritical regimes.

### On-ramps
- Evans, *Partial Differential Equations*, 2nd ed., AMS, 2010 [from memory].
- Tao, *Nonlinear Dispersive Equations: Local and Global Analysis*, CBMS 106, AMS, 2006 [from memory].
- Buckmaster and Vicol, *Convex integration and phenomenologies in turbulence*, arXiv:1901.09023 (opened).
- Hairer, *Introduction to regularity structures*, arXiv:1401.3014 (opened).
- Petrosyan, Shahgholian and Uraltseva, *Regularity of Free Boundaries in Obstacle-Type Problems*, AMS, 2012 [from memory].
- Villani, *A review of mathematical topics in collisional kinetic theory* [from memory]; Saint-Raymond, *Hydrodynamic Limits of the Boltzmann Equation*, Springer, 2009 [from memory].
- Armstrong, Kuusi and Mourrat, *Quantitative Stochastic Homogenization and Large-Scale Regularity*, Springer, 2019 [from memory; a PDF of the book appeared in search results].

### Where the field talks
arXiv math.AP (daily, several dozen new papers); journals Analysis & PDE, Annals of PDE, Archive for Rational Mechanics and Analysis, Communications on Pure and Applied Mathematics, Inventiones, Acta; seminars and programs at research institutes (Oberwolfach workshops, IAS, SLMath); ICM 2026 proceedings (PDE section).

## F1 Frontier map: instructions for this field
Search the arXiv math.AP listing for the last 24 months, the ICM 2026 PDE section and plenary talks, recent Bourbaki exposés and Current Developments surveys. Cover at least: (1) fluids (Euler, Navier-Stokes, Onsager, blow-up, computer-assisted proof, and what an AI-assisted result does and does not establish); (2) dispersive and wave problems (soliton resolution, quasilinear stability, wave turbulence); (3) kinetic theory and Hilbert's sixth problem (read the Fields citation for Deng and follow-up work); (4) free boundaries and regularity; (5) homogenization; (6) singular SPDE and stochastic quantization; (7) geometric and relativistic problems that D-DG and D-MP cover. For each thread give question, state of the art, the two or three defining papers, the technique and what is open. Check the status of the Hou-Wang-Yang, Chen-Hou and Deng-Hani-Ma papers (published, corrected, withdrawn) and of any claim of Navier-Stokes blow-up before including it. Tie every technique to a rung in this ladder.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (check each is still suitable at build time):
- Deng and Hani, arXiv:2301.07063, or an earlier paper in the series: reproduce the diagrammatic expansion for the first two orders and the cancellation of the leading "bad" diagrams.
- Guillen and Silvestre, arXiv:2311.09420: reproduce the monotonicity of Fisher information for a model equation (the heat equation first) and the step that adapts it to Landau.
- Figalli, Ros-Oton and Serra, arXiv:1912.00714: reproduce the one-dimensional and radial models and the classification of blow-ups, then read the genericity argument.
- Albritton, Brué and Colombo, arXiv:2112.03116: reproduce the existence of the unstable manifold in a finite-dimensional model.
- Isett, arXiv:1608.08301 only for a reader ready for a long proof; use the Buckmaster-Vicol survey first.

Starter exercises (the builder must search before presenting any as open):
1. Carry out one Nash iteration step for a toy transport equation and see which error terms are exponentially small.
2. Compute the first correction in a two-scale expansion for a one-dimensional random medium and compare with the stationary corrector.
3. Study the Wick-renormalized stochastic heat equation in $d=2$ numerically and compare the mollified and renormalized solutions.
4. Determine for which exponents $p$ the Fisher-information argument extends to a Landau-type equation with a modified kernel (probably known; search first).
5. For the radial obstacle problem with a periodic perturbation of the obstacle, track the free boundary numerically as the perturbation varies and see when singular configurations appear.

## Honest notes
- A 280-hour ladder reaches the language and main methods of the current literature. It does not reach the technical core of the major proofs (Isett's gluing in full, Chen-Hou's weighted estimates, the Deng-Hani-Ma cumulant analysis, Hairer's regularity structures with the BPHZ renormalization), which are research-level and taken at the level of architecture. Kinetic theory has no shared rung; R-AP-03 is compressed.
- The skeleton's five field-rung topics were kept. I placed R-AP-04 before S27, so a reader who skips stochastic analysis can drop S27 and R-AP-05 without losing the other four field rungs.
- Not verified: the identifier arXiv:1912.07664 (surfaced by a title search, abstract page not opened); arXiv:2609.35406 (not opened); the status of Hou-Wang-Yang as a peer-reviewed paper; the book entries marked from memory.
- Elliptic regularity on manifolds is only touched (S07). Geometric flows, general relativity and Schrödinger operators are covered by D-DG, D-MP and D-SP.

---

---
id: R-AP-01
title: 'Fluids at the frontier: convex integration and singularity formation'
kind: field
hours: 20
requires: [S24, S23]
destinations: [D-AP]
moves_used: [BOUND, APPROXIMATE, LINEARIZE, FIX, COMPUTE, DEFORM]
cast: [string-drum-rod, monsters, function-spaces]
sources: ['Buckmaster and Vicol, Convex integration and phenomenologies in turbulence, EMS Surveys in Mathematical Sciences 6 (2019), arXiv:1901.09023', 'De Lellis and Szekelyhidi, High dimensionality and h-principle in PDE, Bulletin of the AMS 54 (2017)', 'Isett, A proof of Onsager''s conjecture, arXiv:1608.08301', 'Majda and Bertozzi, Vorticity and Incompressible Flow, Cambridge University Press, 2002', 'Chen and Hou, Stable nearly self-similar blowup of the 2D Boussinesq and 3D Euler equations with smooth data, arXiv:2210.07191']
---
# R-AP-01 Fluids at the frontier: convex integration and singularity formation

## Purpose
Two opposite surprises define current work on the Euler and Navier-Stokes equations: weak solutions can be wildly non-unique, and smooth solutions can sometimes form singularities. This rung teaches the two machines behind them, convex integration (build solutions by an infinite sequence of small oscillatory corrections) and stability of approximately self-similar profiles (prove a singularity by linearizing around a numerically found profile). Afterwards the reader can read papers on Onsager's conjecture, non-uniqueness for Navier-Stokes, and computer-assisted blow-up.

## Reader arrives knowing
- Leray weak solutions, strong solutions, vorticity and the Beale-Kato-Majda criterion (S24).
- Hölder estimates and the idea of a priori estimates for elliptic and parabolic equations (S23).
- FIX in the contraction and Newton forms, and LINEARIZE (T04.09, T04.05).
- Fourier series and mollification (T06.06, T06.04).

## Narrative arc
- Hook: Onsager (1949) predicted that turbulent flow can dissipate energy with zero viscosity, if the velocity is only Hölder continuous of exponent below one third. For decades this was a physical prediction without a mathematical model.
- Turn: Nash's iteration for isometric embeddings, transplanted to fluids, builds solutions as a limit of corrections whose frequency grows super-exponentially; the error shrinks while the exponent stays just below $1/3$.
- Payoff: Isett's proof of Onsager's conjecture, non-uniqueness of Navier-Stokes weak solutions, and the first computer-assisted proofs of singularities for Euler and non-uniqueness of Leray solutions, with a clear account of what each does and does not say about the smooth Millennium problem.

## Beats
1. [NEW] The two sides of Onsager's conjecture. Weak solutions of Euler on the torus; the Constantin-E-Titi argument: if $v\in C^\alpha$ with $\alpha>1/3$ then energy is conserved (mollify, bound the energy flux by $\ell^{3\alpha-1}$). Kernel: the flux is cubic in $v$ and gains a derivative at scale $\ell$, giving $\ell^{3\alpha-1}\to0$. (L3.)
2. [MOVE:APPROXIMATE] The Euler-Reynolds system: $\partial_t v+\operatorname{div}(v\otimes v)+\nabla p=\operatorname{div}\mathring R$, with $\mathring R$ symmetric and trace free, and the plan to drive $\mathring R\to0$. Building blocks: Beltrami flows, then Mikado flows. One Nash step: add $w$ of amplitude $\|\mathring R\|^{1/2}$ at frequency $\lambda$ so that $w\otimes w$ cancels $\mathring R$ on average; list the error terms (oscillation, transport, Nash) and their sizes. Kernel: high-frequency oscillation averages out, so a large perturbation fixes a stress without changing the weak limit. (L2.)
3. [NEW] From exponent $1/5$ to $1/3$: the role of Isett's gluing (make the solution exactly Euler near a time grid, so the transport error stays small) and of the Buckmaster-De Lellis-Szekelyhidi-Vicol scheme. The h-principle point of view: subsolutions and wild solutions. (L2: statements and architecture, no full proof.)
4. [NEW] Navier-Stokes: viscosity breaks the scaling. Intermittency (concentrating the building blocks in space) as the new ingredient of Buckmaster-Vicol; non-uniqueness of finite-energy weak solutions; why Leray-Hopf non-uniqueness is a different and harder statement. Scaling exercise: energy is supercritical in three dimensions. (L2.)
5. [MOVE:LINEARIZE] Singularity formation. Self-similar ansatz $u=(T-t)^{-r/(1+r)}U\big(x/(T-t)^{1/(1+r)}\big)$ and dynamic rescaling; the profile equation; stability by a weighted energy estimate on the linearized operator, split into a coercive part plus a finite-rank part. Elgindi's finite-time singularity for $C^{1,\alpha}$ velocity; Chen-Hou for smooth data. (L2.)
6. [MOVE:COMPUTE] Computer-assisted proof as a mathematical genre: a numerically computed profile with a rigorously bounded residual; interval arithmetic; what is proved and what is merely checked. The 2025 claims on unstable singularities by machine-learned profiles and on non-uniqueness of Leray-Hopf solutions are read as examples, with the status of each stated (preprint, refereed, verified). (L1-L2.)
7. [NEW] The map of the open region: smooth finite-energy blow-up for Euler in the whole space and for Navier-Stokes is open; Onsager at the borderline $\alpha=1/3$; conservation versus dissipation in $L^p$ scales. (L1.)

## Problems
**P1** [forge · prove · tags: BOUND, APPROXIMATE] @beat-1 — Let $v$ be a weak solution of Euler on $\mathbb T^3$ with $v\in L^3_tC^\alpha_x$, $\alpha>1/3$. Mollify at scale $\ell$ and prove that the energy flux through scale $\ell$ is $O(\ell^{3\alpha-1})$, hence energy is conserved. *Why:* the reader owns the easy half of Onsager, so convex integration is understood as the sharp converse.
**P2** [wield · compute · tags: LINEARIZE] @beat-2 — Check that $v(x)=(\sin x_3,\cos x_3,0)$ satisfies $\operatorname{curl}v=v$ and is a steady Euler solution with constant pressure. Find another Beltrami field with a different direction of oscillation. *Why:* Beltrami flows are the first building block, and the check shows why oscillation costs nothing in the nonlinearity.
**P3** [forge · prove · tags: APPROXIMATE, FIX] @beat-2 — Let $\lambda_q=2^{2^q}$ and $f_q(x)=\lambda_q^{-\alpha}\cos(\lambda_q x)$. Show $\|f_q\|_{C^\beta}\lesssim\lambda_q^{\beta-\alpha}$ for $0\le\beta\le1$, so $\sum_qf_q$ converges in $C^\beta$ for every $\beta<\alpha$ but the estimate gives no convergence at $\beta=\alpha$. *Why:* the loss of a little regularity at each stage is the price of the iteration, and this is the cleanest model of it.
**P4** [probe · critique · tags: BOUND] @beat-3 — A student says Isett's solutions contradict the energy identity for Euler. Find the step in the derivation of the identity that fails for Hölder exponent below $1/3$. *Why:* locating the failure shows exactly what regularity the identity needs.
**P5** [wield · compute · tags: DEFORM] @beat-5 — Euler is invariant under $u(x,t)\mapsto\lambda^{r}u(\lambda x,\lambda^{1+r}t)$. Derive the self-similar form above, show $\|\nabla u\|_\infty\sim(T-t)^{-1}$ for every $r$, and find the $r$ for which $\|u\|_{L^2}$ is constant in time. *Why:* the blow-up rate is forced by scaling; this tells the reader what a singularity must look like.
**P6** [probe · explain · tags: BOUND] @beat-4 — For Navier-Stokes the scaling is $u\mapsto\lambda u(\lambda x,\lambda^2t)$. Compute how $\|u\|_{L^\infty_tL^p_x}$ scales in three dimensions, find the critical $p$, and say why energy is supercritical. *Why:* explains why weak solutions in the energy class are not expected to be unique or regular by soft methods.
**P7** [connect · explain · tags: COMPUTE] @beat-6 — Read the abstracts of arXiv:2210.07191 and arXiv:2509.25116. For each, state what is proved by hand, what by computer, and what the initial data are. *Why:* the reader practices placing a recent paper on the map from its abstract.

## Leaves the reader with
- Terms: Euler-Reynolds system, Mikado flow, intermittency, gluing, self-similar profile, dynamic rescaling, computer-assisted proof, supercritical.
- Results: Constantin-E-Titi (energy conservation above $1/3$; kernel above); Isett's theorem (non-conservative solutions below $1/3$; L2); Buckmaster-Vicol (non-uniqueness of weak Navier-Stokes solutions; L2); finite-time blow-up for $C^{1,\alpha}$ Euler (Elgindi; L1).

## Removal test
Without it the reader cannot read the current Euler and Navier-Stokes literature; the F1 map for D-AP loses its fluid thread.

## Builder notes
Follow Buckmaster-Vicol (survey) for beats 1 to 4 and De Lellis-Szekelyhidi for the h-principle viewpoint. For beats 5 to 7 read the papers themselves: check status and corrections of arXiv:2210.07191 and arXiv:2509.25116 at build time (both were revised in 2026), and treat claims of Navier-Stokes blow-up with forcing as unrefereed unless confirmed. Do not present any result as solving the Millennium problem.

---

---
id: R-AP-02
title: 'Dispersive and wave equations at the frontier'
kind: field
hours: 20
requires: [S24, S22]
destinations: [D-AP]
moves_used: [COMPACTIFY, EXTREMIZE, SPLIT, RANDOMIZE, LINEARIZE, SYMMETRIZE]
cast: [oscillator, gaussian-bell, function-spaces]
sources: ['Kenig and Merle, Global well-posedness, scattering and blow-up for the energy-critical focusing nonlinear Schrodinger equation in the radial case, Inventiones Mathematicae 166 (2006)', 'Tao, Nonlinear Dispersive Equations: Local and Global Analysis, CBMS 106, AMS, 2006', 'Jendrej and Lawrie, Soliton resolution for energy-critical wave maps in the equivariant case, arXiv:2106.10738', 'Deng and Hani, Derivation of the wave kinetic equation: full range of scaling laws, arXiv:2301.07063', 'Duyckaerts, Kenig and Merle, Soliton resolution for the radial critical wave equation in all odd space dimensions, arXiv:1912.07664']
---
# R-AP-02 Dispersive and wave equations at the frontier

## Purpose
The reader learns the two big ideas that organize critical dispersive problems, concentration-compactness with rigidity and soliton resolution, and the new probabilistic programme of deriving kinetic equations from waves. Afterwards the reader can read the energy-critical literature and the Deng-Hani papers on wave turbulence.

## Reader arrives knowing
- Strichartz estimates, local and global well-posedness, scattering, criticality (S24).
- Littlewood-Paley theory, Fourier multipliers and bilinear estimates (S22).
- Compactness arguments in Hilbert space (T09.02), and conserved quantities (T08.09).

## Narrative arc
- Hook: A focusing wave or Schrödinger flow with large data either scatters, blows up, or stays near a stationary solution (a soliton). Which, and why?
- Turn: Argue by contradiction with a minimal counterexample. Compactness forces it to be a special, almost periodic object; rigidity kills it. Then go one step further: describe every solution as a sum of solitons plus radiation.
- Payoff: Kenig-Merle, soliton resolution for wave maps and the critical wave equation, and the Deng-Hani derivation of the wave kinetic equation, where Feynman diagrams make an appearance inside a PDE proof.

## Beats
1. [NEW] The energy-critical focusing equation $\partial_t^2u-\Delta u=|u|^{4/(d-2)}u$ and NLS analog; the ground state $W$ and the threshold theorem below the energy of $W$. (L2.)
2. [MOVE:COMPACTIFY] Linear profile decomposition (Bahouri-Gerard, Keraani): bounded sequences split into concentrating profiles, with orthogonality of parameters. Kernel: dispersion kills what is not a profile. (L2.)
3. [MOVE:EXTREMIZE] Kenig-Merle roadmap: a minimal energy blow-up or non-scattering solution exists; it is a critical element with compact orbit modulo symmetries; rigidity (virial or channel-of-energy arguments) shows none exists. (L2, proof architecture.)
4. [NEW] Soliton resolution: statements for radial energy-critical wave equation (Duyckaerts-Kenig-Merle) and for equivariant wave maps (Jendrej-Lawrie); multi-bubble interactions and modulation. What is known for continuous time versus a sequence of times. (L1-L2.)
5. [NEW] Random data and invariant measures: Gibbs measures for NLS on the circle and torus (Bourgain), randomization improving regularity. (L1.)
6. [MOVE:RANDOMIZE] Wave turbulence: NLS on a large torus with random data, the kinetic time scale, the wave kinetic equation; the diagrammatic expansion of the solution (Feynman trees), the bad diagrams and their cancellations. The result of Deng-Hani: derivation up to a small multiple of the kinetic time. (L1-L2.)
7. [NEW] The map: threshold phenomena, large-data global behavior, quasilinear problems (water waves, Einstein) as the next layer. (L1.)

## Problems
**P1** [forge · prove · tags: SYMMETRIZE] @beat-1 — Find the scaling symmetry of $\partial_t^2u-\Delta u=|u|^{p-1}u$ in $\mathbb R^{1+d}$, the critical exponent for $\dot H^{1}$, and verify that $W(x)=(1+|x|^2/(d(d-2)))^{-(d-2)/2}$ solves $-\Delta W=W^{(d+2)/(d-2)}$ for $d=3$. *Why:* fixes the notion of criticality and the first stationary solution.
**P2** [forge · construct · tags: COMPACTIFY] @beat-2 — For $\varphi\in C_c^\infty(\mathbb R^3)$ nonzero, show that $f_n(x)=n^{1/2}\varphi(nx)$ and $g_n(x)=\varphi(x-x_n)$ with $|x_n|\to\infty$ are bounded in $\dot H^1(\mathbb R^3)$, weakly null, and have $L^6$ norms bounded below. *Why:* the two ways compactness fails (concentration, translation) are exactly the profiles of the decomposition.
**P3** [wield · explain · tags: EXTREMIZE] @beat-3 — State the Kenig-Merle strategy as four steps and say for each step which of the earlier tools (Strichartz, profile decomposition, conservation law, virial identity) is used. *Why:* the reader owns the template used in dozens of later papers.
**P4** [probe · counterexample · tags: LINEARIZE] @beat-4 — Show that $W$ is a nonscattering global solution (stationary). Explain why this prevents a scattering theorem for all data of energy $\ge E(W)$. *Why:* the threshold in the theorem is sharp for a reason.
**P5** [wield · prove · tags: SPLIT] @beat-6 — For cubic NLS the Fourier modes interact through $k_1-k_2+k_3=k$. Prove $|k_1|^2-|k_2|^2+|k_3|^2-|k|^2=-2(k_2-k_1)\cdot(k_2-k_3)$, deduce that in one dimension the resonant interactions are only the trivial ones ($k_2\in\{k_1,k_3\}$), and say what changes in dimension two. *Why:* sees why kinetic collisions need dimension at least two and how a four-wave resonance enters.
**P6** [connect · explain · tags: SPLIT] @beat-6 — Compare the abstracts of arXiv:2301.07063 and arXiv:2408.07818. Name the common method and the physical equation derived in each. *Why:* places both derivations in one pattern (long-time expansion by diagrams).

## Leaves the reader with
- Terms: critical element, profile decomposition, rigidity, soliton resolution, kinetic time, wave kinetic equation.
- Results: Kenig-Merle theorem and strategy (L2); soliton resolution statements (L1-L2); Deng-Hani derivation (L1).

## Removal test
D-AP loses the dispersive thread; D-MP and D-DS lose the long-time-behavior vocabulary used in soliton and turbulence papers.

## Builder notes
Use Tao's CBMS book for beats 1 to 3 and the original papers for beats 4 and 6. Check the status of the identifier arXiv:1912.07664 (surfaced by title search, abstract page not opened) before citing. Keep proofs of Strichartz out; they live in S24.

---

---
id: R-AP-03
title: 'Kinetic theory and hydrodynamic limits'
kind: field
hours: 20
requires: [S24, T06.11]
destinations: [D-AP]
moves_used: [BOUND, DOUBLE-COUNT, SPLIT, TRANSFER, COMPACTIFY, LINEARIZE]
cast: [random-walk, gaussian-bell, delta-and-bump]
sources: ['Villani, A review of mathematical topics in collisional kinetic theory, Handbook of Mathematical Fluid Dynamics, vol. 1, Elsevier, 2002', 'Saint-Raymond, Hydrodynamic Limits of the Boltzmann Equation, Lecture Notes in Mathematics 1971, Springer, 2009', 'Mouhot and Villani, On Landau damping, arXiv:0904.2760', 'Deng, Hani and Ma, Long time derivation of the Boltzmann equation from hard sphere dynamics, arXiv:2408.07818', 'Guillen and Silvestre, The Landau equation does not blow up, arXiv:2311.09420']
---
# R-AP-03 Kinetic theory and hydrodynamic limits

## Purpose
Kinetic equations describe a gas by a density $f(t,x,v)$ on phase space. The rung teaches the equations (Vlasov, Boltzmann, Landau), their entropy structure, and the three research questions around them: derivation from particles, regularity, and convergence to fluid equations. Afterwards the reader can read the work behind Hilbert's sixth problem, nonlinear Landau damping and regularity of the Landau equation.

## Reader arrives knowing
- Transport equations and characteristics (T09.06); Strichartz-type dispersion for free transport and the Fourier transform in $v$ (S24, T06.07).
- Markov chains and entropy; relative entropy and Jensen (T06.11, T06.09).
- Weak compactness and the direct method (T09.02).

## Narrative arc
- Hook: A gas of $10^{23}$ molecules obeys Newton's laws, yet air obeys Navier-Stokes. Hilbert (1900) asked for an axiomatic derivation of the second from the first.
- Turn: Boltzmann inserted the assumption of molecular chaos and found an irreversible equation. Lanford (1975) proved that it follows from hard-sphere dynamics, but only for a fraction of a mean free time.
- Payoff: the long-time derivation of Deng-Hani-Ma, nonlinear Landau damping, global regularity for the homogeneous Landau equation, and the hydrodynamic limit scheme.

## Beats
1. [NEW] The free transport and Vlasov equations; the Vlasov-Poisson system; the Boltzmann equation with hard-sphere kernel; the Landau equation as the grazing limit. Conservation laws. (L2.)
2. [MOVE:BOUND] Boltzmann's $H$-theorem as monotone entropy; equilibria are Maxwellians. Kernel: symmetrize the collision integral over pre- and post-collision pairs to expose $(\log f'f_*'-\log ff_*)(f'f_*'-ff_*)\ge0$. (L3.)
3. [MOVE:LINEARIZE] Linear Landau damping: plasma echo-free decay of the electric field for the linearized Vlasov-Poisson around a Maxwellian; phase mixing; the role of analytic or Gevrey regularity. Nonlinear statement of Mouhot-Villani and the Bedrossian-Masmoudi-Mouhot approach. (L2.)
4. [NEW] Regularity: for Landau, the Fisher information is a Lyapunov quantity for the space-homogeneous equation (Guillen-Silvestre); contrast with the open large-data problem for the full Boltzmann equation. (L1-L2.)
5. [MOVE:TRANSFER] From particles to Boltzmann: BBGKY hierarchy, Boltzmann-Grad scaling, Lanford's theorem; the cumulant and diagram expansion of Deng-Hani-Ma that extends it to the lifetime of the Boltzmann solution. Dictionary: Wick expansion in wave kinetic theory, collision trees here. (L2, statements and architecture.)
6. [MOVE:SPLIT] Hydrodynamic limits: Hilbert expansion, Chapman-Enskog, moment method; the scaling of the Knudsen number; the formal derivation of compressible Euler and incompressible Navier-Stokes-Fourier; the rigorous scheme (relative entropy, Bardos-Golse-Levermore programme), and the particle-to-fluid derivation of Deng-Hani-Ma. (L1-L2.)

## Problems
**P1** [forge · prove · tags: DOUBLE-COUNT] @beat-2 — Using the change of variables $(v,v_*)\leftrightarrow(v',v_*')$ and the swap $(v,v')\leftrightarrow(v_*,v_*')$, prove $\int Q(f,f)\log f\,dv\le0$ and find all $f$ with equality. *Why:* the reader reproves the $H$-theorem from its kernel.
**P2** [wield · compute · tags: SPLIT] @beat-3 — Linearize Vlasov-Poisson in one space dimension around the Maxwellian and take the Fourier transform in $x$ and Laplace transform in $t$. Show the electric field decays if the dispersion relation has no zero in the right half plane. *Why:* a short computation reveals why decay needs no collisions.
**P3** [probe · counterexample · tags: LINEARIZE] @beat-3 — Show that if the initial perturbation is only $C^k$ in $v$ the Fourier decay in $t$ is only polynomial. Where does the $C^\omega$ or Gevrey condition enter? *Why:* regularity is the whole difficulty of the nonlinear theory.
**P4** [forge · explain · tags: BOUND] @beat-4 — Define the Fisher information $\int|\nabla f|^2/f$. Show that for the heat flow it decreases, and say why one expects an analog for Landau. *Why:* trains the reader to recognize a Lyapunov functional before reading the proof.
**P5** [wield · estimate · tags: TRANSFER] @beat-5 — Estimate the mean free path of $N$ hard spheres of radius $\varepsilon$ in the Boltzmann-Grad limit $N\varepsilon^{d-1}=1$ in $\mathbb T^d$, and the probability that a given particle collides in time $O(1)$. *Why:* the scaling that makes the limit meaningful.
**P6** [connect · explain · tags: SPLIT] @beat-6 — State in one paragraph how incompressible Navier-Stokes arises from Boltzmann by diffusive scaling, and which conserved quantities drive the closure. *Why:* the reader owns the formal derivation before reading rigorous ones.

## Leaves the reader with
- Terms: Boltzmann-Grad limit, molecular chaos, Maxwellian, Knudsen number, phase mixing, Gevrey regularity, cumulant.
- Results: the $H$-theorem (L3); linear Landau damping (L2); Lanford's and Deng-Hani-Ma's derivation statements (L1-L2); Landau global regularity statement (L1).

## Removal test
D-AP loses kinetic theory, and D-MP loses the link from mechanics to fluid equations.

## Builder notes
Follow Villani's review for beats 1 and 2, Mouhot-Villani for beat 3, Saint-Raymond for beat 6. The arXiv:2408.07818 and arXiv:2503.01800 papers (Deng-Hani-Ma) are the research end; check their publication status at build time. Do not sketch more than the architecture of the long-time proof.

---

---
id: R-AP-04
title: 'Free boundaries, calculus of variations and regularity'
kind: field
hours: 20
requires: [S23, T06.08]
destinations: [D-AP]
moves_used: [LOCALIZE, EXTREMIZE, COMPACTIFY, DEFORM, BOUND, INDUCT]
cast: [delta-and-bump, string-drum-rod, function-spaces]
sources: ['Caffarelli and Salsa, A Geometric Approach to Free Boundary Problems, Graduate Studies in Mathematics 68, AMS, 2005', 'Petrosyan, Shahgholian and Uraltseva, Regularity of Free Boundaries in Obstacle-Type Problems, Graduate Studies in Mathematics 136, AMS, 2012', 'Figalli, Ros-Oton and Serra, Generic regularity of free boundaries for the obstacle problem, arXiv:1912.00714', 'Giusti, Direct Methods in the Calculus of Variations, World Scientific, 2003']
---
# R-AP-04 Free boundaries, calculus of variations and regularity

## Purpose
In many equations the interesting object is a boundary that is itself unknown: where ice meets water, where a membrane touches an obstacle. The rung teaches the obstacle problem as the model, the blow-up and monotonicity method for regularity, and the genericity results of the last decade. Afterwards the reader can read current papers on free boundaries, minimizers of energies and singular sets.

## Reader arrives knowing
- Weak solutions, De Giorgi-Nash-Moser and Schauder estimates (S23, T09.08).
- The direct method and weak lower semicontinuity (T09.02).
- Hausdorff dimension, differentiation of measures (T06.08).

## Narrative arc
- Hook: Stretch a membrane over an obstacle. On the contact set the membrane equals the obstacle; off it the membrane is harmonic. Where is the edge of the contact set, and how rough can it be?
- Turn: The edge is rough only at singular points, which are governed by blow-up limits and a monotonicity formula.
- Payoff: Caffarelli's regularity theory, the structure of singular points, and the theorem of Figalli-Ros-Oton-Serra that, generically, singular points disappear in dimension up to four and are small beyond.

## Beats
1. [NEW] The obstacle problem as a minimization: $\min\int|\nabla u|^2$ subject to $u\ge\varphi$; variational inequality; optimal $C^{1,1}$ regularity of solutions. Kernel: $u$ is harmonic where it is above the obstacle and a quadratic growth bound follows from the minimum property. (L3 for existence, L2 for $C^{1,1}$.)
2. [MOVE:LOCALIZE] Blow-ups: rescale $u_r(x)=u(rx)/r^2$ at a free boundary point and extract a limit; classify limits (half-space solutions or quadratic polynomials). (L2.)
3. [MOVE:BOUND] Monotonicity formulas (Almgren, Weiss), and the dichotomy regular point versus singular point. Kernel: a scale-invariant energy that is non-decreasing in $r$ is constant exactly for homogeneous functions. (L2.)
4. [MOVE:DEFORM] Regular points: Caffarelli's theorem that free boundaries are $C^{1,\alpha}$ near them and then smooth; singular points lie on a stratified set. (L2, statements.)
5. [NEW] Generic regularity: Schaeffer's conjecture and Figalli-Ros-Oton-Serra's result on generic free boundaries and the dimension of singular sets. Outline: perturb the boundary data, use a Lyapunov argument on the cylindrical singular points. (L1-L2.)
6. [NEW] Other free boundary problems: one-phase Bernoulli, Stefan, thin obstacle problem; minimal surfaces as a neighbor (S21). (L1.)

## Problems
**P1** [forge · compute · tags: EXTREMIZE] @beat-1 — In one dimension minimize $\int_{-1}^{1}u'^2$ subject to $u(\pm1)=0$ and $u\ge1-4x^2$. Show the contact set is $[-a,a]$ with $a=1-\sqrt3/2$, that $u$ is linear outside it, and that $u$ is $C^1$ across $\pm a$. *Why:* a concrete minimizer in which the free boundary is two points found by a tangency condition.
**P2** [wield · prove · tags: BOUND] @beat-1 — Check that $u(x)=\tfrac12(x_1^+)^2$ solves $\Delta u=\mathbf 1_{\{u>0\}}$, $u\ge0$, and that it is $C^{1,1}$ but not $C^2$. *Why:* shows that the optimal regularity theorem is sharp.
**P3** [forge · compute · tags: LOCALIZE] @beat-2 — In the plane the radial solution with contact disc of radius $\rho$ is $u=\tfrac{r^2-\rho^2}{4}-\tfrac{\rho^2}{2}\ln\tfrac r\rho$ for $r\ge\rho$. Verify it, compute $u''(\rho)$, and show the blow-up at a boundary point is $\tfrac12((x\cdot e)^+)^2$. *Why:* a worked blow-up that shows the half-space limit.
**P4** [wield · prove · tags: BOUND] @beat-3 — For harmonic $u$ on a ball define $N(r)=r\int_{B_r}|\nabla u|^2\big/\int_{\partial B_r}u^2$. Prove $N$ is nondecreasing and constant exactly when $u$ is homogeneous. *Why:* the monotonicity proof used throughout free boundary theory.
**P5** [probe · explain · tags: DEFORM] @beat-5 — Let $\rho\to0$ in the radial solutions of P3 and show they converge to $|x|^2/4$, whose contact set is a single point (a singular point). Explain why this singular configuration is unstable inside the family, and what generic regularity says about it. *Why:* the meaning of generic regularity, seen in one family.
**P6** [connect · explain · tags: LOCALIZE] @beat-5 — Read the abstract of arXiv:1912.00714 and say what each hypothesis ($n\le4$, generic) is for. *Why:* practice in reading a theorem from its abstract.

## Leaves the reader with
- Terms: obstacle problem, free boundary, contact set, blow-up, frequency function, regular and singular point, generic.
- Results: optimal $C^{1,1}$ regularity (L2); monotonicity formulas (L2); Caffarelli's dichotomy (L2); generic regularity theorem (L1).

## Removal test
D-AP loses regularity theory as practiced after 2010; D-DG and D-MG lose the free boundary viewpoint on minimal surfaces.

## Builder notes
Follow Petrosyan-Shahgholian-Uraltseva for beats 1 to 4 and the FRS paper for beat 5. Do not claim stronger dimension bounds than the abstract states; check recent surveys for any later dimension improvements.

---

---
id: R-AP-05
title: 'Homogenization and singular stochastic PDE'
kind: field
hours: 20
requires: [S23, S27]
destinations: [D-AP]
moves_used: [LOCALIZE, RANDOMIZE, SPLIT, APPROXIMATE, FIX, BOUND]
cast: [gaussian-bell, random-walk, string-drum-rod]
sources: ['Armstrong, Kuusi and Mourrat, Quantitative Stochastic Homogenization and Large-Scale Regularity, Grundlehren der mathematischen Wissenschaften 352, Springer, 2019', 'Bensoussan, Lions and Papanicolaou, Asymptotic Analysis for Periodic Structures, North-Holland, 1978', 'Hairer, A theory of regularity structures, Inventiones Mathematicae 198 (2014), arXiv:1303.5113', 'Hairer, Introduction to regularity structures, arXiv:1401.3014', 'Friz and Hairer, A Course on Rough Paths, Universitext, Springer, 2nd edition 2020']
---
# R-AP-05 Homogenization and singular stochastic PDE

## Purpose
Two questions meet here: what does an equation with rapidly oscillating or random coefficients look like on large scales, and what does it mean to solve an equation whose forcing is so rough that the nonlinearity is not defined. The rung teaches periodic homogenization, the stochastic (quantitative) version, and the two modern theories of singular SPDE (regularity structures and paracontrolled distributions) at the level of ideas and one worked model.

## Reader arrives knowing
- De Giorgi-Nash-Moser, Schauder estimates and Harnack inequalities (S23).
- Itô calculus, SDEs, Feynman-Kac, Markov semigroups (S27).
- Distributions and Fourier transform (T06.07), Besov-type function spaces by Littlewood-Paley (S22, optional).

## Narrative arc
- Hook: The effective conductivity of a composite is not the average of the conductivities. What is it, and how fast does a random medium forget its randomness?
- Turn: Corrector equations turn "many scales" into one cell problem. For random media the correctors exist only on average, and a spatial renormalization argument gives their quantitative control.
- Payoff: Rough noise breaks products of distributions. Hairer's regularity structures give a solution theory for the $\Phi^4_3$ stochastic quantization equation and KPZ by expanding a solution locally in a basis of noise-built objects, after renormalization.

## Beats
1. [NEW] Periodic homogenization of $-\nabla\cdot(a(x/\varepsilon)\nabla u^\varepsilon)=f$: two-scale expansion, corrector $\chi$ solving a cell problem, homogenized matrix $\bar a$; convergence by the energy method with oscillating test functions (Tartar). Kernel: weak convergence of the flux and strong convergence of the gradient of the corrector-corrected solution. (L3 in one dimension, L2 in general.)
2. [MOVE:LOCALIZE] Random coefficients: stationarity, ergodicity, the qualitative theorem of Papanicolaou-Varadhan and Kozlov; the corrector is only stationary in its gradient. Rates through subadditive energy quantities and large-scale regularity (Armstrong-Kuusi-Mourrat; Gloria-Otto). (L2.)
3. [MOVE:RANDOMIZE] Large-scale regularity: Liouville property and Schauder-type estimates for $\bar a$-harmonic functions at scales above a random minimal scale. (L1-L2.)
4. [NEW] Why singular SPDE are singular: the additive stochastic heat equation $\partial_tu=\Delta u+\xi$ with space-time white noise $\xi$ has a solution with Hölder regularity $\alpha<(2-d)/2$ in space dimension $d$ (negative for $d\ge2$), so $u^3$ makes no sense for $d\ge2$. Power counting and the notion of subcritical equations. (L2.)
5. [MOVE:APPROXIMATE] Renormalization on the model case: Wick powers; mollify noise at scale $\varepsilon$, add a counterterm $C_\varepsilon u$ and see the limit exist in $d=2$ for $\partial_tu=\Delta u-u^3+\xi$. (L2.)
6. [MOVE:FIX] Regularity structures at the level of ideas: model, modeled distributions, reconstruction theorem, a fixed point in a space of modeled distributions, renormalization group acting on models. Paracontrolled distributions as a Fourier-analytic alternative. The $\Phi^4_3$ and KPZ equations as outputs. (L1-L2.)
7. [NEW] The map: stochastic quantization, universality of KPZ and $\Phi^4$ limits, connections to D-PR and D-MP. (L1.)

## Problems
**P1** [forge · compute · tags: SPLIT] @beat-1 — In one dimension compute the homogenized coefficient of $-(a(x/\varepsilon)u')'=f$ with $a$ periodic and positive, and show it is the harmonic mean of $a$. Why is it not the arithmetic mean? *Why:* the first computation of an effective coefficient, and the cleanest example of non-averaging.
**P2** [wield · prove · tags: BOUND] @beat-1 — Show the harmonic mean is at most the arithmetic mean, with equality only for constant $a$. *Why:* the inequality $\bar a\le\langle a\rangle$ is the shadow of a variational principle.
**P3** [forge · prove · tags: APPROXIMATE] @beat-4 — Show that the stationary solution $Z$ of $\partial_tZ=\Delta Z-Z+\xi$ on $\mathbb T^d$, tested against $\varphi$, has variance $\sum_k|\hat\varphi(k)|^2/\big(2(1+4\pi^2|k|^2)\big)$ and that $Z$ is a function only for $d=1$. *Why:* explains where the dimension threshold comes from.
**P4** [wield · compute · tags: RANDOMIZE] @beat-5 — For $d=2$ with mollified $Z_\varepsilon$, show $\mathbb E[Z_\varepsilon^2]\sim\frac1{4\pi}\log(1/\varepsilon)$ (cut the Fourier sum at $|k|\le1/\varepsilon$), so $Z_\varepsilon^2$ has no limit but the Wick square $Z_\varepsilon^2-\mathbb E[Z_\varepsilon^2]$ does. *Why:* the simplest instance of renormalization.
**P5** [probe · explain · tags: FIX] @beat-6 — Explain why a fixed-point argument for $\partial_tu=\Delta u-u^3+\xi$ in $d=3$ with ordinary Hölder spaces fails, and what the extra ingredient of regularity structures supplies. *Why:* the motivation for the theory.
**P6** [connect · explain · tags: LOCALIZE] @beat-2 — Read the first page of the Armstrong-Kuusi-Mourrat book (or an introduction to their theory) and name the three key quantities used in the renormalization (subadditive energy, corrector, flux). *Why:* orients the reader in the quantitative theory.

## Leaves the reader with
- Terms: corrector, homogenized matrix, stationary and ergodic coefficients, subcritical, Wick power, counterterm, model, reconstruction.
- Results: one-dimensional and periodic homogenization (L2-L3); Wick renormalization in $d=2$ (L2); the statement that regularity structures solve $\Phi^4_3$ (L1).

## Removal test
D-AP loses its stochastic wing; D-PR loses the SPDE bridge and D-NA loses the analysis of multiscale methods.

## Builder notes
Follow Bensoussan-Lions-Papanicolaou for beat 1 and the AKM book for beats 2 and 3. For beats 4 to 6 use Hairer's lecture notes (arXiv:1401.3014) and the original paper; keep to the model case $d=2$ in full. The constant in P4 depends on the noise and Fourier normalization; recompute it in the normalization the unit adopts.

---

---
id: D-DS
title: 'Dynamical systems'
arxiv: math.DS
msc: ['37']
ladder: [S31, R-DS-01, R-DS-02, R-DS-03, R-DS-04, R-DS-05, F1, F2]
optional: [S19, S27, S32]
hours: 210
as_of: '2026-12'
---
# D-DS Dynamical systems

## Scope
Dynamical systems studies what happens when a rule is applied again and again: the long-time behavior of maps and flows, their invariant sets and measures, their statistics, and how all of this changes under perturbation. The field has several communities that share tools: smooth and hyperbolic dynamics and ergodic theory, one-dimensional and holomorphic dynamics, Hamiltonian dynamics and KAM theory, homogeneous and Teichmuller dynamics, and topological dynamics. Neighbors: D-PR (ergodic theory and random dynamics), D-NTB (homogeneous dynamics and Diophantine problems), D-GR (group actions and rigidity), D-CV (complex dynamics), D-SG (Hamiltonian dynamics, Floer theory), D-SP (quantum chaos), D-MP.

## The ladder
Trunk prerequisites: T09.09 and T09.10 (the two dynamics units), T08.04 for Lie groups, T07.05 for conformal maps, T08.09 for Hamiltonian mechanics, T07.07 and T10.09 for surfaces.
- S31 Ergodic theory and homogeneous dynamics (22 h): entropy, mixing, Howe-Moore, Ratner's theorems stated.
- R-DS-01 Hyperbolic dynamics and thermodynamic formalism (22 h): Anosov systems, shadowing, Markov partitions, equilibrium states, decay of correlations.
- R-DS-02 Smooth ergodic theory, Lyapunov exponents and rigidity (22 h): Oseledets, Pesin, entropy formulas, surface diffeomorphisms, the Zimmer programme. Uses R-DS-01.
- R-DS-03 One-dimensional and complex dynamics (22 h): Sharkovskii, renormalization, Fatou-Julia, Mandelbrot set.
- R-DS-04 Hamiltonian dynamics, KAM theory and billiards (22 h): KAM by Newton's method, Aubry-Mather, Arnold diffusion, the Birkhoff conjecture.
- R-DS-05 Translation surfaces and Teichmuller dynamics (24 h): flat surfaces, $SL_2(\mathbb R)$ orbit closures, Lyapunov spectrum.
- F1 Frontier map (20 h) and F2 Apprenticeship (40 h).
Optional: S19 (geometric group theory, for Zimmer and rigidity), S27 (random dynamical systems), S32 (additive combinatorics, for Furstenberg-style recurrence and fractal projections).
The five field rungs are nearly independent; only R-DS-02 needs R-DS-01. A reader targeting dynamics on moduli spaces can go S31, R-DS-05, R-DS-01.

## Frontier seed
All identifiers below were opened in December 2026 unless marked.

### Landmark results
1. Measure classification on moduli space. Eskin-Mirzakhani proved that every ergodic $SL_2(\mathbb R)$-invariant measure on a stratum of translation surfaces is affine (arXiv:1302.3320); with Mohammadi, every orbit closure is an affine invariant manifold (arXiv:1305.3015). Filip proved such manifolds are algebraic (arXiv:1311.2350); Mirzakhani-Wright classified the full-rank ones (arXiv:1608.02147, Duke Math. J. 167, 2018); Eskin-Filip-Wright studied the algebraic hull of the Kontsevich-Zorich cocycle (arXiv:1702.02074). Eskin-Kontsevich-Zorich computed the sum of the Lyapunov exponents (arXiv:1112.5872, Publ. IHES 2014); Avila-Viana proved the spectrum is simple (arXiv:math/0508508).
2. The Zimmer programme. Brown-Fisher-Hurtado proved Zimmer's conjecture on smooth actions of higher-rank lattices in low dimension: cocompact case (arXiv:1608.04995) and non-uniform case (arXiv:2105.14541). Survey: Fisher, arXiv:0809.4849.
3. Birkhoff conjecture. Avila-De Simoi-Kaloshin: integrable deformations of ellipses of small eccentricity are ellipses (arXiv:1412.2853); Kaloshin-Sorrentino: the local Birkhoff conjecture (arXiv:1612.09194).
4. Exponential mixing. Tsujii-Zhang: smooth mixing Anosov flows in dimension three are exponentially mixing (arXiv:2006.04293).
5. Furstenberg's $\times p,\times q$ intersection conjecture. Shmerkin (arXiv:1609.07802, Ann. of Math. 189, 2019) and Wu (arXiv:1609.08053) proved it independently; related is Hochman's work on self-similar sets with overlaps and inverse theorems for entropy (arXiv:1212.1873, Ann. of Math. 180, 2014).
6. Julia sets of positive area. Buff-Cheritat: quadratic polynomials with Julia sets of positive Lebesgue measure (arXiv:math/0605514); Avila-Lyubich: Feigenbaum quadratics with Julia sets of positive Lebesgue measure (arXiv:1504.02986).
7. Measures of maximal entropy. Buzzi-Crovisier-Sarig: $C^\infty$ surface diffeomorphisms of positive entropy have finitely many ergodic measures of maximal entropy, at most one if transitive (arXiv:1811.02240).
8. Arnold diffusion. Bernard-Kaloshin-Zhang: diffusion in arbitrary degrees of freedom (arXiv:1112.2773).
9. Effective equidistribution. Einsiedler-Lindenstrauss-Mohammadi-Wieser: fully effective adelic equidistribution of semisimple periods, with explicit counts of representations by quadratic forms (arXiv:2503.21068, 2025); Lindenstrauss-Mohammadi: polynomial effective density in quotients of $\mathbb H^3$ and $\mathbb H^2\times\mathbb H^2$ (arXiv:2112.14562).
10. Typical periodic optimization. Huang-Jenkinson-Xu-Zhang: for typical Lipschitz functions the maximizing measure is periodic or on the Markov boundary in shift spaces (Invent. Math. 245, 2026; arXiv:2603.07224).
11. Fractal uncertainty. Cohen proved the fractal uncertainty principle in higher dimensions under line porosity (arXiv:2305.05022; published in Ann. of Math. 2025 according to Quanta's account, not checked against the journal).

### Active programs and open problems
- The full Birkhoff conjecture: only ellipses are integrable (open; local results only).
- Local connectivity of the Mandelbrot set (MLC) and density of hyperbolicity in the complex quadratic family [open, from memory].
- Palis's conjecture on density of hyperbolicity or finitely many attractors (Crovisier-Pujals, arXiv:1011.3836, for strongly dissipative diffeomorphisms) [wider status from memory].
- Classification of affine invariant manifolds in each stratum; effective versions of the orbit-closure theorem.
- Furstenberg's $\times2\times3$ measure rigidity conjecture: invariant measures of zero entropy [open, from memory].
- Zimmer's programme beyond the dimension bound and for rank-one groups; classification of actions in the borderline dimensions [from memory].
- Classification of Anosov flows in three dimensions (recent work of Barthelme, Frankel and Mann; known to us only through a Cornell news item, arXiv ids not retrieved) [unverified].
- Arnold diffusion for generic smooth Hamiltonians and quantitative speeds [from memory].
- Effective and quantitative versions of Ratner-type theorems, with applications to counting and to Diophantine problems (item 9).

### On-ramps
- Zorich, Flat surfaces, arXiv:math/0609392; Wright, Translation surfaces and their orbit closures, arXiv:1411.1827; Forni-Matheus, arXiv:1311.2758.
- Fisher, arXiv:0809.4849.
- Viana, Lectures on Lyapunov Exponents (CUP, 2014); Barreira-Pesin, Nonuniform Hyperbolicity (CUP, 2007).
- Milnor, Dynamics in One Complex Variable (Princeton, 3rd ed. 2006).
- Sorrentino, Action-Minimizing Methods in Hamiltonian Dynamics (Princeton, 2015); Tabachnikov, Geometry and Billiards (AMS, 2005).
- Einsiedler and Ward, Ergodic Theory with a View Toward Number Theory (Springer GTM 259, 2011).

### Where the field talks
arXiv math.DS; Ergodic Theory and Dynamical Systems, Inventiones, Annals, Journal of Modern Dynamics, Commentarii, Acta; the ICM dynamical systems section; the Banff, Oberwolfach, MSRI/SLMath and CIRM programmes; the Cornell and Chicago dynamics seminars [event lists unverified].

## F1 Frontier map: instructions for this field
Search the arXiv math.DS listing for the last 24 months and the ICM 2026 dynamics talks. Organize by question: (1) rigidity and the classification of invariant measures (moduli space, homogeneous spaces, Zimmer); (2) statistical properties of hyperbolic and nonuniformly hyperbolic systems; (3) holomorphic dynamics; (4) Hamiltonian dynamics and billiards; (5) effective and quantitative results; (6) fractal geometry and projections; (7) classification of Anosov and partially hyperbolic systems. Refresh items 1 to 11; verify the Barthelme-Frankel-Mann papers directly. Tie each technique to R-DS-01 to R-DS-05 or to S31.

## F2 Apprenticeship: candidate papers and starter questions
Candidates:
- Buzzi-Crovisier-Sarig, arXiv:1811.02240: the finiteness argument given Sarig's coding.
- Kaloshin-Sorrentino, arXiv:1612.09194: the local Birkhoff result for ellipses of small eccentricity, via KAM and Lazutkin coordinates.
- Avila-Viana, arXiv:math/0508508 (simplicity of the spectrum): the argument for the model case.
- Buff-Cheritat, arXiv:math/0605514: the construction of a Siegel disc with Julia set of positive area.
Starter exercises:
1. Compute the $SL_2(\mathbb Z)$-orbit sizes of square-tiled surfaces in $\mathcal H(2)$ and $\mathcal H(1,1)$ with $n\le8$ squares and tabulate their Lyapunov-related data (known; compare with the literature).
2. Compute numerically the hyperbolic components of the Mandelbrot set up to period 8 and test a conjecture on how their number grows (known).
3. Estimate by simulation the decay of correlations for a nonuniformly expanding map $x\mapsto x+x^{1+\alpha}$ and compare with the rate $n^{-(1/\alpha-1)}$ (known).
4. Compute rotation-number Arnold tongues of the standard family and test KAM predictions (known).

## Honest notes
A ladder of about 210 hours reaches the language and the principal techniques of each subfield but not the proofs of the landmark theorems; those in items 1, 2, 5 and 9 are read for architecture. It omits topological dynamics (symbolic and Cantor dynamics beyond R-DS-01), partially hyperbolic and robust dynamics, random and nonautonomous dynamics, dynamics on infinite-dimensional spaces, and ergodic Ramsey theory beyond what S31 and S32 touch. The skeleton's five topics were rearranged: smooth ergodic theory and rigidity share a rung, and thermodynamic formalism joins hyperbolic dynamics. Unverified items are marked. Published-journal details were checked against arXiv journal references only where stated.

---

---
id: R-DS-01
title: 'Hyperbolic dynamics and thermodynamic formalism'
kind: field
hours: 22
requires: [T09.10, S31]
destinations: [D-DS]
moves_used: [FIX, ENCODE, SPLIT, LINEARIZE, BOUND, COMPACTIFY]
cast: [maps-of-circle, cantor-set, torus, matrices-2x2]
sources: ['Katok and Hasselblatt, Introduction to the Modern Theory of Dynamical Systems, Cambridge University Press, 1995, chs. 6, 18-20', 'Bowen, Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms, Lecture Notes in Mathematics 470, 2nd revised edition, Springer, 2008', 'Parry and Pollicott, Zeta functions and the periodic orbit structure of hyperbolic dynamics, Asterisque 187-188, 1990', 'Baladi, Positive Transfer Operators and Decay of Correlations, World Scientific, 2000', 'Tsujii and Zhang, Smooth mixing Anosov flows in dimension three are exponentially mixing, arXiv:2006.04293']
---
# R-DS-01 Hyperbolic dynamics and thermodynamic formalism

## Purpose
Hyperbolic systems are those in which every orbit has directions of exponential expansion and contraction. They are the chaotic systems that can be understood completely. The rung teaches the geometry (stable and unstable manifolds, shadowing), the coding (Markov partitions and subshifts), and the statistics (equilibrium states, transfer operators, decay of correlations). Afterwards the reader can read Bowen-Ruelle theory and the recent mixing theorems for Anosov flows.

## Reader arrives knowing
- Symbolic dynamics, the shift, the cat map, topological entropy and mixing (T09.10).
- Measure-preserving systems, entropy and the variational idea, spectral theory of dynamical systems (S31).
- Linear maps, eigen-directions, the contraction mapping theorem (T03.05, T04.03).
- Flows, linearization and Hartman-Grobman (T09.09).

## Narrative arc
- Hook: The cat map on the torus is a linear map with eigenvalues $\frac{3\pm\sqrt5}2$. Every question about its orbits (counting periodic points, equidistribution, how fast correlations decay) can be answered, and by methods that work for every perturbation.
- Turn: Why do the answers survive perturbation? Because hyperbolicity is an open condition and a fixed-point argument rebuilds the invariant objects.
- Payoff: pressure, equilibrium states and SRB measures, a transfer-operator proof that correlations decay exponentially, and what is known for flows.

## Beats
1. [MOVE:LINEARIZE] Hyperbolic sets and Anosov diffeomorphisms: an invariant splitting $T M=E^s\oplus E^u$ with uniform contraction and expansion. Stable manifold theorem for hyperbolic sets, absolute continuity of the foliations (statement). Structural stability. Kernel (stable manifold): the stable manifold is the unique fixed point of a graph transform, a contraction on Lipschitz graphs. (L2.)
2. [MOVE:FIX] The shadowing lemma and expansivity: every sufficiently good pseudo-orbit is $\varepsilon$-shadowed by a unique true orbit; consequences: density of periodic points, specification, the growth $\#\mathrm{Fix}(f^n)\sim e^{nh}/n$. Kernel: correct the pseudo-orbit coordinate by coordinate with a contraction on bi-infinite sequences of small vectors. (L3.)
3. [MOVE:ENCODE] Markov partitions and subshifts of finite type: construction for the cat map by hand, existence for Axiom A systems (Sinai, Bowen; statement), the coding map is finite-to-one and one-to-one off a small set. Consequence: ergodic theory of the system is that of a shift. (L2.)
4. [NEW] Thermodynamic formalism. Pressure $P(\phi)=\sup_\mu\big(h_\mu+\int\phi\,d\mu\big)$ and the variational principle; equilibrium states. Ruelle-Perron-Frobenius theorem: for Holder $\phi$ on a mixing subshift of finite type the transfer operator $\mathcal L_\phi g(x)=\sum_{Ty=x}e^{\phi(y)}g(y)$ has a simple maximal eigenvalue $e^{P(\phi)}$ with a spectral gap, giving a unique Gibbs equilibrium state. Kernel: $\mathcal L_\phi$ contracts a Birkhoff cone of positive log-Holder functions in the Hilbert projective metric. (L3.)
5. [NEW] SRB measures and statistics. For Anosov maps the potential $-\log|\det Df|_{E^u}|$ gives the SRB measure, the unique measure with absolutely continuous conditionals on unstable leaves and the physical measure for Lebesgue-almost every initial point. Pesin's entropy formula; the central limit theorem and large deviations for Holder observables as consequences of the spectral gap; the measure of maximal entropy as the case $\phi=0$. (L2.)
6. [MOVE:SPLIT] Flows. Suspension and special flows; Ruelle zeta function and its meromorphic continuation (L1); Dolgopyat's estimates give exponential mixing for contact Anosov flows and for geodesic flows of negatively curved surfaces. Tsujii-Zhang: every smooth mixing Anosov flow in dimension three is exponentially mixing. The two-sided picture: transfer operators on anisotropic Banach spaces (Baladi-Tsujii, Gouezel-Liverani) as the modern tool. (L1.)

## Problems
**P1** [forge · prove · tags: FIX] @beat-2 — Prove the shadowing lemma for the cat map $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ acting on $\mathbb T^2$ by solving for the correction along the eigendirections. *Why:* the linear case shows the fixed-point mechanism in full.
**P2** [wield · compute · tags: ENCODE] @beat-3 — Find a Markov partition of the cat map into three rectangles and write its transition matrix; compute the number of periodic points of period $n$ from it and compare with $|\operatorname{tr}A^n-2|$. *Why:* coding and counting agree.
**P3** [wield · compute · tags: COMPUTE] @beat-4 — For the full shift on two symbols and $\phi$ depending on the first coordinate, compute $P(\phi)$ and the equilibrium state. Repeat with $\phi$ depending on two coordinates. *Why:* equilibrium states of Markov type; pressure as a log of a spectral radius.
**P4** [forge · prove · tags: FIX] @beat-4 — Show that a positive matrix is a contraction of the Hilbert projective metric on the positive cone and deduce the Perron-Frobenius theorem. *Why:* the finite-dimensional model of the cone argument.
**P5** [connect · prove · tags: BOUND] @beat-5 — Use a spectral gap for $\mathcal L_\phi$ to prove exponential decay of correlations for Holder observables on a subshift of finite type. *Why:* the standard application, joining spectral theory with Birkhoff averages.
**P6** [probe · counterexample · tags: COMPACTIFY] @beat-1 — Give a hyperbolic set that is not a manifold (the horseshoe) and an Axiom A system with infinitely many basic sets, and say which statements of beat 1 hold. *Why:* hyperbolic sets versus Anosov systems.
**P7** [discover · conjecture · tags: ENCODE] @beat-6 — Compute numerically the correlation $\int f\circ T^n\,g\,d\mu-\int f\int g$ for the doubling map and for a one-dimensional intermittent map $x\mapsto x+x^{1+\alpha}$ (mod 1); compare the rates. *Why:* what failure of uniform hyperbolicity costs.

## Leaves the reader with
- Terms: hyperbolic set, Anosov system, stable and unstable manifold, shadowing, Markov partition, pressure, equilibrium state, Gibbs state, transfer operator, SRB measure, Ruelle zeta function.
- Results: shadowing (kernel: contraction on sequences); Ruelle-Perron-Frobenius (kernel: cone contraction in Hilbert's metric); exponential decay of correlations on subshifts of finite type; exponential mixing for three-dimensional Anosov flows (statement).

## Removal test
Without it, D-DS loses uniformly hyperbolic theory and the thermodynamic formalism; D-NTB and D-GR lose their geodesic-flow and coding input; D-MP loses the periodic-orbit and transfer operator methods behind quantum chaos.

## Builder notes
Follow Katok-Hasselblatt for beats 1-3 and Bowen for beats 3-5; Baladi for the transfer operator proof. Beat 6 should state Dolgopyat and Tsujii-Zhang with their context only. Check at build time for new extensions of exponential mixing.

---

---
id: R-DS-02
title: 'Smooth ergodic theory, Lyapunov exponents and rigidity'
kind: field
hours: 22
requires: [R-DS-01, T08.01]
destinations: [D-DS]
moves_used: [LINEARIZE, LOCALIZE, BOUND, SPLIT, COMPACTIFY, RANDOMIZE]
cast: [maps-of-circle, torus, matrices-2x2]
sources: ['Viana, Lectures on Lyapunov Exponents, Cambridge University Press, 2014', 'Barreira and Pesin, Nonuniform Hyperbolicity, Cambridge University Press, 2007', 'Sarig, Symbolic dynamics for surface diffeomorphisms with positive entropy, J. Amer. Math. Soc. 26 (2013)', 'Buzzi, Crovisier and Sarig, Measures of maximal entropy for surface diffeomorphisms, arXiv:1811.02240', 'Fisher, Groups acting on manifolds: around the Zimmer program, arXiv:0809.4849', 'Brown, Fisher and Hurtado, Zimmer''s conjecture: subexponential growth, measure rigidity, and strong property (T), arXiv:1608.04995']
---
# R-DS-02 Smooth ergodic theory, Lyapunov exponents and rigidity

## Purpose
Real systems are hyperbolic only almost everywhere, and only in a weak sense. This rung teaches what survives: Lyapunov exponents and the Oseledets theorem, Pesin's stable manifolds, the entropy formulas of Ruelle, Pesin and Ledrappier-Young, and symbolic dynamics for nonuniformly hyperbolic surface maps. It then meets rigidity: when a large group acts, the action is forced to be algebraic. Afterwards the reader can read Sarig, Buzzi-Crovisier-Sarig, and the Brown-Fisher-Hurtado proof of Zimmer's conjecture.

## Reader arrives knowing
- Hyperbolic sets, shadowing, Markov partitions, equilibrium states, SRB measures (R-DS-01).
- Ergodic theorems, entropy and the Shannon-McMillan-Breiman theorem, measure rigidity as a statement (S31).
- Smooth manifolds, tangent maps, cocycles over them (T08.01).
- Random walks and the strong law (T06.03, T06.11).

## Narrative arc
- Hook: A product of random matrices $A_n\cdots A_1$ grows like $e^{n\lambda}$ for a single number $\lambda$, almost surely. For a smooth map the same is true, along every orbit, with a whole spectrum of exponents.
- Turn: The exponents tell expansion from contraction without any uniform hypothesis, and they bound and sometimes equal entropy. Where exponents are nonzero the picture of R-DS-01 returns, but with constants that vary from orbit to orbit.
- Payoff: countable Markov partitions for surface diffeomorphisms; at most finitely many measures of maximal entropy; and Zimmer's conjecture, where Lyapunov exponents of a cocycle prove that a lattice in a higher-rank group cannot act on a small manifold.

## Beats
1. [NEW] Cocycles and exponents. Kingman's subadditive ergodic theorem; the Furstenberg-Kesten theorem for $\frac1n\log\|A_n\cdots A_1\|$; the Oseledets multiplicative ergodic theorem: a measurable splitting $E_1\oplus\dots\oplus E_k$ and exponents $\lambda_1>\dots>\lambda_k$ with $\frac1n\log\|Df^nv\|\to\lambda_i$. Kernel (Kingman route): $a_{n+m}\le a_n+a_m\circ f^n$ for $\log\|\cdot\|$ of a product. Proof of Oseledets for $2\times2$ cocycles. (L3 for Kingman, L2 for Oseledets.)
2. [MOVE:LINEARIZE] Nonuniform hyperbolicity and Pesin theory. Lyapunov charts in which the dynamics looks uniformly hyperbolic with a varying loss; Pesin sets on which constants are uniform (MOVE:LOCALIZE: exhaust the full measure set by compact pieces); the stable manifold theorem along almost every orbit; absolute continuity. (L2.)
3. [MOVE:BOUND] Entropy and exponents. Ruelle's inequality $h_\mu(f)\le\int\sum\lambda_i^+\,d\mu$; Pesin's formula with equality when $\mu$ is SRB (absolutely continuous on unstable manifolds); Ledrappier-Young: $h_\mu=\sum\lambda_i^+\gamma_i$ with $\gamma_i$ the dimension of the measure along the $i$th unstable direction, so dimension, entropy and exponents are tied. Kernel (Ruelle): cover an $n$-ball by the image of a small ball using the exponents. (L2.)
4. [NEW] Surface diffeomorphisms. Sarig's theorem: a $C^{1+\varepsilon}$ surface diffeomorphism of positive entropy is conjugate, off a set of small measure, to a countable-state topological Markov shift. Consequence (Buzzi-Crovisier-Sarig): a $C^\infty$ surface diffeomorphism with positive topological entropy has finitely many ergodic measures of maximal entropy, at most one in the transitive case. The role of $C^\infty$ (Yomdin's theory). (L1-L2.)
5. [MOVE:RANDOMIZE] Random products and simplicity. Furstenberg's theorem: a nonelementary random product in $SL_2(\mathbb R)$ has $\lambda_1>0$ via a stationary measure on the projective line; Lyapunov exponents of cocycles over hyperbolic base maps; what "simple spectrum" means and why it is proved for Teichmuller flow (R-DS-05). (L2.)
6. [NEW] Rigidity. The Zimmer programme (Fisher's survey): actions of lattices in higher-rank simple groups on compact manifolds. Zimmer's cocycle superrigidity; Brown-Fisher-Hurtado: a smooth action of a lattice in $SL_n(\mathbb R)$, $n\ge3$, on a compact manifold of dimension $<n-1$ has finite image (cocompact lattices in arXiv:1608.04995; non-uniform lattices in arXiv:2105.14541 and earlier work on $SL_n(\mathbb Z)$ [regularity hypotheses to be checked at build time]). Architecture: Lyapunov exponents, the Ledrappier-Young formula, measure rigidity (S31) and strong property (T). Extensions to non-uniform lattices (BFH 2021). (L1.)

## Problems
**P1** [forge · prove · tags: BOUND] @beat-1 — Prove that for a stationary sequence of positive reals with $a_{n+m}\le a_n+a_m\circ f^n$ and ergodic $f$, $a_n/n$ converges a.s. (Kingman) in the special case of bounded $a_1$, and deduce the existence of $\lambda_1$. *Why:* the subadditive route to exponents.
**P2** [wield · compute · tags: LINEARIZE] @beat-1 — Compute the Lyapunov exponents of the cat map, of the cocycle $x\mapsto\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and of a diagonal random product with i.i.d. entries. *Why:* three computable cases, and the dependence on the base measure.
**P3** [forge · prove · tags: BOUND] @beat-3 — Prove the Ruelle inequality for a $C^1$ map of the circle (one exponent), and check it against the doubling map and the tent map. *Why:* the simplest case of the key entropy inequality.
**P4** [probe · counterexample · tags: LOCALIZE] @beat-2 — The Pesin set $\Lambda_\ell$ is compact but the orbit leaves it infinitely often; give a map (an intermittent one) where the exponent is $0$ almost everywhere for Lebesgue measure and explain what breaks. *Why:* nonuniform hyperbolicity requires the nonzero exponent hypothesis.
**P5** [wield · compute · tags: RANDOMIZE] @beat-5 — For the random product of two matrices in $SL_2(\mathbb R)$ chosen with probability $\frac12$, estimate $\lambda_1$ numerically and compare with the Furstenberg formula $\int\log\|Ax\|\,d\nu(x)\,d\mu(A)$ for a computed stationary measure $\nu$. *Why:* an exponent as an integral against a stationary measure.
**P6** [probe · construct · tags: SYMMETRIZE] @beat-6 — Show that $SL_n(\mathbb Z)$ acts on $\mathbb{RP}^{n-1}$ with infinite image, and on $\mathbb T^n$, so the bound $\dim M<n-1$ cannot be improved. *Why:* sharpness of the dimension bound in the Zimmer programme.

## Leaves the reader with
- Terms: cocycle, Lyapunov exponent, Oseledets splitting, Pesin set, Lyapunov chart, unstable manifold of a point, SRB measure, Ledrappier-Young formula, countable Markov shift, Zimmer programme, higher-rank lattice.
- Results: Kingman and Furstenberg-Kesten; Oseledets (statement and $2\times2$ proof); Ruelle's inequality and Pesin's formula; finiteness of measures of maximal entropy for $C^\infty$ surface diffeomorphisms.

## Removal test
Without it, D-DS loses the nonuniformly hyperbolic and rigidity half of the field; D-GR loses the Zimmer programme; D-NTB loses the Lyapunov-exponent and cocycle input to homogeneous dynamics.

## Builder notes
Follow Viana for beats 1-3 and 5, Barreira-Pesin for Pesin theory, Fisher's survey for beat 6. Beats 4 and 6 are statements with architecture; check Sarig's current framework (inverse limit versions, Lima-Sarig) and the BFH extensions at build time.

---

---
id: R-DS-03
title: 'One-dimensional and complex dynamics'
kind: field
hours: 22
requires: [T07.05, T09.10]
destinations: [D-DS]
moves_used: [COMPACTIFY, DEFORM, ENCODE, LINEARIZE, FIX, TRANSFER]
cast: [maps-of-circle, sphere, cantor-set, hyperbolic-plane]
sources: ['Milnor, Dynamics in One Complex Variable, 3rd edition, Annals of Mathematics Studies 160, Princeton University Press, 2006', 'Carleson and Gamelin, Complex Dynamics, Springer, 1993', 'de Melo and van Strien, One-Dimensional Dynamics, Springer, 1993', 'Kozlovski, Shen and van Strien, Density of hyperbolicity in dimension one, Ann. of Math. 166 (2007)', 'Buff and Cheritat, Quadratic Julia sets with positive area, arXiv:math/0605514', 'Avila and Lyubich, Lebesgue measure of Feigenbaum Julia sets, arXiv:1504.02986']
---
# R-DS-03 One-dimensional and complex dynamics

## Purpose
Iterating a single map of an interval or of the Riemann sphere is the simplest nonlinear dynamics and the best understood. The rung teaches the combinatorics of interval maps (Sharkovskii, kneading), the Fatou-Julia dichotomy, the Mandelbrot set, and the tools (holomorphic motions, quasiconformal surgery, renormalization) that connect the real and complex theories. Afterwards the reader can read about density of hyperbolicity, Julia sets of positive area and the local connectivity of the Mandelbrot set.

## Reader arrives knowing
- Normal families, Montel's theorem, the Riemann mapping theorem, automorphisms of the disc and the Riemann sphere (T07.05, T07.01).
- The doubling map, the logistic family, period doubling, the horseshoe (T09.10).
- Hyperbolic metrics and the Schwarz lemma (T07.05, T02.08).
- Newton's method and fixed-point multipliers (T04.05, T09.09).

## Narrative arc
- Hook: The family $z\mapsto z^2+c$ has a single parameter and a picture, the Mandelbrot set, that contains every phenomenon: periodic attractors, chaos, period doubling, infinitely many copies of itself.
- Turn: The real slice and the complex plane are two views of one family. Complex methods (normal families, conformal maps) prove real theorems; real combinatorics (kneading, renormalization) describes complex pictures.
- Payoff: hyperbolicity is dense among real quadratics; the Feigenbaum and Yoccoz theories explain universality and local connectivity; and Julia sets of positive area exist.

## Beats
1. [MOVE:ENCODE] Interval maps. Sharkovskii's theorem (a period-3 point forces all periods); kneading sequences of unimodal maps as an invariant; topological entropy and monotonicity of entropy in the real quadratic family (Milnor-Thurston, Douady-Hubbard, Sullivan) [from memory; check attribution]. Kernel (Sharkovskii): a periodic orbit forces covering relations among intervals, read as a directed graph. (L3 for the period-3 case, L2 in general.)
2. [NEW] Period doubling and renormalization. A unimodal map is renormalizable if some iterate restricted to a smaller interval is again unimodal; the Feigenbaum fixed point of the renormalization operator and its unstable manifold explain universal scaling constants (L2; Sullivan, McMullen, Lyubich).
3. [MOVE:COMPACTIFY] The Fatou-Julia dichotomy for rational maps $f\colon\hat{\mathbb C}\to\hat{\mathbb C}$: the Fatou set as the largest open set where iterates form a normal family; the Julia set is perfect and the closure of repelling cycles; the multiplier of a cycle. Kernel (Montel): three omitted values force normality, so the Julia set is exactly where a neighborhood covers all but two points. Classification of periodic Fatou components: attracting, parabolic, Siegel disc, Herman ring (L2); Sullivan's no wandering domains and the role of critical points (statement, L1).
4. [MOVE:DEFORM] Holomorphic motions and the $\lambda$-lemma; structural stability of hyperbolic rational maps; quasiconformal conjugacy and surgery, the straightening theorem for polynomial-like maps of Douady-Hubbard (L2). Parameter space: the Mandelbrot set $M=\{c:\text{the orbit of }0\text{ stays bounded}\}$ is compact and connected, via the Boettcher coordinate and the Green function; external rays; hyperbolic components and the conjecture that they are dense (hyperbolicity). Kernel (connectedness): the conformal map $\Phi_M\colon\hat{\mathbb C}\setminus M\to\hat{\mathbb C}\setminus\overline{\mathbb D}$ is built by $\Phi_M(c)=\phi_c(c)$. (L3.)
5. [NEW] Fine structure. Yoccoz puzzles: the Julia set of a non-renormalizable quadratic polynomial with only repelling cycles is locally connected, and so is $M$ at such parameters (statement); MLC as the open conjecture (L1). Real quadratics: Jakobson's theorem (positive measure of parameters with an absolutely continuous invariant measure), and density of hyperbolicity in the real quadratic family (Kozlovski-Shen-van Strien; Lyubich-Graczyk-Swiatek, L1-L2).
6. [MOVE:TRANSFER] Positive area. Buff-Cheritat: quadratic polynomials with Julia sets of positive Lebesgue measure (Siegel parameters, Cremer). Avila-Lyubich: Feigenbaum quadratics with Julia sets of positive Lebesgue measure; this gives rational maps whose hyperbolic dimension differs from the Hausdorff dimension of the Julia set. Dictionary: Kleinian groups and rational maps (Sullivan's dictionary), with its failures. (L1.)

## Problems
**P1** [forge · prove · tags: ENCODE] @beat-1 — Prove that a continuous map of an interval with a periodic point of period 3 has periodic points of every period. *Why:* the covering-graph argument in its first case.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — For $f_c(x)=x^2+c$ list the parameters $c\in[-2,\frac14]$ with a superattracting cycle of period 1, 2, 3, 4, and compute the first Feigenbaum ratio from the period-doubling parameters. *Why:* universality as numerics.
**P3** [forge · prove · tags: COMPACTIFY] @beat-3 — Prove that for $f_c$ the filled Julia set is $\{z:\ |f_c^n(z)|\not\to\infty\}$, that it is compact, and that $J$ is the boundary. *Why:* the escape radius argument.
**P4** [forge · prove · tags: DEFORM] @beat-4 — Show $M$ is contained in the disc $|c|\le2$ and that $c\in M$ iff the orbit of $0$ is bounded by $2$, then show $\hat{\mathbb C}\setminus M$ is connected via the Boettcher coordinate $\phi_c$. *Why:* connectedness of $M$ from the dynamical plane.
**P5** [probe · counterexample · tags: LINEARIZE] @beat-3 — For $c=\frac14$ and $c=-\frac34$ identify the parabolic fixed point and the shape of the Julia set; compare with $c=0$ and $c=-2$. *Why:* the boundary of hyperbolicity.
**P6** [wield · compute · tags: LINEARIZE] @beat-3 — Find the Julia set of the Newton map $z\mapsto z-\frac{z^3-1}{3z^2}$ numerically, identify the basins, and find the number of free critical points. *Why:* an important application and the role of critical orbits.
**P7** [connect · explain · tags: TRANSFER] @beat-6 — State precisely the Sullivan dictionary line "no wandering domains $\leftrightarrow$ Ahlfors finiteness" and one place where it fails. *Why:* a Rosetta stone between rational maps and Kleinian groups.

## Leaves the reader with
- Terms: kneading sequence, renormalization, Fatou and Julia set, multiplier, attracting, parabolic and Siegel cycle, Boettcher coordinate, Mandelbrot set, holomorphic motion, polynomial-like map, hyperbolic parameter, Yoccoz puzzle, MLC.
- Results: Sharkovskii (kernel: covering graph); Montel gives the Fatou-Julia dichotomy; $M$ is connected (kernel: $\Phi_M(c)=\phi_c(c)$); density of hyperbolicity in the real quadratic family (statement); existence of Julia sets of positive area.

## Removal test
Without it, D-DS loses one-dimensional and holomorphic dynamics; D-CV loses complex dynamics (a destination in its own right); D-NTB and D-MP lose iteration over $p$-adic fields, and renormalization, at the end of the climb.

## Builder notes
Follow Milnor for beats 3-5, de Melo-van Strien for beats 1-2 and 5. The positive-area results should be stated with their setting, nothing more. Check at build time the status of density of hyperbolicity in the complex quadratic family (the Fatou conjecture is open).

---

---
id: R-DS-04
title: 'Hamiltonian dynamics, KAM theory and billiards'
kind: field
hours: 22
requires: [T08.09, T09.09, T09.10]
destinations: [D-DS]
moves_used: [FIX, LINEARIZE, SPLIT, EXTREMIZE, APPROXIMATE, DEFORM]
cast: [oscillator, torus, circle, maps-of-circle]
sources: ['Arnold, Mathematical Methods of Classical Mechanics, 2nd edition, Springer GTM 60, 1989', 'Moser and Zehnder, Notes on Dynamical Systems, Courant Lecture Notes 12, AMS, 2005', 'Sorrentino, Action-Minimizing Methods in Hamiltonian Dynamics, Mathematical Notes 50, Princeton University Press, 2015', 'Tabachnikov, Geometry and Billiards, Student Mathematical Library 30, AMS, 2005', 'Kaloshin and Sorrentino, On the local Birkhoff conjecture for convex billiards, arXiv:1612.09194', 'Bernard, Kaloshin and Zhang, Arnold diffusion in arbitrary degrees of freedom and crumpled 3-dimensional normally hyperbolic invariant cylinders, arXiv:1112.2773']
---
# R-DS-04 Hamiltonian dynamics, KAM theory and billiards

## Purpose
Conservative systems are neither stable nor chaotic: they are both, on sets of positive measure. This rung teaches integrable systems, the Kolmogorov-Arnold-Moser theorem with its proof by a quickly convergent iteration, variational methods (Aubry-Mather, weak KAM), instability (Arnold diffusion), and billiards as the test case. Afterwards the reader can read the recent work on the Birkhoff conjecture and on Arnold diffusion.

## Reader arrives knowing
- Hamiltonian mechanics, symplectic forms, Poisson brackets, canonical transformations (T08.09).
- Phase portraits, stability, the Poincare map and the horseshoe (T09.09, T09.10).
- Fourier series on the torus, Diophantine approximation as in T10.01 (T06.06).
- Newton's method and its quadratic convergence (T04.05), the Euler-Lagrange equation (T08.06).

## Narrative arc
- Hook: Is the solar system stable? Poincare found homoclinic tangles, which suggest chaos; Kolmogorov, Arnold and Moser found that most invariant tori survive small perturbation, which suggests stability. Both are true.
- Turn: The proof of survival needs a new idea: the small divisors that obstruct perturbation series are beaten by a Newton scheme whose error converges superexponentially.
- Payoff: what is left between the surviving tori; Arnold diffusion along the gaps; and billiards, where the question "which tables are integrable?" is still open.

## Beats
1. [NEW] Integrable systems. Arnold-Liouville: a compact connected level set of $n$ commuting integrals is a torus with linear flow in action-angle coordinates. Twist maps of the annulus, rotation numbers, resonant and Diophantine tori; the Poincare-Birkhoff theorem; Birkhoff normal forms and why perturbation series diverge. (L3 for Arnold-Liouville.)
2. [MOVE:FIX] The KAM theorem. For $H=H_0(I)+\varepsilon H_1(I,\theta)$ analytic with $\det H_0''\ne0$, the Diophantine tori ($|k\cdot\omega|\ge\gamma|k|^{-\tau}$) survive for small $\varepsilon$, with the measure of the surviving set tending to full. Proof by the Newton scheme: solve the linearized (homological) equation $\omega\cdot\partial_\theta u=f-\bar f$ coefficientwise with a loss $\gamma^{-1}|k|^\tau$, absorbed by shrinking the analyticity strip; the error is squared at each step, which beats the loss. Kernel: quadratic convergence of Newton's method defeats the polynomial loss of derivatives. (L2: full proof for a twist map.)
3. [MOVE:EXTREMIZE] Variational theory. Aubry-Mather: minimal orbits of twist maps exist for every rotation number, are ordered, and lie on Lipschitz graphs or Cantor sets ("cantori"); Mather measures; weak KAM theory and the Hamilton-Jacobi equation $H(x,d_xu)=c$; Peierls barrier. (L2.)
4. [MOVE:DEFORM] Instability. Homoclinic tangles, the Smale horseshoe near a transverse homoclinic point and the Melnikov method (L2); Arnold's example and the idea of Arnold diffusion: drift along a chain of normally hyperbolic invariant objects (the mechanism); statement of generic diffusion for more than $2$ degrees of freedom (Bernard-Kaloshin-Zhang, arXiv:1112.2773) and its conditions. (L1.)
5. [NEW] Billiards. A convex table gives an area-preserving twist map of the boundary phase space; the ellipse is integrable (caustics, by conic sections); Lazutkin's KAM theorem for smooth convex billiards; the Birkhoff conjecture: ellipses are the only integrable convex billiards. Results: Avila-De Simoi-Kaloshin (integrable deformations of ellipses of small eccentricity are ellipses) and Kaloshin-Sorrentino (the local version). Contrast: dispersing and semi-dispersing billiards (Sinai), which are hyperbolic (R-DS-01). (L1-L2.)
6. [MOVE:APPROXIMATE] Infinite dimensions. KAM for PDEs: reducibility, quasi-periodic solutions of nonlinear Schrodinger and wave equations (Kuksin, Poschel; Bourgain); why small divisors are worse in infinite dimensions. (L1.)

## Problems
**P1** [forge · prove · tags: LINEARIZE] @beat-1 — Prove the Arnold-Liouville theorem for $n=2$: a compact regular level set of two commuting integrals is a torus, and the flows are conjugate to linear flows. *Why:* the structure all of KAM perturbs.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Iterate the standard map $p'=p+K\sin\theta$, $\theta'=\theta+p'$ for $K=0.5,1,2$ in the Stepper and describe the phase portraits; find $K$ near which the last invariant circle seems to break. *Why:* the transition from stability to chaos, seen.
**P3** [forge · prove · tags: FIX] @beat-2 — Show that if $|k\cdot\omega|\ge\gamma|k|^{-\tau}$ then the homological equation has a solution of strip width $\rho-\delta$ with norm at most $C\gamma^{-1}\delta^{-\tau-n}\|f\|_\rho$. *Why:* the quantitative loss that Newton's method must beat.
**P4** [wield · explain · tags: FIX] @beat-2 — Run the argument for the circle map $x\mapsto x+\omega+\varepsilon f(x)$ (conjugacy to rotation) and say which hypothesis fails for rational $\omega$. *Why:* the simplest KAM-type statement (Arnold's theorem), with the small divisor visible.
**P5** [forge · prove · tags: EXTREMIZE] @beat-3 — Prove that a minimizing orbit of a twist map is ordered, and deduce that two minimizing orbits of the same rotation number do not cross. *Why:* order structure from a variational principle.
**P6** [wield · compute · tags: SYMMETRIZE] @beat-5 — For the ellipse show that the reflection law preserves the confocal conic caustic, and compute the second integral of the billiard map. *Why:* integrability of the ellipse, the model case of the conjecture.
**P7** [probe · counterexample · tags: BOUND] @beat-2 — Show that for $n=1$ degrees of freedom (area-preserving maps of the annulus) KAM circles divide phase space, but for $n\ge3$ the invariant tori have codimension at least $2$ in the energy surface and do not; explain why this allows diffusion. *Why:* the dimensional heart of Arnold diffusion.

## Leaves the reader with
- Terms: integrable system, action-angle variables, twist map, Diophantine frequency, small divisor, homological equation, Aubry-Mather set, Mather measure, weak KAM solution, homoclinic tangle, Arnold diffusion, Birkhoff billiard, caustic.
- Results: Arnold-Liouville; KAM for twist maps (kernel: Newton scheme beats the derivative loss); order of minimal orbits; integrability of the ellipse.

## Removal test
Without it, D-DS loses the Hamiltonian branch (KAM theory and Arnold diffusion); D-SG loses its dynamical motivation (the Arnold conjecture); D-MP loses classical stability and quantization of tori; D-CA loses small-divisor methods.

## Builder notes
Follow Moser-Zehnder for beats 1-2, Sorrentino for beat 3, Tabachnikov for beats 4-5. Check Arnold diffusion's current state (generic diffusion has several approaches: variational, geometric, Cheng-Yan, Kaloshin-Zhang) and the status of the Birkhoff conjecture at build time. P7's dimension count must be checked: tori of dimension $n$ in an energy surface of dimension $2n-1$ separate it only for $n=2$.

---

---
id: R-DS-05
title: 'Translation surfaces and Teichmuller dynamics'
kind: field
hours: 24
requires: [S31, T07.07, T08.04, T10.09]
destinations: [D-DS]
moves_used: [GLUE, SYMMETRIZE, SPLIT, LINEARIZE, TRANSLATE, TRANSFER]
cast: [torus, matrices-2x2, hyperbolic-plane, circle]
sources: ['Zorich, Flat surfaces, arXiv:math/0609392', 'Wright, Translation surfaces and their orbit closures: an introduction for a broad audience, arXiv:1411.1827', 'Forni and Matheus, Introduction to Teichmuller theory and its applications to dynamics of interval exchange transformations, flows on surfaces and billiards, arXiv:1311.2758', 'Eskin and Mirzakhani, Invariant and stationary measures for the SL(2,R) action on moduli space, arXiv:1302.3320', 'Eskin, Kontsevich and Zorich, Sum of Lyapunov exponents of the Hodge bundle with respect to the Teichmuller geodesic flow, arXiv:1112.5872', 'Mirzakhani and Wright, Full rank affine invariant submanifolds, arXiv:1608.02147']
---
# R-DS-05 Translation surfaces and Teichmuller dynamics

## Purpose
A billiard ball in a polygon with rational angles moves on a surface made of polygons glued by translation. The space of such surfaces carries an action of $SL_2(\mathbb R)$, and the rigidity theory of that action (an analog of Ratner's theorems, proved by Eskin-Mirzakhani and Eskin-Mirzakhani-Mohammadi) controls billiards and interval exchange maps. The rung builds the geometry, the dynamics and the statement of the rigidity theorems.

## Reader arrives knowing
- Homogeneous dynamics, Ratner's theorems and Howe-Moore mixing, as statements (S31).
- Classification of surfaces, gluing polygons, covering spaces (T07.07, T07.03).
- $SL_2(\mathbb R)$ and its action on the upper half-plane; lattices such as $SL_2(\mathbb Z)$ (T08.04).
- Riemann surfaces, holomorphic one-forms, genus (T10.09).

## Narrative arc
- Hook: On the square billiard, every direction is periodic or dense. On an L-shaped table, a theorem of Veech and Masur says: almost every direction is uniquely ergodic, and some directions are periodic. How does one see this?
- Turn: Unfold the billiard into a surface with a flat metric and the action of rotations and shears. Then a direction of a billiard is a point of an orbit of the group, and flow along the orbit is the geodesic flow on the moduli space.
- Payoff: orbit closures are always algebraic and have rich structure: the rigidity theorem of Eskin-Mirzakhani-Mohammadi, with consequences (counting, Lyapunov exponents, billiard asymptotics).

## Beats
1. [MOVE:GLUE] Translation surfaces: a finite union of polygons glued by translations, equivalently a Riemann surface $X$ with a nonzero holomorphic one-form $\omega$, with cone points at its zeros. Strata $\mathcal H(k_1,\dots,k_n)$ with $\sum k_i=2g-2$; local coordinates by periods; saddle connections, cylinders and holonomy. Billiards in rational polygons unfold to translation surfaces (Katok-Zemlyakov); the torus and the $L$-shaped table as examples. Kernel (unfolding): reflect the table across its sides; rational angles close the group of reflections to a finite one. (L3.)
2. [MOVE:SYMMETRIZE] The $SL_2(\mathbb R)$ action on a stratum; the diagonal subgroup is the Teichmuller geodesic flow $g_t=\operatorname{diag}(e^t,e^{-t})$, the rotations change the direction. Veech surfaces: stabilizer a lattice (Veech's dichotomy: every direction is periodic or uniquely ergodic); square-tiled surfaces and their $SL_2(\mathbb Z)$-orbits as finite-orbit examples. Kernel (square-tiled case): the orbit of a surface covering the torus with $n$ squares is finite under $SL_2(\mathbb Z)$. (L3.)
3. [NEW] Interval exchange maps as the first return of a directional flow; Rauzy-Veech induction as a coding of the geodesic flow; Masur and Veech: almost every interval exchange is uniquely ergodic (Masur's criterion via recurrence of $g_t$ in moduli space), and the Masur-Veech measure on a stratum is finite, ergodic and invariant. (L2.)
4. [MOVE:LINEARIZE] The Kontsevich-Zorich cocycle: the action of the flow on the first cohomology $H^1(X,\mathbb R)$ (the Hodge bundle). Lyapunov spectrum $1=\lambda_1>\lambda_2\ge\dots\ge\lambda_g\ge0$ and the symmetric negatives; simplicity of the spectrum for the Masur-Veech measure (Avila-Viana). The Eskin-Kontsevich-Zorich formula for $\lambda_1+\dots+\lambda_g$, as a sum over cylinders and the Siegel-Veech constant, proved by an analytic Riemann-Roch argument. (L1-L2.)
5. [MOVE:TRANSFER] The rigidity theorem and orbit closures. Eskin-Mirzakhani (stationary measures for a random walk on $SL_2(\mathbb R)$, upgraded to invariant measures by exponential drift and the Benoist-Quint entropy method): every ergodic $SL_2(\mathbb R)$-invariant probability measure on a stratum is affine, supported on an affine invariant manifold; Eskin-Mirzakhani-Mohammadi: every orbit closure is such a manifold. Filip: they are algebraic varieties, and the cocycle splits; Mirzakhani-Wright: full-rank manifolds are components of strata; Wright's cylinder deformation theorem. Dictionary with Ratner: unipotent flows on homogeneous spaces $\leftrightarrow$ $SL_2(\mathbb R)$ on strata; homogeneous orbit closures $\leftrightarrow$ affine ones. It breaks where strata fail to be homogeneous. (L1-L2: statements and architecture.)
6. [NEW] Consequences. Counting saddle connections and closed billiard trajectories (Eskin-Masur, Siegel-Veech); the wind-tree model. Open: classification of affine invariant manifolds in each stratum. (L1.)

## Problems
**P1** [forge · prove · tags: GLUE] @beat-1 — Unfold the $L$-shaped table (three unit squares) into a translation surface by reflecting in its sides; count the cone points and use Euler characteristic to find the genus and the stratum. *Why:* the dictionary from billiards to surfaces on the smallest nontrivial example.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — Show $\sum k_i=2g-2$ for a translation surface by Euler characteristic and Gauss-Bonnet applied to the flat metric. *Why:* why the strata have the form they do.
**P3** [forge · prove · tags: SYMMETRIZE] @beat-2 — For the torus with $\mathbb Z^2$ as its lattice, compute the stabilizer of the unit square under $SL_2(\mathbb R)$ and the orbit, a copy of $SL_2(\mathbb R)/SL_2(\mathbb Z)$. *Why:* the base case for Veech surfaces.
**P4** [wield · compute · tags: SPLIT] @beat-2 — Find the $SL_2(\mathbb Z)$-orbit of the square-tiled surface made of three squares in an L, and the number of surfaces in it. *Why:* a finite orbit computed by hand.
**P5** [forge · prove · tags: COMPACTIFY] @beat-3 — Show that on the square torus a direction of rational slope is periodic and one of irrational slope is uniquely ergodic (Weyl), and say which half of Veech's dichotomy each recovers. *Why:* the dichotomy in the case it is proved by elementary means.
**P6** [wield · estimate · tags: LINEARIZE] @beat-4 — In $\mathcal H(2)$ one has $\lambda_2=\frac13$ (Bainbridge). Use the Eskin-Kontsevich-Zorich formula $\lambda_1+\dots+\lambda_g=\frac1{12}\sum_i\frac{k_i(k_i+2)}{k_i+1}+\frac{\pi^2}3c_{\rm area}$ to find the Siegel-Veech constant $c_{\rm area}$. *Why:* using the formula, not proving it.
**P7** [probe · explain · tags: TRANSFER] @beat-5 — List three properties of unipotent flows on $SL_n(\mathbb R)/SL_n(\mathbb Z)$ used in Ratner's proof, and say for each whether it holds, fails, or is replaced in the $SL_2(\mathbb R)$ case on strata. *Why:* the Rosetta-style comparison that organizes the whole literature.

## Leaves the reader with
- Terms: translation surface, stratum, saddle connection, cylinder, Veech surface, square-tiled surface, Teichmuller flow, interval exchange map, Kontsevich-Zorich cocycle, Siegel-Veech constant, affine invariant manifold.
- Results: unfolding of rational billiards; Veech dichotomy; Masur-Veech unique ergodicity for almost every direction; the Lyapunov spectrum is simple (statement); the Eskin-Mirzakhani rigidity theorem (statement and architecture).

## Removal test
Without it, D-DS loses its most active area (the measure classification on moduli space); D-AG, D-CV and D-GT lose the flat-geometry view of Teichmuller theory; D-NTB loses an application of homogeneous dynamics outside homogeneous spaces.

## Builder notes
Follow Zorich's survey for beats 1-4, Wright's survey for beat 5, and Forni-Matheus for the Teichmuller geodesic flow. Check the status of classification results for affine invariant manifolds at build time, including the finiteness and algebraicity results (Filip; Eskin-Filip-Wright, arXiv:1702.02074). Check the value $c_{\rm area}=10/(3\pi^2)$ for $\mathcal H(2)$ against the literature before building P6's solution.
