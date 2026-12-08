# Trunk batch B18: T09.09, T09.10, T09.14

Files: `04-units/trunk/T09.09-dynamics-i-flows-stability-bifurcation.md`,
`04-units/trunk/T09.10-dynamics-ii-chaos-and-ergodic-theory.md`,
`04-units/trunk/T09.14-asymptotics-and-perturbation.md`. All pass `tools/validate.py` with no errors or warnings.

## (a) Map items in my areas on my units' topics that I did not claim

DYN
- DYN-C-001 to 004, 015, 017 to 023, 025 to 027, 030, 037; DYN-T-001 to 005; DYN-P-001, 005: elementary ODE items, left to T04.08 and T04.12 as instructed.
- DYN-C-014 (flows on manifolds, compact means complete): belongs to T08.02.
- DYN-C-035 (Frobenius series method, L2): not in any skeleton entry I own. It is a standard ODE qualifying topic. Proposed home: T09.03 (beside Sturm-Liouville) or one paragraph in T04.12.
- DYN-C-038 to 049, DYN-T-022 to 024, DYN-P-014 to 016 (Sturm-Liouville, Sturm comparison and oscillation, Prufer, Green's function for BVP, Rayleigh quotient): belong to T09.03. Sturm comparison and separation and the Prufer substitution are not named in T09.03's skeleton entry. Someone must make sure they are claimed there.
- DYN-C-062 (uniform stability for nonautonomous systems, L2): left out for lack of room.
- DYN-C-089, 092 to 095 (Hamilton's equations, symplectic maps, Poisson bracket, Legendre transform, Hamilton-Jacobi): taught in T08.09 (and T09.06 for Hamilton-Jacobi). T09.09 uses them but does not claim them.
- DYN-C-113 (complex dynamics, Julia sets, L1): not in the skeleton. Proposed home: a sentence in T09.10, or the DS ladder.
- DYN-C-125 (shadowing and structural stability of hyperbolic maps, L2), DYN-C-127 (cone criteria, L2): T09.10 mentions shadowing only at L1, for lack of room. These belong to the DS ladder.
- DYN-C-145 (Kingman, L1), DYN-C-148 (thermodynamic formalism, L1), DYN-C-149 (geodesic flows, L1): left to the DS ladder.

APM (asymptotics, perturbation, dimensional analysis, transforms, Green's functions)
- APM-C-102, 103, 106 to 109 (Fourier series and transform, sampling, distributions, residues): taught in T06.06, T06.07 and T07.04.
- APM-C-105 (Mellin and Hankel transforms, L2): not in the skeleton. T09.14 says it omits them. Proposed home: the AP ladder.
- APM-C-111 to 114, 116 to 121; APM-T-030, 031, 033; APM-P-020, 022, 023 (Green's functions for ODEs and Laplace, images, integral equations, Fredholm theory, Lax-Milgram, spectra): taught in T09.03, T09.05, T09.07 and T09.04. T09.14 uses Green's functions only as a common thread.
- APM-C-115 (causal Green's functions for heat and wave, Duhamel): T09.05 and T09.06. T09.14 also touches it in P6 but does not claim it.

## (b) Where the skeleton seems wrong or the hours look unrealistic

1. T09.09 hours (12) are too few. To reach qualifying-exam level in ODEs, the unit also has to teach maximal intervals, blow-up, Gronwall-based dependence and the variational equation. T04.12 is only a "first encounter" and does not list these. I added them as beat 1. Proposal: 14 hours, or move maximal intervals, Gronwall and the variational equation into T04.12.
2. Levels in T09.09. The skeleton marks Floquet multipliers and Poincare maps (L2) and bifurcations (L2), but the map has DYN-C-028, 029, 061, 074 and 082 to 085 at L3. I followed the skeleton's labels. However, the spec has a forge problem in which the reader proves Floquet's theorem, and it derives the one-dimensional bifurcation conditions from the implicit function theorem. So a reader can do the exam problems. Proposal: raise Floquet and the one-dimensional bifurcations to L3 in the skeleton, and keep Hopf at L2.
3. In T09.10 the "(L2)" after "Smale's horseshoe; hyperbolic sets; the cat map" is ambiguous. The map has the horseshoe (DYN-C-119) at L3, so I taught the horseshoe at L3 and hyperbolic sets and the cat map at L2.
4. The requires lists of T09.14 and T09.10 are incomplete. T09.14 relies on T09.03 (Fredholm alternative, used as the solvability condition), T09.05 (heat kernel) and T09.09 (van der Pol). T09.10 relies on T06.06 (Fourier series and Weyl) and T09.02 (Banach-Alaoglu, for Krylov-Bogolyubov). These units all come earlier in the path, so this is legal. I kept the skeleton's requires lists unchanged. Proposal: add T09.03 and T09.09 to T09.14's requires.
5. Moves and cast. I added moves and cast members beyond the skeleton, each used in a beat:
   - T09.09: COMPACTIFY (limit sets) and FIX (return maps).
   - T09.10: COMPACTIFY (Krylov-Bogolyubov), plus cast member `fibonacci-catalan` (golden-mean shift).
   - T09.14: TRANSFER and rosetta R3 (Laplace transform as the continuous generating function), plus cast member `delta-and-bump` (Green's functions).

   Proposal: add R3 to T09.14's row in `rosetta.md`.
6. T09.14 is 12 hours for about ten L3 methods, which is dense. 14 hours would be more realistic.

## (c) Mathematical points where I was unsure
- T09.09 P8, the Strogatz-type system $x'=x-y-x(x^2+5y^2)$, $y'=x+y-y(x^2+y^2)$. A numerical root search found that the origin is the only equilibrium in $[-1.5,1.5]^2$, so there is none in the annulus. The hand proof that no equilibrium lies in the annulus works by substituting $x=y(r^2-1)$ and checking that a one-variable function keeps its sign. This is doable but fiddly. The builder should write out that proof in the solution.
- T09.09 P11. The first Lyapunov coefficient formula is quoted from Guckenheimer-Holmes [from memory]. I cross-checked the value $-3/8$ by averaging, since $\overline{\cos^4}=3/8$, and the two agree.
- T09.10 P7. The threshold $\mu>2+\sqrt5$ for $|f'|>1$ on $f^{-1}[0,1]$ is the standard one (Devaney) [from memory].
- T09.14 P1. Computed: the best truncation is at $n=9$, with error $1.8\times10^{-4}$, and $S(0.1)=0.915633$.
- T09.14 P12. The exact solutions $\sqrt{1+x}\,J_{\pm1/4}(\lambda(1+x)^2/2)$ come from the standard Bessel reduction of $y''+k^2z^2y=0$ [from memory].
