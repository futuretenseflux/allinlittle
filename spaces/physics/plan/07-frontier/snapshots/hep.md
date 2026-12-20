# Particle physics frontier snapshot (compiled 20 Dec 2026)

Web-search budget ran out mid-task: LZ/XENONnT 2026 updates, SMEFT global fits, SUSY/naturalness status and open-data tooling were NOT freshly searched. Items marked `verified_by_search: false` come from memory.

## State of the field (as of Dec 2026)

**Collider physics.** The LHC's Run 3 proton programme ended in late June 2026 and Long Shutdown 3 began in July for the LHC, with the machine due back as HL-LHC in 2030. Run 3 gives 13.6 TeV data; ATLAS now has evidence for H→μμ (3.4σ, Run 2+3), and CMS and ATLAS both see a threshold excess in tt̄ production, probably from a toponium-like quasi-bound state (ATLAS 7.7σ). No new particle has appeared. The Higgs self-coupling is still essentially unmeasured: the joint ATLAS+CMS Run 2 HH combination gives −0.71<κλ<6.1 at 95% CL. HL-LHC is expected to reach only an O(50%) level on κλ (from memory, unverified here).

**Future colliders.** On 22 May 2026 CERN Council updated the European Strategy: finish HL-LHC first, with FCC-ee (90.7 km) as the preferred next flagship, and a formal go/no-go around 2028 depending on funding and host-state consultations. A descoped FCC-ee was the Strategy Group's fallback. China's CEPC was left out of the 15th Five-Year Plan (2026–30); IHEP plans to resubmit in 2030 or join FCC if it is approved. Muon-collider R&D continues, on a US and CERN demonstrator track, but it was not selected as the next machine.

**Precision tests.** The Muon g-2 Theory Initiative's 2025 white paper takes the leading hadronic vacuum polarisation (HVP) from lattice QCD alone, because the e⁺e⁻ data sets (notably CMD-3 vs older ones) disagree. Result: a_μ(SM) is 38(63)×10⁻¹¹ below the E821+E989 experimental average, i.e. no significant discrepancy. The old "5σ anomaly" was a data-driven artefact. The unresolved question is why e⁺e⁻ data disagree with lattice. The May 2026 LHC-TeV combination puts m_W at 80.3625 ± 0.0077 GeV, consistent with the electroweak-fit prediction, and the 2022 CDF value is an outlier excluded from the average.

**Flavour and CP violation.** LHCb's first Run 3 γ measurement (5.8 fb⁻¹ of 2024 data) gives γ = (68.1 ± 6.7)°, statistically limited. CP violation in baryon decays has been observed. Belle II's B⁺→K⁺νν̄ rate stays about 2.7σ above the SM, and phenomenologists are testing a light invisible resonance near 2 GeV. The R(D*) world average is 0.280 ± 0.011 against an SM average of 0.254 ± 0.005, a mild ~2σ tension. The classic B-anomalies in b→sμμ ratios have faded (from memory).

**Neutrinos.** JUNO started data-taking in August 2025. Its first 59 days gave sin²θ₁₂ = 0.3092 ± 0.0087 and Δm²₂₁ = 7.50(12)×10⁻⁵ eV². Its 207-day analysis (Sept 2026 preprint) reaches ~1% on Δm²₃₁ and a ≥2.1σ combined preference for normal ordering. Joint T2K+NOvA analysis shows no significant ordering preference, and CP violation in the lepton sector is not established. KATRIN's limit is m_β < 0.45 eV (259 days); its data-taking ended in 2025 and a final, tighter result is not yet verified. KamLAND-Zen limits 0νββ in Xe-136 to T½ > 3.8×10²⁶ y (m_ββ < 28–122 meV); LEGEND-200 reports first results. MicroBooNE's December 2025 Nature paper excludes the single-sterile-neutrino explanation of LSND/MiniBooNE at 95% CL. DUNE far-detector cryostat construction began in 2026, with beam targeted around 2031. Hyper-K is scheduled for 2028 (as of a mid-2025 source).

**Dark matter.** LZ's 4.2 tonne-year exposure gives σ_SI < 2.2×10⁻⁴⁸ cm² at 40 GeV, with boron-8 solar-neutrino scattering seen at 4.5σ (via a secondary source). XENONnT and PandaX-4T each report ~2.6–2.7σ boron-8 CEνNS indications, so detectors are entering the "neutrino fog". ADMX excluded KSVZ axions over 4.54–5.41 µeV but not yet DFSZ in that run. WIMP parameter space above ~10 GeV is shrinking, and the field is pivoting to axions, light dark matter and dark sectors.

**BSM theory and phenomenology.** With no LHC discovery of the superpartners or top partners that naturalness expected, the field has diversified: SMEFT global fits as a model-independent frame for precision data, axions/ALPs, dark sectors and feebly interacting particles, and amplitude/bootstrap methods. The cosmological constant and electroweak hierarchy remain unexplained. (Not freshly searched.)

**Lattice QCD.** Lattice now sets the SM prediction for the HVP: BMW's 2024 result reached 0.45% in a hybrid approach and was independently confirmed by Mainz and RBC/UKQCD. Lattice also supplies decay constants, form factors (B→D(*)ℓν) and CKM inputs for flavour physics.

## Register entries

```yaml
- key: hep_estrat_2026_fcc_preferred
  claim: CERN Council updated the European Strategy on 22 May 2026, naming FCC-ee the preferred next flagship after HL-LHC and planning a decision around 2028.
  as_of: 2026-05-22
  source: CERN Courier, "CERN Council updates the European Strategy"
  url: https://cerncourier.com/cern-council-updates-the-european-strategy/
  volatility: fast
  verified_by_search: true
- key: hep_estrat_2026_fallback_descoped
  claim: The Strategy Group (Dec 2025) named a descoped FCC-ee as the fallback if the full FCC-ee proves unaffordable.
  as_of: 2025-12-12
  source: CERN, "European Strategy for Particle Physics reaches important milestone"
  url: https://home.cern/european-strategy-particle-physics-reaches-important-milestone/
  volatility: fast
  verified_by_search: true
- key: hep_fccee_baseline
  claim: FCC-ee is a 90.7 km ring with four operating energies (Z, WW, ZH, tt̄), planning ~6×10¹² Z and 2.7×10⁶ Higgs bosons in 15 years.
  as_of: 2026-07-23
  source: CERN Courier, "CERN Council updates the European Strategy"
  url: https://cerncourier.com/cern-council-updates-the-european-strategy/
  volatility: medium
  verified_by_search: true
- key: hep_cepc_not_in_15fyp
  claim: CEPC is absent from China's 2026–30 Five-Year Plan; IHEP plans to resubmit in 2030 or join FCC if approved first.
  as_of: 2025-10-26
  source: CERN Courier, "CEPC matures but approval is on hold"
  url: https://cerncourier.com/a/cepc-matures-but-approval-is-on-hold/
  volatility: fast
  verified_by_search: true
- key: hep_lhc_run3_end_ls3
  claim: LHC Run 3 physics ended in June 2026 and Long Shutdown 3 began; the machine is expected back as HL-LHC in 2030.
  as_of: 2026-03
  source: CERN, "Accelerator Report: 2026 run will be short, intense"
  url: https://home.cern/accelerator-report-2026-run-will-be-short-intense/
  volatility: fast
  verified_by_search: true
- key: hep_hh_combo_run2_kappalambda
  claim: Joint ATLAS+CMS Run 2 HH combination finds no HH signal (1.1σ) and constrains the Higgs trilinear modifier to −0.71<κλ<6.1 at 95% CL.
  as_of: 2026-03-02
  source: ATLAS and CMS, combination of HH searches (arXiv:2602.23991)
  url: https://arxiv.org/abs/2602.23991
  volatility: fast
  verified_by_search: true
- key: hep_atlas_hmumu_evidence
  claim: ATLAS Run 2+3 data give 3.4σ evidence for H→μμ with signal strength 1.4±0.4.
  as_of: 2025-12-05
  source: ATLAS, Evidence for the dimuon decay of the Higgs boson (arXiv:2507.03595)
  url: https://arxiv.org/pdf/2507.03595
  volatility: fast
  verified_by_search: true
- key: hep_ttbar_threshold_toponium
  claim: CMS (>5σ) and ATLAS (7.7σ) see a tt̄ threshold excess, leading interpretation a toponium-like quasi-bound state; QCD modelling still being refined.
  as_of: 2025-07-08
  source: CERN, "Elusive romance of top-quark pairs observed at the LHC"
  url: https://home.cern/elusive-romance-top-quark-pairs-observed-lhc/
  volatility: fast
  verified_by_search: true
- key: hep_gm2_sm_prediction_2025
  claim: 2025 Theory Initiative white paper gives a_μ(SM)=116592033(62)×10⁻¹¹ using lattice HVP, only 38(63)×10⁻¹¹ from experiment.
  as_of: 2025-05
  source: Muon g-2 Theory Initiative, White Paper (2025)
  url: https://muon-gm2-theory.illinois.edu/white-paper-25/
  volatility: medium
  verified_by_search: true
- key: hep_gm2_exp_average
  claim: The E821+E989 experimental average is a_μ=116592071.5(14.5)×10⁻¹¹ (final Fermilab result included).
  as_of: 2025-05
  source: Muon g-2 Theory Initiative, White Paper (2025)
  url: https://muon-gm2-theory.illinois.edu/white-paper-25/
  volatility: medium
  verified_by_search: true
- key: hep_hvp_lattice_bmw_2024
  claim: BMW/DMZ lattice-based HVP reaches ~0.45% precision in a hybrid approach and agrees with experiment within 0.5σ; independent lattice groups confirm.
  as_of: 2026-03-04
  source: Stokes & Zhang, BMW/DMZ proceedings (arXiv:2603.03835)
  url: https://arxiv.org/html/2603.03835v1
  volatility: medium
  verified_by_search: true
- key: hep_w_mass_world_avg_2026
  claim: LHC-TeV W-mass working group (May 2026) average is 80.3625±0.0077 GeV; CDF 2022 is excluded as inconsistent.
  as_of: 2026-05
  source: PDG RPP 2026, W-boson mass review
  url: https://pdgweb.lbl.gov/2026/reviews/rpp2026-rev-w-mass.pdf
  volatility: medium
  verified_by_search: true
- key: hep_lhcb_gamma_run3
  claim: LHCb Run 3 (2024 data, 5.8 fb⁻¹) measures CKM angle γ=(68.1±6.7)° from B→DK/Dπ.
  as_of: 2026-08-10
  source: LHCb, Measurement of γ (arXiv:2605.03501)
  url: https://arxiv.org/pdf/2605.03501
  volatility: fast
  verified_by_search: true
- key: hep_belle2_bknunu_excess
  claim: Belle II B⁺→K⁺νν̄ is ~2.7σ above the SM; a light invisible resonance near 2.1 GeV is one tested explanation.
  as_of: 2026-09-28
  source: Gärtner et al., arXiv:2602.09666
  url: https://arxiv.org/abs/2602.09666
  volatility: fast
  verified_by_search: true
- key: hep_rdstar_hflav_2026
  claim: HFLAV R(D*) average 0.280±0.011 vs SM average 0.254±0.005, a ~2σ tension (my arithmetic).
  as_of: 2026-07
  source: HFLAV ICHEP 2026 R(D*) summary
  url: https://hflav-eos.web.cern.ch/hflav-eos/semi/ichep26/r_dtaunu/rdrds_rds_ichep26.pdf
  volatility: fast
  verified_by_search: true
- key: hep_juno_first_result
  claim: JUNO's first 59.1 days gave sin²θ₁₂=0.3092±0.0087 and Δm²₂₁=(7.50±0.12)×10⁻⁵ eV², 1.6× better than prior combined precision.
  as_of: 2025-11-18
  source: JUNO Collaboration, first measurements (arXiv:2511.14593)
  url: https://arxiv.org/abs/2511.14593
  volatility: fast
  verified_by_search: true
- key: hep_juno_207d_ordering
  claim: JUNO 207 live days measure Δm²₃₁ to ~1% and, with long-baseline data, favour normal ordering at ≥2.1σ. Preprint number looks unusual; treat as provisional.
  as_of: 2026-09-29
  source: JUNO Collaboration, Measurement of oscillation parameters (arXiv:2609.37895)
  url: https://arxiv.org/pdf/2609.37895
  volatility: fast
  verified_by_search: true
- key: hep_t2k_nova_joint
  claim: Joint T2K+NOvA analysis shows no significant mass-ordering preference and a CP-phase interval still allowing CP-conserving values at 3σ in normal ordering.
  as_of: 2025-10-24
  source: T2K and NOvA, joint analysis (arXiv:2510.19888)
  url: https://arxiv.org/pdf/2510.19888
  volatility: fast
  verified_by_search: true
- key: hep_katrin_0p45
  claim: KATRIN's 259-day result limits the effective electron-antineutrino mass to <0.45 eV (90% CL); final-data result not verified.
  as_of: 2025-04-11
  source: KIT press release 029/2025
  url: https://www.kit.edu/kit/english/pi_2025_029_astroparticle-physics-neutrinos-weigh-less-than-0-45-electronvolts.php
  volatility: fast
  verified_by_search: true
- key: hep_kamlandzen_0vbb
  claim: KamLAND-Zen limits Xe-136 0νββ half-life to >3.8×10²⁶ y, i.e. m_ββ<28–122 meV depending on nuclear matrix elements.
  as_of: 2026-03-23
  source: KamLAND-Zen, arXiv:2406.11438 v2
  url: https://arxiv.org/abs/2406.11438v2
  volatility: fast
  verified_by_search: true
- key: hep_microboone_sterile
  claim: MicroBooNE (Nature, Dec 2025) excludes the single sterile-neutrino explanation of LSND/MiniBooNE at 95% CL.
  as_of: 2025-12-03
  source: Fermilab news, "MicroBooNE finds no evidence for a sterile neutrino"
  url: https://news.fnal.gov/2025/12/microboone-finds-no-evidence-for-a-sterile-neutrino/
  volatility: medium
  verified_by_search: true
- key: hep_dune_construction
  claim: DUNE far-detector cryostat construction began at SURF in late 2026; detectors due ~2030 and PIP-II beam ~2031.
  as_of: 2026-11-10
  source: Berkeley Lab news, "Construction begins on DUNE far detectors"
  url: https://newscenter.lbl.gov/2026/11/10/construction-begins-on-dune-far-detectors/
  volatility: fast
  verified_by_search: true
- key: hep_hyperk_start_2028
  claim: Hyper-Kamiokande was scheduled to begin operation in 2028 (mid-2025 report); no 2026 schedule update verified.
  as_of: 2025-08-25
  source: U. Tokyo, Hyper-K cavern tour
  url: https://www.u-tokyo.ac.jp/focus/en/articles/z0208_00226.html
  volatility: fast
  verified_by_search: true
- key: hep_lz_4p2_tonne_year
  claim: LZ 4.2 tonne-year result: σ_SI<2.2×10⁻⁴⁸ cm² at 40 GeV (90% CL), PRL 135, 011802.
  as_of: 2025-07-01
  source: LZ Collaboration, arXiv:2410.17036
  url: https://arxiv.org/abs/2410.17036
  volatility: fast
  verified_by_search: true
- key: hep_xenonnt_pandax_b8
  claim: XENONnT and PandaX-4T report ~2.7σ and ~2.6σ indications of solar ⁸B CEνNS; LZ reports 4.5σ (secondary source).
  as_of: 2025-10
  source: ICRC 2025 dark-matter review (arXiv:2510.17473); arXiv:2603.00554
  url: https://arxiv.org/pdf/2510.17473
  volatility: fast
  verified_by_search: true
- key: hep_admx_ksvz
  claim: ADMX (data Dec 2023–Nov 2024) excluded KSVZ axions at 4.54–5.41 µeV but did not reach DFSZ sensitivity in that run.
  as_of: 2025-10-03
  source: ADMX Collaboration, arXiv:2504.07279
  url: https://arxiv.org/html/2504.07279v2
  volatility: fast
  verified_by_search: true
- key: hep_hllhc_hh_kappalambda_projection
  claim: HL-LHC projected sensitivity on κλ is of order tens of percent; exact projection not checked here.
  as_of: 2026-12-20
  source: not found in this session
  url: https://arxiv.org/abs/1910.00012
  volatility: medium
  verified_by_search: false
- key: hep_lz_xenonnt_2026_updates
  claim: LZ and XENONnT likely released updated datasets in 2026; not checked here.
  as_of: 2026-12-20
  source: not found in this session
  url: https://arxiv.org/abs/2410.17036
  volatility: fast
  verified_by_search: false
```

## Durable open problems

- Is the Higgs potential SM-like (self-coupling κλ, quartic), and what is the origin of electroweak symmetry breaking?
- The hierarchy/naturalness problem and the tiny cosmological constant: does a mechanism exist, or is it anthropic or dynamical?
- The nature of dark matter: particle, axion, primordial black hole, hidden sector?
- Neutrino mass origin: Dirac vs Majorana, absolute scale, mass ordering, leptonic CP phase.
- Baryon asymmetry: baryogenesis/leptogenesis and the size of CP violation.
- The flavour puzzle: why three families with these masses and mixings.
- Strong CP problem and the axion.
- Do any precision deviations survive (B→Kνν̄, R(D*), g-2 data-driven vs lattice)?
- Physics beyond the SM at higher scales via SMEFT, where is the cutoff?
- Quantum gravity and unification: the link between gauge couplings, gravity and the SM.
- Nature of the vacuum: stability of the Higgs potential and early-universe phase transitions.
- Non-perturbative QCD: confinement, hadron structure, precision lattice with controlled uncertainties.

## Reading ladder

**(a) Entry texts and free lecture notes.** Griffiths *Introduction to Elementary Particles*; Thomson *Modern Particle Physics*; Schwartz *QFT and the Standard Model*; Tong's QFT and Gauge Theory notes (damtp.cam.ac.uk/user/tong); Peskin & Schroeder; PDG Review of Particle Physics reviews (pdg.lbl.gov); CERN Summer Student lectures; TASI lecture notes on arXiv (not searched, from memory).

**(b) Recent reviews.** arXiv:2505.21476 (Muon g-2 Theory Initiative white paper 2025); arXiv:2512.21445 (Turyshev, "Fundamental Physics in 2025", broad); arXiv:2601.08101 (lepton magnetic moments); arXiv:2504.10607 (searching for the QCD axion); arXiv:2503.23695 / 2504.21417 (muon collider); arXiv:1910.00012 (Higgs potential at colliders, older but standard); PDG 2026 reviews at https://pdg.lbl.gov (W mass etc.). I did not verify content for 2601.08101 or 2504.10607 beyond titles.

**(c) Landmark papers (from memory, not search-verified).** Weinberg 1967 and Glashow-Salam; Higgs/Englert-Brout 1964; ATLAS and CMS Higgs discovery 2012; Super-Kamiokande 1998 and SNO 2001 oscillation evidence; Cabibbo, Kobayashi-Maskawa; Peccei-Quinn 1977; Buchmüller-Rączka-Wyler / Grzadkowski et al. SMEFT basis 2010; Muon g-2 Fermilab and Brookhaven results.

**(d) Where current work appears.** arXiv hep-ex, hep-ph, hep-th, hep-lat, astro-ph.CO; collaborations ATLAS, CMS, LHCb, Belle II, JUNO, KATRIN, LZ, XENONnT, PandaX, DUNE; conferences ICHEP, Lepton-Photon, Moriond, Neutrino, TAUP, Lattice, EPS-HEP; HEPData; INSPIRE.

**(e) Open data and tools.** ATLAS Open Data (https://opendata.atlas.cern/, verified: notebooks and Python package, laptop suitability not stated); CMS Open Data portal and HEPData (from memory); MadGraph5_aMC@NLO, Pythia, Delphes, Rivet, pyhf, uproot/coffea, FlavIO/smelli, SModelS, CosmoMC/CLASS (from memory, not search-verified).

## First reproductions

1. ATLAS Open Data: reproduce an H→γγ or H→ZZ→4ℓ invariant-mass peak with the published notebooks; about 1–2 days (check ATLAS notebooks for laptop-sized samples).
2. Fit a Breit-Wigner Z-peak and extract mass/width from open dimuon data (CMS/ATLAS open data); half a day.
3. Reproduce the Z-pole electroweak prediction of m_W from tree-level relations plus Δr corrections, compare with 80.3625 GeV (PDG 2026); a few days.
4. Neutrino oscillation toy: two-flavour and three-flavour vacuum survival probability at the JUNO baseline (~52.5 km) with Δm² values above; reproduce the oscillation spectrum shape, 1 day.
5. Compute the one-loop QED contribution α/2π to a_μ, then compare with the experimental–SM difference in the Theory Initiative table; 1 day.
6. Recompute a limit with pyhf from a HEPData-published likelihood (from memory, tool availability not searched); a few days.

## Bridging topics

- Non-abelian gauge theory, Yang-Mills and the full SM Lagrangian
- Spontaneous symmetry breaking and the Higgs mechanism, with gauge boson masses
- Loop calculations, dimensional regularisation, Feynman diagrams beyond tree level
- Renormalisation group running, anomalous dimensions, and effective field theory
- SMEFT, Wilson coefficients and operator bases
- Parton distribution functions, factorisation and QCD jets
- Detector basics: tracking, calorimetry, triggers, luminosity
- Statistics: likelihood, profile likelihood, CLs, look-elsewhere effect, Asimov data
- CKM matrix, unitarity triangle and CP violation, meson mixing
- Neutrino oscillations in matter (MSW), PMNS, Majorana mass terms, seesaw
- Lattice QCD concepts: Euclidean path integral, continuum extrapolation, systematic errors
- Dispersion relations and optical theorem (HVP data-driven)
- Anomalies, strong CP, axion physics
- Cosmology basics: thermal freeze-out, relic abundance, BBN and CMB constraints on neutrinos
- Direct detection: nuclear recoils, form factors, neutrino fog
- Monte Carlo event generators and detector simulation
