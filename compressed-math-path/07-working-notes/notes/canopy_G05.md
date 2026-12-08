# Canopy batch G05: D-GT and D-GR

Written: 8 field rungs (R-GT-01..04, R-GR-01..04) and 2 destination files. validate_canopy: 0 errors, 0 warnings.

## (a) Trunk gaps
- Kirby calculus and handle decompositions are not in the trunk (T08.02 has Morse functions only); R-GT-03 teaches them.
- Seifert-van Kampen is in; Dehn-Nielsen and Teichmuller theory are not; R-GT-01 supplies them. Quadratic differentials need some Riemann surface theory (T10.09 helps).
- Morse homology and flow lines are assumed from T08.02; R-GT-04 recaps.
- Induced characters, Clifford theory and Mackey in R-GR-01 assume T05.10 covers only basic character theory.
- Profinite groups: T10.06 gives profinite Galois groups; R-GR-04 builds the general theory.
- Property (T) and Haar measure on non-compact groups (T06.08, T08.04) are assumed.

## (b) Possible errors in the canopy skeleton
- D-GT uses S07 (Fredholm theory and Dirac operators for gauge theory); the skeleton does not list D-GT among S07's users. I added S07 to D-GT's ladder.
- S11 lists D-GT as a user but D-GT's row does not list S11; I made it optional.
- S18 lists D-GR as a user; D-GR's row has it optional; kept optional.
- Skeleton topics for D-GT "hyperbolic 3-manifolds after geometrization" went to D-GR (R-GR-02, cubulation), and "contact topology" merged with Floer theories (R-GT-04); knots (R-GT-02), four-manifolds and gauge theory (R-GT-03), mapping class groups (R-GT-01).
- Skeleton topics for D-GR: finite groups, geometric group theory II, lattices, asymptotic/profinite all kept; mapping class groups moved to D-GT.
- R-GR-03 lists D-DS and R-GR-01 lists D-RT as destinations; adjust if undesired.

## (c) Claims not verified
- Bamler-Kleiner statements (only titles opened): arXiv:1712.06197, 1909.08710.
- Brittenham-Hermiller: Annals publication status.
- Whether Manolescu arXiv:2601.05425 is his ICM 2026 proceedings paper; his plenary status rests on the Simons Foundation announcement.
- Kaluba-Nowak-Ozawa for n=5 (from memory); KKN abstract not read.
- Alperin weight conjecture status, height zero conjecture at p=2.
- Unknot recognition in NP/co-NP (R-GT-02 beat 7 states only NP and Lackenby's polynomial bound; confirm).
- Platonov-Tavgen example; Nikolov-Segal; Eliashberg, Giroux, Kutluhan-Lee-Taubes, Colin-Ghiggini-Honda statements are from memory and flagged for opening at build time.
- Open-problem lists are from standard knowledge, not rechecked.
- arXiv search API rate-limited; some listed arXiv ids were verified only through search-result titles (Helfgott math/0509024).
