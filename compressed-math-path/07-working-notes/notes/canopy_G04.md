# Canopy batch G04: D-AT, D-KT, D-CT (as of 2026-12)

Files: 9 field rungs (R-AT-01..03, R-KT-01..03, R-CT-01..03) in 04-units/rungs/; 3 destinations in 04-units/destinations/. All pass tools/validate_canopy.py (0 errors).

## (a) Trunk gaps
- R-KT-01 uses T05.07 (modules) and assumes K_0 of projectives; trunk T05.07 teaches modules, not projectives in depth (T07.11 covers projective resolutions). Fine, but "projective module" and Picard group of a Dedekind domain (T10.05) must be present.
- R-KT-02 needs Galois cohomology of fields (S13 recommended, optional). Trunk covers only H^1/Hilbert 90 (T05.08, T10.06) and low-degree group cohomology (T07.11, L2). The rung treats S13 as optional; a builder may need a short recap box.
- R-KT-03 needs Hochschild homology of algebras; trunk T07.11 has Tor/Ext but not HH. Introduced in beat 1.
- R-CT-02 uses cobordism categories lightly; no trunk gap.
- R-AT-03 needs transversality and Thom classes (T08.02, S06): fine.

## (b) Skeleton issues
- Skeleton lists five field-rung topics per destination; with three rungs each I dropped: D-AT equivariant/motivic and rational/applied; D-KT operator K-theory, cyclic homology and NCG; D-CT categorical logic/type theory and condensed (reduced to beats in R-CT-03). Skeleton row for D-CT says "S12, S11, S02"; I added R-CT-01 before S12 (it requires only T05.13, T07.11, S02).
- S12 content ("operads and E_n-algebras", "presentable and stable infinity-categories") overlaps R-CT-03 beats 2 and 4; the S12 builder should keep S12 at definitions and R-CT-03 at straightening, Pr^L, topoi.
- D-AT skeleton includes S01 though S11 does not require it; kept as in skeleton.
- S11 requires S02 but S06 does not; ladders order accordingly.
- R-AT-02 is useful for D-KT readers (redshift, purity) but requires R-AT-01; not on KT ladder, mentioned in text.

## (c) Unverified
- Verified by opening arXiv API entries (2026-12-07): all arXiv ids cited in the destination files and rung sources. Abstracts read for 2412.10879, 2310.17459, 2207.09929, 2405.04329, 2408.00987, 2309.08463, 2112.14723, 2405.12169, 2605.03658, 2605.11731.
- Marked [from memory] or unchecked: journal details (HHR Annals 2016; Voevodsky Annals 2011; Haesemeyer-Weibel; Riehl-Verity book; Johnson-Yau Oxford), Madsen-Weiss and GMTW (not cited with ids), Devinatz-Hopkins-Smith / Hopkins-Smith journal data, Kervaire-Milnor bP formula (checked against 28 and 992 from memory), Leinster arXiv:math/9810017 and Selinger arXiv:0908.3347 (not opened), Kerodon, HoTT book, Lurie notes 252x, Krause-Nikolaus notes.
- Not done: 2025-2026 literature sweep (arXiv API returned 429 after the first calls), ICM 2026 program (fetch failed). F1 builders must cover.
- Open-problem lists are standard but not source-checked.
