# Canopy notes, batch G10 (D-MP, D-AM)

Files: destinations D-MP, D-AM; field rungs R-MP-01 to R-MP-05, R-AM-01 to R-AM-05. All pass tools/validate_canopy.py with 0 errors and 0 warnings.

## (a) Trunk gaps
- R-MP-01 uses Hardy's inequality, Fekete's lemma and Fock space; T09.07 gives Sobolev inequalities but I did not see Hardy's inequality or subadditive limits in the trunk skeleton. Builders should include them inline.
- R-MP-03 needs Lorentzian geometry and Raychaudhuri's equation, taught inline (trunk has Riemannian geometry T08.07 only).
- R-MP-04 uses the Liouville-Arnold theorem and Poisson brackets: relies on T08.09 and T09.09; check that action-angle variables appear.
- R-AM-02 and R-AM-05 need branching processes and generating functions; check T06.11/T06.12 cover them (otherwise teach inline).
- R-AM-03 beat 5 uses random-matrix RIP bounds, which belong to S29 (listed only as optional for D-AM).
- R-AM-04 uses the div-curl lemma and ergodic theorem; T09.10 gives the latter.

## (b) Skeleton issues
- S24 requires S22, but the D-AM row of the skeleton lists S24 without S22. I added S22 to D-AM's ladder (adds 24 h).
- S24, S08 and S17 list D-MP in "used by", but D-MP's shared row omits them. I made them optional (S24 as background for R-MP-03; S08, S17 plus S01, S06 as prerequisites of R-MP-05).
- S27 and S30 are "light" for D-AM; a ladder cannot hold half a rung. They appear in full, with the used parts named in the rungs.
- Skeleton D-MP field topics: all five written; R-MP-05 (geometry and strings) kept optional because its prerequisites (S01, S06, S08, S17) add about 90 hours.
- D-AM topic 5 (networks, finance) is written as R-AM-05 and kept optional.

## (c) Frontier claims not verified
- Opened (arXiv abstract page, or Crossref): all identifiers in the destination files. Authors beyond the fourth are abbreviated (arXiv listing truncation).
- From memory, not opened: the Clay problem statements (Yang-Mills, Navier-Stokes); open status of Bose-Einstein condensation in the thermodynamic limit; status of full Kerr stability and C^2 strong cosmic censorship; ICM 2026 and ICIAM programs; journal names and congress schedules; Gillespie's J. Phys. Chem. reference; Clay Mathematics Proceedings vol. 17 for Dafermos-Rodnianski; the Constantin-Lax-Majda suggestion in D-AM F2; dimension dependence of the homogenization corrector.
- GraphCast, GenCast and Pangu-Weather: only title, authors and abstract (GenCast) or date read; the claim about GenCast's skill is the authors' own.
- Dafermos-Luk: the abstract says that, combined with exterior Kerr stability, the C^0 formulation of strong cosmic censorship follows to be false; I stated it conditionally.
- Guo-Janda-Ruan: abstract states the proof of three of four conjectures; I wrote that.
- Starter exercises are not searched for novelty; all marked known or probably known.
- Remaining mathematical checks done by hand: Toda/Flaschka change of variables, KdV soliton and Lax pair signs, Yang-Baxter for u+eta P, Picard-Fuchs recursion for the quintic, the multiple-cover value N_2 = 4876875/8, Turing conditions, Tikhonov rate delta^(2/3). The 2D Yang-Baxter proof and the Raychaudhuri constant 2/|theta| should be re-checked by the builder.
