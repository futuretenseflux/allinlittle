# Trunk batch B03 report: T02.03 to T02.08

Specs written (all pass `tools/validate.py` with 0 errors, 0 warnings):
T02.03-vectors, T02.04-the-circle-and-its-functions, T02.05-complex-numbers-the-plane-as-a-number-system,
T02.06-symmetry, T02.07-linear-maps-of-the-plane, T02.08-other-geometries-sphere-projective-plane-hyperbolic-plane.

Word counts (body, `wc -w`): 1624, 1521, 1605, 1840, 1558, 1744. T02.06 and T02.08 are somewhat over the
1,700 target (under the validator's 1,900 limit); both carry more beats than usual because the skeleton
entries are dense.

## (a) Map items in my areas near my topics, not claimed

SCH:
- SCH-C-008 absolute value, SCH-C-013 Vieta, SCH-C-011/012 quadratics: Book 1 (T01.02, T01.08).
- SCH-C-029 parallel axioms, SCH-C-030/031 congruence and similarity: T02.01's home. T02.08 uses the parallel postulate but teaches only its failure.
- SCH-C-043 conics by focus and directrix: T02.07 classifies conics as quadratic forms (claims SCH-T-017, SCH-P-010) but does not teach focus-directrix; belongs to T02.02 if anywhere.
- SCH-C-045 parametric curves: the circle is parametrized in T02.04 but parametric curves in general belong to T02.02 or T04.04.
- SCH-C-067 lim sin x/x (L3): T02.04 proves $|\sin t/t-1|\le t^2/2$ but limits are defined only in T04.02; leave to T04.04.
- SCH-C-068 hyperbolic functions: T04.07.
- SCH-C-095 Euler formula, complex exponential (L3): T02.05 introduces $e^{i\theta}$ as notation justified by the exponent law; the series identity is T04.07, which should claim it.
- SCH-C-171 complex exp/log multivalued: T07.01 (T02.05 P7 only prepares it).
- SCH-C-189 inverse of a matrix (general), SCH-C-191 is claimed by T02.03 as 3x3 determinant L2; SCH-C-192 multiplicativity in general, SCH-C-195/196 eigen and diagonalization including 3x3, SCH-P-034 matrix powers via diagonalization: T02.07 does all of these for 2x2 only; T03.01, T03.04, T03.05 should claim them. (SCH-P-034 is used as a tag only.)
- SCH-C-047 quadric surfaces: Book 4.
- SCH-C-034, 054, 058, 062, 065, 069, SCH-T-021, 022, SCH-P-014, 015 (downstream = no): pruned, deliberately not taught.
- SCH-P-016 periodic modeling (L1, weak): not worth the words.

ALG (T02.06 only; claimed ALG-C-010, ALG-T-008, ALG-C-045):
- ALG-C-014 symmetric groups (cycles, sign, conjugacy classes, L3): cycles and sign are taught in T02.06 to L3, but conjugacy classes and class sizes are T05.02, so the item belongs there.
- ALG-C-016 dihedral groups (presentation, subgroups, classes, L3): T02.06 introduces $D_n$ but presentations and conjugacy classes come in T05.01-T05.03.
- ALG-C-006 actions (transitive, faithful, free) and ALG-T-001 orbit-stabilizer counting including class sizes: orbit-stabilizer is proved in T02.06 (ALG-T-001 used as a tag), but class sizes need conjugation; T05.02's home.
- ALG-C-001 group axioms, order: T05.01 (already claimed there).

## (b) Places where the skeleton seems wrong or tight

- T02.06 requires [T02.03, T01.06] but naturally uses rotation by an angle (T02.04) and roots of unity (T02.05). Both are earlier in path order, so the spec uses them lightly and says so; consider adding T02.04 to `requires`.
- T02.03 teaches "dot product: length, angle" but comes before T02.04, where cosine is defined. The spec defers the name: the ratio $u\cdot v/(|u||v|)$ is a "signed shadow" in T02.03 and is proved equal to the cosine of the arc-length angle in T02.04. Swapping T02.03 and T02.04 is an alternative, but T02.04's proof of the addition formulas uses vector addition, so the current order is workable.
- moves_used expanded beyond the skeleton's `moves:` lines (all moves already introduced earlier): T02.04 adds GLUE (circle as wound line), APPROXIMATE (sin t < t < tan t), INDUCT (cos nt as a polynomial); T02.05 adds INDUCT (de Moivre); T02.08 adds GLUE (homogeneous coordinates). Suggest updating the skeleton lines.
- Hours: T02.06 (12 h) is very full: isometries, permutations and sign, Euler and the Platonic solids, actions, Burnside, axioms. 14 h would be more realistic. T02.03 (10 h) also carries 3x3 determinants and the cross product in addition to the dot product; realistic but tight.
- T02.08 at 10 h for three geometries at L2 is fine provided builders stay at L2.

## (c) Mathematical points of uncertainty

- T02.04 beat 4 argues that a rotation is linear from rigidity (it carries parallelograms to parallelograms). This is at the rigor of T02.01's synthetic geometry, not axiomatic; flagged for builders.
- T02.03 beat 8: multilinearity of signed volume is stated at L2 (Cavalieri). The cross product is defined by $u\cdot(v\times w)=\det(u,v,w)$; this is forward-compatible (Hodge dual) but unusual at school level; builders must also give the coordinate formula and the geometric description.
- T02.06: the claim that the cube's rotation group acting on the four long diagonals is all of $S_4$ is given at L2 (injectivity plus counting); the classification of finite rotation groups is L1 only.
- T02.08: "defect equals area" in the hyperbolic plane depends on the normalization of curvature to $-1$; stated at L1 with that caveat.
- T02.05 beat 6: "Cardano's formula must pass through non-real numbers when the cubic has three real roots" (casus irreducibilis) is stated at L1; its proof needs Galois theory (T05.09).
All numerical answers in the problems were checked by hand (e.g. necklace counts 14 and 13, cube colorings 10, $F_{30}=832040$, $F_{1000}$ has 209 digits, France-sized triangle excess about $0.78^\circ$, the projective meets and the hyperbolic-line example).
