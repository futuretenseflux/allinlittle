# The map of physics

Plan dated 20 December 2026. Tables between `generated` markers are written by `scripts/build_coverage.py`.

## Two maps, kept apart on purpose

**The plan's own map** is the ledger: `data/units.yaml` lists, for each of the 62 units, exactly what it teaches. That is what the plan promises.

**The independent map** is a benchmark compiled by helpers who were forbidden to look at the plan: 441 topics from published PhD qualifying-exam syllabi, the GRE Physics outline and standard core texts (`data/benchmark_core.yaml`), and 523 topics beyond the exam subjects, from graduate lecture-note series and standard texts, each rated A ("any research physicist should know") or B ("expected only near that subfield") (`data/benchmark_beyond.yaml`). That is what physics, as usually taught, contains. Each file names the sources its compiler actually opened and says which parts came from memory of standard texts.

Coverage is the second map traced onto the first. Every one of the 964 benchmark items is in `data/coverage.yaml` (and `data/map.csv` for a spreadsheet) with one of these fates:

- **in the trunk, named**: a `teaches` line names it;
- **in the trunk, implied**: no line names it, but a named item cannot be taught without it;
- **added to the trunk after the audit**: the audit found it missing and a unit's `teaches` list was extended;
- **taught in a Ladder**: too specialised for the trunk; a named rung of a named Ladder carries it;
- **excluded**, with the reason.

## Result

<!-- generated:summary:start -->
Of 441 qualifying-exam items, 441 are taught in the trunk (20 of them only after the audit), 0 in a Ladder, 0 excluded. Of 308 beyond-exam items rated 'any research physicist should know', 308 are in the trunk (29 only after the audit), 0 in a Ladder, 0 excluded.
<!-- generated:summary:end -->

<!-- generated:areas:start -->
| Area | Items | Named in trunk | Implied in trunk | Added after audit | Ladder only | Excluded | Main units |
|---|---|---|---|---|---|---|---|
| Classical mechanics | 60 | 56 | 1 | 3 | 0 | 0 | U04, U12, U13, U10, U11 |
| Electromagnetism and optics | 75 | 68 | 7 | 0 | 0 | 0 | U18, U16, U19, U22, U17 |
| Quantum mechanics | 90 | 87 | 2 | 1 | 0 | 0 | U30, U32, U29, U34, U33 |
| Thermodynamics and statistical mechanics | 67 | 60 | 5 | 2 | 0 | 0 | U25, U26, U39, U27, U24 |
| Special relativity | 18 | 18 | 0 | 0 | 0 | 0 | U15, U19 |
| Mathematical methods | 62 | 47 | 5 | 10 | 0 | 0 | U23, U17, U20, U09, U08 |
| General and modern physics (exam level) | 69 | 62 | 3 | 4 | 0 | 0 | U41, U52, U53, U01, U35 |
| Quantum field theory | 47 | 26 | 0 | 2 | 19 | 0 | U49, U48, U46, U47, U50 |
| Particle physics | 35 | 26 | 4 | 0 | 5 | 0 | U51, U50, U61, U60, U49 |
| Nuclear physics | 24 | 14 | 4 | 0 | 6 | 0 | U52, U06, U58, U50 |
| General relativity | 34 | 26 | 3 | 0 | 5 | 0 | U55, U54, U56, U61, U58 |
| Cosmology | 34 | 30 | 0 | 0 | 4 | 0 | U60, U59, U58 |
| Astrophysics | 35 | 24 | 2 | 2 | 7 | 0 | U58, U39, U57, U52, U11 |
| Condensed matter | 72 | 53 | 5 | 1 | 13 | 0 | U41, U44, U43, U42, U40 |
| Atomic, molecular, optical | 39 | 25 | 3 | 3 | 8 | 0 | U36, U35, U34, U29, U46 |
| Quantum information | 27 | 16 | 1 | 2 | 8 | 0 | U38, U29, U44 |
| Plasma physics | 21 | 14 | 1 | 1 | 5 | 0 | U57, U20 |
| Fluids and continuum mechanics | 25 | 18 | 1 | 1 | 5 | 0 | U57, U09, U41, U01, U45 |
| Nonlinear dynamics | 15 | 11 | 0 | 2 | 2 | 0 | U14, U45 |
| Soft matter and biological physics | 26 | 17 | 0 | 1 | 8 | 0 | U45, U27 |
| Computational physics | 28 | 11 | 0 | 9 | 8 | 0 | U23, U02, U07, U40, U26 |
| Experimental methods and statistics | 31 | 26 | 0 | 0 | 5 | 0 | U53, U23, U21, U08, U43 |
| Advanced mathematics | 30 | 14 | 1 | 5 | 10 | 0 | U54, U50, U47, U20, U31 |
| **All** | **964** | **749** | **48** | **49** | **118** | **0** | |
<!-- generated:areas:end -->

How the audit was run, what it found the first time, and how far its grading can be trusted are in `08-quality/checks.md`, section 2.

## What was kept, merged and cut

**Kept in the trunk:** everything on the qualifying-exam map and everything rated A beyond it. The trunk is deliberately broader than a qualifying exam (it includes quantum field theory through the Standard Model, general relativity, cosmology, condensed matter through topology, soft matter, plasmas, instruments and statistics), because the finish line is a research physicist's working knowledge, and narrower in drill.

**Merged:** the eleven merges of `01-strategy.md` section 6. In map terms: the separate "mathematical methods" area has no unit of its own (its 62 exam items and 30 advanced items are taught inside physics units, see the "Main units" column); thermodynamics and statistical mechanics are one sequence; "modern physics" as a survey course does not exist, because each of its topics is met where its theory is.

**Moved to Ladders:** tier-B items, by field.

<!-- generated:ladders:start -->
| Ladder | Benchmark items it carries |
|---|---|
| L01 | Anharmonic effects and thermal expansion; de Haas–van Alphen and Shubnikov–de Haas; Feynman diagrams at finite temperature; Quantum phase transitions; Spin liquids and frustrated magnetism; Quantum spin chains and Bethe ansatz; Luttinger liquid and bosonization; Quasicrystals and amorphous solids; Defects, dislocations, and mechanical properties; Thermoelectric effects; Neutron scattering and dynamic structure factor; Fermi liquid instabilities, charge density waves; Electron microscopy and AFM; Random matrix theory |
| L02 | Gross–Pitaevskii equation; Autler–Townes splitting and EIT; Sub-Doppler cooling and Sisyphus; Feshbach resonances; Ultracold Fermi gases, BEC–BCS crossover; Ion traps (Paul trap); Quantum noise and input-output theory; Mass spectrometry |
| L03 | Quantum Fourier transform; Quantum complexity classes BQP; Quantum channels and Kraus operators; Surface code idea; Variational quantum eigensolver; Superconducting qubits (transmon); Trapped-ion and neutral-atom qubits; Holevo bound and quantum capacity |
| L04 | Hong–Ou–Mandel effect; Ultrafast optics and high-harmonic generation |
| L05 | LSZ reduction formula; Generating functionals and Schwinger–Dyson equations; Callan–Symanzik equation; Faddeev–Popov gauge fixing and ghosts; BRST symmetry; Ward–Takahashi identities; Infrared divergences and Bloch–Nordsieck; Soft and collinear divergences, KLN theorem; Dispersion relations and analyticity of S-matrix; Fujikawa method for anomalies; Instantons and theta vacuum; Schwinger effect and pair production in strong fields; Parton distribution functions and DGLAP evolution; Chiral perturbation theory; Heavy quark effective theory; Strong CP problem and axions; Young tableaux and tensor products of reps |
| L06 | Hadron collider kinematics (rapidity, pT); Double beta decay and neutrinoless searches; Monte Carlo simulation and unfolding; Time-of-flight and coincidence techniques; Trigger and data acquisition systems |
| L07 | Compound nucleus and optical model; Collective models: rotation and vibration; Nuclear magnetic moments and Schmidt lines; Nuclear halos and drip lines; Mössbauer effect |
| L08 | Black hole accretion disks and shakura-Sunyaev; Active galactic nuclei and quasars; Galactic structure and Milky Way dynamics; Dynamical friction and relaxation time; Interstellar medium phases and HII regions; Gamma-ray bursts and fireballs; Bondi accretion and Bondi–Hoyle |
| L09 | Press–Schechter and halo mass function; Weak lensing and cosmic shear; N-body simulations of structure formation; Cosmological gravitational waves and primordial black holes |
| L10 | Energy conditions; ADM formalism and 3+1 decomposition; Numerical relativity basics; Quasinormal modes and ringdown; Tetrad/spin connection formalism |
| L11 | Solitons, kinks, and monopoles; Large-N expansion; Thermal field theory and Matsubara formalism; Schwinger–Keldysh closed-time-path formalism; Conformal field theory basics (2D, Virasoro); Quantum field theory in curved spacetime; Unruh effect and Hawking radiation derivation; Lie derivatives; Fiber bundles and connections; Homotopy groups and topological defects; Homology, Euler characteristic; Chern–Simons and characteristic classes; Zeta-function regularization; Perturbation theory and Borel summation |
| L12 | Granular matter; Reptation and polymer dynamics; Viscoelasticity and rheology; Protein folding and energy landscapes; Neuron membrane: Hodgkin–Huxley, cable equation; Stochastic gene expression and chemical master equation; Single-molecule force spectroscopy |
| L13 | MHD equilibrium and Grad–Shafranov; MHD instabilities: kink, sausage, interchange, Rayleigh–Taylor; Laser–plasma interaction; Space plasmas: solar wind and magnetosphere; Particle-in-cell simulations |
| L14 | Lift, drag, and aerodynamic forces; Rotating fluids, Coriolis, geostrophic balance; Solitons and KdV equation; Elastic beams, plates, buckling; Poincaré–Bendixson theorem; Synchronization and Kuramoto model; Population dynamics, Lotka–Volterra; Elliptic integrals and elliptic functions |
| L15 | Lattice Boltzmann and CFD basics; Stability analysis, CFL condition; Finite element method; Spectral methods; Cluster algorithms and critical slowing down; Exact diagonalization and Lanczos; Parallel computing and HPC; Automatic differentiation; Sparse matrices and iterative solvers (conjugate gradient) |
<!-- generated:ladders:end -->

**Excluded from the benchmark, with reasons:**

<!-- generated:excluded:start -->
No benchmark item is excluded.
<!-- generated:excluded:end -->

**Excluded by design, whether or not a benchmark lists them:**

| Left out | Reason |
|---|---|
| History of physics, priority, biography | The path follows the logic of the subject. People appear only when their reasoning is the shortest route to an idea. |
| Mathematical rigour: measure theory, functional analysis, existence and uniqueness proofs, distribution theory done properly | The reader needs to compute and to know where care is required; U17, U30 and U48 flag the places. Ladder L11 teaches the geometry and topology that current formal theory uses. |
| A second formalism where one suffices (Routhians, matrix mechanics as a separate development, Gaussian units as a working system, the Hamiltonian formulation of general relativity outside L10) | Each costs hours and unlocks nothing the first formalism does not. |
| Special functions beyond those the trunk meets (hypergeometric, elliptic, Mathieu, Airy beyond its use in WKB) | Looked up when needed; the trunk teaches how such functions arise and how to handle one never seen before (U17). |
| Engineering practice: circuit design beyond op-amp level, antenna and optical design, reactor engineering, device fabrication | Outside physics as a research subject; the physical principles are in U18, U21, U22, U41, U52. |
| Laboratory craft that needs apparatus | Fixed by the brief. U53 teaches how instruments work and how measurements are designed and analysed; hands-on skill is not acquired. See `08-quality/weaknesses.md`. |
| Whole applied fields: geophysics, atmospheric physics beyond L14, medical physics, acoustics, materials processing, physical chemistry beyond the bond | Each is an application of trunk physics with its own literature; L00 says how to build a Ladder to any of them. |
| Production-scale computing: parallel programming, large codes, GPU methods | Ladder L15. The trunk teaches numerical methods at the scale of a laptop and a page of code. |

## The removal test on units

A unit survives if cutting it would lose something. Three independent supports were checked for every unit; the numbers are in `08-quality/results/validation_report.md`.

1. **Dependents.** Is it a prerequisite of a later unit? Units with none are leaves.
2. **Coverage.** How many benchmark items have it as their home? A unit that no benchmark item points to would be teaching something no independent syllabus asks for.
3. **Forms.** Does it forge a Form, or supply one of the recognitions that a Form needs to count as one?

Each spec also carries its own one-line removal test, naming what would break. Leaves are justified by coverage and by the Ladders that start from them; the leaf list and the per-unit coverage counts are in the validation report. The one unit no benchmark item points to is U62 (how to enter a research field), which the finish line requires and no syllabus lists.

## The removal test on problems

Every problem in a spec declares the techniques it exercises and a `why` line. The validator flags a problem when every technique it carries is already practised in at least four other units and it is not a gate, an estimate, a regeneration, an experiment, a data analysis or an open investigation. Flagged problems were then reviewed one by one and cut unless their `why` named an experience no other problem gives. Counts before and after are in `08-quality/checks.md`, section 4.
