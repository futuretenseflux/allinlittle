# AMO / quantum information / optics frontier snapshot (compiled 20 Dec 2026)

Note: the search budget ran out mid-task, so several subfields rest on memory or only on result titles; these are flagged "unverified".

## State of the field (as of Dec 2026)

**Quantum error correction.** Below-threshold memory is established: Google's Willow showed distance-3→5→7 surface codes with error suppression Λ≈2.14 per distance step and ~0.14% logical error per cycle at d=7 (arXiv 2408.13687). Neutral atoms reproduced Λ≈2.1 in a four-round surface-code circuit with loss detection and ML decoding, plus transversal gates and lattice surgery on up to 448 atoms (arXiv 2506.20661). Trapped ions run many *error-detecting* (distance-2, then concatenated d=4) logical qubits, 48–94 on Helios, beating unencoded circuits (arXiv 2602.22211). Contested: how much "logical qubit" counts mean when codes only detect errors, and whether non-surface codes (qLDPC, cat/bosonic) will win on overhead. Being built: real-time decoding, magic-state/non-Clifford logic, qLDPC modules (IBM), cat-qubit chips (AWS, Alice & Bob; AWS/bosonic specifics unverified here).

**Platforms.** Trapped ions lead on gate quality: Quantinuum Helios (98 ¹³⁷Ba⁺ qubits, all-to-all) reports two-qubit infidelity 7.9×10⁻⁴; IonQ/Oxford Ionics claims 99.99% two-qubit fidelity (company claim). Neutral atoms lead on size: 6,100-atom tweezer array with ~13 s coherence (Caltech), and >3,000 atoms run continuously for >2 h by atom reloading (Harvard/MIT). Superconducting devices (Willow 105 qubits) lead on speed and QEC cycle rate. IBM's roadmap targets Nighthawk-class modular chips in 2026–27 and a 200-logical-qubit-class Starling by 2029 (company roadmap, roadmap text only partly legible). Photonic and spin platforms, and Microsoft's topological claim, I could not verify in this session.

**Resource estimates for useful algorithms.** Estimates for RSA-2048 fell from ~20 million noisy qubits (2019) to under one million with <1 week runtime (Gidney, May 2025), and in 2026 to tens of thousands of qubits under architecture-specific assumptions: ~10,000 reconfigurable atoms for Shor-type attacks, with ECC-P256 in days at 26,000 qubits (arXiv 2603.28627), and 22,593 cat qubits for RSA-2048 in ~3 days (Alice & Bob, an ePrint preprint, not verified as peer-reviewed). These are paper estimates assuming high-rate codes, fast parallel operations and hardware not yet built; treat all as preprint-level and volatile.

**Quantum advantage and classical challenges.** Google's "Quantum Echoes" (OTOC) experiment on Willow claims ~13,000× speedup over Frontier-class simulation and is verifiable in the sense of being reproducible on another quantum device; the NMR application is explicitly not beyond classical. Random-circuit sampling and D-Wave annealing claims have repeatedly drawn tensor-network and other classical rebuttals (a 2026 review covers IBM, D-Wave and Google cases, arXiv 2603.18825). The consensus view (Eisert & Preskill, arXiv 2510.19928) is that credible, verifiable, useful advantage is still gated by error correction and algorithms.

**Quantum simulation, networking, sensing.** Analog atom and ion simulators and digital devices now probe dynamics beyond easy classical reach, but "useful" simulation advantage is unsettled (review arXiv 2606.02721). Networking: device-independent QKD between two single-atom nodes was shown over fibre up to 100 km (key rate demonstrated at 11 km; Science 2026, arXiv 2602.09596). Quantum sensing, repeaters beyond that, and ultracold-molecule/quantum-gas-microscope highlights could not be searched; treat as unverified.

**Clocks and the second.** Best single-ion systematic uncertainty: 5.5×10⁻¹⁹ for Al⁺ (NIST, PRL 2025). The CCTF roadmap keeps CGPM 2030 as the decision point for redefining the second, with CGPM 2026 reviewing progress. For Th-229, the nuclear transition was measured against a Sr clock with a VUV comb in 2024, and in Oct 2026 two Nature papers (Vienna; Tsinghua/Beijing) reported the first nuclear clocks closing a feedback loop, still far from target performance. Contested/unknown: how soon a nuclear clock beats optical clocks, and which clock set (or ensemble) defines the second.

**Precision tests with atoms and molecules.** The JILA HfF⁺ electron-EDM bound is |dₑ|<4.1×10⁻³⁰ e·cm (90% C.L.); the ThF⁺ next-generation run and ACME III are underway (status unverified). The fine-structure constant is best known to ~81 ppt from a rubidium recoil measurement (Paris, 2020), in mild tension with the Berkeley Cs value; no newer result found. Proton radius: recent hydrogen spectroscopy tends toward ~0.84 fm matching muonic hydrogen, but electron-scattering discrepancies are not fully settled. Antimatter: ALPHA measured antihydrogen ground-state hyperfine splitting to ~4 ppm (Nature, June 2026), 100× better than 2017.

**Optics, photonics, GW detectors.** LIGO's A+ upgrade in O4 used frequency-dependent squeezing for 5.2 dB (Hanford) and 6.1 dB (Livingston) of broadband quantum-noise reduction, giving ~152–160 Mpc BNS range. Integrated photonic quantum computing (silicon to lithium niobate) is being reviewed (arXiv 2601.16484, title only), and Xanadu/PsiQuantum fault-tolerance claims were not verified. Attosecond science, frequency combs, topological/nonlinear photonics and optomechanics: no 2025–26 search results obtained; describe only from established knowledge (attosecond pulses recognised by the 2023 Nobel Prize; combs underpin clock comparisons, as in the Th-229 measurement).

## Register entries

```yaml
- key: qi_google_willow_below_threshold
  claim: Surface-code memory on a 105-qubit superconducting chip; distance 7 (101 qubits) gave 0.143% logical error per cycle, with Λ=2.14 per distance step.
  as_of: 2024-08-24
  source: Quantum error correction below the surface code threshold (Google Quantum AI)
  url: https://arxiv.org/abs/2408.13687
  volatility: fast
  verified_by_search: true
- key: qi_neutral_atom_448_ft_architecture
  claim: Up to 448 reconfigurable atoms ran surface-code QEC at Λ≈2.14(13) over four rounds, with transversal logic, lattice surgery and teleportation-based universal gates.
  as_of: 2025-06-25
  source: Architectural mechanisms of a universal fault-tolerant quantum computer
  url: https://arxiv.org/abs/2506.20661
  volatility: fast
  verified_by_search: true
- key: qi_helios_logical_qubits
  claim: On the 98-qubit Helios, error-detecting/concatenated codes gave 48–94 logical qubits that outperformed unencoded circuits (distance 2 and 4 codes).
  as_of: 2026-02-25
  source: Computing with many encoded logical qubits beyond break-even
  url: https://arxiv.org/abs/2602.22211
  volatility: fast
  verified_by_search: true
- key: qi_helios_98_ion_fidelity
  claim: Helios has 98 barium-ion qubits; average infidelities are 2.5e-5 (1q), 7.9e-4 (2q), 4.8e-4 (SPAM).
  as_of: 2025-11-07
  source: Helios: A 98-qubit trapped-ion quantum computer
  url: https://arxiv.org/abs/2511.05465
  volatility: fast
  verified_by_search: true
- key: qi_ionq_9999_two_qubit
  claim: IonQ (with Oxford Ionics technology) announced 99.99% two-qubit gate fidelity; this is a company claim from a press/blog release.
  as_of: 2025-10-21
  source: Accelerating Towards Fault Tolerance - Unlocking 99.99% Two-Qubit Gate Fidelities
  url: https://www.ionq.com/blog/accelerating-towards-fault-tolerance-unlocking-99-99-two-qubit-gate
  volatility: fast
  verified_by_search: false
- key: qi_caltech_6100_atom_array
  claim: A 6,100-atom caesium tweezer array with ~13 s coherence and 99.98% single-qubit accuracy (not yet used for computation).
  as_of: 2025-09-24
  source: Caltech team sets record with 6,100 qubit array
  url: https://www.pma.caltech.edu/news/caltech-team-sets-record-with-6100-qubit-array
  volatility: fast
  verified_by_search: true
- key: qi_harvard_3000_continuous
  claim: A neutral-atom array of >3,000 qubits operated continuously for >2 hours via reloading at ~300,000 atoms/s.
  as_of: 2025-09-15
  source: Continuous operation of a coherent 3,000-qubit system (Nature 646)
  url: https://eapg.mit.edu/wp-content/uploads/2026/01/3000-qbit-processor-Bluvstein-Nature.pdf
  volatility: fast
  verified_by_search: true
- key: qi_gidney_rsa2048_2025
  claim: RSA-2048 factoring estimated at under 1 million noisy superconducting-style qubits in under one week (vs 20 million in 2019).
  as_of: 2025-05-21
  source: How to factor 2048 bit RSA integers with less than a million noisy qubits
  url: https://arxiv.org/abs/2505.15917
  volatility: fast
  verified_by_search: true
- key: qi_cain_10k_atoms_shor
  claim: Paper estimate that Shor-type attacks fit on ~10,000 reconfigurable atoms; P-256 discrete log in days with 26,000 qubits; RSA-2048 1–2 orders longer.
  as_of: 2026-03-30
  source: Shor's algorithm is possible with as few as 10,000 reconfigurable atomic qubits
  url: https://arxiv.org/abs/2603.28627
  volatility: fast
  verified_by_search: true
- key: qi_alicebob_cat_rsa_estimate
  claim: Alice & Bob estimate 22,593 cat qubits break RSA-2048 in ~3.14 days (29,588 qubits for ECDLP-256 in ~62 min); theoretical projection, peer-review status unknown.
  as_of: 2026-10-29
  source: Alice & Bob Estimates 22,593 Qubits to Break RSA-2048 (Quantum Insider)
  url: https://thequantuminsider.com/2026/10/29/alice-bob-22593-qubits-break-rsa-2048/
  volatility: fast
  verified_by_search: true
- key: qi_resource_estimate_trend_2026
  claim: Per Physics World, RSA-2048 qubit estimates went ~1M (2025) to ~100,000 (Feb 2026) to 10,000 (May 2026); Google separately puts ECC-256 at ~500,000 superconducting qubits in minutes. Secondary source.
  as_of: 2026-06-01
  source: New findings shorten the road to cryptographically relevant quantum computers
  url: https://physicsworld.com/a/new-findings-shorten-the-road-to-cryptographically-relevant-quantum-computers/
  volatility: fast
  verified_by_search: true
- key: qi_google_quantum_echoes
  claim: Google claims ~13,000x speedup for a second-order OTOC on Willow (65 of 105 qubits) over a classical supercomputer; NMR application not beyond classical.
  as_of: 2025-10-22
  source: A verifiable quantum advantage (Google Research blog; Nature paper)
  url: https://research.google/blog/a-verifiable-quantum-advantage/
  volatility: fast
  verified_by_search: true
- key: qi_advantage_tensor_network_review
  claim: A 2026 review examines IBM, D-Wave and Google advantage claims against tensor-network classical simulation and where advantage is most likely to survive.
  as_of: 2026-03-26
  source: Quantum Advantage - a Tensor Network Perspective
  url: https://arxiv.org/abs/2603.18825
  volatility: fast
  verified_by_search: true
- key: qi_eisert_preskill_gaps
  claim: Four gaps separate NISQ from application-scale fault-tolerant machines: error mitigation to correction, scalable fault tolerance, verifiable algorithms, credible simulation advantage.
  as_of: 2026-05-21
  source: Mind the gaps - The fraught road to quantum advantage
  url: https://arxiv.org/abs/2510.19928
  volatility: medium
  verified_by_search: true
- key: qi_ibm_roadmap
  claim: IBM roadmap lists Nighthawk 360 qubits/7,500 gates (2026), 1,080 qubits (2027), Starling 200 logical-qubit-class/100M gates (2029), Blue Jay 1B gates (2033+); company roadmap, column reading uncertain.
  as_of: 2025-12-19
  source: IBM Quantum roadmap PDF
  url: https://www.ibm.com/roadmaps/quantum.pdf
  volatility: fast
  verified_by_search: true
- key: qi_di_qkd_100km
  claim: Device-independent QKD between two single-atom nodes over fibre up to 100 km; full results at 11 km, 1.2M Bell pairs over 624 h, 0.112 bits/event finite-size key.
  as_of: 2026-02-10
  source: Device-independent quantum key distribution over 100 km with single atoms
  url: https://arxiv.org/abs/2602.09596
  volatility: fast
  verified_by_search: true
- key: amo_al_ion_clock_5e19
  claim: Al+ single-ion clock with systematic uncertainty 5.5e-19 and stability 3.5e-16/sqrt(tau).
  as_of: 2025-07-14
  source: High-Stability Single-Ion Clock with 5.5x10^-19 Systematic Uncertainty (PRL 135, 033201)
  url: https://arxiv.org/abs/2504.13071
  volatility: medium
  verified_by_search: true
- key: amo_second_redefinition_timeline
  claim: CGPM 2026 reviews progress; CCTF 2028-29 shortlists a single option; CGPM 2030 decides on redefinition if criteria and consensus are met.
  as_of: 2025-12-31
  source: FAQ concerning the Redefinition of the Second (BIPM)
  url: https://bipm.org/faq-redefinition-second
  volatility: medium
  verified_by_search: true
- key: amo_th229_frequency_ratio_2024
  claim: Th-229 nuclear transition frequency and its ratio to Sr-87 were measured with a VUV frequency comb (Nature 633, 63).
  as_of: 2024-09-07
  source: Frequency ratio of the 229mTh nuclear isomeric transition and the 87Sr atomic clock
  url: https://arxiv.org/abs/2406.18719
  volatility: medium
  verified_by_search: true
- key: amo_th229_first_nuclear_clocks
  claim: Two Nature papers (Vienna; Tsinghua/BAQIS) report first Th-229 nuclear clocks with a feedback loop; performance still far from target; no uncertainty numbers retrieved.
  as_of: 2026-10-09
  source: Researchers in Vienna and Beijing report nuclear clock milestone (ANS news)
  url: https://www.ans.org/news/2026-10-09/article-8477/researchers-in-vienna-and-beijing-report-nuclear-clock-milestone/
  volatility: fast
  verified_by_search: true
- key: amo_electron_edm_jila
  claim: Electron EDM bound |d_e|<4.1e-30 e cm (90% C.L.) from HfF+ ions; no newer result found in this search.
  as_of: 2023-01-01
  source: An improved bound on the electron's electric dipole moment (JILA, Science 2023; arXiv 2212.11841)
  url: https://arxiv.org/abs/2212.11841
  volatility: medium
  verified_by_search: true
- key: amo_alpha_paris_rb_2020
  claim: Fine-structure constant 1/137.035999206(11), ~81 ppt, from Rb recoil (Paris, Nature 2020); no newer headline value found.
  as_of: 2020-12-15
  source: Fundamental constant measured at highest precision yet (Physics World)
  url: https://physicsworld.com/a/fundamental-constant-measured-at-highest-precision-yet/
  volatility: medium
  verified_by_search: true
- key: amo_proton_radius_status
  claim: Proton radius puzzle described as not fully settled; recent hydrogen results near 0.84 fm agree with muonic hydrogen but scattering tensions remain.
  as_of: 2025-01-01
  source: The Proton Radius Puzzle and Discrepancies in Proton Structure Measurements
  url: https://arxiv.org/abs/2501.11195
  volatility: medium
  verified_by_search: true
- key: amo_antihydrogen_hyperfine_2026
  claim: ALPHA-related result measured antihydrogen ground-state hyperfine splitting to ~4 ppm, 100x better than 2017's 400 ppm.
  as_of: 2026-06-02
  source: UBC researchers help measure tiny energy gap in antimatter
  url: https://science.ubc.ca/news/2026-06/ubc-researchers-help-measure-tiny-energy-gap-antimatter-improved-precision
  volatility: medium
  verified_by_search: true
- key: opt_ligo_o4_squeezing
  claim: A+ with 300 m filter cavity gave up to 5.2 dB (Hanford) and 6.1 dB (Livingston) squeezing; BNS ranges 152/160 Mpc median.
  as_of: 2024-11-21
  source: Broadband quantum enhancement of the LIGO detectors with frequency-dependent squeezing
  url: https://arxiv.org/abs/2411.14607
  volatility: medium
  verified_by_search: true
- key: opt_integrated_photonic_qc_review
  claim: A January 2026 review of integrated photonic quantum computing from silicon to lithium niobate exists; only the title was seen.
  as_of: 2026-01-01
  source: Integrated Photonic Quantum Computing - From Silicon to Lithium Niobate
  url: https://arxiv.org/abs/2601.16484
  volatility: medium
  verified_by_search: false
- key: qi_neutral_atom_review_2026
  claim: August 2026 review of neutral-atom quantum computing tracks hardware progress from 2000 to 2026 and lists scalability, loss, lasers and interconnects as bottlenecks.
  as_of: 2026-08-10
  source: Neutral Atom Quantum Computing - Principles, Routes, Progress, and Challenges
  url: https://arxiv.org/abs/2608.05010
  volatility: medium
  verified_by_search: true
- key: qi_condmat_simulation_review_2026
  claim: June 2026 review surveys condensed-matter simulation on digital and analog quantum hardware, calling today's noisy runs prototypes of fault-tolerant simulation.
  as_of: 2026-06-04
  source: Simulating Condensed Matter Physics on Quantum Hardware
  url: https://arxiv.org/abs/2606.02721
  volatility: medium
  verified_by_search: true
```

## Durable open problems

- Can fault-tolerant machines reach 10⁶–10⁹ logical operations at practical overhead, and which code family wins (surface, qLDPC, bosonic)?
- Where is the first useful, verifiable quantum advantage, and can classical methods always catch up on noisy circuits?
- Do noisy analog simulators reveal physics classical methods cannot (e.g. 2D Fermi-Hubbard at low temperature)?
- Does the electron have an EDM at the 10⁻³¹–10⁻³² e·cm level, and what does it say about CP violation beyond the Standard Model?
- Are fundamental constants (α, mₑ/mₚ) and nuclear transitions drifting, or coupled to dark matter?
- How far can clock stability go (10⁻²⁰?), and what limits it (gravity, relativistic geodesy, correlations)?
- Why does antimatter appear to behave exactly like matter, and does it fall identically in gravity?
- What is the true proton charge radius and how reliable are QED and structure corrections?
- Can quantum networks link nodes with memories over continental distances (repeaters, transduction)?
- Can quantum-enhanced sensing and squeezing push gravitational-wave detectors past the standard quantum limit across all frequencies?
- What are the limits of strong-field and attosecond control of electron dynamics in matter?
- Can topological or nonlinear photonics yield devices with robust, scalable function beyond classical analogues?
- What is the ultimate quantum-classical boundary (macroscopic superposition via optomechanics)?

## Reading ladder

Entry texts and tools below were not all verified by search; arXiv/URL items marked (v) were seen in search results.

### AMO
- (a) Entry: Steck's free *Quantum and Atom Optics* and *Classical and Modern Optics* notes (https://steck.us/teaching); Foot, *Atomic Physics*; Ludlow et al. RMP 2015 optical clocks.
- (b) Reviews: neutral-atom QC review arXiv 2608.05010 (v); condensed-matter simulation review 2606.02721 (v); proton radius puzzle 2501.11195 (v); Prospects for a solid-state nuclear clock arXiv 2511.13017 (title seen).
- (c) Landmarks: Th-229 comb ratio arXiv 2406.18719 (v); Al⁺ clock 2504.13071 (v); JILA eEDM 2212.11841 (v); Caltech/Harvard arrays (Nature 2025, v); Ludlow RMP 2015 "Optical atomic clocks" (unverified arXiv:1407.3493).
- (d) Where it appears: PRL, PRX, PRA, Nature, Science, Nature Physics, arXiv physics.atom-ph and quant-ph.
- (e) Tools: ARC (https://github.com/nikolasibalic/ARC-Alkali-Rydberg-Calculator), QuTiP (https://qutip.org), NumPy/SciPy.

### Quantum information/computing
- (a) Entry: Preskill's free Ph219 notes (http://theory.caltech.edu/~preskill/ph229/); Nielsen & Chuang; Gottesman's QEC notes; Google Quantum AI/Stim docs.
- (b) Reviews: Eisert & Preskill 2510.19928 (v); tensor-network advantage review 2603.18825 (v); neutral-atom review 2608.05010 (v); simulation review 2606.02721 (v).
- (c) Landmarks: Google below threshold 2408.13687 (v); Gidney 2505.15917 (v); Harvard FT architecture 2506.20661 (v); Helios paper 2511.05465 (v); Cain et al. 2603.28627 (v); Fowler et al. surface code review arXiv 1208.0928 (unverified).
- (d) Where it appears: Nature, Science, PRX Quantum, Quantum (journal), npj Quantum Information, arXiv quant-ph; QIP and TQC conferences.
- (e) Tools: Stim and PyMatching (https://github.com/quantumlib/Stim), Cirq, Qiskit, PennyLane, QuTiP.

### Optics/photonics
- (a) Entry: Steck's optics notes; Saleh & Teich *Fundamentals of Photonics*; Meep tutorials (https://meep.readthedocs.io).
- (b) Reviews: integrated photonic QC arXiv 2601.16484 (title only); LIGO O4 paper 2411.14607 (v); Prospects for a solid-state nuclear clock 2511.13017 (title only); others not located.
- (c) Landmarks: LIGO frequency-dependent squeezing (2411.14607, v); Xanadu/PsiQuantum photonic FT claims (unverified); optical comb Nobel 2005 and attosecond Nobel 2023 literature (unverified).
- (d) Where it appears: Nature Photonics, Optica, Light: Science & Applications, PRL, Physical Review X; CLEO.
- (e) Tools: Meep, Lumerical-free alternatives (e.g. MPB), Strawberry Fields/Piquasso (unverified), QuTiP.

## First reproductions

1. Surface-code threshold curve: simulate memory experiments with Stim + PyMatching and plot logical error vs. physical error for d=3,5,7 (~1 day; compare Λ≈2 trend in 2408.13687).
2. Rabi/optical Bloch dynamics with decay and detuning in QuTiP (~half a day).
3. Rydberg blockade level structure with ARC: C₆ coefficients and blockade radius for Rb (~half a day).
4. Iceberg [[k+2,k,2]] code logic in Stim: postselection rate vs. noise, mimicking arXiv 2602.22211 trends (~2 days).
5. Small-system OTOC/echo on a 10–16-qubit random circuit with Cirq or QuTiP (~2 days; qualitative echo, not Google's scale).
6. Squeezed vacuum and balanced-homodyne noise reduction in QuTiP; compute dB improvement vs. loss (~1 day; relate to 5–6 dB in LIGO).
7. 2D photonic crystal band structure/waveguide in Meep (~1 day).

## Bridging topics

- Stabilizer formalism and Clifford group; Gottesman-Knill.
- Quantum error correction basics: distance, thresholds, decoding (MWPM, ML), Λ.
- Surface codes, lattice surgery and transversal gates; magic-state distillation/cultivation.
- qLDPC and bosonic codes (cat, GKP): construction and overhead logic.
- Randomized benchmarking, cross-entropy benchmarking, XEB and fidelity metrics.
- Complexity-theory basics for advantage claims (sampling hardness, verifiability, BQP).
- Classical simulation methods: tensor networks, Pauli-path, stabilizer-rank.
- Rydberg physics and blockade gates; tweezer array rearrangement, atom loss.
- Ion-trap motional modes, Mølmer-Sørensen gates, shuttling.
- Circuit QED: transmon, Josephson junction, dispersive readout, TLS and leakage.
- Open quantum systems: Lindblad master equation, quantum trajectories.
- Clock metrology: Allan deviation, systematics, frequency combs, comb-clock comparison, SI second.
- Nuclear-atomic overlap: Th-229 isomer, solid-state host, VUV laser sources.
- Squeezed states, homodyne detection, standard quantum limit, cavity optomechanics.
- Photon statistics, nonlinear optics (χ², χ³), integrated waveguides, topological band theory.
- Precision tests: parity/T violation, effective electric field in molecules, QED bound-state corrections.
- Quantum networking: Bell tests, heralded entanglement, quantum memories and frequency conversion.
- Strong-field ionisation and high-harmonic generation (attosecond physics).
