---
id: S22
title: 'Harmonic analysis: the real-variable toolkit'
kind: shared
hours: 24
requires: [T06.08, T06.07]
destinations: [D-CA, D-AP, D-NTB, D-PR, D-FA, D-CV]
moves_used: [DENSIFY, LOCALIZE, SPLIT, DUALIZE, BOUND, APPROXIMATE]
cast: [delta-and-bump, gaussian-bell, function-spaces, sphere]
sources: ['L. Grafakos, Classical Fourier Analysis, 3rd ed., Graduate Texts in Mathematics 249, Springer, 2014', 'L. Grafakos, Modern Fourier Analysis, 3rd ed., Graduate Texts in Mathematics 250, Springer, 2014', 'E. M. Stein, Harmonic Analysis: Real-Variable Methods, Orthogonality, and Oscillatory Integrals, Princeton University Press, 1993', 'J. Duoandikoetxea, Fourier Analysis, Graduate Studies in Mathematics 29, AMS, 2001', 'C. Demeter, Fourier Restriction, Decoupling, and Applications, Cambridge Studies in Advanced Mathematics 184, Cambridge University Press, 2020']
---
# S22 Harmonic analysis: the real-variable toolkit

## Purpose
The reader can prove $L^p$ bounds for the operators that run through analysis: maximal functions, singular integrals, square functions, Fourier multipliers and oscillatory integrals. Afterwards they can read papers on singular integrals, restriction and decoupling, the harmonic analysis inside PDE (S24), and the exponential-sum estimates of analytic number theory.

## Reader arrives knowing
- The Hardy-Littlewood maximal function, Vitali covering, weak $(1,1)$ and Lebesgue differentiation (T06.08).
- The Fourier transform on $\mathbb{R}^n$, Plancherel, distributions and principal values; Hausdorff-Young stated (T06.07).
- $L^p$ spaces, duality and Riesz-Thorin and Marcinkiewicz stated without proof (T06.04).
- Stationary phase as a formal method (T09.14); Calderón-Zygmund $W^{2,p}$ estimates named (T09.08).
- Dvir's finite-field Kakeya theorem (T11.04).

## Narrative arc
- Hook: the Hilbert transform is bounded on $L^2$ by Plancherel, yet maps $\mathbf 1_{[0,1]}$ to a function with logarithmic spikes and a $1/x$ tail. Is it bounded on $L^p$ at all?
- Turn: cut $f$ at a height into a good part (use $L^2$) and a bad part with mean zero on disjoint cubes (use cancellation of the kernel). One decomposition, then interpolation, gives every $1<p<\infty$.
- Payoff: the same split-and-cancel scheme gives square functions and multipliers; curvature, through oscillatory integrals, opens the restriction and Kakeya problems, where the field works now.

## Beats
1. [MOVE:DENSIFY] Interpolation proved: Riesz-Thorin by the three lines lemma, Marcinkiewicz by cutting $f$ at height $t$. Kernels: $\log\|T\|_{p\to q}$ is convex in $(1/p,1/q)$ because analytic families obey three-lines; weak bounds at both ends integrate to a strong bound between. Hausdorff-Young and Young now proved.
2. [MOVE:LOCALIZE] Covering in depth: dyadic cubes, the dyadic maximal function, Besicovitch (L2). The Calderón-Zygmund decomposition $f=g+\sum b_Q$. Kernel: stop at the maximal dyadic cubes whose average exceeds $t$; their total measure is at most $\|f\|_1/t$.
3. [NEW] Singular integrals: the Hilbert and Riesz transforms; the Calderón-Zygmund theorem ($L^2$ bound plus Hörmander's smoothness condition gives weak $(1,1)$, hence $L^p$ for $1<p<\infty$ by interpolation and duality). Kernel: on each bad cube, mean zero lets kernel smoothness pay; the enlarged cubes are thrown away. Payoff: $\|\partial_i\partial_ju\|_p\le C_p\|\Delta u\|_p$.
4. [MOVE:SPLIT] Littlewood-Paley theory: dyadic frequency pieces, the square function $\|Sf\|_p\approx\|f\|_p$, Bernstein inequalities, the Mikhlin-Hörmander multiplier theorem (L2 proof). Kernel: the square function is a vector-valued singular integral.
5. [MOVE:DUALIZE] Hardy space $H^1$ (atomic) and BMO: the endpoint substitutes for $L^1$ and $L^\infty$; singular integrals map $H^1\to L^1$ and $L^\infty\to\mathrm{BMO}$; John-Nirenberg proved by iterated Calderón-Zygmund decomposition; Fefferman's duality $(H^1)^*=\mathrm{BMO}$ (L2).
6. [MOVE:BOUND] Oscillatory integrals: van der Corput's lemma, stationary phase with error bounds in one and several variables (Morse lemma), decay $|\widehat{\sigma}(\xi)|\le C|\xi|^{-(n-1)/2}$ for surface measure on the sphere. Kernel: integrate by parts where the phase moves fast; the region where it is slow is short.
7. [NEW] Restriction and Kakeya (L2): the restriction conjecture; Tomas-Stein proved by $TT^*$, decay of $\widehat\sigma$ and interpolation; the Knapp example shows the exponent is sharp; Besicovitch sets of measure zero; the Kakeya conjecture and its link to restriction stated.
8. [NEW] Decoupling (L1): the Bourgain-Demeter $\ell^2$ decoupling theorem for the paraboloid stated, and its use to prove the Vinogradov mean value conjecture (Bourgain-Demeter-Guth).

## Problems
**P1** [forge · prove · tags: DENSIFY] @beat-1 — Prove the three lines lemma, then derive Hausdorff-Young $\|\hat f\|_{p'}\le\|f\|_p$ for $1\le p\le2$ from the cases $p=1$ and $p=2$. *Why:* the reader proves the interpolation theorem that the trunk only stated.
**P2** [forge · prove · tags: LOCALIZE] @beat-2 — Carry out the Calderón-Zygmund decomposition of $f\in L^1(\mathbb{R}^n)$ at height $t$; show $|g|\le2^nt$ and $\|g\|_2^2\le2^nt\|f\|_1$. *Why:* the stopping-time argument used in every later beat.
**P3** [probe · counterexample · tags: BOUND] @beat-3 — Compute the Hilbert transform of $\mathbf 1_{[a,b]}$ and show it lies in no $L^1$ and in no $L^\infty$ neighborhood of the endpoints. *Why:* the endpoints really fail, which is why weak $(1,1)$ and BMO are needed.
**P4** [wield · prove · tags: SPLIT] @beat-3 — Using Riesz transforms, prove $\|\partial_i\partial_ju\|_p\le C_p\|\Delta u\|_p$ for $u\in C_c^\infty(\mathbb{R}^n)$, $1<p<\infty$. *Why:* the bridge from singular integrals to the elliptic regularity of T09.08.
**P5** [forge · prove · tags: SPLIT, BOUND] @beat-4 — With a smooth partition $\sum_j\psi(2^{-j}\xi)^2=1$, prove $\|Sf\|_2=\|f\|_2$; then prove Bernstein's inequality $\|f\|_\infty\le CR^{n/p}\|f\|_p$ when $\hat f$ is supported in $|\xi|\le R$. *Why:* the two facts every Littlewood-Paley argument starts from.
**P6** [forge · prove · tags: BOUND] @beat-6 — Prove van der Corput: if $\varphi''\ge\lambda>0$ on $[a,b]$ then $|\int_a^be^{i\varphi}|\le8\lambda^{-1/2}$. Deduce $|\widehat\sigma(\xi)|\le C|\xi|^{-1/2}$ for the circle. *Why:* curvature turned into decay.
**P7** [probe · counterexample · tags: BOUND] @beat-7 — Knapp example: test $g=\mathbf 1$ on a cap of radius $\delta$ to show that $\|\widehat{g\,d\sigma}\|_{L^q(\mathbb{R}^n)}\le C\|g\|_{L^2(S^{n-1})}$ forces $q\ge2(n+1)/(n-1)$. *Why:* shows Tomas-Stein is sharp.
**P8** [connect · explain · tags: APPROXIMATE] @beat-7 — Recall Dvir's proof for Kakeya sets in $\mathbb F_q^n$ (T11.04). Say which step has no Euclidean analog and what tubes of width $\delta$ change. *Why:* places the finite-field model beside the real problem.

## Leaves the reader with
- Terms: Calderón-Zygmund decomposition, kernel, operator; Hörmander condition; Hilbert and Riesz transforms; Littlewood-Paley pieces, square function; Fourier multiplier; Hardy space $H^1$, atom, BMO; van der Corput lemma; extension operator; restriction, Kakeya and decoupling conjectures; Knapp example.
- Notation: $H$, $R_j$, $P_j$ or $\Delta_j$, $Sf$, $\|\cdot\|_{\mathrm{BMO}}$, $\widehat{g\,d\sigma}$.
- Results: Riesz-Thorin and Marcinkiewicz (three lines; cut at height). Calderón-Zygmund theorem (mean zero on bad cubes pays for kernel smoothness). Littlewood-Paley inequality (vector-valued singular integral). John-Nirenberg (iterate the decomposition). Van der Corput (integrate by parts where the phase moves). Tomas-Stein ($TT^*$ plus decay). Mikhlin, Fefferman duality (L2). Decoupling (L1).

## Removal test
D-CA loses its foundation (restriction, Kakeya and weights all start here). D-AP loses the Strichartz and Littlewood-Paley machinery used by S24. D-NTB loses van der Corput, stationary phase and the decoupling route to Vinogradov. D-FA and D-PR lose interpolation and square functions; D-CV loses BMO and $H^p$ as endpoint spaces.

## Builder notes
Follow Grafakos (Classical) for beats 1 to 4, Stein 1993 chapters IV and VIII for BMO and oscillatory integrals, and Demeter's book for beats 7 and 8. Duoandikoetxea is the right density for a 24-hour rung. At build time, check the state of Kakeya: Wang and Zahl's preprint arXiv:2502.17655 (2025) claims the Kakeya set conjecture in $\mathbb{R}^3$; report its status, not as settled unless refereed. Pitfall: keep the Fourier normalization of the conventions, so Plancherel has no constants.
