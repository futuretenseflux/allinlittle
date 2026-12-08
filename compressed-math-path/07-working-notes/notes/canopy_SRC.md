# Canopy batch SRC: shared rungs S22 to S33

Wrote 12 rung specs in `04-units/rungs/` (S22-S33). All pass `tools/validate_canopy.py` with 0 errors and 0 warnings. Word counts (body, LaTeX tokens included) are 830 to 1,030; four slightly exceed the 900 target.

## (a) Trunk gaps
- **Hilbert transform / conjugate function.** No trunk unit mentions it. S22 introduces it from scratch; fine, but T06.06 or T06.07 could name it (L1) as the multiplier $-i\operatorname{sgn}\xi$.
- **Riesz-Thorin and Marcinkiewicz** are stated, not proved, in T06.04. S22 beat 1 proves them; consistent.
- **Lattices in Lie groups, $SL_2(\mathbb{Z})\subseteq SL_2(\mathbb{R})$ as a lattice, the modular surface.** S31 needs them but its prerequisites (T09.10, T08.04) do not teach them; T07.05 and T10.11 touch the modular group. S31 beat 5 must introduce lattices itself. Consider adding T10.11 (or T07.05) as an optional prerequisite of S31.
- **Random graphs.** S28 builds on the giant component (T11.04, L2), which the skeleton does not list as a prerequisite. I added T11.04 to S28's `requires`.
- **Martingales.** S27 and S29 rely on T06.10 (Doob, Azuma), not in the skeleton's `requires`. I added T06.10 to both.
- **Unbounded operators.** T09.04 defines them and gives Stone (L2); S26 proves the full spectral theorem. Consistent.
- **Boolean Fourier analysis** ($\{0,1\}^n$, Walsh characters) is not taught in the trunk; T05.10 gives characters of finite abelian groups, which suffices. S33 beat 1 covers it.
- **T11.07** is not yet written; S33 relies on its skeleton entry. The builder must reconcile beat 2 (PCP) with whatever T11.07 finally proves.
- **Ising model and Gibbs measures** appear in the trunk only as an L1 example in T06.11; S28 starts from scratch, fine.

## (b) Canopy-skeleton concerns
- S28's content (Gibbs measures, Ising, percolation, random graphs, random matrices, SLE, KPZ, spin glasses) is too much for 24 hours. The spec puts random matrices at L2 and SLE, KPZ and spin glasses at L1. D-PR's field rungs should carry random matrices and SLE in depth.
- S22's hours are tight for everything listed; BMO and $H^1$ were kept at L2 or L3 only for John-Nirenberg.
- S24 combines dispersive PDE and fluids, which are two different subjects. It works at 24 hours only because kinetic theory and convex integration are L1.
- S31 "requires: T09.10, T08.04" should probably add a unit that teaches $SL_2(\mathbb{Z})$ and the upper half-plane (see (a)).
- S33's "used by" could include D-QA or D-MP for quantum complexity, but that is minor.

## (c) Frontier claims not verified, or verified
Verified by web search this session: Wang-Zahl, Kakeya set conjecture in $\mathbb{R}^3$, arXiv:2502.17655 (2025; cited in S22 builder notes as a preprint whose status must be checked); Kelley-Meka, "Strong bounds for 3-progressions", arXiv:2302.05537 (cited in S32 sources).
Cited from memory, not opened this session (all standard; the builder should confirm details): Gowers-Green-Manners-Tao PFR arXiv:2311.05762; Isett, Ann. of Math. 2018 (Onsager); Lee-Simchowitz-Jordan-Recht COLT 2016 (saddle avoidance); Duminil-Copin and Tassion, CMP 343 (2016); Bourgain-Demeter and Bourgain-Demeter-Guth (decoupling, Vinogradov); Einsiedler-Katok-Lindenstrauss (Littlewood). Book and journal citations in `sources` are standard references I am confident exist; page ranges for the journal articles (Crandall-Ishii-Lions, Keel-Tao, De Lellis-Székelyhidi, Hoory-Linial-Wigderson, Razborov-Rudich, Ellenberg-Gijswijt, Green-Tao, Gowers) were not rechecked online.
