# Canopy notes, batch G03 (D-RT, D-QA, D-RA)

Files written: rungs R-RT-01..03, R-QA-01..03, R-RA-01..03 in 04-units/rungs/; destinations D-RT, D-QA, D-RA in 04-units/destinations/. All validate with 0 errors and 0 warnings (validate_canopy.py).

## (a) Trunk gaps (things the rungs need that the trunk skeleton does not teach)
- Coxeter groups, the length function and Bruhat order are not taught (T08.05 has Weyl groups and root systems only). R-RT-01 beat 2 needs them; builder must add a short bridge or move it into S09.
- Hecke algebras of Coxeter groups appear nowhere in the trunk or in S09; R-RT-01 introduces them from scratch.
- Constructible sheaves, Deligne's extension and perverse sheaves are not in S01 or S02 (S01 mentions Verdier duality at L1 only). R-RT-02 teaches intersection cohomology at L2 from a weak base and may need an extra short section.
- D-modules are not in the skeleton at all; R-RT-02 beat 3 introduces them (L2).
- The Weil group, Weil-Deligne representations and smooth representations of p-adic groups are not in the trunk; S15 covers GL_2 only at L1-L2 and is optional for D-RT. R-RT-03 beat 5 is therefore stated at L1.
- Group cohomology in degree 3 (H^3(G, C^x) for associators of Vec_G^omega) is needed by R-QA-02 beat 1; T07.11 has group cohomology in low degrees only (L2), and S13 is not on the D-QA ladder.
- Affine Lie algebras / Kac-Moody algebras and loop groups are not in S09 (which stops at semisimple); R-QA-03 beat 1 and 3 and R-RT-03 beat 2 use them.
- Formal distributions and basic modular forms (eta, theta) are needed by R-QA-03 beat 2; T10.11 has modular forms but not eta products in the vertex-algebra setting.
- Galois cohomology (S13) is not on the D-RA ladder; R-RA-01 beat 4 states Br(k) = H^2(G_k, kbar^x) without proof.
- Proj, quasi-coherent sheaves and Serre's theorem are needed by R-RA-03 beat 2; T10.12 gives schemes but the full theory of coherent sheaves is in S03, which is only optional for D-RA.

## (b) Possible errors or tensions in the canopy skeleton
- S36 is overloaded for 22 hours (quivers, AR theory, Hopf algebras, U_q(sl_2), R-matrices, crystals, cluster algebras, tensor categories). R-RA-02 and R-QA-01 assume L2 of crystals, cluster algebras and tensor categories. The S36 writer must keep each at L2 or the three field rungs repeat or leave gaps.
- The skeleton lists four to five field-rung topics for each of my destinations; I wrote three each, as instructed. Left out: D-RT: representations of real and p-adic groups (compressed into R-RT-03), categorification and quiver varieties (S36, F1); D-QA: deformation quantization and integrable systems; D-RA: nonassociative algebras and noncommutative geometry were merged (nonassociative reduced to one L1 beat in R-RA-01).
- D-QA: S12 is listed as optional in the skeleton; R-QA-03 uses the cobordism hypothesis only at statement level, so optional is right.
- D-RA's skeleton shared rungs (S36, S02) leave out S16; the AS-regular and Calabi-Yau material benefits from it, so I made it optional.
- R-QA-01 lists destinations [D-QA, D-RT] because quantum groups and canonical bases are used on both sides; the canopy skeleton table does not say field rungs may be shared. If that is not allowed, change `destinations` to [D-QA].
- Hour totals: D-RT 240, D-QA 200, D-RA 176 (below the 200 to 300 target for D-RA; the field has a short on-ramp).

## (c) Frontier claims I could not verify
Verified by looking up arXiv records (title, authors, date, abstract, journal reference where the API gave one): all arXiv identifiers cited. Journal references not shown by arXiv are marked [from memory] in the files: Williamson JAMS 2017; Etingof-Nikshych-Ostrik Annals 2005; Bruillard-Ng-Rowell-Wang JAMS 2016; Gross-Hacking-Keel-Kontsevich JAMS 2018; Adachi-Iyama-Reiten Compositio 2014; Derksen-Weyman-Zelevinsky Selecta 2008; Lenagan-Smoktunowicz JAMS 2007; de Jong's period-index theorem for surfaces. Also from memory and unchecked: Riche-Williamson in Asterisque; Bezrukavnikov-Mirkovic Annals 2013 (not cited with journal). Marked [unverified]: seminar and conference lists, Bourbaki surveys, the unitary dual of real groups, status of Koethe's conjecture, the 1-categorical rank-finiteness for fusion categories, characteristic 2 and 3 simple Lie algebras, Jones unknot problem, moonshine generalizations.
- For the five geometric Langlands papers I read the abstract of I and the listing (titles, authors) of II to V only.
- arXiv searches sorted by date returned some 2026 entries (for example papers on classification of fusion categories and local Langlands); I did not open them and did not cite them. The arXiv API was rate limited for a few minutes during the work.
- Problem checks I did by hand: the S_4 Kazhdan-Lusztig polynomials (only 3412 and 4231 nontrivial), the Kac polynomial of the Kronecker quiver (q+1 in dimension vectors (1,1) and (2,2)), the Satake dimensions for SL_2. Problems were not run by computer.
