# Canopy notes, batch G06 (D-DG, D-SG, D-CV)

Files: 9 field rungs (R-DG-01..03, R-SG-01..03, R-CV-01..03) in 04-units/rungs/, 3 destinations in 04-units/destinations/. All pass tools/validate_canopy.py with no errors or warnings.

## (a) Trunk gaps
- R-DG-01 uses harmonic coordinates and Hessian comparison; the trunk (T08.07) has Jacobi fields and curvature but not Bochner on distance functions; S20 is assumed to cover Bochner and Bishop-Gromov. Needs confirming in S20 builder notes.
- R-CV-03 needs the Beurling transform's L^p bounds (Calderon-Zygmund). Quoted, not taught; S22 is optional.
- R-SG-01 uses Riemann-Roch for Cauchy-Riemann operators on a surface with boundary-free case only; relies on S07/S08 and T10.09-level Riemann-Roch. Index formula n*chi + 2c_1 must be proved or quoted in S07/S08.
- R-SG-02 uses Maslov and Conley-Zehnder indices; no shared rung teaches the Maslov index (S17 should; check).
- R-CV-03 requires T10.09 (Riemann-Roch on curves), which the trunk skeleton says unlocks "ladders CV": consistent.

## (b) Possible skeleton errors
- D-SG shared list (S17, S06, S08, S02, S35 light) omits S01 and S07, which S08 requires; the honest ladder is S01, S07, S06, S08, S17, S02 (280 h total, above the 200-300 norm only at the top). Consider adding S01, S07 to the D-SG row.
- D-CV row omits S01/S07 in the "Shared rungs" column only partly (lists S08, S01, S07): fine. S22 is listed light; kept optional.
- Field-rung topic lists have five items per destination; with three rungs assigned I merged: D-DG (comparison+convergence; Ricci flow; minimal surfaces+scalar curvature+GR-lite), special holonomy and Kahler-Einstein dropped to optional S08 and F1; D-SG (curves/GW; Floer+contact/quantitative; Fukaya+HMS); D-CV (SCV and d-bar; pluripotential+hyperbolicity; QC/Teichmuller/dynamics). Contact topology and ECH are only L1 inside R-SG-02.

## (c) Unverified frontier claims
- All arXiv ids cited in the destinations were opened via the arXiv API (title, authors, year); abstracts read for: 2103.01507, 2209.08599, 2209.11165, 2405.16513, 2001.01792, 2110.02925, 2308.02948, 1508.07542, 1604.00311, 1703.07560, 1311.3781, 1310.7169, 1808.10425, 1801.00656, 1305.3015, 1504.02986, 1506.07129.
- Only titles/authors read (descriptions from memory): D-DG items 1-9 (Marques-Neves, IMN, Song, CDS, LXZ, Bamler-Kleiner, Chodosh-Li, Chodosh-Mantoulidis, KS/GKS/DHRT, Foscolo-Haskins-Nordstrom); D-SG: Ganatra-Pardon-Shende, Sheridan, Gross-Siebert, AGI, Cieliebak-Mohnke, Pardon 1309.2370; D-CV: Siu, Demailly survey, Eskin-Mirzakhani 1302.3320, BBGZ, Darvas survey.
- Blocki's paper cited by DOI only (10.1007/s00222-012-0423-2), seen in a search result, not opened.
- Pardon's 2026 Fields Medal citation: one sentence from Stanford news page and the Simons Foundation announcement; full IMU citation not read.
- Not searched: Yau problem list, nearby Lagrangian conjecture, Hopf conjecture; items in "Where the field talks" marked [not opened].
- Textbook edition details (Petersen 3rd ed., McDuff-Salamon editions, Hormander 3rd ed., Milnor 3rd ed.) are from memory; builders must check. Hutchings "Quantitative embedded contact homology", J. Differential Geom. 88 (2011) is from memory.
- Several rung problems rely on formulas worth re-checking at build time: Berger-sphere limit S^2(1/2); Willmore/Clifford value 2*pi^2; ECH capacity formula for ellipsoids; Teichmuller distance factor 1/2 log K.
