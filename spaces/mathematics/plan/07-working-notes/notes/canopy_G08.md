# Canopy batch G08: D-FA, D-OA, D-SP

Files: 9 field rungs (R-FA-01..03, R-OA-01..03, R-SP-01..03) in 04-units/rungs/, 3 destinations in 04-units/destinations/. Validator: 0 errors, 0 warnings.

## (a) Trunk gaps
- R-OA-02 and R-OA-03 use ultraproducts, amenability and property (T) of groups; no trunk unit teaches these. They rely on S25 (amenability L1) and S19 (property (T) L2), which is why S19 is in D-OA's ladder.
- R-OA-03 needs Wigner's law and Gaussian moment (Wick) computations; I assumed T06.09 plus the rung teaching them. S28 also covers Wigner's law (L2) but is not a D-OA rung.
- R-SP-02 assumes the Birkhoff ergodic theorem (T09.10) and basic percolation-free probability; R-SP-03 assumes ergodicity of geodesic flow definitions (T09.10).
- R-FA-02 uses Brunn-Minkowski/Prekopa-Leindler, which the trunk skeleton does not list; taught inside the rung.
- R-FA-03 uses Bochner integrals and martingales in Banach spaces; T06.10 covers scalar martingales only.

## (b) Possible skeleton problems
- D-FA's shared list (S25, S26, S22 light, S29 light) is workable but S25 contributes only Gelfand theory to FA; S29 is needed (not light) for the local theory. I made S22 and S29 full ladder members.
- Field-rung topics: I dropped "topological vector spaces and distribution theory in depth" for FA (covered by T06.07/T09.02/S26) and merged FA's "function spaces and interpolation" and "operator theory and semigroups" and nonlinear FA into R-FA-03. For OA, "noncommutative geometry, KK-theory and quantum groups" has no rung (optional S06, S36 only); for SP, "scattering and resonances" is one beat of R-SP-03. Ladders total 220 (FA), 170 (OA), 175 (SP) hours, below the 200 to 300 range for OA and SP.
- S19 is "light" for D-OA in the skeleton; I made it a full ladder member because R-OA-02 needs property (T).

## (c) Claims not verified (opened sources only for those listed in the destination files)
- Journal data from memory: Marcus-Spielman-Srivastava (Annals 2015), Argyros-Haydon (Acta 2011), Avila (Acta 2015), Avila-Jitomirskaya (Annals 2009), almost-Mathieu Lyapunov formula normalization, Bourgain slicing early bound O(n^{1/4} log n), Ten Martini details beyond the abstract.
- Not opened: Belinschi-Capitaine paper id; Elliott-Gong-Lin-Niu; Castillejos et al.; Enflo/Read counterexamples; Gowers-Maurey; Li-Zhang 3D Bernoulli; Dyatlov-Jin-Nonnenmacher; Anantharaman-Nonnenmacher; the status of the Hilbert-space invariant subspace problem (a survey abstract was opened, not its conclusion) and of KLS.
- Several book citations (GSM numbers, LMS numbers) are from memory and should be checked at build time.
- The wording of Ding-Smart follow-ups in other dimensions comes only from search-result titles.
