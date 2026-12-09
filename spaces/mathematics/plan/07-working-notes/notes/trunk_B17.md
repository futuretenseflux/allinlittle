# Batch B17 report: T09.05, T09.06, T09.07, T09.08 (area PDE)

Files: `04-units/trunk/T09.05-laplace-and-heat.md`, `T09.06-waves-characteristics-and-shocks.md`,
`T09.07-sobolev-spaces-and-weak-solutions.md`, `T09.08-regularity-and-evolution.md`.
Validator: 0 errors, 0 warnings for all four.

PDE claims: 170 of 250 PDE items, with no overlaps between units (T09.05: 52, T09.06: 33, T09.07: 37, T09.08: 53).
I also claimed a few APM, ANA and NUM items that these units clearly teach (APM-C-114/122/123/125/128,
APM-T-032, APM-P-024, ANA-C-163/218/219/220/223, NUM-C-137/140). The batches that own those areas
may claim them too.

## Qualifying-exam readiness (honest summary)

All 30 PDE-P problem types except one are exercised by at least one problem. The exception is
PDE-P-018 (existence for an evolution equation by Galerkin), which is reached only at L2.

Reached at L3 (exam-ready if the reader works the problems): characteristics, Burgers, Riemann
problems, separation of variables, heat by kernel or Fourier transform, d'Alembert and Kirchhoff,
Green's functions and images, mean-value consequences, energy and maximum-principle uniqueness,
fundamental solutions, Sobolev membership, Sobolev, Poincaré and trace inequalities,
Rellich-type compactness, Lax-Milgram, Fredholm and eigenvalue problems, interior regularity,
the direct method with Euler-Lagrange.

**Not reached at the stated level in the 54 hours:**
- Parabolic and hyperbolic weak solutions and Galerkin existence (C-138, C-139, C-143, T-016, P-018;
  all L3 in the map). The skeleton marks them L2. This is the largest gap: standard Evans-based exams
  ask for a Galerkin existence proof for the heat equation.
- $C_0$ semigroups and generators (C-147, L3 in the map). The skeleton marks them L2.
- General parabolic maximum principles: strong principle and parabolic Harnack (C-142, L3).
- Schauder and Calderón-Zygmund estimates (C-133, C-134, L2). The skeleton marks them L1.
- Moser Harnack (C-131, L2).
- Hamilton-Jacobi and Hopf-Lax (C-020), Lax-Oleinik (C-017), Charpit (C-010, C-011), Kruzhkov (C-018).
  These are L2 in the map and L1 or absent in the skeleton.
- Cauchy-Kovalevskaya (C-005, L2). The skeleton marks it L1.
- Mountain pass and semilinear variational existence (C-160, C-161).

## (a) Unclaimed PDE items in my units' topics, with reasons

- C-005 Cauchy-Kovalevskaya (L2): the skeleton has it at L1. One paragraph in T09.06.
- C-006 Holmgren and Lewy (L1, freq 0): not worth teaching. Belongs to a ladder.
- C-010, C-011 Charpit equations and complete integrals: no room. The skeleton gives Hamilton-Jacobi
  one L1 line. Belongs to ladder AP.
- C-017 Lax-Oleinik, C-018 Kruzhkov, C-019 systems of conservation laws, C-022 viscosity solutions,
  C-026 hyperbolic systems: no room. Entropy uniqueness is stated only. Belongs to ladder AP.
- C-020 Hamilton-Jacobi and Hopf-Lax (L2): taught at L1. Belongs to ladder AP.
- C-021 Legendre transform: taught in T08.09, T06.09 and T09.02. Not mine to claim.
- C-045 Newtonian potential Holder regularity: no room. It is the Schauder theory, which the skeleton
  has at L1.
- C-054 backward uniqueness: ill-posedness is taught (P6 of T09.05), but the log-convexity
  uniqueness proof is not.
- C-057 parabolic Harnack, C-066 Strichartz, C-136 ABP, C-137 elliptic systems, C-156, C-159,
  C-167, C-168 (all L1, low frequency): not worth the words. Belong to the ladder.
- C-068, C-069, C-072, C-073, C-075 to C-081, C-084 to C-086, C-088, C-089, C-091, C-111 to C-115,
  C-117: these are taught earlier (T06.04 to T06.07, T09.01 to T09.03, T09.14). The writers of those
  units work in other areas and may not claim PDE items. **Orchestrator: please assign them to those
  units' covers.** Specifically: C-068 to T06.06; C-072, C-073, C-078, C-079, C-080, C-081 to T06.07;
  C-076, C-077, C-091 to T06.04; C-069, C-113, C-114 to T09.03; C-111 to T09.02; C-112 to T06.05;
  C-115 to T04.08 or T09.02; C-117 to T06.02 or T06.08; C-075 to T09.14; C-089 to T09.02.
- C-084, C-085, C-086, C-088 (L1): would fit T06.07 at L1. Not mine.
- C-102 Gagliardo-Nirenberg interpolation, C-104 Rademacher, C-107 Hardy, C-108 Moser-Trudinger,
  C-110 Aubin-Lions: no room in T09.07's 14 hours. Rademacher could be added to T09.07 as one L2 line
  if wanted.
- C-131, C-133, C-134 (L2): the skeleton has them at L1 (De Giorgi-Nash-Moser, Calderón-Zygmund,
  Schauder). I claimed only C-132 (L1).
- C-138, C-139, C-142, C-143, C-147, T-016, P-018: see the readiness section above. The skeleton has
  them at L2; the map has them at L3.
- C-145 hyperbolic regularity, C-146 Friedrichs systems: no room.
- C-153 second variation (L2): belongs to T08.07 or T08.09. Not in my skeleton entries.
- C-158 Noether: taught in T08.09.
- C-160 mountain pass, C-161 semilinear variational existence (L2): not in the skeleton. Ladder AP.
- C-172 to C-179 (harmonic analysis): C-172 is in T06.08 and C-173 in T06.04. The rest belong to the
  ladder; the skeleton has CZ and Littlewood-Paley at L1 in T09.08, too thin to claim C-174 at L2.
- C-180, C-181, T-036 (numerics): belong to T09.12.
- T-032 (maximum principle applied to a derived quantity, such as $|Du|^2$): no room. It would make
  a good extra problem for T09.08 if hours allow.
- T-033, T-034, T-035 (L1 harmonic-analysis techniques): belong to T06.08 and to the ladder.

## (b) Skeleton issues and hours

1. **T09.08 is overloaded.** At 14 hours it holds interior and boundary regularity, all maximum
   principles, the sharp estimates, evolution by energy and Galerkin, semigroups, three nonlinear
   methods, variational problems, blow-up, Navier-Stokes and dispersive equations. Realistic time is
   20 or more hours. Proposed fix: split it into two units.
   - T09.08a "Regularity and maximum principles" (12 h): difference quotients, bootstrapping,
     boundary regularity (L2), the general maximum principles with Hopf, and the general parabolic
     maximum principle.
   - T09.08b "Evolution and nonlinearity" (12 h): Gronwall; parabolic Galerkin at **L3**, with Bochner
     spaces at L2; hyperbolic Galerkin (L2); semigroups and Hille-Yosida at L3 for the contraction
     case via Lumer-Phillips; the nonlinear sampler; blow-up.
   This lets C-138, C-139, C-147 and P-018 reach their exam level. Without the split, a reader aiming
   at a PDE qualifying exam must take the first rung of ladder AP.
2. **T09.05 at 14 hours** is dense but feasible: about 50 items, most of them short consequences of
   the mean value property. Perron and Kelvin are kept to a paragraph.
3. **T09.06 at 12 hours** is about right. The skeleton's Hamilton-Jacobi at L1 is below most
   syllabi, where Hopf-Lax is L2. If one hour can be added, raise Hamilton-Jacobi and Hopf-Lax to L2.
4. **Gronwall** appears nowhere in the skeleton but is L3 in the map (C-116). I placed it in T09.08,
   beat 5. T04.12, where continuous dependence is proved, would be its natural first home; the skeleton
   should name it there.
5. **Distribution items** (C-079, C-080, C-082, C-083) are L3 in the map. T06.07's skeleton gives
   fundamental solutions only a "first look". I claimed C-082 (T09.05) and C-083 (T09.06) where the
   verification is done properly.
6. **T09.07** requires T09.05 but not T09.06; that is correct. T09.08 requires both.

## (c) Mathematical points where I was unsure or that builders should double-check

- T09.05, Harnack constant: $\sup_{B(x_0,r)}u\le3^n\inf_{B(x_0,r)}u$ for $u\ge0$ harmonic in
  $B(x_0,4r)$. Derived from $B(x,r)\subseteq B(x_0,2r)\subseteq B(y,3r)\subseteq B(x_0,4r)$; I believe
  it is correct.
- T09.05, P8: the Duhamel answer $te^{-t}\cos x$ is checked: $\int_0^te^{-(t-s)}e^{-s}\,ds=te^{-t}$.
- T09.06, P5 (traffic flux, concave): both Riemann problems have Rankine-Hugoniot speed 0. The Lax
  condition uses $F'(\rho)=1-2\rho$: the shock is admissible for $(0.2,0.8)$ and not for $(0.8,0.2)$.
  Checked.
- T09.06, P8 (descent in $\mathbb{R}^2$): $u(0,t)=t-\sqrt{t^2-1}$ for $t>1$ with $h=\mathbf 1_{B(0,1)}$,
  from Poisson's formula $u=\frac1{2\pi}\int_{B(x,t)}h(y)(t^2-|y-x|^2)^{-1/2}\,dy$. Checked against
  the $t<1$ value $u=t$.
- T09.07, trace: I claimed C-096, which includes "characterization by zero trace". The spec proves
  the trace inequality but states the characterization at L2. This is borderline; remove C-096 if the
  standard is strict.
- T09.07, C-094 (approximation up to the boundary): this is proved only for $C^1$ domains by
  translation. That is the standard exam setting.
- T09.08, P11 (Kaplan): it presumes a classical nonnegative solution; the builder note says so. The
  blow-up time bound $\log\frac{a_0}{a_0-1}$ comes from comparison with $a'=a^2-a$.
- T09.08, P10 requires $n\le3$ so that $u^4$ is integrable for $u\in H^1_0$. The spec states this.
- T09.07, $H^s$ weights: with the project's Fourier convention the exact weight is
  $(1+4\pi^2|\xi|^2)^s$. The spec uses $(1+|\xi|^2)^s$ and notes that the norms are equivalent.
