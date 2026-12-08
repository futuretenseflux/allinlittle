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
