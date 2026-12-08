# Trunk batch B13: T07.07 to T07.12 (topology and homological algebra)

Specs written: T07.07, T07.08, T07.09, T07.10, T07.11, T07.12 in `04-units/trunk/`.
`python3 tools/validate.py T07.07 ... T07.12`: 0 errors, 0 warnings.
Word counts after the front matter: 1820, 1775, 1514, 1701, 1651, 1588. T07.07 and T07.08 are
above the 1,700 target but inside the validator's limit. The extra words come from the amount of
content the skeleton gives these units.

## (a) Map items on these topics that no unit of this batch claims

Point-set (TOP, PS)
- TOP-C-012 Heine-Borel, TOP-C-013 sequential compactness: taught in T04.03 (metric setting).
- TOP-C-023 Urysohn metrization: mentioned at L1 in T07.07 only; the item needs L2. No room.
- TOP-C-024 nets, TOP-C-029 filters: L1/L2 alternatives to sequences. Not worth the hours.
- TOP-C-025 paracompactness: belongs to T08.01 (partitions of unity).
- TOP-C-026 compact-open topology: no room. A good candidate for the AT ladder.
- TOP-C-030 Zorn: taught in T05.04.

Homotopy and coverings
- TOP-C-034, 036, 048, 049: fundamental groupoid, $\pi_1(S^1)$, covering definitions, lifting: taught in T07.03.
- TOP-C-044 homotopy extension property: not taught. Belongs to the AT ladder.
- TOP-C-062 cellular approximation (L2): only stated in T07.08 for $\pi_k(S^n)=0$, $k<n$. The item needs L2 use.
- TOP-C-124, 125, 126, 127, 129 to 132 (homotopy groups of spheres, Hurewicz, Whitehead, Postnikov, Freudenthal, obstruction theory, CW approximation, Brown): belong to the AT ladder. The skeleton keeps higher homotopy at L1/L2.
- TOP-T-030, TOP-T-032, TOP-P-024 (Hurewicz, Whitehead, vanishing by skeleta): same reason.
- TOP-C-142 knots (L1): T07.08 computes the trefoil group, but the Wirtinger presentation and the Alexander polynomial are not taught.

Homology and cohomology
- TOP-C-096 transfer, TOP-C-107 Steenrod squares, TOP-C-108 local coefficients, TOP-C-109 Cech comparison, TOP-C-111 Lie group cohomology, TOP-C-112 compact supports, TOP-C-119 Thom, TOP-C-120 intersection theory (L1 items): belong to the AT and GT ladders. TOP-C-109 belongs to T10.12.
- TOP-C-140 (Euler characteristic of manifolds and Poincare-Hopf): T07.12 gives the odd-dimension vanishing; Poincare-Hopf is in T08.02.
- TOP-C-134, 136 bundles, TOP-C-137 to 139, 141 manifold topics: belong to Book 8 and the ladders.
- TOP-C-078 categories: taught in T05.13.

Algebra (ALG, HOM and MOD)
- ALG-C-115 to ALG-C-122 (exact sequences, snake and five lemmas, Hom exactness, projective, injective, flat, tensor products): taught in T05.07, T05.12 and T05.13. T07.10 and T07.11 use them.
- ALG-C-220 abelian categories (L2): the skeleton puts abelian categories at L1 in T07.11, so the item is not claimed.

## (b) Where the skeleton seems wrong, or the hours look unrealistic

1. **T07.07 (14 h) is overloaded.** It holds all of general topology (including Tychonoff, Urysohn, Tietze and Baire), CW complexes, topological groups and the classification of surfaces.
   - Proposed fix: make it 16 h, or move topological groups and $SO(3)\cong\mathbb{RP}^3$ to T07.08, where they are used.
2. **T07.08 (12 h) is tight.** It holds van Kampen, the classification of coverings with proof, Nielsen-Schreier, group actions and higher homotopy with fibrations.
   - Proposed fix: make it 14 h.
3. **The cast member `three-sphere` appears in T07.08,** but `cast.md` gives T08.04 as its debut.
   - Proposed fix: make T07.08 the debut (as the unit sphere in $\mathbb C^2$, the cover of lens spaces, and the Hopf map), or drop it from T07.08. I followed the skeleton, and the spec tells the builder to introduce $S^3$ only as the unit sphere in $\mathbb C^2$.
4. **Chain homotopy comes before T07.11.** The skeleton assigns it to T07.11, but T07.09 needs it to prove homotopy invariance.
   - What I did: T07.09 introduces chain homotopy only as far as that proof needs; T07.11 treats it abstractly.
   - Proposed fix: add "chain homotopy (first use)" to T07.09's skeleton entry.
5. **T07.11 lists "universal coefficient theorems" before cohomology is defined (T07.12).**
   - What I did: T07.11 proves both theorems algebraically for free chain complexes; T07.12 applies them to spaces. This works, but the skeleton entry should say so.
6. **T07.11 uses Rosetta stone R1 (integers and polynomials) for Tor and Ext over $\mathbb Z$ and $k[x]$.**
   - Proposed fix: add T07.11 to R1's unit list in `rosetta.md`.
7. **Higher homotopy groups in T07.08.** $\pi_n(S^n)\cong\mathbb Z$ and $\pi_3(S^3)\cong\mathbb Z$ are stated, not proved (the Hopf degree theorem and Hurewicz are not in the trunk). The spec therefore shows only $\pi_3(S^2)\cong\pi_3(S^3)$.

## (c) Mathematical points where I was unsure

- **Counting covers (T07.08 P7).** I said the figure-eight has 7 connected 3-sheeted covers up to isomorphism, 4 of them regular. This rests on Hall's count of 13 index-3 subgroups of $F_2$: 4 are normal (kernels of maps onto $\mathbb Z/3$), and the other 9 fall into 3 conjugacy classes of size 3. I checked this by hand, not by computer.
- **Van Kampen (T07.08).** The injectivity half is marked L2. Whether that suffices for "TOP-C-038 L3" depends on whether examiners ask for the proof; most ask only for use.
- **Hurewicz in degree one (T07.09).** Surjectivity is marked L3 and injectivity L2. The claim of TOP-C-043 (L3) assumes this is enough.
- **Poincare duality (T07.12).** It is proved only through dual cells on triangulated manifolds; topological manifolds need not be triangulable. The spec says this. I claimed TOP-C-114 (L3) on the grounds that the statement, its use and the kernel are at L3.
- **$\operatorname{Ext}^1(\mathbb Q,\mathbb Z)\ne0$ (T07.11 P6).** The argument is that $\operatorname{Hom}(\mathbb Q,\mathbb Q/\mathbb Z)$ is uncountable while $\operatorname{Hom}(\mathbb Q,\mathbb Q)\cong\mathbb Q$ is countable. Uncountability comes from choosing compatible images of $1/n!$. The builder should check that the hint ladder makes this choice explicit.
- **$H_*(S^3\setminus K)$ (T07.10 P4 and T07.12 P12).** The knot is assumed tame, with a solid-torus neighborhood. The specs say so.
