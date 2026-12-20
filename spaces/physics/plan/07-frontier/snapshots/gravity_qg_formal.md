# Snapshot: gravitation, quantum gravity, formal theory (compiled 20 Dec 2026)

Method note: about 30 searches/fetches. Fetch results were served partly from stored copies and often only abstracts. Items marked "unverified" come from memory and were not confirmed by search.

## State of the field (as of Dec 2026)

**Gravitational-wave observation and strong-field tests.** The LVK fourth run (O4) ended on 18 Nov 2025 with about 250 real-time candidates. Only the first segment (O4a) is in a formal catalogue: GWTC-4.0 adds 128 candidates, for 218 in total. The loud event GW250114 (network SNR about 80) was used to test Hawking's area law and to find the l=2 mode plus a first overtone, with frequencies consistent with Kerr to roughly 30%. Established: GR passes every test so far. Contested: how robust overtone and ringdown-start-time claims are, and how much ringdown analysis depends on where it starts. A science run is expected in 2026–27 (schedule per LVK; could slip). LISA has been adopted by ESA (launch in the mid-2030s; headline-level check only).

**Two-body theory and numerical relativity.** Post-Minkowskian (PM) scattering from amplitudes and worldline QFT has reached 5PM at second self-force order in conservative dynamics, a four-loop calculation with a spurious divergence at gamma=3 that needed a special prescription. Extreme-mass-ratio waveforms for hyperbolic encounters are available through 5PM, serving as benchmarks. Second-order self-force inspiral waveforms are being hybridised with SXS numerical-relativity waveforms. Established: the PM/PN/self-force/EOB cross-checks agree where they overlap. Open: turning these results into accurate waveforms for LISA-type extreme-mass-ratio inspirals, and for eccentric or highly spinning systems. Next-generation detector (3G) requirements are unverified here.

**Black-hole information, islands and holography.** Established: the island formula reproduces a Page-like curve in semiclassical gravity (replica wormholes), and AdS/CFT is a well-tested framework. Contested: what this means physically. One camp argues islands appear even with massless gravitons and no reservoir. Another argues that boundary observables at infinity already contain everything, so Page curves reflect restricted access ("blind spots"), not information release. Speculative: any microscopic derivation for real, non-AdS black holes.

**de Sitter, flat-space and celestial/Carrollian holography.** There is no accepted holographic description of de Sitter. Current work includes horizon "edge" partition functions in de Sitter and Nariai space, and arguments that de Sitter is a finite-dimensional system whose models stay ambiguous. Carrollian holography (dual theory on null infinity) is organised and growing but remains a proposal, with open questions on its dynamics.

**String theory, swampland and dark energy.** DESI DR2 (BAO + CMB) prefers evolving dark energy at 3.1σ, with 2.8–4.2σ depending on the supernova sample; a critical review finds the preference at or below about 3σ for most data combinations and driven by low-redshift supernovae in one sample. String-inspired work (swampland arguments on de Sitter, quintessence models) uses this as motivation, but it is speculative and rests on a contested data signal; the difficulty of controlled de Sitter vacua is established, and the swampland conjectures themselves are unproven.

**Other approaches.** Asymptotic safety (functional RG plus lattice) claims constraining power but has no decisive result. Loop quantum gravity, causal sets and CDT: I found no 2026-specific result by search; treat the state as ongoing, with no empirical test (unverified).

**Tabletop quantum gravity.** A 55-author white paper (Sep 2025) proposes a spin-based entanglement-witness experiment with micron crystals; it needs a consortium and heavy decoherence control. No gravity-mediated entanglement has been observed. Interpretation is contested: a positive result would show gravity cannot be a classical local channel, under stated assumptions; some argue it would not settle graviton quantisation. Superposition records: a Vienna sodium-cluster experiment (about 8 nm, over 170,000 amu, macroscopicity 15.5) is far below the masses where gravity matters.

**Formal QFT.** Amplitudes feed directly into gravity (PM above) and, as of 2026, AI-assisted claims (below). Conformal bootstrap has mature numerics (3D Ising exponents) with a 2025 historical review; generalised and non-invertible symmetries now have standard lecture notes (2023–2026). SYK, complexity and code-based approaches to quantum gravity are active; I verified none of the 2025–26 specifics by search.

**Quantum simulation of wormholes.** The 2022 Sycamore "traversable wormhole" claim was criticised in 2023 (a commuting simplified Hamiltonian; the signal not unique to gravity). Established: the experiment is a small-system simulation, not a real wormhole. Later developments unverified.

**Quantum foundations.** Loophole-free Bell tests date from 2015 and are established. Interpretations are unresolved with no new decisive result found.

**AI in theory.** Feb 2026: a preprint reported a nonzero single-minus gluon tree amplitude in the half-collinear regime, with the general formula proposed by GPT-5.2 Pro and proved by an internal OpenAI model (authors from IAS, Vanderbilt, Cambridge, Harvard, OpenAI). Also: DeepMind's "Aletheia" agent reports autonomous solutions to four open Erdős problems, and Quanta (Apr 2026) describes mathematicians' wider adoption, with caveats about unreported failures. Status: promising, novelty and independent verification still being assessed.

## Register entries

```yaml
- key: gr_gw250114_area_law
  claim: GW250114 (masses ~34+32 Msun, SNR ~80) was used to test the area theorem and showed l=2 plus first-overtone ringdown consistent with Kerr within ~30%.
  as_of: 2025-09-09
  source: "GW250114: testing Hawking's area law and the Kerr nature of black holes"
  url: https://arxiv.org/abs/2509.08054
  volatility: medium
  verified_by_search: true
- key: gr_gwtc4_size
  claim: GWTC-4.0 adds 128 O4a candidates, bringing the catalogue to 218 candidates.
  as_of: 2026-03-05
  source: LIGO science summary on GWTC-4.0 (and MIT News)
  url: https://ligo.org/science-summaries/O4a_catalog_omnibus/
  volatility: fast
  verified_by_search: true
- key: gr_lvk_o4_end
  claim: O4 ran 24 May 2023 to 18 Nov 2025 with ~250 real-time candidates; a ~6-month science run was expected in 2026-27 after upgrades.
  as_of: 2025-11-18
  source: LVK wraps up its fourth observing run
  url: https://ligo.org/ligo-virgo-kagra-collaboration-successfully-wraps-up-its-fourth-observing-run/
  volatility: fast
  verified_by_search: true
- key: gr_5pm_gsf2
  claim: Conservative black-hole scattering was computed at 5PM, second self-force order (four loops), needing a prescription to handle a spurious divergence at gamma=3.
  as_of: 2026-01-22
  source: Conservative Black Hole Scattering at Fifth Post-Minkowskian and Second Self-Force Order
  url: https://arxiv.org/abs/2601.16256
  volatility: medium
  verified_by_search: true
- key: gr_emri_hyperbolic_5pm
  claim: Extreme-mass-ratio hyperbolic-encounter waveforms were computed through 5PM / 6PN accuracy and agree with 4PM results up to a time shift.
  as_of: 2026-03-12
  source: High post-Minkowskian gravitational waveform for hyperbolic encounters in the extreme-mass-ratio limit
  url: https://arxiv.org/abs/2603.11774
  volatility: medium
  verified_by_search: true
- key: gr_gsf_nr_hybrid
  claim: Second-order self-force inspiral waveforms have been hybridised with 68 SXS NR simulations (mass ratios 1 to 20, non-spinning) to cut the NR cost.
  as_of: 2025-10-13
  source: Hybridization of second-order gravitational self-force and numerical relativity waveforms
  url: https://arxiv.org/abs/2510.11685
  volatility: medium
  verified_by_search: true
- key: gr_lisa_adoption
  claim: ESA formally adopted LISA in January 2024, with launch planned around 2035 (confirmed at search-headline level only).
  as_of: 2024-01-25
  source: ESA, LISA gets go-ahead
  url: https://www.esa.int/Science_Exploration/Space_Science/LISA/Capturing_the_ripples_of_spacetime_LISA_gets_go-ahead
  volatility: medium
  verified_by_search: true
- key: gr_microscope_wep
  claim: MICROSCOPE final result tests the weak equivalence principle at roughly the 1e-15 level for Ti vs Pt (number from memory, not read in this session).
  as_of: 2022-09-30
  source: MICROSCOPE mission: final results of the test of the equivalence principle
  url: https://arxiv.org/abs/2209.15487
  volatility: slow
  verified_by_search: false
- key: gr_short_range_update
  claim: A 2026 review updates short-distance inverse-square-law limits using tabletop, Casimir, neutron-scattering and collider data in one formalism (no numeric bounds read).
  as_of: 2026-05-18
  source: Short-Range Tests of the Gravitational Inverse-Square Law
  url: https://arxiv.org/abs/2605.18212
  volatility: medium
  verified_by_search: true
- key: qg_islands_apologia
  claim: Argues islands and Page curves arise even with massless gravitons and no external reservoir, and that Hawking-radiation operators can approximate island operators.
  as_of: 2025-06-04
  source: An apologia for islands
  url: https://arxiv.org/abs/2506.04311
  volatility: medium
  verified_by_search: true
- key: qg_islands_blinders
  claim: Argues the asymptotic algebra is complete in AdS and flat space, so Page curves and islands reflect restricted access, not true information release.
  as_of: 2026-02-06
  source: Seeing Page Curves and Islands with Blinders On
  url: https://arxiv.org/abs/2602.06543
  volatility: medium
  verified_by_search: true
- key: qg_ds_banks
  claim: Argues that if de Sitter space is a finite-dimensional quantum system, semiclassical reasoning leaves models ambiguous; proposes embedding via flat-space superstring completions.
  as_of: 2026-08-11
  source: What does it mean to have a quantum gravitational theory of de Sitter Space?
  url: https://arxiv.org/abs/2605.13490
  volatility: medium
  verified_by_search: true
- key: qg_ds_edge_partition
  claim: Computes horizon-edge spectra for gravity and higher-spin fields in de Sitter and Nariai spacetimes, exhibiting universal shift symmetries.
  as_of: 2026-04-14
  source: Horizon Edge Partition Functions in Lambda>0 Quantum Gravity
  url: https://arxiv.org/abs/2603.20913
  volatility: medium
  verified_by_search: true
- key: qg_carrollian_review
  claim: Review of Carrollian holography (flat-space gravity dual to a Carrollian CFT on null infinity), linking Carrollian and celestial amplitudes.
  as_of: 2026-09-29
  source: Carrollian Physics and Holography
  url: https://arxiv.org/abs/2602.02644
  volatility: medium
  verified_by_search: true
- key: qg_desi_swampland
  claim: Review arguing that the difficulty of stable de Sitter vacua in string theory plus DESI evolving-dark-energy hints put LambdaCDM under pressure (an advocacy-leaning review).
  as_of: 2026-07-21
  source: Breaking Free from the Swampland of Impossible Universes through the DESI Portal
  url: https://arxiv.org/abs/2605.10476
  volatility: fast
  verified_by_search: true
- key: th_desi_dr2
  claim: DESI DR2 BAO+CMB prefers dynamical dark energy at 3.1 sigma; adding supernovae gives 2.8 to 4.2 sigma depending on sample.
  as_of: 2025-03-18
  source: DESI DR2 Results II (abstract)
  url: https://arxiv.org/abs/2503.14738
  volatility: fast
  verified_by_search: true
- key: th_desi_critical_review
  claim: A critical review finds the preference at or below ~3 sigma for most combinations, ~3.8 sigma only with DES-SN5Y, and removed if low-z supernovae are excluded.
  as_of: 2025-12-24
  source: Is Dark Energy Dynamical in the DESI Era? A Critical Review
  url: https://arxiv.org/abs/2512.10585
  volatility: fast
  verified_by_search: true
- key: qg_asymptotic_safety_review
  claim: Asymptotic safety is presented as a candidate unifying theory with quantum scale symmetry, studied by functional-RG and lattice methods; no decisive result.
  as_of: 2025-09-30
  source: Asymptotically safe quantum gravity: functional and lattice perspectives
  url: https://arxiv.org/abs/2509.26352
  volatility: medium
  verified_by_search: true
- key: qg_bmv_spin_whitepaper
  claim: A 55-author white paper proposes a spin-based test of gravity-mediated entanglement between micron crystals; it is a proposal, not an observation.
  as_of: 2025-09-01
  source: A Spin-Based Pathway to Testing the Quantum Nature of Gravity
  url: https://arxiv.org/abs/2509.01586
  volatility: medium
  verified_by_search: true
- key: qg_sycamore_wormhole_critique
  claim: The 2022 Sycamore wormhole-dynamics claim was challenged in 2023 on grounds that the simplified Hamiltonian and the signal are not uniquely gravitational.
  as_of: 2023-03-23
  source: Quanta, Wormhole experiment called into question
  url: https://www.quantamagazine.org/wormhole-experiment-called-into-question-20230323
  volatility: slow
  verified_by_search: true
- key: th_macroscopic_superposition
  claim: Vienna group reports interference of ~8 nm sodium clusters (>170,000 amu, macroscopicity 15.5) in Nature; sources disagree on the date (Jan vs May 2026).
  as_of: 2026-05-11
  source: ScienceDaily / Scientific American coverage of the Nature paper
  url: https://sciencedaily.com/releases/2026/05/260509210650.htm
  volatility: fast
  verified_by_search: true
- key: th_ai_single_minus_gluon
  claim: A preprint reports nonzero single-minus gluon tree amplitudes in the half-collinear regime; general formula proposed by GPT-5.2 Pro and proved by an internal model.
  as_of: 2026-02-13
  source: OpenAI post and arXiv:2602.12176
  url: https://openai.com/index/new-result-theoretical-physics/
  volatility: fast
  verified_by_search: true
- key: th_ai_aletheia
  claim: DeepMind's Aletheia agent reports autonomous solutions to four open Erdős problems and a machine-written paper (self-reported).
  as_of: 2026-02-10
  source: Towards Autonomous Mathematics Research
  url: https://arxiv.org/abs/2602.10177
  volatility: fast
  verified_by_search: true
- key: th_ai_math_quanta
  claim: Quanta reports AI tools are now routinely used in maths research (e.g. AlphaEvolve improved 23 of 67 problems), with caveats on failures and verification.
  as_of: 2026-04-13
  source: The AI Revolution in Math Has Arrived
  url: https://www.quantamagazine.org/the-ai-revolution-in-math-has-arrived-20260413/
  volatility: fast
  verified_by_search: true
- key: th_generalized_symmetries_notes
  claim: Kaidi's lecture notes introduce higher-form and non-invertible symmetries via fusion categories, self-contained for newcomers.
  as_of: 2026-09-18
  source: Introduction to Generalized Symmetries
  url: https://arxiv.org/abs/2603.08798
  volatility: slow
  verified_by_search: true
- key: th_bootstrap_history
  claim: Rychkov's review traces the conformal bootstrap from the 1970s to the numerical 3D Ising determination and lists open challenges.
  as_of: 2026-09-18
  source: Conformal bootstrap: from Polyakov to our times
  url: https://arxiv.org/abs/2509.02779
  volatility: slow
  verified_by_search: true
- key: th_bell_loophole_free
  claim: Three groups closed the main Bell-test loopholes in 2015 (search-headline level).
  as_of: 2015-10-30
  source: Physics Today, three groups close the loopholes in tests of Bell's theorem
  url: https://physicstoday.aip.org/news/three-groups-close-the-loopholes-in-tests-of-bells-theorem
  volatility: slow
  verified_by_search: true
```

## Durable open problems

- A non-perturbative, background-independent definition of quantum gravity in de Sitter / cosmological spacetimes.
- Whether islands and replica wormholes explain unitarity for real (non-AdS) evaporating black holes, and what the Page curve measures.
- A microscopic account of black-hole entropy and interiors beyond supersymmetric/near-extremal cases.
- Whether controlled de Sitter vacua exist in string theory; the status of swampland conjectures.
- Whether flat-space (celestial/Carrollian) holography is a complete duality.
- Direct evidence that gravity is quantum (entanglement mediation or other signals).
- Resolution of the dark-energy question (constant vs evolving) and its link to fundamental theory.
- Accurate two-body waveforms for extreme and intermediate mass ratios, eccentric and highly spinning systems, for LISA/3G.
- Cosmic censorship and black-hole stability in generic settings (unverified status).
- Classification of generalised symmetries and their role in gravity (no global symmetries, completeness).
- Rigorous or analytic control of conformal bootstrap solutions in higher dimensions.
- The measurement problem and the interpretation of quantum mechanics.
- Reliability, novelty and verification standards for AI-generated physics and maths results.

## Reading ladder

Items marked (m) are from memory and not verified this session; arXiv numbers in the other lists were seen in search.

**Classical / numerical GR**
- (a) Carroll, *Spacetime and Geometry* and his free lecture notes (m); Poisson & Will, *Gravity* (m); Poisson, *A Relativist's Toolkit* (m); Baumgarte & Shapiro, *Numerical Relativity* (m).
- (b) Reviews: 2510.11685 (self-force/NR hybrids); 2601.16256 (PM+self-force); 2603.11774; Living Reviews in Relativity articles on self-force, EOB and NR (Living Reviews series, specific titles unverified); GWTC-4.0, arXiv:2508.18082.
- (c) Landmarks (m): Abbott et al. 2016 (GW150914); Pretorius 2005 (first binary BH merger); Buonanno–Damour 1999 (EOB); Bern et al. 2019 (3PM); Teukolsky 1973.
- (d) arXiv gr-qc and hep-th; Phys. Rev. D; Class. Quantum Grav.; LIGO science summaries.
- (e) Einstein Toolkit, SageManifolds, xAct, PyCBC, Bilby, GWpy (all m, free).

**Quantum gravity & holography**
- (a) Harlow, *TASI/Jerusalem lectures on black holes and quantum information* (m); Hartman's AdS/CFT notes (m); Maldacena's AdS/CFT overview (m); Polchinski, *String Theory* (m).
- (b) 2506.04311; 2602.06543; 2605.13490; 2602.02644; 2605.10476; 2509.26352; 2509.01586.
- (c) (m) Maldacena 1997; Ryu–Takayanagi 2006; Almheiri–Engelhardt–Marolf–Maxfield 2019 and Penington 2019 (islands); Penington–Shenker–Stanford–Yang 2019 (replica wormholes); Hawking 1975.
- (d) arXiv hep-th and gr-qc; JHEP; Phys. Rev. Lett.; Quanta/Physics Today for coverage.
- (e) Python/Mathematica toy models (Page curve with random states); QuTiP; SYK exact diagonalisation (m).

**Formal QFT / amplitudes / bootstrap**
- (a) Elvang & Huang, *Scattering Amplitudes* (m); Simmons-Duffin TASI bootstrap lectures (m); Tong's QFT/gauge theory notes (m).
- (b) 2509.02779 (bootstrap history); 2603.08798 (generalised symmetries); 2308.00747 (TASI non-invertible); 2305.18296 (ICTP non-invertible); 2307.07547 (generalised symmetries lectures); 2602.12176 (AI-assisted amplitude paper, as a case study).
- (c) (m) Parke–Taylor 1986; Britto–Cachazo–Feng–Witten 2005; Rattazzi–Rychkov–Tonni–Vichi 2008; Gross–Wilczek-type asymptotic freedom is background; Gaiotto–Kapustin–Seiberg–Willett 2014 (higher-form symmetries).
- (d) arXiv hep-th; JHEP; SciPost Physics; Phys. Rev. Lett.
- (e) FORM, SDPB, simpleboot/other bootstrap codes (m), Mathematica+FeynCalc, Python/SymPy for spinor-helicity.

## First reproductions

1. Schwarzschild geodesics: integrate the effective-potential equations; reproduce perihelion precession and the ISCO at 6M (SageMath or Python).
2. Quasinormal modes of Schwarzschild via WKB; check the l=2 fundamental mode against published tables.
3. Page curve toy model: Page's random-state entanglement-entropy average for subsystem sizes; plot the rise and fall.
4. Tree-level amplitudes by BCFW: derive the 4-gluon MHV Parke–Taylor formula and check numerically against a Feynman-diagram evaluation.
5. 2D Ising bootstrap-style toy: crossing equation numerics for a 1D/2D truncated bootstrap (conceptual precursor to SDPB runs).
6. Post-Newtonian binary inspiral phase: integrate the quadrupole-formula chirp and compare the f(t) curve with a GW150914-like template (PyCBC).
7. Hawking temperature and Bekenstein–Hawking entropy for Kerr from the metric, by hand.

## Bridging topics

- GR/Math: differential-geometry tools (tetrads, Killing/Petrov classification, Newman–Penrose, spinors).
- GR: conformal compactification and asymptotic structure at null infinity (BMS).
- GR: ADM/Hamiltonian formulation, constraints, gauge conditions for numerical relativity.
- GR: black-hole perturbation theory (Regge–Wheeler/Teukolsky) and quasinormal modes.
- GR/Obs: GW data analysis (matched filtering, Bayesian inference, waveform families).
- GR: post-Newtonian expansion, effective-one-body, and self-force ideas.
- GR: horizon thermodynamics (area theorem, first law, Wald entropy).
- QFT in curved space: Unruh/Hawking effect, Bogoliubov coefficients, stress tensor regularisation.
- QG: Euclidean gravitational path integral and saddles (Gibbons–Hawking).
- QG/Holography: AdS/CFT dictionary, conformal field theory basics, Ryu–Takayanagi and quantum extremal surfaces.
- QG/QI: entanglement entropy, Renyi entropies, replica trick, relative entropy, error correction.
- QG: supersymmetry and basic string theory (strings, D-branes, compactification) for swampland and landscape papers.
- Amplitudes: spinor-helicity, on-shell methods, unitarity cuts, integrals via IBP/differential equations.
- Formal: representation theory of the conformal group and conformal blocks for the bootstrap.
- Formal: higher-form and non-invertible symmetries, fusion categories, anomalies.
- Math: semidefinite programming for numerical bootstrap.
- Foundations: Bell inequalities, decoherence and collapse-model constraints.
- Meta: critical use of AI-assisted derivations (verification, independent checks).
