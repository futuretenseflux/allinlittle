# fix_FX3: revisions to seven trunk specs

Validation: `python3 tools/validate.py T05.02 T11.02 T06.11 T09.09 T06.10 T09.03 T12.05` gives 0 errors and 2 warnings, both on T12.05 and both expected (see below). Word counts after the front matter: T05.02 1885, T11.02 1898, T06.11 1885, T09.09 1894, T06.10 1859, T09.03 1878, T12.05 1587. All are under 1,900. Hours were not changed.

## T05.02 Groups in action
- Beat 6: simplicity of A_n for n >= 5 is now L3. It covers 3-cycles generating A_n and being conjugate in A_n. Kernel: take a non-identity element of N that moves the fewest points; unless it is a 3-cycle, its commutator with (3 4 5) is nontrivial and moves fewer points (EXTREMIZE).
- New problem P12 (forge, prove): the reader proves the key step in both cases, a cycle of length at least 3 and disjoint transpositions, and concludes that A_n is simple.
- Purpose, Leaves the reader with and Builder notes were updated to match (the builder note no longer says L2).
- Newly claimed: ALG-C-015, ALG-P-008.

## T11.02 Graphs
- Beat 6: Tutte's theorem is now L3. The Tutte-Berge formula and Petersen's theorem are corollaries. Kernel: Lovász's edge-maximal counterexample.
- Beat 9: Brooks' theorem is L3, with a kernel (greedy coloring by decreasing distance, two non-adjacent neighbors of v colored alike). Vizing's theorem is L3, with a kernel (a maximal fan and one Kempe swap). Kuratowski is unchanged: still a statement only.
- Problems rebuilt, still 12:
  - New P8 (forge): the reader proves the sufficiency step of Tutte's theorem by symmetric difference, then derives Tutte-Berge and Petersen's theorem.
  - P11 (forge): the five-color theorem plus the key case of Brooks.
  - P12 (probe): chromatic polynomials, the Mycielski graph, and Petersen's χ' = 4, which shows Vizing's bound is attained.
  - Dropped: Kempe's four-color gap, the greedy-coloring order on K_{n,n} minus a perfect matching, and P(K4 - e).
- Builder notes now ask for full proofs of Tutte, Brooks and Vizing.
- Wording was tightened in Purpose, Narrative arc, beats 1 and 8 (the Heawood and Hadwiger remarks were cut) and Removal test. The Results list in Leaves now points to the kernels in the beats.
- Newly claimed: CMB-C-075, CMB-C-088, CMB-C-089. CMB-C-100 (Kuratowski, L3) stays unclaimed because the theorem is only stated.

## T06.11 Markov chains and random walks
- Beat 10: the Poisson process is now L3:
  - construction from i.i.d. exponential gaps;
  - the exponential law characterized as the only memoryless law, with kernel;
  - N(t) ~ Poisson(λt), and uniform order statistics given the count;
  - independent Poisson increments, and the converse, giving the equivalent definitions;
  - superposition and thinning, with kernel: gamma densities, and multinomial splitting of a Poisson number of points.
- Continuous-time chains stay L2.
- New problem P12 (forge, prove): the construction, conditional uniformity, independent counts, and superposition including the race probability λ/(λ+μ). P11 is now also tagged PRB-P-020.
- Purpose, Leaves the reader with and Builder notes were updated.
- Newly claimed: PRB-C-125, PRB-C-126, PRB-P-020. PRB-C-119 (continuous-time chains, L3) stays unclaimed because the topic remains L2.

## T09.09 Dynamics I
- Beat 8: Floquet theory is now L3. Kernels: Φ(t)e^{-tB} is periodic, and Liouville's formula. A builder note warns that a real B may need period 2T.
- Beat 9: saddle-node, transcritical and pitchfork are now L3, with conditions and a kernel from the implicit function theorem (m''(0) = -f_xx/f_μ; for transcritical and pitchfork, write f = xg). Hopf stays L2.
- P11 is now (wield, prove): the reader proves the saddle-node theorem before the diagrams.
- Wording was trimmed in beats 1, 4 (Chetaev cut), 5, 9 and 10, in P2, and in Removal test and Builder notes.
- Newly claimed: none. All the Floquet and one-dimensional bifurcation items were already claimed: DYN-C-028, C-029, C-074, C-081 to C-084, T-018, T-021, P-010, P-012.
- Flag: DYN-C-085 (Hopf, L3) is already claimed although Hopf is taught at L2. The Lyapunov-coefficient formula is given and used, so exam computations are possible. I left the claim in place; the orchestrator may want to remove it.

## T06.10 Conditional expectation and martingales
- Beat 8: the "L^1 iff in probability plus UI" sentence now names Vitali's convergence theorem and gives its kernel. Vitali was added to Results.
- Newly claimed: ANA-C-072 (Vitali, L2). Also claimed ANA-C-071 (uniform integrability, L2), which the same beat teaches and no unit claimed.

## T09.03 Compact operators and Fredholm theory
- Beat 8: added Lagrange's identity, which makes L symmetric. This supports DYN-C-039.
- The Results list in Leaves now points to the kernels in the beats.
- Builder note corrected from "Twelve hours" to "Sixteen hours", to match the front matter.
- Newly claimed:
  - DYN-C-038, C-039, C-040, C-041, C-042, C-047, C-048, C-049;
  - DYN-T-023, T-024; DYN-P-014, P-016;
  - PDE-C-069, PDE-C-113, PDE-T-005.
- Not claimed, because the beats do not support them:
  - DYN-C-043 to C-046, DYN-T-022 and DYN-P-015: Sturm comparison, oscillation and Prüfer. The builder notes assign these to ODE theory.
  - DYN-C-037: second-order linear theory.
  - PDE-C-034 and PDE-C-070: multi-dimensional Green's functions and expansions.
- Note: DYN-C-038 mentions weights w and periodic conditions. The spec treats separated conditions with w = 1.

## T12.05 The architecture of mathematics
- requires: T09.08 replaced by T09.15.
- The validator warns "skeleton prerequisites missing: ['T09.08']" because the skeleton entry still lists T09.08. Either the skeleton needs the same change, or the warning should be accepted.
- The warning "covers is empty" was already there before this change.
