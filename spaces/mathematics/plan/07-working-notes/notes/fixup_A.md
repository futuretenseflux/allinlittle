# Fix-up batch A

All seven files validate with 0 errors and 0 warnings. Every spec is under 1,900 words after the front matter. No `hours:` were changed.

## T04.07 Power series and the exponential (1888 words)
- New beat 9 [NEW] (L2): antiderivatives with exp, log, trig, arctan, arcsin; integration by parts; $e^{ax}\cos bx$ through complex exponentials; partial fractions given a real factorization (existence by Bezout, idea only); choosing a technique.
- New P12 (wield, compute): $\int_0^1dx/(1+x^3)=\tfrac13\log2+\pi/(3\sqrt3)$ and four integrals where the reader chooses the technique (answers checked). Problem count is now 12.
- Scales now include integrals. "Arrives knowing" gains T01.09 (polynomial division and Bezout). "Leaves" gains the term partial fractions and an L2 result. Builder note: no reduction formulas for $k\ge2$, no trigonometric substitution. Two builder notes shortened.
- Newly claimed: SCH-T-044, SCH-P-040 (both L2 in the map).

## T04.06 The integral
- Builder note: trigonometric substitution moved from "excluded here" (which implied it comes in T04.07) to "excluded from the trunk altogether". This was a one-phrase edit. Nothing else in the file promised it.

## T04.08 Functions as points (1754 words)
- Beat 4: Stone-Weierstrass raised to L3. It now includes the lattice form and a kernel: approximating $|t|$ makes the closure a lattice; match at pairs of points; finite min, then finite max, by compactness.
- P4 rewritten (forge, prove): prove the lattice step ($|f|\in\mathcal A$). Then apply the theorem to show sums $\sum g_i(x)h_i(y)$ are dense in $C([0,1]^2)$, and that even polynomials are dense in $C[0,1]$ but not in $C[-1,1]$. The moment-problem part was removed.
- "Leaves" now has an L3 result with its kernel and the term separating points. The builder note now asks for the full real proof.
- Newly claimed: ANA-C-026 (L3).

## T04.12 Differential equations: a first encounter (1865 words)
- Beat 6 extended: variable-coefficient $y''+py'+qy=0$, the Wronskian, Abel's formula (kernel $W'=-pW$), independence if and only if $W\ne0$, and reduction of order.
- P2 rewritten: it keeps the integrating-factor example and adds $x^2y''-3xy'+4y=0$ ($y_1=x^2$, $W=Cx^3$, $y_2=x^2\log x$, checked) plus a proof of the Wronskian criterion. The separable example $y'=xy^2$ was dropped (P4 and Gate 1 still cover separable equations).
- "Leaves" updated. Stakes, Removal test and builder notes tightened.
- Newly claimed: DYN-C-037 (L3). Not claimed: DYN-C-024 (Wronskian and Liouville-Abel formula, L3). This unit now teaches it, but T09.09 already claims it, so I left it there.

## T09.03 Compact operators and Fredholm theory (1894 words)
- Beat 9 (RETURN:string-drum-rod) extended with Sturm theory:
  - Sturm separation (L3, kernel: $pW$ is nonzero and $u_1'$ changes sign).
  - Sturm comparison (L3, kernel: integrate $(p(u_1'u_2-u_1u_2'))'=(q_2-q_1)u_1u_2$).
  - Prufer angle $\theta'=\cos^2\theta/p+q\sin^2\theta$ (L2).
  - Oscillation theorem (L2).
- P12 replaced (forge, prove): prove comparison and deduce separation. Then, for $-u''+xu=\lambda u$ with Dirichlet conditions, show $n^2\pi^2\le\lambda_n\le n^2\pi^2+1$ by zero counting against $\sin n\pi x$ (argument checked). The old Rayleigh bound $\lambda_1\le\pi^2+\frac12$ is kept as a comparison.
- Builder note "Sturm comparison and oscillation belong to ODE theory" removed. To stay under the limit I tightened Purpose, Stakes, Payoff, beat 8, beat 10, diagrams, scales, the Removal test, builder notes and several problem *Why* lines.
- Newly claimed: DYN-C-043, DYN-C-044 (L3), DYN-C-045, DYN-C-046 (L2), DYN-T-022, DYN-P-015 (L3).
- Weak point: no problem uses the Prufer angle directly. It appears in beat 9 only, and the oscillation theorem (L2) is used in P12.

## T09.06 Waves, characteristics and shocks (1893 words)
- Beat 1 extended (L2): Charpit characteristic strips, the noncharacteristic condition, local existence, complete integrals and envelopes (general and singular integrals).
- Beat 4 extended (L2):
  - Hamilton-Jacobi equations and the Hopf-Lax formula, with the least-action proof idea.
  - The Lax-Oleinik formula as the entropy solution for uniformly convex flux.
- Beat 10: the L1 mention of Hamilton-Jacobi removed (it is now taught at L2).
- New P12: complete integral and envelope for the eikonal equation ($\sqrt{x^2+y^2}$). Hopf-Lax for $u_t+\frac12u_x^2=0$ with $g=\pm|x|$; differentiating gives Burgers' rarefaction and stationary shock (all checked).
- "Arrives knowing" gains the Legendre transform (T08.09, T09.02). Purpose, Terms and Results updated. The ladder-deferral builder note was replaced by an L2 scope note (no viscosity solutions). Prose was tightened in several places.
- Newly claimed: PDE-C-010, PDE-C-011, PDE-C-017, PDE-C-020 (all L2).

## T09.07 Sobolev spaces and weak solutions (1773 words)
- Beat 4 extended: Gagliardo-Nirenberg interpolation (L2), with exponents forced by scaling and the proof idea. Two models: $\|u'\|_2^2\le\|u\|_2\|u''\|_2$, and Ladyzhenskaya $\|u\|_4^2\le2\|u\|_2\|Du\|_2$ in $\mathbb{R}^2$ (the use: the Navier-Stokes nonlinearity, T09.15).
- P4 extended: derive Ladyzhenskaya by applying P4's inequality to $u^2$, and check the exponent by scaling. Tag PDE-T-026 added.
- Terms and Results updated.
- Newly claimed: PDE-C-102 (L2).
