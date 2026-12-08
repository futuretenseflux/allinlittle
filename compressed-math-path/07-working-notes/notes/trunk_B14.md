# Trunk batch B14 report: T08.01 to T08.05

Specs written: `04-units/trunk/T08.01-manifolds.md`, `T08.02-vector-fields-flows-and-morse-functions.md`,
`T08.03-differential-forms-and-stokes.md`, `T08.04-lie-groups-and-lie-algebras.md`,
`T08.05-root-systems-and-the-ade-pattern.md`. Validator: 0 errors, 0 warnings for all five.
Body lengths 1,510 to 1,780 words (slightly above the 1,700 target for four of them; the
validator's limit is 1,900, and the qualifying-exam density asked for made cutting further costly).

Items claimed outside GEO and TOP because they are clearly taught: ANA-C-036 (T08.01), DYN-C-014
(T08.02), ALG-C-042, ALG-C-179, ALG-C-181 (T08.04), ALG-C-043 (T08.05). Remove if those areas'
writers prefer to own them.

## (a) Map items in my topics not claimed
- GEO-C-011 Sard (L3): skeleton says "statement, with use"; T08.01 proves only the case dim M <= dim N. Applications (GEO-T-018, GEO-C-073, GEO-P-013) are claimed. Fix: a DG or GT ladder rung, or +1 hour in T08.01 for Milnor's proof.
- GEO-C-055 compactly supported de Rham cohomology (L2): no room in T08.03; belongs to the DG/AT ladder (Bott-Tu).
- GEO-C-059, GEO-C-060 (Thom/Euler class, Hodge theorem, L1): T08.08 per skeleton.
- GEO-C-045, GEO-C-046 (div/grad/curl on Riemannian manifolds, Riemannian volume): need a metric; T08.06.
- GEO-C-047, GEO-C-048 (symplectic, Hamiltonian): T08.09.
- GEO-C-066 intersection numbers of submanifolds (L2) and GEO-T-019 (perturb to transverse and count, L2): only mod 2 intersection mentioned at L1 (TOP-C-138 claimed). No room; DG/GT ladder.
- GEO-C-067 winding number and Jordan-Brouwer (L2): belongs to T07.10.
- GEO-C-085 fundamental vector fields of an action (L2): not in the skeleton; one paragraph could be added to T08.04 beat 6 if hours allow.
- GEO-C-099 Weyl integration formula (L1): used for SU(2) only in T08.04 P10; general statement not given. Could be claimed at L1 if the builder adds a sentence.
- GEO-C-102 Maurer-Cartan form (L2): no room in T08.04; DG ladder.
- GEO-C-143 bi-invariant metrics' curvature: T08.06/T08.07.
- GEO-C-012 is claimed in T08.04 (quotient manifold theorem); covering-space quotients are taught in T08.01 beat 2.
- TOP-C-027, TOP-C-137 (topological vs smooth manifolds, L2), TOP-C-058/123/124 (fibrations, Hopf), TOP-C-111 (cohomology of Lie groups): belong to Book 7 units or ladders; T08.04 uses the fibration sequence at L2 as known from T07.08.
- TOP-C-113 to TOP-C-117 (orientation and Poincare duality, topological): T07.12. T08.03 gives the de Rham version (GEO-C-056, L2).

## (b) Skeleton concerns
- Hours: T08.01 (14 h) and T08.04 (14 h) are overfull for qualifying-exam level. T08.04 has ten beats (Lie correspondence, double cover and topology of classical groups, homogeneous spaces, Ad, Haar, sl2 representations, spherical harmonics, Peter-Weyl). Proposed: T08.04 to 16 h, or move spherical harmonics and Peter-Weyl to T08.05 (which has slack at 12 h) or to the RT ladder. T08.01: proposed 15-16 h.
- moves_used: I added LOCALIZE and GLUE to T08.02 (flows glued from local solutions; bundles glued by cocycles) and TRANSFER to T08.05 (required by its R8 beat, since rosetta.md lists T08.05 under R8). The skeleton's moves lines omit these.
- Cast: I added `exponential` to T08.04 (its arc in cast.md ends with "exponential map of a Lie group"; the skeleton entry omits it).
- cast.md gives `three-sphere` debut T08.04, but the skeleton already uses it in T07.08. One of the two should be corrected (debut T07.08 seems right).
- T08.03 requires T08.02 and T07.10, but its de Rham theorem and Poincare duality beats lean on T07.12 (cohomology, duality). T07.12 precedes it in path order so nothing breaks, but `requires` could list T07.12.
- T08.05 cliffhanger points to T08.06, which does not require T08.05; fine as narrative, noted only.

## (c) Mathematical points to double-check
- T08.02 beat 8: the "barycentric field" of a triangulation with index (-1)^k at k-simplex barycenters is standard (e.g. in Milnor/Guillemin-Pollack style expositions) [from memory]; the builder should construct it carefully or cite.
- T08.02 P11: on D^3 the inward radial field has index -1 while chi(D^3)=1; the repaired statement needs the field outward-pointing on the boundary.
- T08.03 beat 9: the claimed L3 proof that integration gives H^n_dR(M) = R for compact connected oriented M uses the compactly supported Poincare lemma in top degree on R^n, proved by induction on n; this is elementary but the builder must include it.
- T08.04 P8: det on sl2(R) has signature (1,2) (one positive, two negative); Ad(SL2(R)) is the identity component of SO(1,2). Only the preservation of det and the kernel are asked.
- T08.04 P10: Haar measure on SU(2) for class functions, (2/pi) sin^2(theta) d(theta) on [0,pi], normalized to total mass 1. Checked.
- T08.05 P10: the criterion 1/p+1/q+1/r>1 for the star-shaped tree T_{p,q,r} is stated for the reader to accept [from memory, standard]; arms have p-1, q-1, r-1 vertices off the center.
- T08.01 P5: dimension of rank-r n x n matrices is n^2-(n-r)^2 = r(2n-r). Checked.
