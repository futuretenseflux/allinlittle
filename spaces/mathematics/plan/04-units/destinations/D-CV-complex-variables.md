---
id: D-CV
title: 'Complex variables'
arxiv: math.CV
msc: ['30', '31', '32', '37F']
ladder: [S01, S07, S08, R-CV-01, R-CV-02, R-CV-03, F1, F2]
optional: [S22, S06, S05]
hours: 200
as_of: '2026-12'
---
# D-CV Complex variables

## Scope
Complex analysis in the trunk (T07.01 to T07.06) is the theory of one holomorphic variable. Research in math.CV is much wider. It has three centers of gravity.
- **Several complex variables.** Holomorphic functions of $z_1,\dots,z_n$ behave very differently: they extend across holes (Hartogs), domains have their own natural functions (domains of holomorphy), and the key analytic tool is the $\bar\partial$-equation with weighted $L^2$ estimates. Related: extension theorems, multiplier ideals, Bergman kernels, and CR geometry.
- **Pluripotential theory and complex geometry.** Plurisubharmonic functions, the complex Monge-Ampere operator, Kahler potentials, singular Kahler-Einstein metrics, K-stability, and Kobayashi hyperbolicity.
- **One-variable geometry and dynamics.** Riemann surfaces, quasiconformal maps, Teichmuller theory, Kleinian groups, and iteration of rational maps (the Mandelbrot set).

Neighbors: D-AG (the algebraic side: multiplier ideals, vanishing theorems, hyperbolicity), D-DG (Kahler geometry and canonical metrics), D-DS (holomorphic dynamics, Teichmuller dynamics), D-CA and D-AP (harmonic analysis, elliptic equations), D-NTA (complex tori, modular forms), D-GT (Teichmuller space, mapping class groups).

## The ladder
Trunk units the reader needs if some were skipped: T07.01 to T07.06 (one-variable complex analysis), T08.01 to T08.03 and T08.08 (manifolds, forms, Hodge theory), T09.05 to T09.08 (Sobolev and elliptic theory), T09.10 (chaotic dynamics), T10.09 (curves and Riemann surfaces).

1. **S01 Sheaf theory and cohomology** (20 h). Dolbeault theory is sheaf cohomology; coherent analytic sheaves appear in multiplier ideals.
2. **S07 Elliptic operators on manifolds and Hodge theory** (22 h). Fredholm and regularity theory on compact manifolds, which the $\bar\partial$-method uses.
3. **S08 Complex manifolds and Kahler geometry** (22 h). Almost complex structures, Dolbeault and Hodge decomposition, Kodaira vanishing.
4. **R-CV-01 Several complex variables and the d-bar problem** (24 h). Hartogs, pseudoconvexity, Hormander's $L^2$ method, extension theorems, multiplier ideals, Kobayashi metric.
5. **R-CV-02 Pluripotential theory, complex Monge-Ampere equations and positivity** (22 h). Currents, Bedford-Taylor, Yau's theorem, Kahler potentials, hyperbolicity.
6. **R-CV-03 Quasiconformal maps, Teichmuller theory and holomorphic dynamics** (22 h). Beltrami equation, Teichmuller space, Julia and Mandelbrot sets, Sullivan's theorem. This rung is independent of R-CV-01 and R-CV-02 and may be taken first by a reader aimed at one-variable geometry and dynamics.
7. **F1 Frontier map** (20 h) and **F2 Apprenticeship** (40 h or more).

Optional: S22 harmonic analysis (singular integrals behind the Beurling transform and Bergman projections; the skeleton lists it "light"); S06 for Chern classes in positivity; S05 for the algebraic-geometry side of vanishing theorems.

## Frontier seed
Every arXiv identifier below was opened in December 2026 and its abstract or title and author line read; summaries follow the abstracts unless marked.

### Landmark results
1. **Strong openness conjecture** (Guan and Zhou, 2013). For a plurisubharmonic function $\varphi$, the set of $c>0$ with $e^{-c\varphi}$ locally integrable is open; proved in the strong form of Demailly's conjecture. arXiv:1311.3781.
2. **Optimal $L^2$ extension and the Suita conjecture** (Blocki, 2013; Guan and Zhou, 2013; Berndtsson and Lempert, 2014). Ohsawa-Takegoshi extension with the optimal constant; consequences include Suita's conjecture on Bergman kernels and logarithmic capacity and its equality case. Blocki: Invent. Math. 193 (2013), doi:10.1007/s00222-012-0423-2; Guan-Zhou: arXiv:1310.7169; Berndtsson-Lempert: arXiv:1407.4946.
3. **Kobayashi's hyperbolicity conjecture** (Siu, 2012; Brotbek, 2016). Brotbek proves that a general sufficiently ample hypersurface in a smooth projective variety is Kobayashi hyperbolic; Deng gives effective degree bounds for the Debarre and Kobayashi conjectures. Siu: arXiv:1209.2723; Brotbek: arXiv:1604.00311; Deng: arXiv:1703.07560; Demailly's survey: arXiv:1801.04765 (survey title read, content not re-read).
4. **Canonical Kahler metrics and properness** (Chen and Cheng, 2018; Darvas and Rubinstein, 2015). For discrete automorphism group, existence of constant scalar curvature Kahler metrics and properness of the $K$-energy are tied to the non-existence of destabilizing geodesic rays; Darvas-Rubinstein give counterexamples to Tian's original properness conjecture with continuous automorphisms, and replace it by a corrected form. arXiv:1801.00656, arXiv:1506.07129. Background: Berman-Boucksom-Guedj-Zeriahi, arXiv:0907.4490; Darvas's survey, arXiv:1902.01982.
5. **Mandelbrot set and Julia sets** (Dudko and Lyubich, 2018; Avila and Lyubich, 2015). The Mandelbrot set is locally connected at certain infinitely renormalizable satellite parameters, and the Julia sets there have positive area; Feigenbaum quadratic polynomials with Julia sets of positive Lebesgue measure. arXiv:1808.10425, arXiv:1504.02986.
6. **Orbit closures in moduli spaces** (Eskin and Mirzakhani, 2013; Eskin, Mirzakhani, Mohammadi, 2013). Invariant measures and orbit closures for the $SL_2(\mathbb R)$ action on moduli spaces of abelian differentials, with unipotent-flow-style rigidity. arXiv:1302.3320, arXiv:1305.3015.

### Active programs and open problems
- The MLC conjecture (local connectivity of the Mandelbrot set) and the density of hyperbolicity in the quadratic family; renormalization of polynomial-like and pacman maps.
- Green-Griffiths-Lang conjectures: that varieties of general type have a proper subvariety containing all entire curves; Kobayashi hyperbolicity of complements of curves in projective surfaces and of generic hypersurfaces with effective bounds.
- Extension theorems and multiplier ideals: effective versions, the openness conjectures in all settings, optimal constants for non-reduced and singular centers.
- Canonical Kahler metrics: the Yau-Tian-Donaldson conjecture for cscK metrics in general, singular Kahler-Einstein metrics, and the geometry of the space of Kahler potentials.
- Bergman kernels and CR geometry: asymptotics, Szego projections, sub-Riemannian geometry of boundaries [no verified source opened].
- Teichmuller dynamics: classification of orbit closures in strata in all genus, and the geometry of the Weil-Petersson metric.
- Quasiconformal analysis and conformal dimension [no verified source opened].

### On-ramps
- Hormander, *An Introduction to Complex Analysis in Several Variables*, 3rd ed. (North-Holland, 1990).
- Demailly, *Complex Analytic and Differential Geometry* (online book, Institut Fourier).
- Krantz, *Function Theory of Several Complex Variables*, 2nd ed. (AMS Chelsea, 2001).
- Milnor, *Dynamics in One Complex Variable*, 3rd ed. (Princeton, 2006); Carleson and Gamelin, *Complex Dynamics* (Springer, 1993).
- Ahlfors, *Lectures on Quasiconformal Mappings*, 2nd ed. (AMS, 2006); Hubbard, *Teichmuller Theory*, vol. 1 (Matrix Editions, 2006).
- Darvas, Geometric pluripotential theory on Kahler manifolds, arXiv:1902.01982.

### Where the field talks
arXiv math.CV (with math.AG, math.DS, math.DG cross-lists); journals: Annals, Invent. Math., Acta Math., J. Geom. Anal., Math. Ann., Ann. Inst. Fourier, Ergodic Theory Dynam. Systems; the Several Complex Variables seminars at Michigan and Princeton and the Madrid and Wuppertal meetings [not opened]; Current Developments in Mathematics talks on dynamics and canonical metrics.

## F1 Frontier map: instructions for this field
Search arXiv math.CV for the last 24 months and cross-lists in math.AG and math.DS. Threads to cover: (1) $L^2$ methods, extension and openness; (2) pluripotential theory and Monge-Ampere equations on singular spaces; (3) cscK, Kahler-Einstein and K-stability; (4) Kobayashi hyperbolicity and the Green-Griffiths-Lang conjectures, including recent work on surfaces (an arXiv title on Kobayashi hyperbolicity of general surfaces via the Poincare problem appeared in a search; it was not opened and is an unverified lead); (5) holomorphic dynamics, renormalization and MLC; (6) Teichmuller theory and dynamics; (7) Bergman kernels and CR geometry. Verify each seed result still stands and look for follow-ups, especially on the Mandelbrot set and on hyperbolicity bounds.

## F2 Apprenticeship: candidate papers and starter questions
Papers (refresh at build time):
- Berndtsson and Lempert (arXiv:1407.4946): a short proof of Ohsawa-Takegoshi with sharp estimates; reproduce the one-dimensional case and the use of a twisted $\bar\partial$ equation.
- Guan and Zhou on strong openness (arXiv:1311.3781): reproduce the one-variable case of strong openness and the use of the multiplier ideal.
- Avila and Lyubich (arXiv:1504.02986): reproduce the geometric lemma on thin Julia sets in the quadratic family at a hyperbolic example.
- Darvas and Rubinstein (arXiv:1506.07129): reproduce the counterexample structure on a toric or homogeneous model.
Starter exercises:
1. Compute the Bergman kernel of the unit disc, the ball and the bidisc, and check the Suita inequality for the disc (known).
2. Compute multiplier ideals and jumping numbers of monomial and quasi-homogeneous weights (known; compare with the log canonical threshold literature).
3. Compute the Kobayashi pseudometric of annuli and of the punctured disc (known).
4. Plot the Mandelbrot set near a satellite parameter of bounded type and count periods of hyperbolic components (computation).
5. Find the extremal quasiconformal map on a torus with a slit (possibly known; search first).

## Honest notes
- The skeleton's five field-rung topics were compressed to three because three rungs were assigned. Geometric function theory and hyperbolicity are folded into R-CV-01 (Kobayashi metric) and R-CV-02 (positivity); Kleinian groups, CR geometry and conformal dimension are not covered at all. Complex dynamics beyond the quadratic family and holomorphic dynamics in several variables (Bedford-Smillie, Dinh-Sibony) are not covered.
- S22 harmonic analysis is listed optional; R-CV-03 quotes the $L^p$ bounds for the Beurling transform instead of proving them.
- The ladder reaches the introductions of current papers; the full proofs of Ohsawa-Takegoshi in sharp form, strong openness, Yau's theorem, Teichmuller's theorem, and Brotbek's theorem are out of reach in about 200 hours.
- Descriptions of Siu's theorem, Demailly's survey, Blocki's paper and the Eskin-Mirzakhani theorem come from the abstracts read for Guan-Zhou, Brotbek, Deng, Chen-Cheng, Darvas-Rubinstein, Dudko-Lyubich, Avila-Lyubich and EMM; for Siu, Demailly, Blocki and Eskin-Mirzakhani (arXiv:1302.3320) only titles and authors were read.
