# Trunk batch B15: T08.06, T08.07, T08.08, T08.09

Files written:
- 04-units/trunk/T08.06-riemannian-metrics-and-geodesics.md
- 04-units/trunk/T08.07-curvature.md
- 04-units/trunk/T08.08-bundles-connections-and-hodge-theory.md
- 04-units/trunk/T08.09-mechanics-symplectic-geometry-and-relativity.md
Validator: 0 errors, 0 warnings. Body lengths 1,777 to 1,862 words: above the 1,700 target, below the 1,900 warning line. The Riemannian units are dense, and further cuts would have removed problem detail.

Claims: T08.06 21 items, T08.07 36, T08.08 22, T08.09 25 (GEO and APM only).

## (a) Map items in my areas, on my units' topics, not claimed
- GEO-C-105 (rotation index, four-vertex, Whitney-Graustein; L2): only the Umlaufsatz is stated (T08.07 beat 1), because local Gauss-Bonnet needs it. No room for the rest.
- GEO-C-142 (Riemannian submersions, O'Neill; L1): no room. Belongs to ladder DG.
- GEO-C-145 (Einstein metrics, Ricci flow; L1) and GEO-C-146 (metric length spaces; L1): ladder DG.
- GEO-C-059 (Thom class, Gysin sequence; L1): ladder AT/DG. Only the Euler class is taught (T08.08).
- GEO-C-102 (Maurer-Cartan form): belongs to T08.04.
- GEO-T-002 (local coordinates) and GEO-C-020/021/023 (vector bundles): belong to T08.01/T08.02. They are used here but not claimed.
- APM-C-068 (direct method): T09.02. APM-C-071 and APM-C-072 (Rayleigh quotient, Ritz): T09.03/T09.07.
- APM-C-073 to APM-C-078, APM-T-017, APM-P-011 (optimal control): the skeleton puts them in T09.13 (L1). Note that the map wants L2 for most of them, so T09.13 should be checked.
- Overlaps outside my areas, for other writers: DYN-C-090, DYN-C-092, DYN-C-094, PDE-C-152, PDE-C-158 and PDE-T-019 are all taught in T08.09 (or T08.06) to their level. Whoever owns DYN/PDE may claim them there or in their own units.

## (b) Skeleton departures and hour concerns
1. Levels raised (on the orchestrator's instruction that T08.06/T08.07 reach qualifying level). Jacobi fields, the Jacobi equation, the second variation formula and Bonnet-Myers are taught at L3 in T08.07; the skeleton says L2. Cartan-Hadamard stays L2. Proposed fix: change the skeleton marks to match.
2. T08.07 hours: 14 is unrealistic. The unit covers curves, the Gauss map, the curvature tensor, the Egregium, local and global Gauss-Bonnet, constant curvature, Jacobi fields and Bonnet-Myers at L3. Proposal: 18 hours, or move curves and the Gauss map into a short preceding unit (or into T08.06, which is also full at 14).
3. T08.09 hours: 12 is tight for 10 beats (variations, mechanics, Noether, Legendre, symplectic, Hopf oscillator, special relativity, fields, R12). Proposal: 14.
4. Curves (Frenet-Serret, GEO-C-103/104, both L3 on the map) are not in the skeleton. They are placed in T08.07 beat 1. Proposal: add them to the T08.07 skeleton entry.
5. Prerequisites added (all earlier in the path): T08.06 + T07.05 (Schwarz-Pick metric for the hyperbolic-plane problems); T08.07 + T08.04 (bi-invariant metric on SU(2)); T08.09 + T08.04 (three-sphere, Lorentz group).
6. Moves used beyond the skeleton's list: T08.06 COMPACTIFY (Hopf-Rinow); T08.07 LINEARIZE (Jacobi), EXTREMIZE (second variation); T08.08 GLUE (cocycles); T08.09 SPLIT (normal modes).
7. Cast added: T08.07 three-sphere; T08.08 sphere; T08.09 hyperbolic-plane (hyperboloid model).
8. Keystones not listed in keystones.md: T08.08 returns euler-char (Gauss-Bonnet as Chern-Weil); T08.09 returns isoperimetric (Dido's problem by a multiplier, contrasted with the Fourier proof of T06.06). Proposal: add these rows to keystones.md.
9. R12 is listed for T08.09. The [TRANSFER:R12] beat there is L1: it builds the left column and has the reader predict the right column, which T09.04 fills in.

## (c) Mathematical points where I was unsure, or that a builder should check
- Sign conventions. The holonomy around a latitude is $2\pi\cos\theta_0\equiv-2\pi(1-\cos\theta_0)$; its sign depends on orientation. The sign of $c_1$ of the Hopf bundle is convention-dependent, so specs say "$\pm1$" / "degree-one bundle". For the structure equations I fixed $d\omega_1=\omega_{12}\wedge\omega_2$, $d\omega_2=\omega_1\wedge\omega_{12}$, $d\omega_{12}=-K\omega_1\wedge\omega_2$, checked on the unit sphere.
- Catenoid threshold: $a^*=t/\cosh t$ with $t\tanh t=1$, so $t\approx1.1997$ and $a^*\approx0.6627$. Computed by hand [from memory]; a builder should verify numerically.
- T08.07 P8(c) (a compact surface in R^3 has a point with K>0) is standard; the farthest-point argument gives $K\ge1/R^2$ there.
- T08.09 P1 times: straight line $\sqrt{(\pi^2+4)/g}$, cycloid $\pi/\sqrt g$. Both checked by hand.
- "Any two Hopf orbits are linked once" (T08.09 P11): the standard fact; a builder should state the orientation used.
