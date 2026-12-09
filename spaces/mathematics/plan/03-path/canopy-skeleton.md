# Canopy skeleton: from the trunk to the research frontier

The trunk ends with a reader who has qualifying-exam breadth. The canopy takes that reader into
depth in any one field. It has three kinds of piece.

- **Destinations** (`D-XX`): 34 research fields. The list is not ours: it is the arXiv
  mathematics taxonomy (32 categories, less `math.GM` and `math.HO`, with number theory split
  in two) plus three neighbors that are mathematical research fields in all but name
  (theoretical computer science, mathematics of machine learning, applied mathematics and
  modeling). Using an external list answers "any one field they choose" without our choosing.
- **Shared rungs** (`Snn`): 36 units of second-year graduate material that several destinations
  need. Sharing is the canopy's compression: a reader who changes field keeps most of the climb.
- **Field rungs** (`R-XX-nn`): three to five units per destination, special to it.

Each destination ends with two **frontier units** that are not written in advance, because the
frontier moves: `F1 Frontier map` and `F2 Apprenticeship`. They are built at the time of
reading from the live literature by the protocol in `05-builders-guide/frontier-protocol.md`,
seeded by the destination file. A destination file therefore states: scope, the ladder (which
rungs, in what order), and the frontier seed as of the date written.

A rung is about 20 hours of reader time (range 14 to 30). A typical ladder is three to five
shared rungs, three to five field rungs and the two frontier units: roughly 200 to 300 hours
from the end of the trunk to reading current papers with understanding. That figure is a
planning estimate, and it is larger for fields with deep machinery (arithmetic geometry,
homotopy theory) than for fields with a short climb (combinatorics).

**A reader need not finish the trunk first.** Every rung lists its trunk prerequisites;
`tools/path.py D-XX` prints the smallest set of trunk units and rungs that reaches a destination.

---

# Shared rungs

Format: `id title` | hours | requires | used by. Then content. Levels as in the trunk;
rung content is L2 unless marked.

## Sheaves, schemes, cohomology

### S01 Sheaf theory and cohomology
- hours: 20 | requires: T10.12, T07.11, T08.03 | used by: D-AC, D-AG, D-AT, D-CV, D-MP, D-NTA, D-RT, D-SG
- content: Sheaves on a topological space; direct and inverse image, tensor and Hom; injective resolutions; sheaf cohomology as a derived functor; comparison with Cech cohomology; fine and soft sheaves; de Rham and Dolbeault theorems as sheaf theory; local systems and monodromy; Leray spectral sequence stated; proper base change stated; Verdier duality (L1).

### S02 Spectral sequences and derived categories
- hours: 22 | requires: T07.11, T07.12 | used by: D-AG, D-AT, D-CT, D-KT, D-NTA, D-RA, D-RT, D-SG
- content: Spectral sequence of a filtered complex and of a double complex; convergence; Serre, Leray and Grothendieck spectral sequences with worked computations; triangulated categories; the derived category of an abelian category; derived functors revisited; Ext as Hom in the derived category; t-structures (L1); dg-enhancements (L1).

### S03 Schemes I: morphisms and coherent sheaves
- hours: 24 | requires: T10.12 | used by: D-AC, D-AG, D-NTA, D-RA
- content: Properties of schemes and morphisms: reduced, integral, Noetherian, finite type, finite, affine; separated and proper morphisms with the valuative criteria; Proj; closed subschemes and ideal sheaves; quasi-coherent and coherent sheaves in full; pushforward and pullback; base change; fibers and families; the functor of points revisited (L3 on the definitions and standard examples).

### S04 Schemes II: divisors, line bundles, differentials
- hours: 22 | requires: S03 | used by: D-AC, D-AG, D-NTA
- content: Weil and Cartier divisors; the Picard group; invertible sheaves and maps to projective space; ample and very ample; linear systems; Bertini's theorem (statement and use); blowing up in general; Kahler differentials; smooth, etale and unramified morphisms; the canonical sheaf; adjunction; curves revisited in this language.

### S05 Cohomology of schemes
- hours: 24 | requires: S04, S01 | used by: D-AC, D-AG, D-CV, D-NTA
- content: Cohomology of quasi-coherent sheaves; affine schemes have none; cohomology of projective space; Serre finiteness and vanishing; Euler characteristic and Hilbert polynomial; Ext sheaves; Serre duality; higher direct images; flatness, flat base change, semicontinuity; cohomology and base change; Riemann-Roch for curves and surfaces as applications; formal functions (L1).

### S16 Commutative algebra II: homological methods
- hours: 20 | requires: T10.04, T07.11, T10.08 | used by: D-AC, D-AG, D-CO, D-RA
- content: Regular sequences and depth; Koszul complex; Cohen-Macaulay and Gorenstein rings; Auslander-Buchsbaum formula; regular local rings are those of finite global dimension (Serre); canonical modules; local cohomology; Hilbert functions and multiplicity; Grobner bases as the computational shadow.

## Arithmetic

### S13 Galois cohomology and class field theory
- hours: 28 | requires: T10.06, T07.11, T05.09 | used by: D-AG, D-KT, D-NTA
- content: Group cohomology in full; Tate cohomology; cohomology of profinite groups; Hilbert 90 and Kummer theory again; the different, the discriminant and higher ramification groups, tame and wild; Artin L-functions and conductors (L2); Brauer groups; local class field theory (statement, and proof by one chosen route); ideles and global class field theory (statements, with the architecture of proof); Artin reciprocity recovered; local and global duality stated (L1).

### S14 Etale cohomology and the Weil conjectures
- hours: 24 | requires: S05, S13, T10.10 | used by: D-AG, D-NTA, D-RT
- content: Etale morphisms; the etale fundamental group, completing Rosetta stone R5; sites and sheaves on them; etale cohomology of curves; $\ell$-adic cohomology; the Lefschetz trace formula and rationality of the zeta function; statement of Deligne's theorem and the idea of weights (L1); perverse sheaves and the decomposition theorem (L1).

### S15 Automorphic forms and representations
- hours: 26 | requires: T10.11, S13, S09 | used by: D-NTA, D-NTB, D-RT
- content: Adeles in earnest; Tate's thesis; modular forms as functions on adelic groups; automorphic representations of $GL_2$; local representations of $GL_2(\mathbb{Q}_p)$ (L1-L2); Hecke algebras; $L$-functions and their functional equations; Galois representations attached to modular forms (statement); the Langlands correspondence and functoriality as conjectures with known cases; the trace formula as an idea (L1).

## Lie theory and algebra

### S09 Semisimple Lie algebras and compact Lie groups
- hours: 24 | requires: T08.05, T09.04 | used by: D-DG, D-MP, D-NTA, D-QA, D-RT
- content: Full proofs of what T08.05 stated: Cartan subalgebras, root space decomposition, Serre's relations, existence and uniqueness; universal enveloping algebra and Poincare-Birkhoff-Witt; Verma modules; highest-weight classification; Weyl character and dimension formulas. Compact Lie groups: maximal tori, Weyl group, Weyl integration formula, Peter-Weyl proved, Borel-Weil (L2).

### S10 Algebraic groups
- hours: 22 | requires: T10.08, T08.05, T05.09 | used by: D-GR, D-NTA, D-RT
- content: Affine algebraic groups; Jordan decomposition; tori and diagonalizable groups; solvable groups and the Borel fixed point theorem; Borel and parabolic subgroups; flag varieties; reductive groups and root data; Bruhat decomposition; classification statement; groups over non-closed fields (L1); finite groups of Lie type (L2).

### S36 Quivers, Hopf algebras and quantum groups
- hours: 22 | requires: T08.05, T05.11, T07.11 | used by: D-CO, D-OA, D-QA, D-RA, D-RT
- content: Representations of quivers; path algebras; Gabriel's theorem and the ADE pattern again; Auslander-Reiten theory (L2); Hopf algebras; the quantum group $U_q(\mathfrak{sl}_2)$ and its representations; $R$-matrices and braid group representations; crystal bases (L2); cluster algebras (L2); tensor categories (L2).

## Topology

### S06 Characteristic classes and K-theory
- hours: 22 | requires: T08.08, T07.12 | used by: D-AT, D-CV, D-DG, D-GT, D-KT, D-MP, D-OA, D-SG
- content: Classification of vector bundles by maps to Grassmannians; Stiefel-Whitney, Chern, Pontryagin and Euler classes by axioms and by computation; splitting principle; Thom isomorphism; cobordism (L1); topological K-theory; Bott periodicity; Chern character; the Atiyah-Singer index theorem stated, with Gauss-Bonnet, Riemann-Roch and the signature theorem as special cases.

### S11 Homotopy theory
- hours: 24 | requires: T07.12, S02 | used by: D-AT, D-CT, D-GT, D-KT
- content: Cofibrations and fibrations; long exact sequences; Hurewicz and Whitehead theorems proved; cellular approximation; Eilenberg-MacLane spaces and representability of cohomology; Postnikov towers; obstruction theory; Serre spectral sequence at work; Steenrod operations; spectra and generalized cohomology theories (L2); model categories (L2).

### S12 Higher categories
- hours: 24 | requires: S11, T05.13 | used by: D-AT, D-CT, D-KT, D-LO, D-QA, D-SG
- content: Simplicial sets and nerves; quasi-categories; limits, colimits and adjunctions in an $\infty$-category; presentable and stable $\infty$-categories; the $\infty$-category of spectra; operads and $E_n$-algebras; symmetric monoidal $\infty$-categories (L1); $\infty$-topoi and derived geometry (L1). Aim: read papers written in this language, not rebuild its foundations.

### S18 Three-manifolds and hyperbolic geometry
- hours: 22 | requires: T07.12, T08.07 | used by: D-DG, D-GR, D-GT, D-SG
- content: Heegaard splittings; Dehn surgery; prime and torus decompositions; Seifert fibered spaces; hyperbolic structures and ideal triangulations; Mostow rigidity; the eight geometries and the geometrization theorem (statement); knots and links: Seifert surfaces, Alexander polynomial, Jones polynomial by skein relations.

### S19 Geometric group theory
- hours: 20 | requires: T07.08, T08.07 | used by: D-DS, D-GN, D-GR, D-GT, D-MG, D-OA
- content: Cayley graphs and word metrics; quasi-isometry; the Svarc-Milnor lemma; growth; ends; hyperbolic groups and their boundaries; the word problem; CAT(0) spaces and cube complexes; groups acting on trees (Bass-Serre theory); amenability; property (T) (L2).

## Geometry

### S07 Elliptic operators on manifolds and Hodge theory
- hours: 22 | requires: T09.08, T08.08 | used by: D-AG, D-AP, D-AT, D-CV, D-DG, D-GT, D-MP, D-SG, D-SP
- content: Differential operators and symbols; Sobolev spaces on a compact manifold; parametrices; elliptic regularity and the Fredholm property; proof of the Hodge theorem; the Bochner technique; Dirac operators and the index (statement); the heat kernel on a manifold and its short-time expansion (L2).

### S08 Complex manifolds and Kahler geometry
- hours: 22 | requires: S01, S07 | used by: D-AG, D-CV, D-DG, D-MP, D-SG
- content: Complex and almost complex structures; holomorphic vector bundles; Dolbeault cohomology; Hermitian metrics and the Chern connection; Kahler manifolds; the Kahler identities; Hodge decomposition; Lefschetz theorems; Kodaira vanishing and embedding; Calabi-Yau theorem stated (L1).

### S17 Symplectic topology: foundations
- hours: 22 | requires: T08.09, S06 | used by: D-GT, D-MP, D-SG
- content: Moser's method; Darboux and neighborhood theorems; Lagrangian submanifolds; Hamiltonian group actions, moment maps and reduction; toric manifolds and convexity; almost complex structures; pseudoholomorphic curves and Gromov non-squeezing (L2); the Arnold conjecture and the idea of Floer homology (L1-L2).

### S20 Geometric analysis toolkit
- hours: 22 | requires: S07, T08.07 | used by: D-DG
- content: Maximum principles on manifolds; volume comparison (Bishop-Gromov) and splitting; harmonic functions and maps; minimal surfaces: first and second variation, stability, monotonicity; mean curvature flow and Ricci flow: short-time existence and basic estimates (L2); the Yamabe problem (L1); the Einstein constraint equations (L1).

### S21 Geometric measure theory
- hours: 20 | requires: T06.08, T09.07 | used by: D-AP, D-CA, D-DG, D-MG
- content: Hausdorff measure and dimension in depth; covering theorems; rectifiable sets; area and coarea formulas; functions of bounded variation and sets of finite perimeter; the isoperimetric inequality in full; varifolds and currents (L2); existence of area minimizers and the idea of regularity theory (L2).

### S34 Optimal transport and metric measure spaces
- hours: 20 | requires: T09.13, T08.07, T06.09 | used by: D-AM, D-AP, D-DG, D-FA, D-MG, D-ML, D-OC, D-PR, D-ST
- content: Monge and Kantorovich problems; duality; Brenier's theorem; Wasserstein spaces; displacement convexity; gradient flows of entropy and the heat equation; functional inequalities (logarithmic Sobolev, transport-entropy); Gromov-Hausdorff convergence; Ricci curvature bounds without smoothness (L2).

## Analysis

### S22 Harmonic analysis: the real-variable toolkit
- hours: 24 | requires: T06.08, T06.07 | used by: D-AM, D-AP, D-CA, D-CV, D-FA, D-NTB, D-PR, D-SP
- content: Maximal functions and covering lemmas in depth; Calderon-Zygmund decomposition; singular integrals; Marcinkiewicz and Riesz-Thorin interpolation proved; Littlewood-Paley theory; Fourier multipliers; Hardy spaces and BMO; oscillatory integrals and stationary phase with proofs; restriction and Kakeya problems stated with first results (L2); decoupling (L1).

### S23 Nonlinear elliptic and parabolic equations
- hours: 22 | requires: T09.08 | used by: D-AM, D-AP, D-NA
- content: De Giorgi-Nash-Moser theory; Schauder estimates; Harnack inequalities; viscosity solutions; fully nonlinear equations (L2); variational methods: constrained minimization, mountain pass, concentration-compactness; reaction-diffusion equations and traveling waves; free boundary problems (L1).

### S24 Dispersive equations and fluids
- hours: 24 | requires: T09.08, S22 | used by: D-AM, D-AP, D-MP
- content: Dispersion and Strichartz estimates; local and global well-posedness of nonlinear Schrodinger and wave equations; scattering; criticality. Euler and Navier-Stokes: Leray weak solutions, strong solutions, the regularity problem, vorticity, Beale-Kato-Majda; weak solutions of Euler and Onsager's conjecture (L1-L2); kinetic equations (L1).

### S25 Operator algebras
- hours: 22 | requires: T09.04 | used by: D-FA, D-GR, D-KT, D-MP, D-OA, D-PR, D-SP
- content: $C^*$-algebras: Gelfand-Naimark, states and the GNS construction, representations, examples from groups and dynamics. Von Neumann algebras: the double commutant theorem, factors and their types, traces, group von Neumann algebras; amenability and nuclearity (L1); K-theory of $C^*$-algebras (L2); free probability (L2).

### S26 Spectral theory and microlocal analysis
- hours: 24 | requires: T09.04, T09.08 | used by: D-AP, D-CA, D-FA, D-MP, D-SP
- content: Unbounded self-adjoint operators and the spectral theorem in full; quadratic forms; perturbation theory; Schrodinger operators: essential spectrum, bound states; scattering (L2); pseudodifferential operators; wavefront sets and propagation of singularities; semiclassical analysis (L2); proof of Weyl's law.

## Probability, statistics, computation

### S27 Stochastic analysis
- hours: 24 | requires: T06.12, T06.10 | used by: D-AM, D-AP, D-DS, D-FA, D-ML, D-OC, D-PR, D-ST
- content: Continuous martingales and semimartingales; stochastic integration in full; Ito and Stratonovich; Levy's characterization; Girsanov; strong and weak solutions of stochastic differential equations; martingale problems; Markov processes, semigroups and generators; Feynman-Kac proved; local time (L2); Malliavin calculus, rough paths and stochastic PDE (L1).

### S28 Statistical mechanics and random structures
- hours: 24 | requires: T06.11, T06.12, T11.04 | used by: D-CO, D-ML, D-MP, D-PR
- content: Gibbs measures; the Ising model: Peierls argument, uniqueness at high temperature, correlation inequalities; percolation: critical probability, Harris-Kesten; random-cluster representation; random graphs: the phase transition in depth; random matrices: Wigner's law, Gaussian ensembles, the Tracy-Widom law stated (L2); conformal invariance and SLE (L1-L2); KPZ universality (L1); spin glasses (L1).

### S29 High-dimensional probability and learning theory
- hours: 22 | requires: T06.14, T06.10 | used by: D-AM, D-CS, D-FA, D-IT, D-ML, D-NA, D-PR, D-ST
- content: Sub-Gaussian and sub-exponential variables; concentration of Lipschitz functions; non-asymptotic random matrix bounds; chaining and suprema of processes; Vapnik-Chervonenkis dimension and Rademacher complexity; uniform laws; generalization bounds; minimax lower bounds (Le Cam, Fano); sparse recovery; the Johnson-Lindenstrauss lemma.

### S30 Convex optimization and first-order methods
- hours: 20 | requires: T09.13 | used by: D-AM, D-CS, D-IT, D-ML, D-NA, D-OC, D-ST
- content: Subdifferential calculus and Fenchel duality in depth; convergence rates for smooth and strongly convex problems; acceleration and lower bounds; proximal methods and splitting; stochastic gradient methods; mirror descent and online learning (L2); interior-point theory; nonconvex landscapes (L1).

### S31 Ergodic theory and homogeneous dynamics
- hours: 22 | requires: T09.10, T08.04 | used by: D-DS, D-GN, D-GR, D-NTA, D-NTB, D-PR
- content: Entropy theory in depth; joinings and disjointness; spectral theory of dynamical systems; multiple recurrence and Szemeredi's theorem by Furstenberg's method; flows on homogeneous spaces: mixing (Howe-Moore), Ratner's theorems stated, Oppenheim conjecture as an application; measure rigidity (L1).

### S32 Additive combinatorics and higher-order Fourier analysis
- hours: 20 | requires: T11.04 | used by: D-CO, D-CS, D-DS, D-NTB
- content: Sumset calculus; Balog-Szemeredi-Gowers; Freiman's theorem; quantitative Roth; Gowers norms and inverse theorems (L2); arithmetic regularity; the polynomial and slice-rank methods; sum-product phenomena; transference and primes (L1).

### S33 Advanced complexity and pseudorandomness
- hours: 22 | requires: T11.07, T11.05 | used by: D-CO, D-CS, D-IT, D-LO
- content: The PCP theorem with proof outline and hardness of approximation; expanders and their uses; derandomization and pseudorandom generators; communication complexity; circuit lower bounds and the natural-proofs barrier; proof complexity (L1); fine-grained complexity (L1); quantum complexity classes (L2).

### S35 Quantum field theory for mathematicians
- hours: 24 | requires: T09.04, T08.09, T08.08 | used by: D-GT, D-MP, D-QA, D-SG
- content: Classical field theory and symmetry; canonical quantization of free fields; path integrals and perturbation theory, with Feynman diagrams as combinatorics; the idea of renormalization; gauge theories; two-dimensional conformal field theory and vertex algebras (L2); topological field theories by Atiyah's axioms, Chern-Simons theory and the Jones polynomial; mirror symmetry stated (L1).

---

# Destinations

Format: scope, the shared rungs normally used, and the topics its field rungs should cover.
Field-rung topics here are the orchestrator's first design; the destination files in
`04-units/destinations/` give the final ladder after frontier research.

| ID | Field (arXiv) | Shared rungs | Field-rung topics |
|---|---|---|---|
| D-LO | Logic (math.LO) | none | model theory II (stability, o-minimality, applications); set theory II (forcing in full, large cardinals, inner models, determinacy); computability, randomness and descriptive set theory; proof theory, type theory and formalization |
| D-GN | General topology (math.GN) | none (uses R-LO set theory rung) | set-theoretic topology and cardinal invariants; continua and dimension theory; topological groups and topological dynamics |
| D-CO | Combinatorics (math.CO) | S32, S28, S33 (optional), S36 (optional), S16 (optional) | extremal and probabilistic methods II (regularity, containers, absorption, Ramsey bounds); algebraic combinatorics II (symmetric functions, Coxeter combinatorics, matroids and Hodge-theoretic methods); structural and spectral graph theory; discrete and high-dimensional convex geometry; enumerative, analytic and statistical-physics methods |
| D-NTA | Number theory: algebraic and arithmetic geometry (math.NT) | S03, S04, S05, S13, S14, S15, S09, S10, S01, S02 | arithmetic of elliptic curves and abelian varieties; Galois representations and modularity; $p$-adic Hodge theory and perfectoid methods; Shimura varieties and the Langlands program; Diophantine geometry |
| D-NTB | Number theory: analytic and additive (math.NT) | S22, S32, S31, S15 (light) | multiplicative number theory and zeros of $L$-functions; sieves and gaps between primes; circle method and exponential sums; analytic theory of $L$-functions (subconvexity, moments); multiplicative functions, Diophantine approximation and transcendence |
| D-AG | Algebraic geometry (math.AG) | S01, S02, S03, S04, S05, S08, S14 (optional), S16 (optional) | curves, surfaces and classification; intersection theory and enumerative geometry; moduli spaces, stacks and deformation theory; birational geometry and the minimal model program; derived categories and Hodge theory |
| D-AC | Commutative algebra (math.AC) | S16, S03, S05 (light) | homological conjectures and big Cohen-Macaulay algebras; characteristic-$p$ methods and singularities; combinatorial commutative algebra and free resolutions; local cohomology, D-modules and multiplier ideals |
| D-RA | Rings and algebras (math.RA) | S36, S02 | noncommutative ring theory and division algebras; representation theory of finite-dimensional algebras; nonassociative algebras (Lie, Jordan, super); noncommutative algebraic geometry |
| D-GR | Group theory (math.GR) | S19, S18 (optional), S10, S31 (optional), S25 (light) | finite groups: the classification, fusion systems, local-global conjectures; geometric group theory II (boundaries, cube complexes, mapping class groups); lattices, rigidity and arithmetic groups; asymptotic and profinite group theory |
| D-RT | Representation theory (math.RT) | S09, S10, S36, S02, S01, S15 (optional) | geometric representation theory (flag varieties, D-modules, perverse sheaves, Kazhdan-Lusztig); category O, Soergel bimodules and modular representations; representations of real and $p$-adic groups; geometric Satake and geometric Langlands; categorification and quiver varieties |
| D-QA | Quantum algebra (math.QA) | S36, S35, S09, S12 (optional) | quantum groups and crystals in depth; tensor, fusion and modular categories; vertex algebras and conformal field theory; topological field theories and knot homologies; deformation quantization and integrable systems |
| D-CT | Category theory (math.CT) | S12, S11, S02 | category theory II (monads, Kan extensions, enriched categories, toposes); two-dimensional and monoidal category theory; $\infty$-categories II; categorical logic, type theory and condensed mathematics |
| D-KT | K-theory and homology (math.KT) | S06, S11, S02, S12, S25 (optional), S13 (optional) | algebraic K-theory; motivic cohomology and motivic homotopy; trace methods (topological Hochschild and cyclic homology); operator K-theory and index theory; cyclic homology and noncommutative geometry |
| D-AT | Algebraic topology (math.AT) | S11, S02, S06, S12, S01 | stable homotopy theory and the Adams spectral sequence; chromatic homotopy theory; equivariant and motivic homotopy; manifolds, surgery and cobordism; rational homotopy, operads and applied topology |
| D-GT | Geometric topology (math.GT) | S18, S19, S06, S17 (optional), S35 (light) | knot theory and knot homologies; four-manifolds; Floer theories and gauge theory; mapping class groups and Teichmuller theory; hyperbolic three-manifolds after geometrization, and contact topology |
| D-DG | Differential geometry (math.DG) | S07, S20, S06, S08, S21 (optional), S34 (optional) | Riemannian geometry II (comparison, convergence, collapse); Ricci flow; minimal surfaces and mean curvature flow; scalar curvature and general relativity; special holonomy, gauge theory and Kahler-Einstein metrics |
| D-SG | Symplectic geometry (math.SG) | S17, S06, S08, S02, S35 (light) | pseudoholomorphic curves and Gromov-Witten theory; Floer theory and Fukaya categories; homological mirror symmetry; contact topology and quantitative symplectic geometry |
| D-MG | Metric geometry (math.MG) | S34, S21, S19 (light) | convex geometry and asymptotic geometric analysis; discrete geometry: packing, tiling, incidence, rigidity; metric spaces with curvature bounds and analysis on metric spaces; sub-Riemannian geometry and metric embeddings |
| D-CV | Complex variables (math.CV) | S08, S01, S07, S22 (light) | several complex variables and the d-bar problem; Riemann surfaces, Teichmuller theory and quasiconformal maps; complex dynamics; pluripotential theory and complex Monge-Ampere equations; geometric function theory and hyperbolicity |
| D-CA | Classical analysis and ODEs (math.CA) | S22, S21 (light), S26 (light) | restriction, Kakeya and decoupling; singular integrals II, weights and time-frequency analysis; special functions, orthogonal polynomials and Riemann-Hilbert methods; differential equations in the complex domain; fractal geometry and projections |
| D-FA | Functional analysis (math.FA) | S25, S26, S22 (light), S29 (light) | geometry of Banach spaces; operator theory and semigroups; topological vector spaces and distribution theory in depth; function spaces and interpolation; nonlinear functional analysis |
| D-OA | Operator algebras (math.OA) | S25, S06 (light), S19 (light) | classification of $C^*$-algebras; von Neumann algebras and rigidity; free probability; noncommutative geometry, KK-theory and quantum groups; subfactors and links with quantum information |
| D-SP | Spectral theory (math.SP) | S26, S07, S25 (light) | Schrodinger operators and localization; spectral geometry and eigenfunctions; scattering theory and resonances; random operators and universality |
| D-AP | Analysis of PDEs (math.AP) | S22, S23, S24, S07, S21 (optional), S27 (light), S34 (light), S26 (light) | fluid dynamics at the frontier (convex integration, singularity formation); dispersive and wave equations at the frontier; kinetic theory and hydrodynamic limits; calculus of variations, free boundaries and regularity; singular stochastic PDE and homogenization |
| D-DS | Dynamical systems (math.DS) | S31, S19 (light), S27 (light) | hyperbolic dynamics and thermodynamic formalism; one-dimensional and holomorphic dynamics; Hamiltonian dynamics and KAM theory; Teichmuller dynamics and billiards; smooth ergodic theory and rigidity |
| D-PR | Probability (math.PR) | S27, S28, S29, S31 (light), S34 (light) | random matrices and universality; conformally invariant models, Gaussian free field and Liouville quantum gravity; KPZ universality and integrable probability; Markov chain mixing and interacting particle systems; stochastic PDE and random geometry |
| D-ST | Statistics theory (math.ST) | S29, S30, S27 (light) | asymptotic and decision theory in depth; high-dimensional statistics and computational barriers; nonparametric and minimax theory, conformal inference; causal inference and selective inference; Bayesian nonparametrics and computation |
| D-ML | Mathematics of machine learning (stat.ML, cs.LG) | S29, S30, S27 (light), S28 (light), S34 (light) | generalization in overparameterized models; optimization and training dynamics of neural networks; approximation theory and architectures; generative models and diffusion; reinforcement and online learning; AI for mathematics |
| D-NA | Numerical analysis (math.NA) | S30 (light), S29 (light), S23 (light) | finite element methods II and finite element exterior calculus; numerical linear algebra II and randomized methods; numerical methods for conservation laws and structure-preserving integration; high-dimensional approximation and learning-based solvers; inverse problems and uncertainty quantification |
| D-OC | Optimization and control (math.OC) | S30, S27 (light), S34 (light) | nonlinear and nonconvex optimization, variational analysis; combinatorial and integer optimization, semidefinite hierarchies; control theory; stochastic control and mean-field games; control of PDE and shape optimization |
| D-MP | Mathematical physics (math.MP) | S35, S09, S26, S28, S07, S06 (optional), S25 (light), S17 (light) | quantum many-body systems and stability of matter; constructive quantum field theory and statistical field theory; mathematical general relativity; integrable systems and exactly solved models; geometry and string theory (mirror symmetry, gauge theory) |
| D-IT | Information theory (math.IT) | S29, S33 (light), S30 (light) | Shannon theory in depth; coding theory II (algebraic-geometry codes, list decoding, LDPC and polar codes, locally testable and quantum codes); information-theoretic methods in statistics and combinatorics; quantum information theory |
| D-CS | Theoretical computer science (cs.CC, cs.DS, cs.CR) | S33, S29 (light), S32 (light), S30 (light) | algorithms II (spectral and continuous methods, sublinear and streaming); complexity II (circuit lower bounds, meta-complexity, proof complexity); foundations of cryptography; quantum computing theory; average-case complexity and learning |
| D-AM | Applied mathematics and modeling | S23, S24, S27 (light), S30 (light) | continuum mechanics and fluid dynamics; mathematical biology; inverse problems, imaging and data assimilation; multiscale methods and homogenization; networks, finance and other applied domains |

## Not destinations, with reasons

- `math.GM` General mathematics: a miscellany, not a field with a frontier.
- `math.HO` History and overview: the path carries history inside its narrative; historical
  research is a different discipline with different methods.
- Mathematics education (MSC 97): likewise a different discipline.
