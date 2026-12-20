# Condensed matter (hard) — frontier snapshot, 20 Dec 2026

Method note: ~24 web searches plus page fetches. The search budget ran out before the last three planned checks (second source for the Dec 2026 La-Sc-H Nature papers; chiral superconductivity in rhombohedral graphene; a news round-up). Items marked `verified_by_search: false` come from memory only and need checking. Fetched pages were sometimes cached copies; dates are those the pages gave.

## State of the field (as of Dec 2026)

**Cuprates.** The phenomenology is settled: d-wave pairing, a pseudogap, strange-metal transport, and charge/spin stripe tendencies. The ambient-pressure Tc record is still a cuprate, quoted as 151 K in a 2026 nickelate review. The theory question — does the simple doped 2D Hubbard model (with t′) superconduct, or does it favour stripes — is still contested, since DMRG, QMC and embedding methods are very close in energy. Transformer neural quantum states (2025) report a half-filled stripe ground state with next-nearest hopping. Other work argues long-range Coulomb interaction and 3D/layer effects matter, e.g. for why multilayer cuprates have higher Tc. No consensus microscopic pairing glue beyond "spin fluctuations plausibly dominate".

**Nickelates.** Bulk La3Ni2O7 superconducts near 80 K under roughly 14 GPa or more (2023; memory, unverified here), and the early debate on filamentary versus bulk superconductivity eased once cleaner samples arrived. The big change is ambient-pressure superconductivity in compressively strained (La,Pr)3Ni2O7 films on SrLaAlO4: onset near 40 K in 2024–25, about 50 K with improved growth, and a 63 K onset for (La,Pr)3Ni2O7 grown by a gigantic-oxidative-atomic-layer-epitaxy (GAE) method, as reported in an April 2026 review. Zero-resistance temperatures sit lower than onsets. ARPES papers disagree on the Fermi-surface topology, and pairing symmetry (s± versus d-wave, role of the dz² orbital) is open. The goal is a nickelate above 77 K at ambient pressure.

**Hydrides.** LaH10 (about 250–260 K at about 170–190 GPa) and H3S (about 200 K) set the earlier benchmarks. In 2025 the Jilin group reported La-Sc-H (LaSc2H24) with onset Tc 271–298 K at roughly 195–266 GPa. A 17 Dec 2026 news item says three Nature papers (two Chinese labs, one German) appeared on 16 Dec 2026, with resistance onsets near 270 K and zero resistance at 236–262 K. I could confirm this from only one secondary source. Magnetic (Meissner) evidence remains the weak point in the whole field, and the pressures are far too high for application. Theory supports conventional electron-phonon pairing, so the effort now goes to lowering the pressure.

**Retractions and LK-99.** The 2023 Nature lutetium-hydrogen-nitrogen paper was retracted on 7 Nov 2023, with most coauthors asking for it and a later university misconduct finding against Dias. LK-99 (Cu-doped lead apatite) was not reproduced as a superconductor; the apparent signals were traced to Cu2S impurities and ferromagnetism (memory, not re-verified). The lesson is methodological: demand zero resistance, diamagnetism and reproducibility.

**Moiré and 2D materials.** Twisted bilayer graphene has correlated insulators and superconductivity near 1.1°. Kinetic-inductance measurements (2025) probe superfluid stiffness and point to a quantum-geometric contribution. Pairing symmetry is still contested (chiral versus nematic, electron versus phonon mechanisms), and 2026 theory tries to unify them. For fractional quantum anomalous Hall (FQAH) states and fractional Chern insulators, zero-field fractional states are established in twisted MoTe2 and in rhombohedral multilayer graphene on hBN, as an Annual Reviews article summarises. DMRG now reproduces FQAH in lattice models of tMoTe2, with anyon "halos". Whether any state is non-Abelian (higher Chern bands, even-denominator states) is the central open question. Superconductivity next to quantum anomalous Hall (QAH) states in rhombohedral graphene is another focus.

**Topological phases and altermagnets.** Topological band theory is now data-driven (symmetry-indicator databases), and the frontier has moved to interacting and fractional topology and quantum geometry. Altermagnets have zero net magnetisation but momentum-dependent spin splitting set by spin-group symmetry. A Feb 2026 ARPES review treats MnTe and CrSb (g-wave) as established, layered d-wave candidates (KV2Se2O family) as emerging, and RuO2 as debated. Current work covers spin currents, anomalous Hall responses, domain control, and 2D and heterostructure versions.

**Kagome metals and spin liquids.** In AV3Sb5 the charge density wave, nematicity and superconductivity are well documented. Whether the CDW breaks time-reversal symmetry (loop currents) is still disputed between probes. For quantum spin liquids, no material has an unambiguous identification. α-RuCl3 shows half-integer thermal Hall in some labs, while other groups and geometry-based tests contest it, and a 2025 ultraclean-sample paper claims Majorana-like bulk excitations. Herbertsmithite-type kagome magnets and triangular-lattice Heisenberg models are tested with neural quantum states (a 2026 paper reports magnetisation 0.148(1) on a 42×42 triangular cluster).

**Strange metals and criticality.** Linear-in-T resistivity with a scattering rate near the Planckian bound appears in cuprates, heavy fermions, moiré and nickelate systems. Candidate theories are SYK-type or random-coupling models, quantum-critical-metal field theories, and disorder-driven pictures, with shot-noise and optical-conductivity tests. There is no accepted universal mechanism. The gap between solvable models and real materials is the main obstacle.

**Non-equilibrium and Floquet.** Light-induced superconducting-like states in K3C60 and cuprates are reported through terahertz probes. A March 2026 first-principles Migdal–Eliashberg study reproduces pump-probe data for Pb and LaH10 and predicts photo-induced superconductivity in K3C60 and CaC6. Controversy remains about whether the effect is true superconductivity or something else, and about heating. Floquet engineering is clearer in cold atoms and photonic platforms than in solids.

**Quantum simulation of Hubbard models.** Fermionic quantum gas microscopes now reach low enough temperatures to probe pseudogap physics. A Harvard 2025 preprint reports a compressibility maximum at strong coupling (U/t ≥ 4.67), with spectral-weight loss near the antinodes consistent with a pseudogap. Open targets are d-wave superconductivity in the doped Hubbard model, the effect of next-nearest hopping, and dynamics. Programmable analogue and digital simulators on other platforms are growing.

**Non-Abelian anyons and Majorana claims.** Microsoft's 2025 "topological qubit" claims were met with scepticism. In June 2026 a Nature "Matters Arising" by Henry Legg criticised the topological gap protocol, with a published Microsoft reply, and news reports say Microsoft unveiled a "Majorana 2" chip the same month. Critics such as Sergey Frolov call the claim unproven; Microsoft stands by it. I could not verify any Majorana 2 performance figures against primary papers. Independent progress comes from minimal Kitaev chains in quantum dots (Delft) and from fractional quantum Hall platforms in graphene. Braiding of non-Abelian anyons has not been demonstrated beyond dispute.

**Computational methods.** DFT remains the workhorse, but strong-correlation limits drive DFT+DMFT, GW and embedding. Universal machine-learned interatomic potentials (MACE-MP, and others) are replacing DFT for many dynamics tasks. A 2026 commentary argues chemistry may move away from DFT within a decade, and fine-tuning tutorials exist. Failures such as "local topology hallucinations" are being catalogued. DMRG/tensor networks are the standard for 1D and narrow 2D strips (e.g. FQAH models), and quantum Monte Carlo is limited by the sign problem. Neural quantum states (transformers, spatial attention) now compete with DMRG on frustrated and Hubbard models, with the sign-structure and optimisation questions open.

## Register entries

```yaml
- key: cm_nickelate_film_tc_onset_record
  claim: Ambient-pressure (La,Pr)3Ni2O7 films grown by the GAE method reached a reported onset Tc of 63 K, the film record at the time of an April 2026 review. Zero-resistance values are lower.
  as_of: 2026-04-22
  source: "Superconductivity in Ruddlesden-Popper nickelates: a review of recent progress, focusing on thin films (Zhang, Lin, Maier, Dagotto)"
  url: https://arxiv.org/html/2604.18385v2
  volatility: fast
  verified_by_search: true
- key: cm_nickelate_film_discovery
  claim: Ambient-pressure superconductivity with onset above 40 K was reported in (La,Pr)3Ni2O7 films on compressive substrates (Nature 2025).
  as_of: 2025-01-01
  source: "Ambient-pressure superconductivity onset above 40 K in (La,Pr)3Ni2O7 films"
  url: https://www.nature.com/nature-index/article/10.1038/s41586-025-08755-z
  volatility: medium
  verified_by_search: true
- key: cm_nickelate_film_strain_dependence
  claim: Tc in La3Ni2O7 films depends strongly on strain; on a less-compressive LAO substrate it falls to about 10 K, versus about 40-50 K on SrLaAlO4.
  as_of: 2026-04-22
  source: "Superconductivity in Ruddlesden-Popper nickelates (review)"
  url: https://arxiv.org/html/2604.18385v2
  volatility: medium
  verified_by_search: true
- key: cm_nickelate_arpes_disagreement
  claim: ARPES studies of the nickelate films disagree on Fermi-surface topology, and pairing symmetry is unresolved.
  as_of: 2026-06-03
  source: "Progress of ambient-pressure superconductivity in bilayer nickelate thin films (Qiu, Yao)"
  url: https://arxiv.org/abs/2603.11235
  volatility: fast
  verified_by_search: true
- key: cm_la3ni2o7_bulk_pressure_tc
  claim: Bulk La3Ni2O7 was reported in 2023 to superconduct near 80 K above about 14 GPa (Sun et al., Nature 2023). Figures are from memory.
  as_of: 2023-07-01
  source: "Signatures of superconductivity near 80 K in a nickelate under high pressure"
  url: https://arxiv.org/abs/2305.09586
  volatility: medium
  verified_by_search: false
- key: cm_lasch_hydride_claim
  claim: A Jilin-led preprint reported La-Sc-H (hexagonal LaSc2H24) with onset Tc 271-298 K at 195-266 GPa, with zero resistance and field suppression.
  as_of: 2025-09-29
  source: "Room-Temperature Superconductivity at 298 K in Ternary La-Sc-H System at High-pressure Conditions"
  url: https://arxiv.org/abs/2510.01273v1
  volatility: fast
  verified_by_search: true
- key: cm_lasch_hydride_nature_dec2026
  claim: Per a single secondary news item, three Nature papers (16 Dec 2026) from separate labs report La-Sc-H superconductivity, with resistance onsets near 270 K and zero resistance at about 236-262 K at roughly 190-270 GPa. Primary papers not checked.
  as_of: 2026-12-17
  source: "Superconductor near zero Celsius, lanthanum scandium hydride, Nature (news article)"
  url: https://www.martincid.com/science/superconductor-near-zero-celsius-lanthanum-scandium-hydride-nature/
  volatility: fast
  verified_by_search: true
- key: cm_lasch_hydride_caveats
  claim: As of Nov 2025 the isotope effect, critical current and direct Meissner signal for La-Sc-H had not been shown, and the structure data were called not comprehensive.
  as_of: 2025-11-07
  source: "Ternary hydride shows signs of room-temperature superconductivity at high pressures (Physics World)"
  url: https://physicsworld.com/a/ternary-hydride-shows-signs-of-room-temperature-superconductivity-at-high-pressures/
  volatility: fast
  verified_by_search: true
- key: cm_lah10_record_pre_lasch
  claim: LaH10 reached about 260 K near 188 GPa, per the intro of a 2026 theory paper; this was the prior benchmark.
  as_of: 2026-01-04
  source: "Isotropic Superconductivity in Room-temperature Superconductor LaSc2H24"
  url: https://arxiv.org/html/2601.01398v1
  volatility: medium
  verified_by_search: true
- key: cm_dias_lunh_retraction
  claim: Nature retracted the claimed room-temperature Lu-H-N superconductor paper on 7 Nov 2023, at the request of most coauthors, and a later Rochester investigation found misconduct.
  as_of: 2023-11-07
  source: "A controversial room-temperature superconductor result has now been retracted (Science News)"
  url: https://www.sciencenews.org/article/room-temperature-superconductor-retracted-ranga-dias
  volatility: slow
  verified_by_search: true
- key: cm_lk99_status
  claim: LK-99 was not confirmed as a superconductor; Cu2S impurities explain the resistivity drop. Search only found news about Nature retracting a different paper, so the LK-99 detail is from memory.
  as_of: 2023-11-09
  source: "Nature Retracts Controversial Room Temperature Superconductor Paper (But Not LK-99)"
  url: https://www.tomshardware.com/tech-industry/superconductors/nature-retracts-controversial-room-temperature-superconductor-paper-but-not-lk-99
  volatility: slow
  verified_by_search: false
- key: cm_ambient_tc_records
  claim: A 2026 review cites 151 K (cuprates) and 55 K (iron-based) as ambient-pressure Tc records. A Nd-based infinite-layer nickelate film reached 74.2 K only at 91.5 GPa.
  as_of: 2026-04-22
  source: "Superconductivity in Ruddlesden-Popper nickelates (review)"
  url: https://arxiv.org/html/2604.18385v2
  volatility: medium
  verified_by_search: true
- key: cm_tbg_kinetic_inductance
  claim: Kinetic-inductance measurements on magic-angle twisted bilayer graphene (Nature 2025) show a superfluid stiffness that exceeds conventional expectations and points to quantum-geometric contributions.
  as_of: 2025-01-01
  source: "Kinetic Inductance, Quantum Geometry, and Superconductivity in Magic-Angle Twisted Bilayer Graphene"
  url: https://arxiv.org/html/2406.13740v2
  volatility: medium
  verified_by_search: true
- key: cm_tbg_pairing_unification_2026
  claim: A March 2026 theory paper argues that chiral and nematic superconducting states in twisted bilayer graphene can be described in one framework, with nematic usually favoured. Pairing symmetry has no experimental consensus.
  as_of: 2026-03-09
  source: "Unifying description of competing chiral and nematic superconducting states in twisted bilayer graphene"
  url: https://arxiv.org/html/2603.06550v1
  volatility: fast
  verified_by_search: true
- key: cm_fqah_review
  claim: An Annual Review of Condensed Matter Physics article covers FQAH in twisted MoTe2 and rhombohedral multilayer graphene, with composite Fermi liquids, and notes possible routes to non-Abelian states.
  as_of: 2026-01-01
  source: "Fractional Quantum Anomalous Hall Effect (Annu. Rev. Condens. Matter Phys.)"
  url: https://www.osti.gov/biblio/3021157
  volatility: medium
  verified_by_search: true
- key: cm_fqah_dmrg_tmote2
  claim: Large-scale DMRG on a minimal two-band model of twisted MoTe2 at filling -2/3 finds FQAH ground states, fractionally charged anyons with density halos, and charge-ordered states next to it.
  as_of: 2025-12-30
  source: "Fractional quantum anomalous Hall and anyon density-wave halo in a minimal interacting lattice model of twisted bilayer MoTe2"
  url: https://arxiv.org/pdf/2512.23608v1
  volatility: fast
  verified_by_search: true
- key: cm_rhombohedral_qah_review
  claim: A review covers QAH in rhombohedral multilayer graphene/hBN, from trilayer Chern insulators to fully quantised states in thicker systems, and the anomalous Hall crystal.
  as_of: 2026-02-01
  source: "Quantum Anomalous Hall Effect in Rhombohedral Multilayer Graphene/hBN Moire Superlattices"
  url: https://arxiv.org/pdf/2602.12737.pdf
  volatility: medium
  verified_by_search: true
- key: cm_altermagnet_candidates
  claim: A Feb 2026 ARPES review lists MnTe and CrSb (g-wave), layered d-wave KV2Se2O and Rb1-dV2Te2O, and debated RuO2 as altermagnet candidates.
  as_of: 2026-02-14
  source: "Altermagnetism, ARPES, symmetry, non-relativistic band splitting"
  url: https://arxiv.org/abs/2602.13590
  volatility: fast
  verified_by_search: true
- key: cm_kagome_review
  claim: Review of AV3Sb5 kagome superconductors covers CDW, nematicity, pair density wave, and the question of time-reversal symmetry breaking in the CDW state.
  as_of: 2025-02-21
  source: "AV3Sb5 kagome superconductors: a review with transport measurements"
  url: https://arxiv.org/html/2502.13608v2
  volatility: medium
  verified_by_search: true
- key: cm_rucl3_majorana_bulk_claim
  claim: A 2025 preprint claims quantitative evidence of Majorana dispersions in ultraclean alpha-RuCl3. Thermal-Hall quantisation in this material remains contested. I did not read the paper.
  as_of: 2025-05-01
  source: "Bulk excitations in ultraclean alpha-RuCl3: Quantitative evidence for Majorana dispersions in a Kitaev quantum spin liquid"
  url: https://arxiv.org/pdf/2505.00971
  volatility: fast
  verified_by_search: false
- key: cm_hubbard_pseudogap_sim
  claim: A Harvard cold-atom Fermi-Hubbard simulator reports a compressibility maximum at U/t >= 4.67 and spectral-weight loss in the B1 channel, read as a pseudogap, plus a two-magnon peak near omega/t about 1.27.
  as_of: 2025-09-01
  source: "Pseudogap in a Fermi-Hubbard quantum simulator"
  url: https://arxiv.org/html/2509.18075v1
  volatility: fast
  verified_by_search: true
- key: cm_nqs_hubbard_stripes
  claim: Transformer neural quantum states report a half-filled stripe ground state for the 2D Hubbard model with next-nearest-neighbour hopping.
  as_of: 2025-07-10
  source: "Solving the Hubbard model with Neural Quantum States"
  url: https://arxiv.org/abs/2507.02644v2
  volatility: fast
  verified_by_search: true
- key: cm_nqs_triangular_heisenberg
  claim: Spatial-attention neural quantum states reach 42x42 triangular Heisenberg clusters and give a thermodynamic-limit magnetisation of 0.148(1), about 30% of the classical value.
  as_of: 2026-02-02
  source: "Approaching the Thermodynamic Limit with Neural-Network Quantum States"
  url: https://arxiv.org/html/2602.02665v1
  volatility: fast
  verified_by_search: true
- key: cm_mlip_vs_dft
  claim: A 2026 perspective argues foundation machine-learned potentials could displace DFT as the default energy engine in computational chemistry within about a decade. This is an opinion, not a measured result.
  as_of: 2026-04-01
  source: "A New Paradigm for Computational Chemistry"
  url: https://arxiv.org/abs/2604.01360
  volatility: fast
  verified_by_search: true
- key: cm_mlip_failure_modes
  claim: A paper titled "Local topology hallucinations in universal machine-learned interatomic potentials" shows up in search (arXiv number as listed), which signals that failure modes are being studied. I did not read it.
  as_of: 2026-11-01
  source: "Local topology hallucinations in universal machine-learned interatomic potentials"
  url: https://arxiv.org/pdf/2611.21489
  volatility: fast
  verified_by_search: false
- key: cm_floquet_light_sc_theory
  claim: A March 2026 first-principles Migdal-Eliashberg study reproduces pump-probe data for Pb and LaH10 and predicts photo-induced superconductivity in K3C60 and CaC6.
  as_of: 2026-03-20
  source: "Ultrafast dynamics and light-induced superconductivity from first principles"
  url: https://arxiv.org/html/2603.18182v1
  volatility: fast
  verified_by_search: true
- key: cm_microsoft_majorana_legg
  claim: In June 2026 Nature published a Matters Arising by Henry Legg disputing Microsoft's topological gap protocol and a Microsoft reply; Microsoft stands by its results, and critics say no topological qubit is shown.
  as_of: 2026-06-25
  source: "Top quantum computer expert claims Microsoft's topological qubit doesn't hold up (Scientific American)"
  url: https://www.scientificamerican.com/article/top-quantum-computer-expert-claims-microsofts-topological-qubit-doesnt-hold-up/
  volatility: fast
  verified_by_search: true
- key: cm_microsoft_majorana2_roadmap
  claim: News reports say Microsoft announced a "Majorana 2" chip in June 2026 and a scalable machine by 2029. The 1,000-fold reliability figure comes only from one trade-press article, and I found no primary paper.
  as_of: 2026-06-25
  source: "Researchers cast new doubt on Microsoft's quantum computing advance (Computerworld)"
  url: https://www.computerworld.com/article/4189622/researchers-cast-new-doubt-on-microsofts-quantum-computing-advance-2.html
  volatility: fast
  verified_by_search: true
- key: cm_kitaev_chain_quantum_dots
  claim: Delft groups have engineered minimal Kitaev chains in quantum dots, including in 2D electron gases and with single-shot parity readout. These show Majorana-like sweet spots but not topological protection.
  as_of: 2025-01-01
  source: "Engineering the Kitaev chain (TU Delft repository)"
  url: https://repository.tudelft.nl/record/uuid:f85b1055-fe65-4924-9a42-b342f4435fd8
  volatility: fast
  verified_by_search: false
```

## Durable open problems

- What pairing mechanism and symmetry give high-Tc superconductivity in cuprates, and does the pure Hubbard model contain it?
- Is there a general bound or design rule for ambient-pressure Tc (phonon-mediated versus electronic)?
- Can metastable or strained materials keep hydride-like Tc at low pressure?
- What is the universal theory (if any) of strange metals and Planckian transport?
- How does quantum geometry set superfluid stiffness and pairing in flat bands?
- Are there non-Abelian fractional states in moiré or graphene Chern bands, and can they be braided?
- Can topological protection be demonstrated and used for a qubit, with a clean experimental criterion?
- What is the true ground state of frustrated magnets (triangular, kagome, J1–J2), and is there an unambiguous quantum spin liquid material?
- How does an interacting system thermalise or form lasting nonequilibrium phases under drive?
- Can we do reliable strongly correlated electronic structure for real materials, beyond model Hamiltonians?
- How do disorder, electron-phonon coupling and correlations compete in 2D materials?
- Which diagnostics reliably separate superconductivity from artefacts (filaments, impurities, background subtraction)?
- Can quantum simulators reach the temperatures needed to settle Hubbard-model phase diagrams?
- Do machine-learned potentials and neural wavefunctions have controllable errors outside their training data?

## Reading ladder

**(a) Entry texts and free notes.** Kittel, *Intro to Solid State Physics*; Ashcroft–Mermin; Altland–Simons, *Condensed Matter Field Theory*; Coleman, *Introduction to Many-Body Physics*; Bernevig–Hughes, *Topological Insulators and Superconductors*; Girvin–Yang, *Modern Condensed Matter Physics*; Tong's free lecture notes on the quantum Hall effect (damtp.cam.ac.uk/user/tong); Vishwanath/Senthil and Sachdev lecture notes (Sachdev, *Quantum Phases of Matter*); Scalapino and Schollwöck's DMRG review (arXiv:1008.3477). I did not search for these; URLs are not verified.

**(b) Recent reviews.**
- Nickelate films: arXiv:2604.18385 (Zhang, Lin, Maier, Dagotto); arXiv:2603.11235 (Qiu, Yao).
- FQAH: Annual Review of Condensed Matter Physics, https://www.osti.gov/biblio/3021157
- Rhombohedral graphene QAH: arXiv:2602.12737.
- Altermagnet ARPES: arXiv:2602.13590.
- Kagome AV3Sb5: arXiv:2502.13608.
- Strange metals: "Stranger than Metals" arXiv:2205.12979; "Planckian Dissipation in Metals" arXiv:2107.07802.
- Kitaev spin liquids: arXiv:2501.05608.
- Fine-tuning universal MLIPs: arXiv:2506.21935.

**(c) Landmark papers.** From memory (not search-verified): Bednorz–Müller 1986; Cao et al. 2018 (magic-angle graphene, Nature 556); Kitaev 2006 (anyons in exactly solved models, arXiv:cond-mat/0506438); Kane–Mele 2005; Haldane 1988 model; Drozdov et al. 2015 (H3S); Sun et al. 2023 (La3Ni2O7); Cai et al. / Park et al. 2023 (FQAH in tMoTe2); Šmejkal et al. 2022 (altermagnetism, PRX); Carleo–Troyer 2017 (neural quantum states); Anderson 1987 RVB. Also read the Nature 2025 nickelate film paper cited above and the 2026 Nature La-Sc-H papers.

**(d) Where current work appears.** arXiv: cond-mat.supr-con, cond-mat.str-el, cond-mat.mes-hall, cond-mat.mtrl-sci, cond-mat.quant-gas, quant-ph. Journals: PRL, PRX, PRB, Nature, Science, Nature Physics, Annual Review of CMP, Reviews of Modern Physics. Meetings: APS March Meeting (the archive for 2026 appeared in search), the Spectroscopies in Novel Superconductors (SNS), M2S, and the Strongly Correlated Electron Systems (SCES) series.

**(e) Laptop tools.** Kwant (https://kwant-project.org/doc/latest/tutorial/), PythTB (https://pythtb.readthedocs.io), Quantum ESPRESSO, TeNPy, ITensor, NetKet, Materials Project (API), pymatgen, ASE, MACE (pretrained universal potentials), QuSpin, Wannier90, DMRjulia. Only Kwant and PythTB docs were confirmed by search; the others are from memory.

## First reproductions

1. **Haldane/Kane–Mele Chern number and edge states** (PythTB or Kwant; hours). Compute Berry curvature and edge spectrum, then compare with the standard figure.
2. **Bistritzer–MacDonald flat bands in twisted bilayer graphene** (NumPy continuum model; a day). Reproduce the magic angle near 1.1° and the Fermi velocity going to zero.
3. **1D Heisenberg or Hubbard chain with DMRG** (TeNPy/ITensor; a day). Reproduce the entanglement entropy scaling with central charge c=1 and the spin gap of the Haldane chain.
4. **Exact diagonalisation of a small FCI at ν=1/3** (QuSpin or custom, 12–16 sites; days). Show the three-fold ground-state degeneracy and charge pumping.
5. **Hubbard model with neural quantum states on a 4x4 lattice** (NetKet; a day). Compare energies with exact diagonalisation.
6. **Electron-phonon Tc estimate for a hydride** (Quantum ESPRESSO plus the Allen–Dynes formula; a week, a workstation helps). Compare with H3S at moderate pressure.
7. **MLIP versus DFT** (MACE-MP via ASE; a day). Compare phonons or lattice constants for a Materials Project structure with a small DFT calculation.

## Bridging topics

- Green's functions, self-energy and spectral function (ARPES connection)
- Diagrammatic perturbation theory, Matsubara frequencies and analytic continuation
- Fermi-liquid theory and its breakdown (non-Fermi liquids)
- Eliashberg theory and Migdal's theorem beyond BCS mean field
- Hubbard and t-J models, Mott physics, and the Gutzwiller/slave-boson mean fields
- DMFT and its extensions
- Hartree–Fock and the Chern band in strongly interacting limits
- Wannier functions, tight-binding downfolding and symmetry indicators
- Topological classification (tenfold way), Chern/Z2 invariants, and spin groups (for altermagnets)
- Quantum geometry (quantum metric, Berry curvature) and its link to flat-band transport
- Fractional quantum Hall: Laughlin wavefunctions, composite fermions, Chern–Simons, anyon statistics, non-Abelian states
- Topological order, entanglement entropy and tensor network descriptions
- Lattice gauge theories and parton constructions for spin liquids
- Quantum critical points, Hertz–Millis and large-N methods
- Kubo formulas, transport, thermal Hall response and optical conductivity
- Moiré continuum models and Wigner–Seitz/band folding
- Tensor-network and variational Monte Carlo basics, sign problem
- DFT, Kohn–Sham limitations, GW and the idea of a machine-learned potential
- Experimental probes: ARPES, STM, neutron scattering, transport in a dilution fridge, RIXS, pump-probe THz
