# APM gap-fill notes
Counts (35 items): trunk 19, partial 11, ladder 5, excluded 0, hole 0.

No holes. Observations:
- Optimal control (APM-C-073..076, T-017, P-011, all marked [from memory] freq 0): trunk T09.13 gives Pontryagin, HJB and LQR at L1 only; R-OC-03 proves them. Marked partial.
- Continuum mechanics (Reynolds, stress tensor, Euler and Navier-Stokes, elasticity, water waves) is entirely in rung R-AM-01.
- APM-C-105 Mellin and Hankel: T09.14 omits them by design; Mellin appears only for zeta in T10.07.
- APM-P-025 and APM-C-143 (freq 3): modeling from conservation laws is done for heat and traffic only; advection-diffusion and reaction-diffusion are in R-AM-02.
- Items citing T09.15 (evolution/energy) and T09.16 (Chebyshev, interpolation) follow the trunk skeleton, since the specs for those splits do not exist yet.
