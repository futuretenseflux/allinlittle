# Frontier snapshot: nuclear, plasma/fusion, fluids/nonlinear (compiled 20 Dec 2026)

## State of the field (as of Dec 2026)

**Rare isotopes and nuclear structure.** FRIB has run user experiments since May 2022 and by mid-2026 had delivered over 570 rare-isotope beams; FRIB400 (doubling energy to 400 MeV/u) and the High Rigidity Spectrometer (beamline due about 2029) are the planned upgrades. Mapping the neutron drip line and shell evolution far from stability is the main programme. Ab initio theory (chiral EFT with many-body methods, lattice EFT, emulators and Bayesian error budgets) now reaches medium-mass and some heavy nuclei, but power counting, three-nucleon forces and relativistic variants remain contested. Superheavy work: Berkeley made two livermorium (Z=116) atoms with a Ti-50 beam in 2024 and planned an element-120 search that needs a Cf-249 target; I found no confirmed element 120.

**Hot and dense QCD matter.** RHIC ended its 25th and final run on 6 Feb 2026, with STAR (including fixed-target low-energy gold) and sPHENIX (about 300 PB overall) now in the analysis era. The STAR BES-II net-proton C4/C2 data stay below the Poisson baseline, show a 2–5σ deviation from non-critical baselines minimal near 19.6 GeV, and do not repeat the non-monotonic trend hinted by BES-I, so no critical point is claimed. At the LHC, the July 2025 O–O and Ne–Ne runs showed flow comparable to larger systems and early hints of jet quenching, pressing on how small a system can behave hydrodynamically. The Electron-Ion Collider passed CD-3B (long-lead procurement, about $67M) in Feb 2026, and the first RHIC cryostat was removed in May 2026; I did not verify a completion date.

**Hadrons, proton structure, fundamental symmetries.** Exotic hadrons (X, Z, Tcc, pentaquarks) are firmly established at LHCb and elsewhere; the dispute is molecule versus compact tetraquark versus threshold effects. Lattice QCD now tests mass and trace-anomaly decompositions (so far for charmonium) and works on spin and momentum fractions. A 2026 author declares the proton radius puzzle resolved; I could not check the community consensus. The neutron lifetime discrepancy (about 878 s bottle versus about 888 s beam) persists: J-PARC's electron-detection beam result, 877.2 s with +4.0/−3.6 s systematic uncertainty, agrees with bottles and is 2.3σ from earlier proton-detection beams. The best nEDM limit is still 1.8×10⁻²⁶ e·cm (2020), with PSI's n2EDM commissioning; I did not verify any newer result.

**Nuclear astrophysics.** Binary neutron-star mergers are established r-process sites (GW170817 kilonova), but whether they suffice at low metallicity is open. Magnetar giant flares, collapsars and magnetorotational supernovae remain candidate sources, with 2025 claims of r-process signatures in a giant flare. Nuclear inputs (masses, beta-decay rates, fission yields) are being supplied by FRIB.

**Fusion.** NIF reached a record of 8.6 MJ with target gain above 4 (reported March 2026), with an Enhanced Yield Capability upgrade (+20% laser energy, aiming at 30 MJ and more) starting in 2026. ITER's 2024 baseline: research operation 2034 (deuterium), full magnetic energy 2036, D-T 2039, about €5B extra; by July 2026 six of nine sector modules were in the pit. W7-X set a long-pulse triple-product record (43 s, May 2025) and 1.8 GJ turnover; JET reported comparable unpublished results. CFS says SPARC is almost 80% complete, with first plasma in 2027 and Q>1 as its goal (company claims). Helion claims 150 million °C and D-T operation on Polaris, with no independent verification found. Tritium supply and breeding blankets are the least-demonstrated element of any power plant.

**Plasma physics.** Reconnection is studied by MMS, Parker Solar Probe and kinetic simulations; the live issues are plasmoid-mediated fast reconnection, electron-only reconnection inside turbulence, and particle acceleration. A 2025 FACET-II/UCLA beam-driven wakefield stage more than doubled bunch energy in 4 m with a tenfold brightness gain, while AWAKE and laser-driven programmes work on staging, efficiency and repetition rate. Gyrokinetic turbulence simulation and its ML surrogates are central to fusion confinement prediction.

**Fluids and nonlinear dynamics.** Navier–Stokes regularity is open. DeepMind with Gómez-Serrano and collaborators reported (arXiv, Sept 2025) new unstable self-similar singularities for porous-media, Boussinesq-type and boundary Euler equations at near machine precision, aimed at computer-assisted proofs, but no result for Navier–Stokes. A 2026 Frontier run (32,768³ grid, Re about 2,500 in the stated units) found classical scaling laws largely intact but intermittency corrections stronger than usually assumed. ECMWF's ML model AIFS has been operational since Feb 2025, and ECMWF stopped real-time runs of external ML models (Pangu, GraphCast, Aurora, FourCastNet) in 2026. Chaos theory is mature; frontiers are data-driven prediction, Koopman methods and transition to turbulence in pipe flow (directed-percolation scaling).

## Register entries

```yaml
- key: nuc_frib_status
  claim: FRIB has delivered over 570 rare-isotope beams since user operations began in May 2022; FRIB400 and the High Rigidity Spectrometer are the planned upgrades (HRS beamline due about 2029).
  as_of: 2026-07
  source: FRIB Quick Facts July 2026
  url: https://frib.msu.edu/sites/default/files/2026-07/FRIB_quick_facts_july-2026.pdf
  volatility: fast
  verified_by_search: true
- key: nuc_element120_search
  claim: Berkeley made two livermorium atoms with a Ti-50 beam in 2024 and planned an element-120 search needing a Cf-249 target. No discovery of element 120 was found in my searches.
  as_of: 2024-07-23
  source: Berkeley Lab news, new way to make element 116
  url: https://newscenter.lbl.gov/2024/07/23/a-new-way-to-make-element-116-opens-the-door-to-heavier-atoms/
  volatility: fast
  verified_by_search: true
- key: nuc_rhic_final_run
  claim: RHIC's 25th and final run ended with final collisions on 6 Feb 2026; sPHENIX has about 300 PB total, and STAR took Au+Au, p+p, fixed-target and O+O data.
  as_of: 2026-05
  source: The Apex of RHIC Physics, 2026 Users' Meeting recap
  url: https://www.bnl.gov/newsroom/news.php?a=222983
  volatility: medium
  verified_by_search: true
- key: nuc_eic_cd3b
  claim: DOE approved CD-3B for the EIC on 6 Feb 2026, about $67M of long-lead procurement; first RHIC cryostat removal came on 12 May 2026. A completion date was not found.
  as_of: 2026-02-06
  source: DOE Approves Next Phase of Funding for Electron-Ion Collider
  url: https://www.bnl.gov/newsroom/news.php?a=122807
  volatility: fast
  verified_by_search: true
- key: nuc_star_bes2_netproton
  claim: STAR BES-II net-proton C4/C2 in central Au+Au (7.7–27 GeV) lies below Poisson; deviation from non-critical baselines is smallest-valued near 19.6 GeV at 2–5σ, and BES-II does not support the BES-I non-monotonic trend. No critical point is claimed.
  as_of: 2025-04
  source: Precision Measurement of (Net-)proton Number Fluctuations in Au+Au Collisions at RHIC
  url: https://arxiv.org/abs/2504.00817
  volatility: medium
  verified_by_search: true
- key: nuc_lhc_light_ions
  claim: The 2025 LHC O–O and Ne–Ne runs gave flow coefficients comparable to heavy systems; CMS saw R_AA dip to about 0.6–0.65, consistent with parton energy loss.
  as_of: 2025
  source: Light ions at the LHC, first results from O–O and Ne–Ne (CERN EP news)
  url: https://ep-news.web.cern.ch/light-ions-lhc-first-results-oxygen-oxygen-and-neon-neon-collisions/
  volatility: medium
  verified_by_search: true
- key: nuc_neutron_lifetime_jparc
  claim: J-PARC electron-detection beam measurement gives 877.2 s (stat 1.7, sys +4.0/−3.6), consistent with bottle results and 2.3σ from earlier proton-detection beams.
  as_of: 2024-12
  source: Improved measurements of neutron lifetime with cold neutron beam at J-PARC
  url: https://arxiv.org/abs/2412.19519
  volatility: fast
  verified_by_search: true
- key: nuc_nedm_limit
  claim: Best neutron EDM limit is |d_n| < 1.8e-26 e·cm (PSI, 2020); n2EDM design daily sensitivity is 2.6e-26 e·cm, with data taking planned after the summer 2025 shutdown. I did not verify any later result.
  as_of: 2025-05-13
  source: B. Lauss, n2EDM talk (Caltech)
  url: https://indico-tdli.sjtu.edu.cn/event/4106/contributions/15623/attachments/6095/10106/Caltech-Lauss.pdf
  volatility: fast
  verified_by_search: true
- key: nuc_proton_radius_status
  claim: A 2026 arXiv article states the proton radius puzzle is resolved by recent experiments. Community consensus not independently checked.
  as_of: 2026-04
  source: The Proton Radius Puzzle
  url: https://arxiv.org/abs/2604.15546
  volatility: medium
  verified_by_search: true
- key: nuc_lattice_mass_decomposition
  claim: First lattice-QCD test of hadron mass and trace-anomaly sum rules, done for charmonium; extension to nucleons is stated as future work.
  as_of: 2026-01
  source: Lattice-QCD validation of hadron mass and trace-anomaly decomposition sum rules
  url: https://arxiv.org/abs/2601.13070
  volatility: medium
  verified_by_search: true
- key: nuc_rprocess_sites
  claim: A 2026 comparison of seven early-universe r-process scenarios favours magnetorotational supernovae for lighter and common-envelope jets supernovae for third-peak elements; the site question remains open.
  as_of: 2026-01
  source: The early r-process nucleosynthesis scenarios
  url: https://arxiv.org/abs/2601.15187
  volatility: medium
  verified_by_search: true
- key: nuc_chiral_eft_relativistic
  claim: Review of relativistic chiral nuclear forces built to NNLO, with applications to nuclear matter, finite nuclei and hypernuclei.
  as_of: 2026-03
  source: Recent developments and applications of the relativistic chiral nuclear force
  url: https://arxiv.org/abs/2603.01819
  volatility: medium
  verified_by_search: true
- key: pla_nif_record
  claim: NIF record yield 8.6 MJ with target gain above 4; an Enhanced Yield Capability project starting 2026 adds 20% laser energy, aiming at 30 MJ and above.
  as_of: 2026-03-12
  source: NIF and JLF user groups celebrate milestones
  url: https://lmf.llnl.gov/news/nif-jlf-user-groups-celebrate-milestones-new-capabilities
  volatility: fast
  verified_by_search: true
- key: pla_iter_baseline
  claim: ITER baseline: research operation 2034, full magnetic energy 2036, D-T 2039; cost up about €5B.
  as_of: 2026-09-09
  source: ITER reports substantial progress in assembly (ANS)
  url: https://www.ans.org/news/2026-09-09/article-8375/iter-reports-substantial-progress-in-assembly-and-installation-work
  volatility: fast
  verified_by_search: true
- key: pla_iter_modules
  claim: Six of nine tokamak sector modules were in the pit on 29 July 2026; the last is targeted for mid-2027, and module 9 is the critical path.
  as_of: 2026-07-29
  source: ITER press release, two-thirds of tokamak core in place
  url: https://www.iter.org/sites/default/files/media/2026-07/2026-07_pr_two-thirds-of-tokamak-core-in-place_0.pdf
  volatility: fast
  verified_by_search: true
- key: pla_w7x_triple_product
  claim: W7-X set a long-duration triple-product record for 43 s on 22 May 2025, plus 1.8 GJ energy turnover over 360 s. IPP says JET has comparable unpublished values for up to 60 s. No numeric triple product was found on the pages read.
  as_of: 2025-06-30
  source: Wendelstein 7-X sets new performance records (IPP)
  url: https://www.ipp.mpg.de/5532945/w7x
  volatility: medium
  verified_by_search: true
- key: pla_sparc_claims
  claim: CFS claims SPARC is almost 80% complete (Aug 2026) with first plasma in 2027, the first of 18 magnets installed in Jan 2026, and Q>1 as a goal; ARC is claimed for the early 2030s. All are company claims.
  as_of: 2026-08-05
  source: CFS blog, SPARC progress
  url: https://blog.cfs.energy/sparc-progress-doe-milestone-approvals-reflect-cfs-power-plant-maturity/
  volatility: fast
  verified_by_search: true
- key: pla_helion_claims
  claim: Helion claims Polaris reached 150 million °C and runs on D-T fuel; no third-party verification was found and breakeven was not claimed. Its Orion plant is promised to Microsoft for 2028.
  as_of: 2026-02-13
  source: TechCrunch, Helion hits blistering temps
  url: https://techcrunch.com/2026/02/13/fusion-startup-helion-hits-blistering-temps-as-it-races-toward-2028-deadline/
  volatility: fast
  verified_by_search: true
- key: pla_tritium_challenge
  claim: Tritium supply and breeding self-sufficiency are widely flagged as the main fuel-cycle uncertainty for fusion plants. I did not read the sources in depth, so no number is given.
  as_of: 2025
  source: The fusion industry must rise to its tritium challenge (Physics World)
  url: https://physicsworld.com/a/the-fusion-industry-must-rise-to-its-tritium-challenge/
  volatility: medium
  verified_by_search: false
- key: pla_wakefield_facet2
  claim: A SLAC/UCLA plasma stage more than doubled bunch energy in 4 m with over tenfold brightness gain over the FACET-II beam.
  as_of: 2026-01-05
  source: SLAC and UCLA researchers build plasma accelerator
  url: https://www6.slac.stanford.edu/news/2026-01-05-slac-and-ucla-researchers-build-plasma-accelerator-boosts-electron-energy-and
  volatility: medium
  verified_by_search: true
- key: pla_mms_reconnection
  claim: NASA MMS reported a new reconnection process in turbulent magnetosheath plasma (electron-only reconnection); details were not read.
  as_of: 2025
  source: NASA spacecraft discovers new magnetic process in turbulent space
  url: https://science.nasa.gov/solar-system/nasa-spacecraft-discovers-new-magnetic-process-in-turbulent-space
  volatility: medium
  verified_by_search: false
- key: flu_deepmind_singularities
  claim: Unstable self-similar singularities were found for porous-media and boundary Euler equations at near machine precision using ML plus Gauss-Newton; the authors say this is precise enough for computer-assisted proofs. Navier–Stokes remains open.
  as_of: 2025-09-17
  source: Discovery of Unstable Singularities
  url: https://arxiv.org/abs/2509.14185
  volatility: fast
  verified_by_search: true
- key: flu_ns_open
  claim: Navier–Stokes global regularity remains an open Clay problem; the Euler-with-boundary results are analogues, not a resolution.
  as_of: 2025-09
  source: Physics World, neural networks discover unstable singularities
  url: https://physicsworld.com/a/neural-networks-discover-unstable-singularities-in-fluid-systems/
  volatility: fast
  verified_by_search: true
- key: flu_frontier_dns
  claim: A 35-trillion-point (32,768³) Frontier DNS found classical scaling laws including the dissipative anomaly hold, but intermittency corrections are stronger than usually assumed.
  as_of: 2026-02-09
  source: Frontier simulations test turbulence theories at record 35 trillion grid points (ORNL)
  url: https://www.ornl.gov/news/frontier-simulations-test-turbulence-theories-record-35-trillion-grid-points
  volatility: medium
  verified_by_search: true
- key: flu_ecmwf_aifs
  claim: ECMWF's AIFS has been operational since Feb 2025 (v1.1); real-time runs of external ML models were stopped with IFS Cycle 50r1; AIFS v2 is fine-tuned but undated.
  as_of: 2026
  source: Farewell to the external AI models (ECMWF)
  url: https://www.ecmwf.int/en/about/media-centre/aifs-blog/2026/farewell-external-ai-models
  volatility: fast
  verified_by_search: true
```

## Durable open problems

- Nuclear: how far does the neutron drip line extend for Z>10, and how do magic numbers evolve?
- Nuclear: a systematic power counting and uncertainty quantification for chiral three-nucleon forces and beyond.
- Nuclear: existence and location of the superheavy "island of stability".
- QCD: whether a QCD critical point exists in the T–μ_B plane and where.
- QCD: how small a system must be before collective flow and jet quenching vanish.
- Hadrons: structure of near-threshold exotics (molecule vs tetraquark vs cusp) and the origin of the proton's mass, spin and pressure.
- Symmetries: neutron lifetime beam–bottle discrepancy; nonzero nEDM and the baryon asymmetry.
- Astro: dominant r-process site(s) and nuclear equation of state at several times saturation density.
- Fusion: net electricity from a burning plasma, tritium breeding self-sufficiency, and materials under 14 MeV neutrons.
- Plasma: collisionless reconnection rate and particle acceleration; turbulent heating in weakly collisional plasmas.
- Fluids: Navier–Stokes global regularity; a first-principles theory of intermittency and anomalous scaling.
- Fluids: the subcritical transition to turbulence and a predictive, ML-based closure for wall turbulence at high Re.
- Climate: predictability limits and extremes in ML weather/climate emulators, and long-term stability of such models.
- Dynamics: rigorous characterisation of chaos in high-dimensional dissipative systems (attractor dimension, ergodicity).

## Reading ladder

Titles and arXiv numbers below were not all search-verified; entries marked [v] were seen in search results.

**Nuclear.**
(a) Entry: Krane, *Introductory Nuclear Physics*; Povh et al., *Particles and Nuclei*; Bertulani, *Nuclear Physics in a Nutshell*; NSAC Long Range Plan 2023 (nuclear science, free from DOE/NSAC). Lecture notes: FRIB Theory Alliance and INT summer-school notes, and Lepage's EFT lectures (not search-verified).
(b) Reviews: arXiv:2402.14032 [v] (chiral EFT nuclear forces); arXiv:2603.01819 [v] (relativistic chiral force); arXiv:2410.06923 [v] (A Brief Guide to Exotic Hadrons); arXiv:2403.04051 [v] (Exotic Hadrons at LHCb); arXiv:2601.15187 [v] (early r-process).
(c) Landmarks (by name, from memory): Weinberg 1990 nuclear forces from chiral Lagrangians; Epelbaum–Hammer–Meißner EFT review (2009); Abbott et al. GW170817 multi-messenger (2017); Pohl et al. muonic-hydrogen radius (2010); Abel et al. nEDM (2020); BRAHMS/PHENIX/STAR/PHOBOS white papers (2005).
(d) Venues: Phys. Rev. C/Lett., Phys. Lett. B, arXiv nucl-th/nucl-ex/hep-ph, Annual Review of Nuclear and Particle Science; conferences Quark Matter, DNP.
(e) Laptop: NNDC/NuDat and ENSDF data (https://www.nndc.bnl.gov), AME mass tables, NuShellX or BIGSTICK-style small shell-model codes, Woods–Saxon and HFB toy codes in Python; fluctuations analysis on public STAR/ALICE HEPData (https://www.hepdata.net).

**Plasma/fusion.**
(a) Chen, *Introduction to Plasma Physics*; Freidberg, *Plasma Physics and Fusion Energy*; Wesson, *Tokamaks*; Princeton/MIT open course notes and the PlasmaPy docs (https://docs.plasmapy.org).
(b) Reviews: LLNL/NIF ignition papers in Phys. Rev. Lett. 2022–2025 (see https://journals.aps.org/prl/abstract/10.1103/h2ss-6zpf [v]); Physics World tritium piece [v]; ITER Nuclear Fusion progress paper (https://www.iter.org/node/34094 [v]); arXiv numbers for plasma reviews not verified.
(c) Landmarks: Lawson 1957; Wagner et al. H-mode 1982; Zylstra et al. burning plasma (Nature 2022); Abu-Shawareb et al. ignition (PRL 2024); Tajima–Dawson 1979 laser wakefield; Dungey 1961 reconnection (all from memory).
(d) Venues: Nuclear Fusion, Phys. Plasmas, J. Plasma Phys., Phys. Rev. Lett.; IAEA FEC; APS-DPP.
(e) Laptop: PlasmaPy, a 1D electrostatic PIC code (about 100 lines of NumPy), Vlasov–Poisson solvers, Smilei or WarpX small cases, Fusion Energy Research Data (open ITPA/IMAS data subsets, not verified).

**Fluids/nonlinear.**
(a) Pope, *Turbulent Flows*; Frisch, *Turbulence: The Legacy of Kolmogorov*; Strogatz, *Nonlinear Dynamics and Chaos*; Dedalus documentation and tutorials (https://dedalus-project.org); Tao's Navier–Stokes blog posts.
(b) Reviews: arXiv:2509.14185 [v] (singularities); arXiv:2511.05103 [v, subject unchecked: found under turbulence search]; recent ML weather surveys and the ECMWF AIFS pages [v]; Annual Review of Fluid Mechanics turbulence chapters (numbers not verified).
(c) Landmarks: Lorenz 1963; Kolmogorov 1941; Feigenbaum 1978; Beale–Kato–Majda 1984; Hou–Luo 2014 Euler blow-up; Avila et al. pipe-flow transition (Science 2011); Lam et al. GraphCast (Science 2023) (all from memory).
(d) Venues: J. Fluid Mech., Phys. Rev. Fluids, Chaos, Physica D, arXiv physics.flu-dyn / nlin.CD, Weather and Climate ML papers in Science/Nature.
(e) Laptop: Dedalus (2D convection, Kolmogorov flow), Johns Hopkins Turbulence Database (https://turbulence.pha.jhu.edu), ECMWF open data with ai-models, scipy ODE solvers for Lorenz.

## First reproductions

1. Plot the Weizsäcker mass formula residuals against AME data and show shell-closure kinks (NNDC data).
2. Solve the deuteron and a square-well np scattering phase shift; add a Gaussian regulator in a toy chiral-EFT-style potential and show cutoff dependence.
3. Fit the Boltzmann-like freeze-out net-proton cumulants of a simple hadron-resonance toy and compare C4/C2 to the Poisson baseline.
4. Write a 1D electrostatic PIC code and reproduce the two-stream instability and Landau damping rate.
5. Reproduce the Lawson triple-product threshold for D–T using the Bosch–Hale reactivity fit, and place W7-X, JET and NIF points on the plot qualitatively.
6. Integrate the Lorenz system, compute the largest Lyapunov exponent (about 0.9) and a Feigenbaum ratio from the logistic map.
7. Run 2D Kolmogorov or decaying turbulence in Dedalus and reproduce the inverse energy cascade spectrum (k^-5/3); optionally pull a JHTDB slice to check the 4/5 law.

## Bridging topics

- Nuclear: effective field theory and power counting (chiral Lagrangian, renormalisation group flow of nuclear forces).
- Nuclear: many-body methods (coupled cluster, IMSRG, quantum Monte Carlo, shell model with realistic interactions).
- Nuclear: lattice QCD basics and form factors/GPDs, as used for proton spin and mass papers.
- QCD matter: relativistic hydrodynamics with causal viscous corrections, and the heavy-ion collision geometry (Glauber, centrality).
- QCD matter: cumulants, fluctuations and the hadron resonance gas; the Bayesian-inference language of transport parameters.
- Hadrons: amplitude analysis, S-matrix poles, threshold cusps, and heavy-quark effective theory.
- Nuclear astro: neutron-star equation of state, TOV equations, and tidal deformability from gravitational waves.
- Fusion/plasma: tokamak and stellarator equilibria (Grad–Shafranov, flux surfaces), neoclassical transport.
- Plasma: gyrokinetics (gyroaveraging, ordering) and Vlasov–Maxwell numerics.
- Plasma: collisionless reconnection and wave–particle resonance (kinetic Alfvén waves, Landau damping).
- Plasma: laser/beam-plasma interaction and wake theory for accelerators.
- Fluids: Reynolds-averaged and large-eddy closures, spectral methods, and the energy-budget formalism of Kolmogorov–Onsager.
- Fluids: functional analysis for PDEs (Sobolev spaces, weak solutions, Beale–Kato–Majda) as used in regularity papers.
- Fluids: geophysical fluid dynamics (rotating, stratified, quasi-geostrophic) and data assimilation.
- Nonlinear: dynamical-systems tools (Lyapunov exponents, Koopman operators, bifurcation theory) and machine-learning surrogates (neural operators, transformers for weather).
