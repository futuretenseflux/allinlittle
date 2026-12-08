# Trunk batch B16: T09.01 to T09.04 (functional analysis)

Specs written:
- 04-units/trunk/T09.01-banach-spaces-and-the-big-theorems.md
- 04-units/trunk/T09.02-weak-convergence-compactness-and-convex-duality.md
- 04-units/trunk/T09.03-compact-operators-and-fredholm-theory.md
- 04-units/trunk/T09.04-the-spectral-theorem-and-quantum-mechanics.md

Validator: 0 errors, 0 warnings. The word counts are 1,750 to 1,900 (the validator accepts up to 1,900). That is above the 1,700 target because the qualifying-exam problem load is heavy.

Map items claimed: 80 in all (T09.01: 32, T09.02: 13, T09.03: 27, T09.04: 8).

## (a) Items in my areas on these topics that I left unclaimed
- ANA-C-155 to ANA-C-160 and ANA-C-166 (Hilbert-space basics, Bessel, Parseval, Gram-Schmidt, $L^2$ as a Hilbert space) and APM-C-118: taught in T06.05, which these units only use.
- ANA-C-007 (Baire category theorem), ANA-C-013 (Tychonoff): taught in T07.07; used here.
- ANA-C-095 (dual of $L^p$): proved in T06.05. ANA-C-100 (interpolation): T06.04.
- ANA-C-154 (Brouwer and Schauder fixed points): belongs to T09.08 (nonlinear fixed-point methods). It is not in any T09.01 to T09.04 skeleton entry.
- ANA-C-163 (Lax-Milgram), ANA-C-217 to ANA-C-223 (Sobolev spaces), APM-C-119: T09.07.
- ANA-C-211 to ANA-C-216 (distributions): T06.07. T09.02 revisits them as a weak-star dual (L2) but does not claim them.
- APM-C-114 and APM-C-115 (Green's functions for Laplace, heat and wave), APM-T-030, APM-P-021, APM-P-022: T09.05 and T09.06.
- APM-C-025, APM-C-027, APM-C-068, APM-T-006, APM-T-007: convex analysis and the direct method. T09.02 teaches them and uses APM-T-006 and APM-T-007 as problem tags, but I was told to claim only the APM Sturm-Liouville, Green's function and integral-equation items. They should be claimed by T09.02 or T09.13; the orchestrator should decide.
- APM-C-072 (Rayleigh-Ritz and Galerkin): T09.07 and T09.11. T09.03 does only a one-trial-function bound.
- APM-C-120 (contraction mapping and implicit function theorems): T04.03 and T04.09.
- DYN-C-038 to DYN-C-049 and DYN-T-022 and DYN-T-023 (Sturm-Liouville and Green's functions in the ODE area) overlap heavily with T09.03. They are outside my areas, so I did not claim them. T09.03 teaches DYN-C-038 to DYN-C-042, DYN-C-047 to DYN-C-049 and DYN-T-023 at their levels. Sturm comparison, oscillation and Prufer (DYN-C-043 to DYN-C-046) are not taught here. PDE-C-113, PDE-C-114 and PDE-T-030 are taught by T09.03 too.

## (b) Places where the skeleton seems wrong or the hours unrealistic
- T09.03 at 12 hours is the densest unit in Book 9. It covers spectrum, compact operators, the Fredholm alternative and index, the spectral theorem, Sturm-Liouville problems with Green's functions, and integral equations, with 12 exam-style problems. Proposed fix: 16 hours, or move integral equations (beat 10) into T09.14, which already treats Green's functions as a unifying device.
- T09.01 at 14 hours is realistic only if the reader is fluent with T06.05. I propose 16.
- Prerequisites. T09.01 uses the Dirichlet kernel (T06.06) and $C(K)^*$ (T06.08); T09.04 uses $\mathfrak{su}(2)$ (T08.04) and Hamiltonian mechanics (T08.09, the R12 partner). All are earlier in path order, so nothing is broken. I suggest adding them as direct `requires` in the skeleton. I kept the skeleton's lists unchanged.
- Cast. I added `geometric-series` to T09.03 (Neumann series is on its arc in cast.md). This is the only departure from the skeleton.
- DEFORM in T09.01 is used only in its "Baire-generic" sense, following moves.md. The fit is weak; if the moves list is revised, the beat could just as well be tagged [NEW].
- Possible keystone: T09.03-P9 obtains $\zeta(2)$ and $\zeta(4)$ from the Green's function of $-d^2/dx^2$ (trace and Hilbert-Schmidt norm). This would be a natural seventh `basel` proof. I did not add it to keystones.md.

## (c) Mathematical points where I was unsure
- The spectral radius formula is marked L2 (proof idea through the Laurent series of the resolvent, as ANA-C-170 asks). T09.04 uses it to get $r(T)=\|T\|$ for self-adjoint $T$. That is fine, but a builder should not present it as proved at L3.
- T09.01-P9 asks for $\|D_N\|_1\ge c\log N$ with an explicit but unspecified $c$. The sharp asymptotic $(4/\pi^2)\log N$ is from memory and is deliberately not required.
- T09.02-P8 (Bolza example) is posed over piecewise $C^1$ functions so that no Sobolev spaces are needed. The sawtooth value $1/(12n^2)$ was checked by hand.
- T09.03-P7: I checked by hand that the characteristic values of the kernel $x+y$ are $\lambda=-6\pm4\sqrt3$. T09.03-P10: I checked by hand that the Robin rod has no zero or negative eigenvalues. T09.04-P4: the Volterra norm $2/\pi$ comes from $V^*V$ with boundary conditions $g(1)=0$, $g'(0)=0$.
- The Fourier normalization $e^{-2\pi ix\xi}$ makes $P$ correspond to multiplication by $2\pi\xi$. The constant $1/(16\pi^2)$ in the uncertainty inequality follows from that. The builder notes flag it.
