# Canopy notes, batch G01 (D-AG, D-AC)

Files: destinations D-AG-algebraic-geometry.md, D-AC-commutative-algebra.md; rungs R-AG-01..05, R-AC-01..04 (04-units/rungs). Validator: 0 errors; 3 word-count warnings (R-AC-03, R-AG-04, R-AG-05 run 1100 to 1200 words against target 900; trim at build time if wanted).

## (a) Trunk gaps
- Chow groups, Chern classes by Grothendieck's axioms and Hirzebruch-Riemann-Roch are not taught in the trunk (T10.12 is L2, T07.12 has only a first look at characteristic classes); R-AG-02 teaches them from scratch. S06 (topological characteristic classes) is not required by D-AG and need not be.
- Mixed Hodge structures, o-minimality: only mentioned at L1 in R-AG-05.
- Weyl algebra, D-modules and holonomicity are not in the trunk or in S16; R-AC-04 teaches them at L2 and is heavy for 22 hours.
- Perfectoid rings and tilting are not taught anywhere on the shared list for D-AC (D-NTA has R-NTA-03 as its own rung). R-AC-02 teaches them at L2 and relies on T10.02 only; this is tight. If R-NTA-03 is built, R-AC-02 could require it.
- Gröbner bases: S16 mentions them only as a "computational shadow"; R-AC-03 assumes working fluency and a computer algebra system (Macaulay2 or Singular), which no trunk unit installs.
- Unramified cohomology and Brauer groups (for the F2 candidate Schreieder) need S13, listed optional.

## (b) Problems in the canopy skeleton
- S08 requires S07, but D-AG's shared-rung list omits S07; the validator forces S07 into the ladder. I added it (22 h), which raises D-AG to about 320 hours. Alternative: drop the S07 requirement from S08 for a reader who accepts the Hodge theorem as a black box.
- S05 requires S04 and S01, so "S05 (light)" for D-AC is not light: the chain S01, S03, S04, S05 is about 90 hours. I made S05 optional for D-AC and wrote the rungs to need only S16 and S03.
- D-AG skeleton "optional: S14, S16": S14 requires S13, which is not in D-AG's shared list. I listed S13 also as optional.
- Skeleton field-rung topics for D-AG put "derived categories and Hodge theory" in one rung and "curves, surfaces and classification" together; curves are already covered in T10.09, S04, S05, so R-AG-01 is surfaces only. Birational geometry (R-AG-04) is placed after S08 and R-AG-01/02, not on the shared list.

## (c) Claims I could not verify
- Journal references not shown on the arXiv abstract pages are marked [from memory] in the files: BCHM (JAMS 2010), André (Publ. IHES 127), Eisenbud-Schreyer (JAMS 22 (2009), in rung sources), Ananyan-Hochster (JAMS), Birkar (Annals; the page said "to appear in Ann. of Math."), CDS (JAMS), LXZ (Annals). Erman-Sam-Snowden: journal inferred from DOI 10.1007/s00222-... (Inventiones).
- The refereed status of Katzarkov-Kontsevich-Pantev-Yu arXiv:2508.05105 (no journal reference on the page); I could not check independent confirmation.
- ICM 2026 algebraic geometry program and speakers (search returned only news pages; dates 23 to 30 July 2026, Philadelphia, taken from a Simons Foundation page title).
- Existence and details of Xu's K-stability book; status of Serre's positivity conjecture; Kodaira dimension of the moduli space of curves for the remaining genera; existence of stability conditions on all CY threefolds; symbolic-power containment counterexamples; names of recurring commutative algebra conferences; AMS Summer Institute timing.
- Textbook details in rung `sources` (Hartshorne Deformation Theory GTM 257, Sernesi Grundlehren 334, Brodmann-Sharp, Coutinho LMS 33, Hacon-Kovács Oberwolfach Seminars 41, Hochster's "Homological conjectures, old and new", Huybrechts's later cubic hypersurfaces book, Hotta-Takeuchi-Tanisaki) are from memory; builder must look up exact numbers.
- Mathematical statements flagged in the rung builder notes for checking: Kunz's proof route (R-AC-01 beat 1), Smith's tight closure equals plus closure for parameter ideals (beat 6), F-regularity deformation status, Hara-Yoshida scope, the P6 example in R-AC-03, Mayer-Vietoris computation in R-AC-04 P1.
- Caught during the work: a recalled arXiv id for McCullough-Peeva (1609.04957) was wrong (it is an unrelated physics paper); the verified citation is the JAMS 31 (2018) page. Other leads from frontier_leads.md that I did not verify and did not use: Bridgeland stability on CY3 beyond Fano threefolds, Dimitrov-Gao-Habegger, Gaitsgory-Raskin (not my fields).
