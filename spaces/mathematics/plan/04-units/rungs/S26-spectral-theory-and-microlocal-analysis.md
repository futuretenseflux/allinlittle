---
id: S26
title: 'Spectral theory and microlocal analysis'
kind: shared
hours: 24
requires: [T09.04, T09.08]
destinations: [D-SP, D-FA, D-AP, D-MP, D-DG, D-CA]
moves_used: [SPLIT, EXTREMIZE, LOCALIZE, APPROXIMATE, LINEARIZE, TRANSFER]
cast: [oscillator, string-drum-rod, delta-and-bump, function-spaces]
sources: ['M. Reed and B. Simon, Methods of Modern Mathematical Physics, vols. I-IV, Academic Press, 1972-1979', 'G. Teschl, Mathematical Methods in Quantum Mechanics, 2nd ed., Graduate Studies in Mathematics 157, AMS, 2014', 'P. D. Hislop and I. M. Sigal, Introduction to Spectral Theory, Applied Mathematical Sciences 113, Springer, 1996', 'M. Zworski, Semiclassical Analysis, Graduate Studies in Mathematics 138, AMS, 2012', 'A. Grigis and J. Sjostrand, Microlocal Analysis for Differential Operators, LMS Lecture Note Series 196, Cambridge University Press, 1994', 'L. Hormander, The Analysis of Linear Partial Differential Operators I and III, Springer, 1983 and 1985']
---
# S26 Spectral theory and microlocal analysis

## Purpose
The reader can set up a differential operator as a self-adjoint operator, locate its spectrum, count its eigenvalues, and analyze it locally in position and frequency at once. Afterwards they can read papers on Schrödinger operators, spectral geometry, scattering and semiclassical analysis.

## Reader arrives knowing
- The spectral theorem for bounded self-adjoint operators, functional calculus; unbounded, closed, symmetric and self-adjoint operators defined; Stone's theorem (L2); the quantum oscillator (T09.04).
- Compact operators and Fredholm theory (T09.03).
- Sobolev spaces, weak solutions, elliptic regularity by difference quotients (T09.07, T09.08).
- Stationary phase (T09.14); the Fourier transform and distributions (T06.07).

## Narrative arc
- Hook: $-i\,d/dx$ on $[0,1]$ looks self-adjoint, yet it has no real spectrum theory until a boundary condition is chosen, and each choice gives a different spectrum.
- Turn: quadratic forms choose the extension, min-max reads off eigenvalues, and Dirichlet-Neumann bracketing proves Weyl's law: eigenvalue counts see only volume.
- Payoff: pseudodifferential operators make "locally in phase space" precise, so singularities and high-energy eigenfunctions follow the classical flow.

## Beats
1. [NEW] Unbounded self-adjoint operators: adjoints, deficiency indices and von Neumann's extension theory (L2), essential self-adjointness, Kato-Rellich. Spectral theorem in multiplication form proved. Kernel: apply the bounded theorem to the resolvent $(A+i)^{-1}$, a normal operator, and transport back.
2. [NEW] Quadratic forms: closed semibounded forms correspond to self-adjoint operators; Friedrichs extension; Dirichlet and Neumann Laplacians as the forms on $H^1_0$ and $H^1$; KLMN (L1).
3. [MOVE:EXTREMIZE] Min-max principle; Dirichlet-Neumann bracketing; Weyl's law $N(\lambda)\sim(2\pi)^{-n}\omega_n|\Omega|\lambda^{n/2}$ proved. Kernel: cubes are explicit; inner cubes undercount and outer cubes overcount by min-max.
4. [NEW] Schrödinger operators $-\Delta+V$: Weyl's criterion; essential spectrum stable under relatively compact perturbations; hydrogen bound states (L2); HVZ and Cwikel-Lieb-Rozenblum (L1). Analytic perturbation theory and the Rayleigh-Schrödinger series (L2).
5. [NEW] Scattering (L2): wave operators, existence by Cook's method, asymptotic completeness stated; absolutely continuous, singular continuous and point spectrum; RAGE theorem (L1).
6. [MOVE:LOCALIZE] Pseudodifferential operators: symbol classes $S^m$, quantization, composition and adjoint by asymptotic expansion (L2, from stationary phase), Calderón-Vaillancourt stated; elliptic parametrix and elliptic regularity. Kernel: invert the principal symbol, correct order by order, sum asymptotically.
7. [NEW] Wavefront sets: definition by localized Fourier decay; microlocal elliptic regularity; propagation of singularities for real principal type operators (L2). Kernel: a positive commutator with an escape function along a bicharacteristic.
8. [MOVE:TRANSFER] Semiclassical analysis (L2): $h$-quantization; the dictionary between classical and quantum (symbols and operators, flows and propagators); Egorov's theorem; Weyl's law with $h$; quasimodes; quantum ergodicity stated (L1).

## Problems
**P1** [discover · classify · tags: EXTREMIZE] @beat-1 — For $T=-i\,d/dx$ on $C_c^\infty(0,1)$, compute $T^*$, show the deficiency indices are $(1,1)$, and find all self-adjoint extensions: $\psi(1)=e^{i\theta}\psi(0)$. Compute each spectrum. *Why:* boundary conditions are choices of extension.
**P2** [wield · prove · tags: EXTREMIZE] @beat-2 — On $[0,\pi]$ compute the Dirichlet and Neumann eigenvalues from their forms, and prove $\mu_k\le\lambda_k$ by min-max. *Why:* the inequality that drives bracketing.
**P3** [forge · prove · tags: EXTREMIZE, BOUND] @beat-3 — Prove Weyl's law for a rectangle by counting lattice points in a quarter ellipse, then for a general bounded planar domain by bracketing with squares. *Why:* the reader proves Weyl's law.
**P4** [wield · prove · tags: APPROXIMATE] @beat-4 — Build approximate eigenfunctions $R^{-n/2}e^{2\pi ix\cdot\xi}\chi(x/R)$ to show the spectrum of $-\Delta$ on $\mathbb{R}^n$ is $[0,\infty)$. *Why:* Weyl's criterion in use.
**P5** [wield · compute · tags: SPLIT] @beat-4 — Show $\psi=e^{-|x|}$ satisfies $-\Delta\psi-\frac{2}{|x|}\psi=-\psi$ on $\mathbb{R}^3$. Why is $-1$ the bottom of the spectrum? *Why:* the hydrogen ground state; a bound state below the essential spectrum.
**P6** [forge · construct · tags: LOCALIZE] @beat-6 — For $P=-\sum a_{ij}(x)\partial_i\partial_j$ elliptic with smooth coefficients, build $Q$ with symbol $\chi(\xi)/(a_{ij}\xi_i\xi_j)$ and show $PQ-I$ has order $-1$; iterate to a parametrix. *Why:* the construction behind elliptic regularity.
**P7** [wield · compute · tags: LOCALIZE] @beat-7 — Compute the wavefront sets of $\delta_0$ and of $\mathbf 1_{\{x_1>0\}}$ in $\mathbb{R}^n$. *Why:* singularities have directions.
**P8** [connect · compute · tags: TRANSFER] @beat-8 — For $-h^2\partial_x^2+x^2$, eigenvalues are $h(2k+1)$. Count those $\le E$ and compare with the phase-space area of $\{\xi^2+x^2\le E\}$ divided by $2\pi h$. *Why:* semiclassical Weyl law checked on the cast's oscillator.

## Leaves the reader with
- Terms: deficiency indices; essential self-adjointness; closed form, Friedrichs extension; min-max; bracketing; essential and discrete spectrum; Weyl sequence; wave operator; symbol, principal symbol, pseudodifferential operator, parametrix; wavefront set; bicharacteristic; semiclassical quantization; quasimode.
- Notation: $D(A)$, $n_\pm$, $N(\lambda)$, $\sigma_{\rm ess}$, $\sigma_{\rm disc}$, $\Omega_\pm$, $S^m$, $\operatorname{Op}(a)$, $\operatorname{Op}_h(a)$, $\operatorname{WF}(u)$.
- Results: spectral theorem for unbounded operators (resolvent is normal). Form representation theorem. Min-max. Weyl's law (bracketing by cubes). Weyl's criterion and stability of essential spectrum. Elliptic parametrix (invert the symbol). Propagation of singularities and Egorov (positive commutator; symbols follow the flow) (L2). Quantum ergodicity (L1).

## Removal test
D-SP loses its foundation. D-AP loses microlocal methods for wave equations. D-MP loses the mathematics of Schrödinger operators; D-DG loses spectral geometry and Weyl's law; D-FA loses unbounded operator theory; D-CA loses pseudodifferential operators.

## Builder notes
Teschl (free online) for beats 1 to 5, with Reed-Simon IV section XIII.15 for bracketing; Hislop-Sigal for scattering; Grigis-Sjöstrand for beats 6 and 7; Zworski chapters 4, 11 and 15 for beat 8. Pitfall: Zworski uses $e^{ix\xi/h}$ without $2\pi$; state the convention change from the trunk's Fourier normalization explicitly.
