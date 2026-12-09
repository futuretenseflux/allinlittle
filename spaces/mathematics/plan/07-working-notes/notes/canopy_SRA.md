# Canopy batch SRA: notes

Rungs written: S01, S02, S03, S04, S05, S16, S13, S14, S15, S09, S10, S36 (all in
`04-units/rungs/`). `tools/validate_canopy.py` on all twelve: 0 errors, 0 warnings.

## (a) Trunk gaps

1. **T10.12 is L2 throughout.** As instructed, S01 opens by raising sheaves (enough injectives,
   operations, flasque acyclicity, Leray's theorem) to L3, and S03 opens by raising schemes,
   fiber products, separated/proper and quasi-coherent sheaves to L3. This costs about 4 to 5 hours of
   each rung's hours. If readers struggle, T10.12 may be too dense for one trunk unit.
2. **Prerequisites added beyond the skeleton** (each is cited in "Reader arrives knowing" and was
   missing from the rung's dependency closure by `tools/path.py`):
   - S02 + T07.12 (Serre spectral sequence examples need fibrations and cohomology rings of spheres and $\mathbb{CP}^n$).
   - S16 + T10.08 (Hilbert polynomials, Bezout via Koszul).
   - S13 + T05.09 (finite fields, $\operatorname{Br}(\mathbb F_q)=0$).
   - S14 + T10.10 (elliptic curves, Hasse bound).
   - S09 + T09.04 (compact self-adjoint operators for Peter-Weyl).
   - S10 + T05.09 (finite fields for groups of Lie type).
   - S36 + T07.11 (Ext and the Euler form of a hereditary algebra; brings T05.13 for tensor categories).
   The skeleton lines for these rungs should be updated to match.
3. **Not in the trunk at all, supplied inside the rung:** the $\bar\partial$-Poincaré lemma
   (S01, one variable proved); Haar measure and Fourier analysis on locally compact abelian groups
   ($\mathbb Q_p$, $\mathbb A$), self-duality (S15, beat 1); fibrations, if T07.12 does not cover them
   (S02 treats the Serre spectral sequence as stated).
4. Flatness is only L1 in T10.04 and absent from T10.12's results; S04 uses it in defining smooth
   and étale before S05 treats it in full. Builders of S04 should give a short working definition.

## (b) Possible issues in the canopy skeleton

- S01 lists Verdier duality and proper base change; with S02 (derived categories) not a
  prerequisite of S01, Verdier duality can only be L1 there. Consider making S02 come before S01
  in ladders that use both (D-AG, D-RT, D-NTA), or moving Verdier duality to S14/S02.
- S05 requires S04 and S01 but not S02; the Leray spectral sequence is used there only as
  stated. Fine, but ladders should place S02 before S05 where possible.
- S15 requires S09 (compact groups) but its real need is representations of $GL_2(\mathbb R)$
  and of $p$-adic groups, neither in S09. S15 treats them at L1-L2; a D-NTA field rung on
  representations of $p$-adic groups is advisable.
- S14 lists "etale morphisms" as content, but S04 already defines them; S14 beat 1 only revisits
  their local structure.
- S36 is broad for 22 hours (quivers, AR theory, Hopf algebras, quantum groups, crystals, cluster
  algebras, tensor categories); the last three are L2 only. Consider splitting if D-RA or D-QA
  field rungs do not pick them up.

## (c) Claims not verified by an opened source

- All sources are standard books; written from memory `[from memory]` except
  Fomin-Williams-Zelevinsky, arXiv:1608.05735 (opened: "Introduction to Cluster Algebras.
  Chapters 1-3"). Edition years and series numbers should be checked by the builder; most
  uncertain: chapter numbers for Görtz-Wedhorn (ch. 11-13 in S04), Etingof et al.
  (Student Mathematical Library 59), Goldfeld-Hundley (Cambridge Studies 129), Mumford's
  Abelian Varieties section 5.
- Vakil's The Rising Sea is cited as lecture notes; a published edition may exist, not checked.
- S15: Newton-Thorne symmetric power functoriality for holomorphic modular forms dated 2021 from
  memory; the newform for $y^2=x^3-x$ given as $\eta(4z)^2\eta(8z)^2$ (level 32) from memory.
- S13/S14: the convention-dependent statements (reciprocity map normalization, geometric
  versus arithmetic Frobenius) are flagged in builder notes rather than fixed.
