# Frontier snapshot: soft matter / biophysics / stat-mech / physics–ML (dated 2026-12-20)

Verification note: items marked `verified_by_search: true` were fetched this session. Textbooks, landmark papers and tools in the ladder come from background knowledge and were NOT re-checked by search.

## State of the field (as of Dec 2026)

**Active matter and non-equilibrium soft matter.** The field is large enough that it is now debating its own definition. A Rev. Mod. Phys. colloquium (13 Jul 2026) defines active matter by local energy input that produces motion or forces without direction set by external fields. It also discusses "active field theory", nonreciprocal interactions, chemically driven particles, intracellular phase separation and quantum active matter. Active phase separation is organised around continuum field theories (Active Model B+ type), in which several interfacial tensions, some negative, allow microphase separation. A March 2026 review pushes the subject toward biomedical function (collective sensing, adaptation, cilia, biofilms, organoids). Reading papers requires hydrodynamics plus field-theory habits more than particle simulation.

**Glasses, jamming, granular matter.** The glass transition remains unsolved. A Perspective dated 28 Oct 2026 says several mature theories (RFOT, facilitation, elastic models) fit the main phenomenology about equally well. It also says new tests come from deep equilibration (swap Monte Carlo) and direct measurement of configurational entropy, static lengths and barriers, and that a single universal mechanism may not exist. Infinite-dimensional mean-field (replica) theory gives exact results for hard-sphere glasses and jamming, including marginal stability and the Gardner transition. The open issue is how much of it survives in d = 2–3. I did not find a 2025–26 granular/jamming review by search beyond a known 2022 chapter, so that subfield's latest state is unverified.

**Biomolecular condensates, motors, single molecules.** A January 2026 community roadmap (about 60 authors) says equilibrium phase-separation models do not explain many cellular condensates. Priorities are non-equilibrium theory (reactions, active processes, droplet size regulation), multiscale simulation and quantitative in-cell measurement. Single-molecule biophysics keeps its toolkit (optical/magnetic tweezers, AFM, super-resolution) and increasingly pairs it with theory and computation. Motors are treated as stochastic thermodynamic machines operating a few k_BT above equilibrium. Details of 2025–26 motor results were not verified.

**Physics of living systems.** Morphogenesis work uses multi-phase-field models, vertex models, and active gel/active nematic theories of tissues, with growing interest in interface dynamics and tissue fluidity. A 2025 review of physical principles of morphogenesis exists (PMC12690453) but I only saw its title. Neural dynamics and collective animal behaviour were not specifically verified; treat these as standard but unchecked.

**Stochastic thermodynamics.** Fluctuation theorems are textbook-level. The frontier is model-free inference: a Dec 2025 Seifert review covers lower bounds on entropy production from coarse-grained data via the thermodynamic uncertainty relation (TUR), tick counting, correlation functions and waiting-time distributions. Related lines are speed limits, kinetic uncertainty relations and quantum/ open-system extensions. I did not verify a separate 2026 speed-limit review.

**Quantum thermalisation, MBL, time crystals.** ETH is the working framework for thermalisation, and recent derivation attempts keep appearing (e.g. a Dec 2025 "eigenstate typicality" preprint, not accepted wisdom). MBL's status in the thermodynamic limit is unresolved. Reviews through 2024–26 report finite-size drifts toward ergodicity in standard random models, with a book chapter dated Sept 2025 leaning sceptical, while another Jan 2026 review still calls MBL a robust form of ergodicity breaking at accessible sizes. Time crystals are established in experiment on many platforms, and a May 2026 review proposes a broader taxonomy (open, critical, topological, quasiperiodic). Quantum hardware is the main testbed.

**Networks and complex systems.** The 2021 Nobel (announced 5 Oct 2021) went to Manabe and Hasselmann for climate modelling and to Parisi for disorder and fluctuations, so "complex systems" now includes spin glasses and climate. Current network theory emphasises higher-order (hypergraph/simplicial) interactions. A Nov 2026 review warns that many "higher-order" signatures, e.g. explosive synchronisation, can arise from purely pairwise mechanisms, so identifiability matters.

**Statistical physics of learning.** The 2024 Nobel Prize in Physics (announced 8 Oct 2024) went to Hopfield and Hinton for foundations of neural-network learning. A topical review (Front. Phys. 22, 2027) surveys mean-field wide networks, loss-landscape geometry, random matrices and SGD as a Fokker–Planck dynamics. For generative diffusion models, stat-mech analyses identify speciation and collapse/memorisation transitions, and a 2 Dec 2026 preprint classifies them via Yang–Lee zeros as second- and first-order respectively. Scaling laws and feature-learning theory remain open and fast-moving.

**ML as a tool in physics.** Universal interatomic potentials are trained on hundreds of millions of DFT structures (Meta's UMA, revised Mar 2026, with released code/weights). Boltz-2 (June 2025, MIT licence) jointly predicts structure and binding affinity, with self-reported FEP-like accuracy. ECMWF's AI forecasting system went operational on 25 Feb 2025. AI in mathematics moved fast: by mid-2026 a DeepMind-led Lean agent solved 9 of 353 open Erdős problems, and OpenAI reported a counterexample to a 1946 unit-distance conjecture (via press, not verified in the primary source). Physics-specific AI discovery claims were not verified.

**Climate physics.** The June 2026 "Indicators of Global Climate Change 2025" update reports warming of 1.37 °C above 1850–1900 in 2025 and a human-induced rate of 0.27 °C per decade over 2016–2025. Earth's energy imbalance averaged 1.04 W m⁻² for 2006–2025. Reading ladder: radiative–convective balance, forcing/feedback framework, energy budget.

## Register entries

```yaml
- key: soft_active_matter_definition_2026
  claim: Rev. Mod. Phys. colloquium defines active matter as systems with local energy input producing motion/forces not set by external fields, and discusses active field theories and nonreciprocity.
  as_of: 2026-07-13
  source: "Colloquium: What do we mean by 'active matter'?"
  url: https://journals.aps.org/rmp/abstract/10.1103/wd4f-q7kv
  volatility: medium
  verified_by_search: true
- key: soft_active_phase_separation_review
  claim: Review of active fluid-fluid phase separation; active interfaces can carry several, even negative, tensions, enabling microphase separation (reverse Ostwald ripening).
  as_of: 2025-07-10
  source: "Active phase separation: new phenomenology from non-equilibrium physics (Cates, Nardini)"
  url: https://arxiv.org/abs/2412.02854
  volatility: medium
  verified_by_search: true
- key: soft_biomedical_active_matter_review
  claim: A March 2026 review frames collective function in living active matter (cilia, biofilms, neurons, condensates) and its breakdown in disease.
  as_of: 2026-03-16
  source: "Biomedical active matter: Emergence and breakdown of collective functionalities"
  url: https://arxiv.org/abs/2603.15778
  volatility: fast
  verified_by_search: true
- key: soft_glass_transition_unresolved_2026
  claim: A Perspective says no single glass-transition theory is established; deep equilibration and direct measurement of entropy, lengths and barriers now discriminate between theories.
  as_of: 2026-10-28
  source: "The Glass Transition: From Competing Theories to Discriminating Tests"
  url: https://arxiv.org/pdf/2610.36071
  volatility: medium
  verified_by_search: true
- key: soft_jamming_marginal_solid_review
  claim: Standard review of the jamming transition and marginally stable solids from infinite-dimensional mean-field theory (2022 chapter; no 2026 update verified).
  as_of: 2022-09-06
  source: "The Jamming Transition and the Marginally Stable Solid"
  url: https://arxiv.org/pdf/2209.02829
  volatility: slow
  verified_by_search: true
- key: bio_condensate_roadmap_2026
  claim: Community roadmap says equilibrium models are insufficient for cellular condensates and lists open problems in non-equilibrium theory, multiscale simulation and in-cell measurement.
  as_of: 2026-01-07
  source: "Roadmap for Condensates in Cell Biology"
  url: https://arxiv.org/html/2601.03677v1
  volatility: medium
  verified_by_search: true
- key: bio_single_molecule_review
  claim: Review of single-molecule methods (tweezers, AFM, super-resolution) and their pairing with theory; molecular machines operate a few k_BT from equilibrium.
  as_of: 2025-08-27
  source: "Single-molecule biophysics (Leake)"
  url: https://arxiv.org/pdf/2508.19829
  volatility: slow
  verified_by_search: true
- key: bio_multiphase_field_tissues
  claim: Multi-phase-field models are a current tool for tissue mechanics and morphogenesis (review exists; details only skimmed).
  as_of: 2025-03-07
  source: "Multi-phase-field Models of Biological Tissues"
  url: https://arxiv.org/html/2503.05053v2
  volatility: medium
  verified_by_search: false
- key: bio_alphafold_nobel_chem_2024
  claim: The 2024 Chemistry Nobel recognised Baker (protein design) and Hassabis and Jumper (structure prediction); only a search-result fragment, not the page, was seen.
  as_of: 2024-10-09
  source: Nobel Prize in Chemistry 2024 press release
  url: https://www.nobelprize.org/prizes/chemistry/2024/press-release/
  volatility: slow
  verified_by_search: false
- key: bio_boltz2_open_affinity
  claim: Boltz-2 (MIT/Recursion, MIT licence, June 2025) predicts structure and binding affinity; claimed FEP-like accuracy at about 1000x speed is self-reported.
  as_of: 2025-06-06
  source: "Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction"
  url: https://jclinic.mit.edu/boltz-2-towards-accurate-and-efficient-binding-affinity-prediction/
  volatility: fast
  verified_by_search: true
- key: stat_tur_entropy_production_bounds
  claim: Seifert review collects model-free lower bounds on entropy production from coarse-grained data (TUR, tick counting, waiting times) for Markov dynamics.
  as_of: 2025-12-08
  source: "Universal bounds on entropy production from fluctuating coarse-grained trajectories"
  url: https://www.arxiv.org/pdf/2512.07772
  volatility: medium
  verified_by_search: true
- key: stat_mbl_thermodynamic_limit_open
  claim: Review concludes MBL remains unproven in the thermodynamic limit; numerics show finite-size drifts toward ergodicity but strong slowing at large disorder.
  as_of: 2025-02-10
  source: "Many-Body Localization in the Age of Classical Computing"
  url: https://arxiv.org/abs/2403.07111v3
  volatility: medium
  verified_by_search: true
- key: stat_mbl_sceptical_chapter
  claim: Introductory book chapter says MBL existence is not proven beyond reasonable doubt and no evidence exists in the thermodynamic limit.
  as_of: 2025-09-19
  source: "Chapter 0 Many-body localization (Zakrzewski)"
  url: https://arxiv.org/html/2604.12464v1
  volatility: medium
  verified_by_search: true
- key: stat_mbl_facets_2026
  claim: Jan 2026 review still treats MBL as robust ergodicity breaking at accessible sizes while granting the thermodynamic-limit question is open.
  as_of: 2026-01-15
  source: "Facets of Many Body Localization"
  url: https://arxiv.org/html/2601.09494v1
  volatility: medium
  verified_by_search: true
- key: stat_time_crystal_taxonomy_2026
  claim: May 2026 review of time crystals on quantum devices proposes a classification beyond discrete/continuous (open, critical, topological, quasiperiodic).
  as_of: 2026-05-26
  source: "Time Crystals on Quantum Devices"
  url: https://elib.dlr.de/224701/1/2605.27211v1.pdf
  volatility: fast
  verified_by_search: true
- key: stat_nobel_2021_complex_systems
  claim: 2021 physics Nobel (5 Oct 2021): Manabe and Hasselmann for climate modelling, Parisi for disorder and fluctuations in physical systems.
  as_of: 2021-10-05
  source: Nobel Prize in Physics 2021 press release
  url: https://www.nobelprize.org/prizes/physics/2021/press-release/
  volatility: slow
  verified_by_search: true
- key: stat_higher_order_reducibility
  claim: Nov 2026 review argues many higher-order-interaction signatures can come from pairwise mechanisms, and proposes a formal reducibility notion.
  as_of: 2026-11-24
  source: "Higher-Order Interactions in Complex Systems: Mechanisms, Behaviour, Representation and Reducibility"
  url: https://arxiv.org/pdf/2609.20142
  volatility: fast
  verified_by_search: true
- key: ml_nobel_physics_2024
  claim: 2024 physics Nobel (announced 8 Oct 2024) to Hopfield and Hinton for foundational discoveries enabling machine learning with artificial neural networks.
  as_of: 2024-10-08
  source: Nobel Prize in Physics 2024 press release
  url: https://www.nobelprize.org/prizes/physics/2024/press-release/
  volatility: slow
  verified_by_search: true
- key: ml_dl_theory_stat_phys_review
  claim: Topical review surveys mean-field, loss-landscape, random-matrix and Fokker–Planck approaches to deep-learning theory.
  as_of: 2026-11-21
  source: "Deep Learning Theory through the Lens of Statistical Physics: A Topical Review"
  url: https://arxiv.org/pdf/2611.09138
  volatility: medium
  verified_by_search: true
- key: ml_diffusion_speciation_collapse
  claim: Dec 2026 preprint classes speciation as second-order and collapse (memorisation) as first-order transitions in a Gaussian-mixture diffusion model via Yang–Lee zeros.
  as_of: 2026-12-02
  source: "Yang-Lee zeros in machine learning: speciation and collapse in generative diffusion models"
  url: https://arxiv.org/pdf/2612.02062
  volatility: fast
  verified_by_search: true
- key: ml_uma_universal_potential
  claim: Meta FAIR's UMA family of universal atomic models trained on roughly half a billion structures, with released code and weights; the dataset count is stated inconsistently in the paper.
  as_of: 2026-03-04
  source: "UMA: A Family of Universal Models for Atoms"
  url: https://arxiv.org/pdf/2506.23971v2
  volatility: fast
  verified_by_search: true
- key: ml_lean_erdos_agent
  claim: DeepMind-led Lean proof-search agent solved 9 of 353 open Erdős problems and 44 of 492 OEIS conjectures at a few hundred dollars per problem.
  as_of: 2026-06-08
  source: "Advancing Mathematics Research with AI-Driven Formal Proof Search"
  url: https://arxiv.org/abs/2605.22763
  volatility: fast
  verified_by_search: true
- key: ml_openai_unit_distance_press
  claim: Quanta reports OpenAI announced on 20 May 2026 a counterexample to Erdős's unit distance conjecture; secondary source only.
  as_of: 2026-08-03
  source: "How AI tore through a mathematical community (Quanta)"
  url: https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/
  volatility: fast
  verified_by_search: true
- key: ml_ecmwf_aifs_operational
  claim: ECMWF's data-driven AIFS Single became operational on 25 Feb 2025 at 28 km grid alongside the physics-based IFS.
  as_of: 2025-02-25
  source: "ECMWF's AI forecasts become operational"
  url: https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ai-forecasts-become-operational
  volatility: fast
  verified_by_search: true
- key: stat_climate_indicators_2025
  claim: Warming reached 1.37 °C above 1850–1900 in 2025; human-induced warming ran at 0.27 °C/decade in 2016–2025; Earth energy imbalance 1.04 W m⁻² (2006–2025).
  as_of: 2026-06-11
  source: "Indicators of Global Climate Change 2025"
  url: https://essd.copernicus.org/articles/18/3889/2026/
  volatility: fast
  verified_by_search: true
```

## Durable open problems

- Mechanism of the glass transition: is there a true thermodynamic transition, and do replica/mean-field results survive in 2–3 dimensions?
- Existence of MBL as a phase in the thermodynamic limit.
- A general theory of non-equilibrium phase transitions and of active field theories (what replaces free energy).
- Predictive, quantitative theory of biomolecular condensate composition, size control and function in living cells.
- Thermodynamic cost of precision, speed and information processing in small, driven systems; tight, measurable bounds.
- Why overparameterised networks generalise; a predictive theory of feature learning and scaling laws.
- Whether generative models generalise or memorise, and how to control it, in stat-mech terms.
- Physical principles connecting cell-scale mechanics to morphogenesis and robust development.
- Sound uncertainty quantification and transferability of ML interatomic potentials far from training data.
- Marginality, Gardner physics and criticality in finite-dimensional amorphous solids.
- Identifiability of higher-order interactions from network data.
- Climate sensitivity and feedback uncertainty (cloud feedbacks) in an energy-balance framework.
- Reliable validation of AI-generated mathematical/physics results at scale.

## Reading ladder

*Textbook and review titles below come from background knowledge, not search; arXiv IDs listed in sections (b) were seen this session unless noted.*

### Soft matter
- (a) Entry: Chaikin & Lubensky, *Principles of Condensed Matter Physics*; Doi, *Soft Matter Physics*; Rubinstein & Colby, *Polymer Physics*; Kardar, *Statistical Physics of Fields*. Free notes: MIT OCW and Cates's lecture notes (not verified).
- (b) Reviews: arXiv:2412.02854 (active phase separation); RMP colloquium on "active matter" (doi 10.1103/wd4f-q7kv); arXiv:2603.15778; arXiv:2610.36071 (glass); arXiv:2209.02829 (jamming); arXiv:2405.03805 (ML for soft-materials assembly design).
- (c) Landmarks (from memory, unverified): Vicsek et al. 1995; Toner–Tu 1995; Cates–Tailleur on motility-induced phase separation; Berthier–Biroli on glasses (RMP 2011); O'Hern et al. on jamming; Charbonneau et al. on infinite-d glasses (Nat. Commun. 2014).
- (d) Soft Matter, PRL/PRX/PRE, Nature Physics, J. Chem. Phys., arXiv cond-mat.soft.
- (e) Tools: HOOMD-blue, LAMMPS, JAX-MD, Brownian-dynamics scripts in plain NumPy.

### Biological physics
- (a) Nelson, *Biological Physics*; Phillips et al., *Physical Biology of the Cell*; Bialek, *Biophysics: Searching for Principles*; Howard, *Mechanics of Motor Proteins and the Cytoskeleton*.
- (b) arXiv:2601.03677 (condensates roadmap); arXiv:2508.19829 (single molecule); arXiv:2503.05053 (tissue phase fields); arXiv:2603.15778; arXiv:2501.13639 (droplet regulation, title only seen).
- (c) Landmarks (memory): Hyman–Brangwynne on P granules (Science 2009); Julicher–Prost on active gels; Hodgkin–Huxley; Berg–Purcell; Gillespie on stochastic simulation.
- (d) PRX Life, Physical Review E, eLife, Cell Systems, bioRxiv q-bio, Biophysical Journal, Nature Physics.
- (e) Tools: OpenMM, GROMACS, Cytosim, Tellurium/Gillespie code, Napari for imaging.

### Non-equilibrium statistical physics
- (a) Sethna, *Entropy, Order Parameters, and Complexity* (free online); Kardar; Seifert's stochastic thermodynamics review (2012); Sekimoto; Mezard–Parisi–Virasoro for spin glasses.
- (b) arXiv:2512.07772 (entropy-production bounds); arXiv:2403.07111 (MBL numerics); arXiv:2604.12464 (MBL chapter); arXiv:2305.08904 (time-crystal colloquium); arXiv:2605.27211; arXiv:2609.20142.
- (c) Landmarks (memory): Jarzynski 1997; Crooks 1999; Barato–Seifert 2015 (TUR); Basko–Aleiner–Altshuler 2006 (MBL); Deutsch 1991 and Srednicki 1994 (ETH); Khemani et al. and Else et al. on discrete time crystals (2016).
- (d) PRL, PRX, PRE, J. Stat. Mech., Phys. Rev. Research, Rev. Mod. Phys.
- (e) Tools: NumPy Langevin integrators, QuSpin and ED codes, TeNPy/ITensor for tensor networks.

### Physics–ML
- (a) Mezard–Montanari, *Information, Physics, and Computation*; Roberts–Yaida–Hanin, *Principles of Deep Learning Theory* (arXiv:2106.10165, seen); Bahri et al. review (memory); Goodfellow et al. *Deep Learning* (free online).
- (b) arXiv:2611.09138; arXiv:2502.18553 (statistical field theory in DL); arXiv:2402.18491 (diffusion dynamical regimes); arXiv:2506.21935 (fine-tuning universal potentials tutorial); arXiv:2506.23971 (UMA); arXiv:2605.22763.
- (c) Landmarks (memory): Hopfield 1982; Gardner 1988 on storage capacity; Behler–Parrinello 2007; Jumper et al. 2021 (AlphaFold 2); Sohl-Dickstein et al. 2015; Carleo–Troyer 2017.
- (d) NeurIPS/ICML ML4PS workshops, Machine Learning: Science and Technology, J. Stat. Mech., PRX, arXiv cs.LG and cond-mat.dis-nn.
- (e) Tools: PyTorch, JAX, JAX-MD, ASE with MACE/UMA checkpoints, OpenMM, scikit-learn.

## First reproductions

1. 2D Vicsek model: order–disorder transition vs noise, and giant number fluctuations (NumPy, minutes).
2. Active Brownian particles: motility-induced phase separation phase diagram in a small 2D HOOMD or NumPy run.
3. Jarzynski equality and Crooks relation for an overdamped bead dragged in a harmonic trap; check the TUR on a driven ring.
4. Hopfield network storage capacity near α≈0.14 (a Gardner/replica comparison).
5. Kob–Andersen binary Lennard-Jones mixture: two-time correlation, caging, and onset of slow dynamics (LAMMPS).
6. Level-spacing and ETH diagnostics (r-ratio) in the disordered XXZ chain by exact diagonalisation, seeing the finite-size drift cited above for L up to ~16.
7. Small diffusion model on a two-Gaussian mixture, reproducing the speciation time (Biroli–Mézard style) in PyTorch.

## Bridging topics

- [soft] Hydrodynamic field theories: conserved vs non-conserved dynamics, Models A/B/H, active Model B+.
- [soft] Broken-symmetry hydrodynamics of nematics and the Toner–Tu flocking theory.
- [soft] Low-Reynolds-number flow: Stokes equation, hydrodynamic interactions, Oseen tensor.
- [soft] Elasticity and defects: topological defects in liquid crystals, dislocations, rigidity percolation.
- [soft] Glass and jamming vocabulary: caging, dynamic heterogeneity, fragility, isostaticity.
- [soft] Replica method and the 1RSB/FRSB pictures from spin glasses.
- [bio] Chemical master equation, Gillespie algorithm, noise in gene expression.
- [bio] Cell biology basics: cytoskeleton, membranes, protein/RNA phases, enzyme kinetics (Michaelis–Menten).
- [bio] Active gels and viscoelasticity: Maxwell/Kelvin models, vertex models for tissues.
- [stat] Path-integral (Onsager–Machlup, Doi–Peliti, MSR) formalism for non-equilibrium dynamics.
- [stat] Large-deviation theory and Markov jump processes with currents and affinities.
- [stat] Random matrix theory and quantum chaos (GOE level statistics, SYK-style models).
- [stat] Floquet theory and driven many-body systems.
- [ml] Neural-network basics: backprop, optimisers, kernels/NTK, attention and transformers.
- [ml] Bayesian inference, information theory and cavity/AMP methods for teacher–student models.
- [ml] Score-based generative models: SDEs, denoising score matching, reverse-time diffusion.
- [ml] Equivariant graph networks and DFT-label datasets for interatomic potentials.
- [ml] Formal proof assistants (Lean) as the verification layer for AI mathematics.
- [climate] Radiative forcing, feedback parameter, energy balance, Earth energy imbalance.
