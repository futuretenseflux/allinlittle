# The path

Plan dated 20 December 2026. Tables between `generated` markers are written by `scripts/make_tables.py` from `data/units.yaml`; do not edit them by hand.

## Shape

The path has a **trunk** of 62 units in ten Books and 15 **Ladders**. The trunk is one story, written to be read in order from U01 to U62, and it is also a dependency graph, so a reader with a destination can take only the units that destination needs. The Ladders start from the trunk and each climbs into one subfield until the reader can follow its current papers.

<!-- generated:books:start -->
| Book | Title | Units | Hours |
|---|---|---|---|
| 0 | First tools | U01–U06 | 108 |
| 1 | The linear world | U07–U09 | 60 |
| 2 | The principle | U10–U15 | 92 |
| 3 | Fields and light | U16–U22 | 124 |
| 4 | Chance and heat | U23–U27 | 84 |
| 5 | Quantum | U28–U38 | 180 |
| 6 | Quantum matter | U39–U45 | 130 |
| 7 | Relativistic quanta | U46–U53 | 150 |
| 8 | Gravity and the cosmos | U54–U60 | 136 |
| 9 | The edge | U61–U62 | 20 |
| | **Trunk** | **62 units** | **1084** |
<!-- generated:books:end -->

Hours are planned first-pass study time for a reader who arrives with the unit's prerequisites: reading, the embedded problems, and the unit's experiments or programs. They are estimates and have not been tested on people (`08-quality/weaknesses.md`).

## The ten Books

**Book 0, First tools (U01–U06).** From arithmetic to Newton's world. Numbers, units and estimation; calculus invented for motion, with a first program; vectors and forces; the conserved quantities; then the first two members of the Cast, the Spring and the Orbit. A reader leaves able to estimate, differentiate, integrate, simulate, and solve the oscillator and the Kepler problem.

**Book I, The linear world (U07–U09).** Linear algebra arrives as coupled oscillators, Fourier analysis as waves on a string, vector calculus as fluids and heat. Three units carry most of the mathematics the rest of the path runs on.

**Book II, The principle (U10–U15).** Least action, Noether's theorem, Hamiltonian phase space, rotation, chaos, and special relativity. After it, mechanics is a method and spacetime is the arena.

**Book III, Fields and light (U16–U22).** Electrostatics as the potential problem; magnetism derived from relativity; Maxwell's equations in covariant form as the first field theory and the first gauge theory; light in matter (where complex analysis is taught); optics; guided waves and radiation.

**Book IV, Chance and heat (U23–U27).** Probability and inference; entropy by counting; thermodynamics as its consequence; ensembles; transport, noise and hydrodynamics as the first effective theory.

**Book V, Quantum (U28–U38).** The quantum scale by estimation; the whole formalism on two-state systems; wave mechanics; the oscillator and the path integral; symmetry and angular momentum; hydrogen; approximation methods; atoms and molecules; light and atoms; scattering; entanglement and quantum information.

**Book VI, Quantum matter (U39–U45).** Quantum gases; phase transitions and renormalisation; crystals and bands; the many-body language; magnets, superfluids and superconductors; topology and correlation; soft, living and driven matter.

**Book VII, Relativistic quanta (U46–U53).** Fields as oscillators; Dirac; Feynman diagrams; renormalisation and effective field theory; QCD; the electroweak theory and the Standard Model; nuclei; instruments, detectors and the statistics of discovery.

**Book VIII, Gravity and the cosmos (U54–U60).** Curved spacetime; Einstein's equation and black holes; gravitational waves; fluids and plasmas; stars and their remnants; the expanding universe; structure formation and inflation.

**Book IX, The edge (U61–U62).** What is not known about quantum gravity and unification, and how to enter a research field.

## Every unit

<!-- generated:units:start -->
| Unit | Title | Hours | Needs | Forms forged | Spec |
|---|---|---|---|---|---|
| U01 | How big, how many, how sure | 14 | – | – | [spec](04-units/U01.md) |
| U02 | Change | 26 | U01 | – | [spec](04-units/U02.md) |
| U03 | Force and motion in space | 18 | U02 | – | [spec](04-units/U03.md) |
| U04 | What is conserved | 18 | U03 | – | [spec](04-units/U04.md) |
| U05 | The oscillator | 16 | U04 | Oscillator, Linear response and resonance | [spec](04-units/U05.md) |
| U06 | The orbit | 16 | U04 | Inverse-square problem | [spec](04-units/U06.md) |
| U07 | Many oscillators: the eigen-idea | 18 | U05 | Eigenmodes | [spec](04-units/U07.md) |
| U08 | Waves and Fourier | 22 | U07 | Fourier duality, Waves and dispersion | [spec](04-units/U08.md) |
| U09 | Fields and flows | 20 | U08 | Continuity and flow | [spec](04-units/U09.md) |
| U10 | Least action | 16 | U06, U09 | Stationary action | [spec](04-units/U10.md) |
| U11 | Symmetry and conservation | 14 | U10 | Symmetry and conservation | [spec](04-units/U11.md) |
| U12 | Phase space and Hamilton | 16 | U11 | Legendre transform | [spec](04-units/U12.md) |
| U13 | Rotation | 14 | U11 | – | [spec](04-units/U13.md) |
| U14 | When lines bend: nonlinearity and chaos | 14 | U12 | Fixed points and stability | [spec](04-units/U14.md) |
| U15 | Spacetime | 18 | U11 | – | [spec](04-units/U15.md) |
| U16 | Charge and the static field | 16 | U09, U06 | Potential and Green's function | [spec](04-units/U16.md) |
| U17 | The potential machine | 18 | U16 | – | [spec](04-units/U17.md) |
| U18 | Magnetism from motion | 22 | U15, U16 | – | [spec](04-units/U18.md) |
| U19 | Maxwell's equations and light | 18 | U18 | Connection and curvature | [spec](04-units/U19.md) |
| U20 | Light in matter | 18 | U19, U17 | – | [spec](04-units/U20.md) |
| U21 | Rays, images and coherence | 16 | U19 | – | [spec](04-units/U21.md) |
| U22 | Guided waves and radiation | 16 | U20 | – | [spec](04-units/U22.md) |
| U23 | Chance and inference | 18 | U09 | Random walk and diffusion | [spec](04-units/U23.md) |
| U24 | Entropy and temperature | 16 | U23, U10 | Boltzmann weight and partition sum | [spec](04-units/U24.md) |
| U25 | Thermodynamics, the engine | 18 | U24, U12 | – | [spec](04-units/U25.md) |
| U26 | Ensembles | 16 | U25 | – | [spec](04-units/U26.md) |
| U27 | Transport, noise and the road to equilibrium | 16 | U26 | Separation of scales | [spec](04-units/U27.md) |
| U28 | The quantum scale | 12 | U22, U27 | – | [spec](04-units/U28.md) |
| U29 | Two states | 18 | U28, U19 | Two-state system | [spec](04-units/U29.md) |
| U30 | Wave mechanics | 20 | U29, U08 | – | [spec](04-units/U30.md) |
| U31 | The quantum oscillator and the sum over paths | 16 | U30, U12 | Stationary phase | [spec](04-units/U31.md) |
| U32 | Symmetry, rotation and spin | 18 | U31, U13 | – | [spec](04-units/U32.md) |
| U33 | The atom solved | 14 | U32 | – | [spec](04-units/U33.md) |
| U34 | Approximation as an art | 18 | U33, U31 | Perturbation series | [spec](04-units/U34.md) |
| U35 | Identical particles, atoms and molecules | 16 | U34 | – | [spec](04-units/U35.md) |
| U36 | Light meets atom | 18 | U34 | – | [spec](04-units/U36.md) |
| U37 | Scattering | 14 | U35 | Scattering amplitude | [spec](04-units/U37.md) |
| U38 | Mixed states, entanglement and information | 16 | U29, U26 | – | [spec](04-units/U38.md) |
| U39 | Quantum gases | 16 | U35, U26 | Counting modes in a box | [spec](04-units/U39.md) |
| U40 | Phase transitions and the renormalisation idea | 20 | U26, U14 | Order parameter and broken symmetry, Scaling and renormalisation, Mean field and self-consistency | [spec](04-units/U40.md) |
| U41 | Crystals, bands and electrons | 22 | U39, U37 | – | [spec](04-units/U41.md) |
| U42 | The many-body language | 18 | U41, U40, U31 | Field quanta | [spec](04-units/U42.md) |
| U43 | Order: magnets, superfluids, superconductors | 20 | U42, U40 | – | [spec](04-units/U43.md) |
| U44 | Topology and correlation | 18 | U43, U38 | – | [spec](04-units/U44.md) |
| U45 | Soft, living and driven matter | 16 | U40, U27, U16 | – | [spec](04-units/U45.md) |
| U46 | Fields become particles | 18 | U42, U19 | – | [spec](04-units/U46.md) |
| U47 | Spin, Dirac and the Lorentz group | 16 | U46, U32 | – | [spec](04-units/U47.md) |
| U48 | Interactions: Feynman diagrams | 22 | U47, U37 | – | [spec](04-units/U48.md) |
| U49 | Renormalisation and effective field theory | 20 | U48, U40 | – | [spec](04-units/U49.md) |
| U50 | The strong force | 20 | U49 | – | [spec](04-units/U50.md) |
| U51 | The electroweak theory and the Standard Model | 22 | U50, U43 | – | [spec](04-units/U51.md) |
| U52 | Nuclei | 16 | U37, U39 | – | [spec](04-units/U52.md) |
| U53 | How we know: instruments and discovery | 16 | U28 | – | [spec](04-units/U53.md) |
| U54 | Gravity is geometry | 20 | U19, U13 | – | [spec](04-units/U54.md) |
| U55 | Einstein's equation and black holes | 20 | U54 | – | [spec](04-units/U55.md) |
| U56 | Gravitational waves | 12 | U55, U22, U23 | – | [spec](04-units/U56.md) |
| U57 | Flows, turbulence and plasmas | 22 | U27, U22, U40 | – | [spec](04-units/U57.md) |
| U58 | Stars and their remnants | 22 | U52, U57, U55 | – | [spec](04-units/U58.md) |
| U59 | The expanding universe | 20 | U55, U58 | – | [spec](04-units/U59.md) |
| U60 | Structure and the first instants | 20 | U59, U51 | – | [spec](04-units/U60.md) |
| U61 | Where the map ends | 14 | U55, U51, U60 | – | [spec](04-units/U61.md) |
| U62 | Entering a field | 6 | U53 | – | [spec](04-units/U62.md) |
<!-- generated:units:end -->

## Dependencies

A unit's prerequisites are the units whose content it uses directly. The reader of a unit is assumed to know everything taught by its ancestors (prerequisites of prerequisites, and so on) and nothing else; the builder's pack lists it. The graph below is the same information as the "Needs" column above.

<!-- generated:graph:start -->
```mermaid
graph LR
  U01["U01 How big, how many, how sure"]
  U02["U02 Change"]
  U03["U03 Force and motion in space"]
  U04["U04 What is conserved"]
  U05["U05 The oscillator"]
  U06["U06 The orbit"]
  U07["U07 Many oscillators: the eigen-idea"]
  U08["U08 Waves and Fourier"]
  U09["U09 Fields and flows"]
  U10["U10 Least action"]
  U11["U11 Symmetry and conservation"]
  U12["U12 Phase space and Hamilton"]
  U13["U13 Rotation"]
  U14["U14 When lines bend: nonlinearity and chaos"]
  U15["U15 Spacetime"]
  U16["U16 Charge and the static field"]
  U17["U17 The potential machine"]
  U18["U18 Magnetism from motion"]
  U19["U19 Maxwell's equations and light"]
  U20["U20 Light in matter"]
  U21["U21 Rays, images and coherence"]
  U22["U22 Guided waves and radiation"]
  U23["U23 Chance and inference"]
  U24["U24 Entropy and temperature"]
  U25["U25 Thermodynamics, the engine"]
  U26["U26 Ensembles"]
  U27["U27 Transport, noise and the road to equilibrium"]
  U28["U28 The quantum scale"]
  U29["U29 Two states"]
  U30["U30 Wave mechanics"]
  U31["U31 The quantum oscillator and the sum over paths"]
  U32["U32 Symmetry, rotation and spin"]
  U33["U33 The atom solved"]
  U34["U34 Approximation as an art"]
  U35["U35 Identical particles, atoms and molecules"]
  U36["U36 Light meets atom"]
  U37["U37 Scattering"]
  U38["U38 Mixed states, entanglement and information"]
  U39["U39 Quantum gases"]
  U40["U40 Phase transitions and the renormalisation idea"]
  U41["U41 Crystals, bands and electrons"]
  U42["U42 The many-body language"]
  U43["U43 Order: magnets, superfluids, superconductors"]
  U44["U44 Topology and correlation"]
  U45["U45 Soft, living and driven matter"]
  U46["U46 Fields become particles"]
  U47["U47 Spin, Dirac and the Lorentz group"]
  U48["U48 Interactions: Feynman diagrams"]
  U49["U49 Renormalisation and effective field theory"]
  U50["U50 The strong force"]
  U51["U51 The electroweak theory and the Standard Model"]
  U52["U52 Nuclei"]
  U53["U53 How we know: instruments and discovery"]
  U54["U54 Gravity is geometry"]
  U55["U55 Einstein's equation and black holes"]
  U56["U56 Gravitational waves"]
  U57["U57 Flows, turbulence and plasmas"]
  U58["U58 Stars and their remnants"]
  U59["U59 The expanding universe"]
  U60["U60 Structure and the first instants"]
  U61["U61 Where the map ends"]
  U62["U62 Entering a field"]
  U01 --> U02
  U02 --> U03
  U03 --> U04
  U04 --> U05
  U04 --> U06
  U05 --> U07
  U07 --> U08
  U08 --> U09
  U06 --> U10
  U09 --> U10
  U10 --> U11
  U11 --> U12
  U11 --> U13
  U12 --> U14
  U11 --> U15
  U09 --> U16
  U06 --> U16
  U16 --> U17
  U15 --> U18
  U16 --> U18
  U18 --> U19
  U19 --> U20
  U17 --> U20
  U19 --> U21
  U20 --> U22
  U09 --> U23
  U23 --> U24
  U10 --> U24
  U24 --> U25
  U12 --> U25
  U25 --> U26
  U26 --> U27
  U22 --> U28
  U27 --> U28
  U28 --> U29
  U19 --> U29
  U29 --> U30
  U08 --> U30
  U30 --> U31
  U12 --> U31
  U31 --> U32
  U13 --> U32
  U32 --> U33
  U33 --> U34
  U31 --> U34
  U34 --> U35
  U34 --> U36
  U35 --> U37
  U29 --> U38
  U26 --> U38
  U35 --> U39
  U26 --> U39
  U26 --> U40
  U14 --> U40
  U39 --> U41
  U37 --> U41
  U41 --> U42
  U40 --> U42
  U31 --> U42
  U42 --> U43
  U40 --> U43
  U43 --> U44
  U38 --> U44
  U40 --> U45
  U27 --> U45
  U16 --> U45
  U42 --> U46
  U19 --> U46
  U46 --> U47
  U32 --> U47
  U47 --> U48
  U37 --> U48
  U48 --> U49
  U40 --> U49
  U49 --> U50
  U50 --> U51
  U43 --> U51
  U37 --> U52
  U39 --> U52
  U28 --> U53
  U19 --> U54
  U13 --> U54
  U54 --> U55
  U55 --> U56
  U22 --> U56
  U23 --> U56
  U27 --> U57
  U22 --> U57
  U40 --> U57
  U52 --> U58
  U57 --> U58
  U55 --> U58
  U55 --> U59
  U58 --> U59
  U59 --> U60
  U51 --> U60
  U55 --> U61
  U51 --> U61
  U60 --> U61
  U53 --> U62
```
<!-- generated:graph:end -->

Three consequences worth knowing:

- Books III (fields) and IV (heat) do not depend on each other; either may be read first once Book II's first three units are done. The canonical order puts fields first because relativity is fresh.
- Book VIII's first two units (gravity) need only Books 0–III, not quantum mechanics. A reader whose destination is general relativity can go there directly.
- U23 (chance and inference) needs only Book I and can be taken early by a reader who wants the data-analysis thread from the start.

## Shortest routes

For a reader with one destination, the hours below count only the destination unit and its ancestors.

<!-- generated:routes:start -->
| Destination | Last unit(s) | Units on the route | Hours |
|---|---|---|---|
| Lagrangian and Hamiltonian mechanics | U12 | 12 | 214 |
| Electrodynamics complete | U22 | 18 | 324 |
| Statistical mechanics (classical) | U27 | 17 | 298 |
| Quantum mechanics to qualifying-exam level | U37, U38 | 35 | 600 |
| The four qualifying-exam subjects | U14, U22, U27, U37, U38, U39, U40 | 38 | 650 |
| General relativity and black holes | U55 | 18 | 326 |
| Condensed matter to topology | U44 | 42 | 728 |
| Quantum field theory to renormalisation | U49 | 43 | 750 |
| The Standard Model | U51 | 46 | 812 |
| Cosmology | U60 | 53 | 952 |
| Whole trunk | U62 | 62 | 1084 |
<!-- generated:routes:end -->

## Entry points

A reader who already knows some physics starts later. Each entry point is defined by gates: the three exit problems of each listed unit. A reader who can do them without help starts at the entry unit; one who cannot does the unit whose gate failed and tries again. The first unit a late entrant reads opens with a one-page "story so far" (builder's guide, "Adapting to the reader") that introduces the Cast, the Forms already forged and the state of the Sun question.

| Entry | Start at | Intended for | Pass the gates of |
|---|---|---|---|
| A | U01 | School arithmetic only | none |
| B | U07 | School calculus and school physics | U02, U03, U04, U05, U06 |
| C | U10 | First-year university physics and mathematics | U05, U06, U07, U08, U09 |
| D | U28 | Classical physics to second-year university level | U10, U12, U15, U19, U22, U24, U26 |
| E | U39 | A physics degree | U26, U29, U30, U32, U34, U35 |
| F | U46 | Graduate core courses | U15, U19, U34, U37, U40, U42 |
| G | a Ladder | A working physicist changing field | the gates of that Ladder's "Starts from" units |

Late entrants meet the plan's own vocabulary (Forms, Cast, seed cards) without having seen it built. The gates test content, not vocabulary; the "story so far" page supplies the vocabulary.

## From the trunk into depth: the Ladders

<!-- generated:ladders:start -->
| Ladder | Field | Starts from | Trunk hours needed first | Rungs |
|---|---|---|---|---|
| [L01](05-ladders/L01.md) | Quantum materials | U39, U40, U41, U42, U43, U44 | 728 | Spectra at finite temperature; The real crystal: anharmonicity, defects, disorder; Correlation and instabilities of the Fermi sea; One dimension, frustration and tensor networks; Quantum geometry, moiré bands and symmetry classification |
| [L02](05-ladders/L02.md) | Atomic, molecular and optical physics and precision measurement | U33, U38, U39, U53 | 618 | Trapping, cooling and counting single particles; Three levels: dressed states, transparency, Rydberg atoms; Ultracold gases and tunable interactions; Quantum noise, clocks and precision tests |
| [L03](05-ladders/L03.md) | Quantum information and computing | U29, U36, U38, U43 | 728 | Channels, measures and information limits; Algorithms, complexity and classical simulation; Stabiliser codes and fault tolerance; Hardware: superconducting circuits, ions, atoms |
| [L04](05-ladders/L04.md) | Optics and photonics | U19, U22, U36 | 572 | Resonators, photonic crystals and coupled-mode theory; Nonlinear and integrated photonics; Ultrafast optics and strong-field physics; Quantum optics of light |
| [L05](05-ladders/L05.md) | Particle theory and phenomenology | U46, U47, U48, U49, U50, U51 | 812 | Correlators, the S-matrix and signature; Gauge fixing, BRST and anomalies; The infrared and the renormalisation group; Effective theories of QCD and the vacuum; SMEFT and the precision workflow |
| [L06](05-ladders/L06.md) | Experimental particle and neutrino physics | U48, U49, U50, U51, U52, U53 | 844 | Hadron-collider kinematics, timing and triggers; Simulation, unfolding and statistical interpretation; Neutrino experiments and double beta decay; Rare-event detection: dark matter and low background |
| [L07](05-ladders/L07.md) | Nuclear and hadronic physics | U37, U39, U49, U50, U52 | 786 | Nuclear structure beyond the liquid drop; Nuclear reactions: compound, optical, direct; Nuclear forces and ab initio many-body theory; Hadrons and hot QCD matter |
| [L08](05-ladders/L08.md) | Astrophysics | U22, U56, U57, U58 | 746 | Radiative processes and the interstellar medium; Accretion, black holes and active galaxies; Stellar systems and galaxies; Explosions, relativistic flows and multi-messenger sources |
| [L09](05-ladders/L09.md) | Cosmology | U46, U59, U60 | 952 | Perturbations, Boltzmann hierarchies and the CMB; Inference and the distance probes; Large-scale structure, halos and lensing; The early universe and its relics |
| [L10](05-ladders/L10.md) | Gravitation and gravitational-wave science | U54, U55, U56 | 408 | The exact-GR toolkit; The 3+1 split and numerical relativity; Black-hole perturbations, quasinormal modes and ringdown; Two-body dynamics and waveform modelling; Detector data analysis and tests of gravity |
| [L11](05-ladders/L11.md) | Quantum gravity and formal theory | U46, U47, U48, U49, U50, U51, U54, U55, U61 | 966 | Geometry and topology for fields; Quantum field theory beyond the vacuum series; Quantum fields in curved spacetime and black holes; Conformal field theory, bootstrap and holography; Amplitudes and generalised symmetries |
| [L12](05-ladders/L12.md) | Statistical, soft and biological physics | U23, U24, U25, U26, U27, U40, U45 | 364 | Noise, kinetics and excitability in the cell; Polymer dynamics, rheology and single molecules; Landscapes, glasses and grains; Driven matter: field theories and stochastic thermodynamics; Statistical physics of learning |
| [L13](05-ladders/L13.md) | Plasma physics and fusion | U22, U27, U57 | 480 | MHD equilibrium and stability; Kinetic theory and particle-in-cell simulation; Confinement, gyrokinetics and burning plasma; Lasers, wakes and space plasmas |
| [L14](05-ladders/L14.md) | Fluids, nonlinear dynamics and climate | U09, U14, U27, U57 | 480 | Planar flows, oscillator networks and exact pendulums; Rotating flows and the climate system; Turbulence, closure and regularity; Lift, drag, solitons and slender structures |
| [L15](05-ladders/L15.md) | Computational physics and machine learning for physics | U02, U07, U14, U23, U26, U30, U40, U53 | 524 | Grids, stability and spectra; Sparse linear algebra, finite elements and exact diagonalisation; Sampling at research grade; Differentiable programming and machine learning for physics; Scale, verification and trust |
<!-- generated:ladders:end -->

Each Ladder file (`05-ladders/Lxx.md`) has the same parts: three to five **rungs**, which are durable bridging units specified like trunk units; a **reading ladder** from orientation review to this week's preprints; **reproductions** of published results on a laptop; **first open problems**; and a dated **frontier snapshot** that cites the register. `05-ladders/L00.md` is the procedure for making a Ladder to a subfield that is not listed. U62 teaches the reader the skills a Ladder assumes: reading a paper in three passes, reproducing a result, sizing a problem.

A reader does not need the whole trunk before a Ladder. Each Ladder names the trunk units it starts from; the shortest-routes table gives the hours.

## How a unit is used

A reader reaches a unit; a builder model is given that unit's pack (`data/briefs/Uxx.md`) and follows `06-builders-guide/README.md`; the built unit passes the readability test; the reader studies it and attempts its gate. If the gate fails, the builder supplies a recap and variants before the next unit is built. Nothing is built ahead of need, so the frontier content of late units is as fresh as the register on the day they are built.
