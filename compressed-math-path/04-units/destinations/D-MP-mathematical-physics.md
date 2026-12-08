---
id: D-MP
title: 'Mathematical physics'
arxiv: math.MP
msc: ['81', '82', '83', '35', '37']
ladder: [S07, S26, S09, S35, S28, R-MP-01, R-MP-02, R-MP-03, R-MP-04, F1, F2]
optional: [S01, S06, S08, S17, S25, S24, R-MP-05]
hours: 270
as_of: '2026-12'
---
# D-MP Mathematical physics

## Scope
Mathematical physics (arXiv `math.MP`, cross-listed with `math-ph`) is the part of mathematics that proves theorems about the models of physics. It is not one subject. Five threads carry most of the current work.
- *Quantum many-body systems.* Ground states of interacting bosons and fermions, stability of matter, spin systems and the classification of gapped phases.
- *Constructive and statistical field theory.* Making sense of interacting quantum fields as probability measures: $\Phi^4$ models, Yang-Mills, Liouville theory, and the renormalization group that decides which exist.
- *Mathematical general relativity.* The Cauchy problem for Einstein's equations: stability of black holes, singularities, cosmic censorship.
- *Integrable systems and exactly solved models.* Solitons, Bethe ansatz, integrable probability.
- *Geometry and strings.* Mirror symmetry, Gromov-Witten theory, gauge theory and Coulomb branches.

Neighbors: D-AP (analysis of PDE, where the Einstein and kinetic problems live), D-PR (random fields, Liouville, random matrices), D-QA (quantum groups, vertex algebras), D-SG and D-AG (mirror symmetry), D-OA (operator algebras in quantum statistical mechanics), D-SP (Schrodinger operators).

## The ladder
Prerequisites from the trunk: T09.04 and T09.08 (spectral theorem, regularity and evolution), T08.05 and T08.08, T08.09 (Lie algebras, differential forms, symplectic basics), T06.12 (Gaussian processes) and T09.14 (asymptotics).
1. S07 Elliptic operators and Hodge theory (22 h): the analytic base for the constraint equations and for index-theoretic arguments.
2. S26 Spectral theory and microlocal analysis (24 h): Schrodinger operators, bound states, scattering; every thread uses it.
3. S09 Semisimple Lie algebras and compact Lie groups (24 h): symmetry in physics, and the algebra under integrable models.
4. S35 Quantum field theory for mathematicians (24 h): the language of fields, path integrals and gauge theory.
5. S28 Statistical mechanics and random structures (24 h): Gibbs measures, Ising model, random matrices; the probabilistic language of field theory.
6. R-MP-01 Many-body quantum mechanics and stability of matter (22 h): Fock space, Bogoliubov theory, dilute Bose gas, spin systems.
7. R-MP-02 Constructive and statistical field theory (22 h): Wick ordering, $\Phi^4_2$, renormalization group, stochastic quantization, chaos.
8. R-MP-03 Mathematical general relativity (24 h): constraints, well-posedness, black holes, stability statements.
9. R-MP-04 Integrable systems and exactly solved models (22 h): Lax pairs, solitons, Yang-Baxter, Bethe ansatz.
10. F1 Frontier map (about 20 h) and F2 Apprenticeship (40 h or more).

Optional: R-MP-05 (22 h, geometry and string theory) with its prerequisites S01, S06, S08, S17 for readers aiming at mirror symmetry or gauge theory; S25 for quantum statistical mechanics in the operator-algebra form; S24 for dispersive and fluid equations (background to R-MP-03). A reader picks two or three threads: the ladder is a trunk with branches, and a reader who finishes all four field rungs has read about 90 hours of field-specific material beyond the shared rungs.

## Frontier seed
All identifiers were opened on arXiv on 2026-12-08 (title, authors and abstract read; the arXiv listing shows at most the first four authors, so longer author lists are abbreviated) unless marked.

### Landmark results
1. **Lee-Huang-Yang formula for the Bose gas.** Fournais and Solovej (2019) proved the lower bound $e(\rho)\ge4\pi a\rho^2\bigl(1+\tfrac{128}{15\sqrt\pi}\sqrt{\rho a^3}+o(\sqrt{\rho a^3})\bigr)$ for dilute bosons with a positive $L^1$ potential, "thereby proving" the formula, arXiv:1904.06164. Basti, Cenatiempo, Giuliani, Olgiati and coauthors (2022) gave the matching upper bound for hard spheres in the thermodynamic limit, arXiv:2212.04431.
2. **The DOZZ formula.** Kupiainen, Rhodes and Vargas (2017) proved the Dorn-Otto-Zamolodchikov-Zamolodchikov formula for the three-point function of Liouville conformal field theory, built from Gaussian multiplicative chaos, arXiv:1707.08785. Guillarmou, Kupiainen, Rhodes and Vargas (2021) extended to Segal's axioms and a bootstrap, arXiv:2112.14859.
3. **Triviality in four dimensions.** Aizenman and Duminil-Copin (2019) proved that scaling limits of critical and near-critical four-dimensional Ising-type models and of lattice-cutoff $\lambda\phi^4$ are Gaussian, arXiv:1912.07973.
4. **$\Phi^4_3$ by new methods.** Hairer's regularity structures (arXiv:1303.5113) give the dynamics. Gubinelli and Hofmanova (arXiv:1810.01700) built the Euclidean $\Phi^4_3$ measure on $\mathbb R^3$ by PDE arguments, with non-Gaussian limit points that are reflection positive and translation invariant. Barashkov and Gubinelli (arXiv:1805.10814) gave a variational description of the measure.
5. **Stability of black holes.** Dafermos, Holzegel, Rodnianski and Taylor (2021) proved the nonlinear stability of the Schwarzschild exterior, arXiv:2104.08222. Klainerman and Szeftel (2021) is the main paper of a series proving the stability of Kerr for small angular momentum, arXiv:2104.11857. Hintz and Vasy (2016) proved the global nonlinear stability of Kerr-de Sitter, arXiv:1606.04014.
6. **Interior of black holes.** Dafermos and Luk (2017) proved the $C^0$ stability of the Kerr Cauchy horizon for interior data, which, combined with exterior stability, would disprove the $C^0$ formulation of strong cosmic censorship, arXiv:1710.01722. Kehle and Unger (2022) built examples of collapse to extremal Reissner-Nordstrom in finite advanced time, a disproof of the third law of black hole thermodynamics in that model, arXiv:2211.15742.
7. **Two-dimensional Yang-Mills.** Chandra, Chevyrev, Hairer and Shen (2020) constructed the stochastic Yang-Mills heat flow in two dimensions as a Markov process, arXiv:2006.04987; Chevyrev and Shen (2023) proved the Yang-Mills measure invariant, with a universality theorem for lattice approximations, arXiv:2302.12160. Chatterjee (2015) computed Wilson loops in strongly coupled lattice $SO(N)$ gauge theory at large $N$, arXiv:1502.07719.
8. **Hilbert's sixth problem.** Deng, Hani and Ma (2024) derived Boltzmann's equation from hard spheres for arbitrarily long times as long as the Boltzmann solution exists, extending Lanford's theorem, arXiv:2408.07818; the companion paper (2025) derives compressible Euler and incompressible Navier-Stokes-Fourier, arXiv:2503.01800.
9. **Classification of quantum phases.** Ogata defined invariants of symmetry-protected phases: a second cohomology class for split pure states on spin chains (arXiv:1908.08621) and an $H^3(G,\mathbb T)$-valued index in two dimensions (arXiv:2101.00426).
10. **Higher-genus mirror symmetry.** Chang, Guo and Li proved BCOV's Feynman rule for the quintic, giving the genus one and two potentials and the Yamaguchi-Yau equations, arXiv:1810.00394; Guo, Janda and Ruan proved three of the four predicted structural properties of the higher-genus Gromov-Witten theory of the quintic (finite generation, holomorphic anomaly equation, orbifold regularity), arXiv:1812.11908.
11. **Moonshine.** Duncan, Griffin and Ono proved existence of the umbral moonshine modules in the 22 remaining cases, arXiv:1503.01472.
12. **Coulomb branches.** Nakajima proposed a mathematical definition of Coulomb branches of 3d $\mathcal N=4$ gauge theories, arXiv:1503.03676.

### Active programs and open problems
- Existence of four-dimensional quantum Yang-Mills with a mass gap (Clay problem) [statement from memory, not opened]; and any nontrivial interacting scalar field theory in four dimensions: triviality results (item 3) make the latter doubtful.
- Bose-Einstein condensation of the interacting gas in the thermodynamic limit [open to my knowledge; from memory].
- Full subextremal Kerr stability and the formulation of strong cosmic censorship (the $C^2$ form, Christodoulou) [status from memory].
- Hilbert's sixth beyond the rarefied hard-sphere gas: dense gases, quantum and plasma settings.
- Classification of gapped phases beyond symmetry-protected invariants; equivalence of the mathematical indices with those of physics.
- The conifold gap for the quintic, and structure of higher-genus theory for general Calabi-Yau threefolds (the abstract of arXiv:1812.11908 proves three of four).
- Complete conformal bootstrap and integrability for Liouville theory and its relation to random surfaces (links to D-PR).
- Rigorous constructions of three-dimensional Yang-Mills and of gauge theories in dimension four.

### On-ramps
- Chatterjee, Yang-Mills for probabilists, arXiv:1803.01950.
- Hairer, Introduction to regularity structures, arXiv:1401.3014.
- Rhodes and Vargas, Gaussian multiplicative chaos and applications: a review, arXiv:1305.6221; Berestycki and Powell, Gaussian free field and Liouville quantum gravity, arXiv:2404.16642.
- Dafermos and Rodnianski, Lectures on black holes and linear waves, arXiv:0811.0354.
- Nachtergaele, Sims and Young, Quasi-locality bounds for quantum lattice systems I, arXiv:1810.02428.
- Lieb and Seiringer, The Stability of Matter in Quantum Mechanics, Cambridge, 2010; Cox and Katz, Mirror Symmetry and Algebraic Geometry, AMS, 1999.

### Where the field talks
arXiv `math.MP` and `math-ph`; journals Communications in Mathematical Physics, Annales Henri Poincare, Journal of Mathematical Physics, Reviews in Mathematical Physics, Letters in Mathematical Physics, Annals of PDE [from memory]; the International Congress on Mathematical Physics, held every three years [from memory]; Oberwolfach and Current Developments in Mathematics programs; the Clay Millennium Problem list.

## F1 Frontier map: instructions for this field
Search the `math.MP` and `math-ph` listings for the last 24 months, plus `math.AP` for Einstein and kinetic papers, `math.PR` for field theory, and `quant-ph` papers cross-listed to `math-ph` on many-body physics. Check the ICM 2026 proceedings and prize citations, and the most recent Current Developments and Bourbaki talks. Cover at least these threads: the Bose gas and other many-body asymptotics; Yang-Mills and $\Phi^4$ construction; Liouville theory and random surfaces; stability and singularities in general relativity; derivation of macroscopic equations from particle systems; classification of quantum phases; mirror symmetry, Coulomb branches and gauge theory; integrable probability. Re-verify items 1 to 12 above (several series were incomplete when the seed was written: the Kerr stability series and the proofs for the quintic). Tie each technique to a rung: Bogoliubov to R-MP-01, Wick ordering and chaos to R-MP-02, energy estimates to R-MP-03, Lax pairs to R-MP-04.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (check the current versions):
- Aizenman and Duminil-Copin, arXiv:1912.07973. Reproduce the random current switching lemma and the intersection estimate in a toy dimension; locate where $d=4$ is used.
- Barashkov and Gubinelli, arXiv:1805.10814. Reproduce the variational formula for $\Phi^4_2$ on a torus and see what changes in $d=3$.
- Basti et al., arXiv:2212.04431. Reproduce the Bogoliubov energy computation behind the constant $\tfrac{128}{15\sqrt\pi}$ and the structure of the trial state.
- Ogata, arXiv:1908.08621. Reproduce the cohomology class of a split state on a chain, with the AKLT chain as the example.

Starter exercises (none were searched for novelty; treat all as likely known unless a search shows otherwise):
1. Evaluate the Bogoliubov integral that produces $\tfrac{128}{15\sqrt\pi}$ and check it numerically. Known.
2. Simulate lattice $\Phi^4$ in two dimensions and measure the logarithmic mass counterterm. Known.
3. Compute the $\mathbb Z/2\times\mathbb Z/2$ class of the AKLT chain from its matrix product form. Known.
4. Find the moment threshold of Gaussian multiplicative chaos in a numerical experiment and compare it with $\gamma^2<d$. Known.
5. Solve the radial wave equation on Schwarzschild numerically and compare the late-time decay with the expected power law at fixed radius. Probably known; asks for the exponent in your own simulation.

## Honest notes
- The ladder is a trunk with branches. A reader cannot read every thread to the frontier in 270 hours; the frontier of mathematical general relativity alone needs another 100 hours of hyperbolic PDE beyond R-MP-03.
- Mirror symmetry and gauge theory sit in an optional rung because they need four extra rungs (S01, S06, S08, S17) not otherwise used. The skeleton's field-rung list had five topics and all five are written; only four are in the main ladder.
- The skeleton lists S24, S08 and S17 as used by D-MP, but not in D-MP's shared-rung row; they are optional here, and S08 and S17 are required for R-MP-05.
- Not covered: random matrices as such (S28 and D-PR), operator algebra methods in quantum statistical mechanics (S25), the full constructive program in three dimensions, conformal field theory beyond the Liouville picture, topological phases and anyons, and quantum information.
- Not opened: the Clay problem statement, ICM 2026 materials, the published journal versions of the cited preprints. Items marked from memory were not verified.
