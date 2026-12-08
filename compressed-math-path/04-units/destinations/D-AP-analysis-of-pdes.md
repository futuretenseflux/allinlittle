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
