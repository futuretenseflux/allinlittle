---
id: R-CV-01
title: 'Several complex variables and the d-bar problem'
kind: field
hours: 24
requires: [S08, S07, S01]
destinations: [D-CV]
moves_used: [EXTEND, DUALIZE, BOUND, LOCALIZE, EXTREMIZE]
cast: [hyperbolic-plane, sphere, projective-plane]
sources: ['Hormander, An Introduction to Complex Analysis in Several Variables (3rd ed., North-Holland, 1990)', 'Demailly, Complex Analytic and Differential Geometry (online book, Institut Fourier)', 'Krantz, Function Theory of Several Complex Variables (2nd ed., AMS Chelsea, 2001)', 'Berndtsson and Lempert, A proof of the Ohsawa-Takegoshi theorem with sharp estimates, arXiv:1407.4946', 'Guan and Zhou, A solution of an L2 extension problem with optimal estimate and applications, arXiv:1310.7169']
---
# R-CV-01 Several complex variables and the d-bar problem

## Purpose
After this rung the reader can explain why several complex variables is not one variable repeated, can solve $\bar\partial u=f$ with weighted $L^2$ estimates, and can use the resulting extension theorems and multiplier ideals. It opens the research literature on $L^2$ methods, the Ohsawa-Takegoshi theorem and its sharp forms, and Kobayashi hyperbolicity.

## Reader arrives knowing
- Holomorphic functions, Cauchy's theorem and the Riemann mapping theorem in one variable (T07.01 to T07.05).
- Dolbeault cohomology, Hermitian and Kahler metrics, the Kahler identities (S08).
- Elliptic regularity and Hilbert-space methods on manifolds (S07, T09.04).
- Sheaves and coherent sheaves in outline (S01).

## Narrative arc
- Hook: in one variable any domain can be the natural domain of a holomorphic function. In two variables, a function holomorphic on a shell around a ball extends to the whole ball. The domain "knows" which functions it carries.
- Turn: the right domains are pseudoconvex. To prove that a pseudoconvex domain is a domain of holomorphy one must solve $\bar\partial u=f$ with control, and Hormander's weighted $L^2$ estimate solves it by duality.
- Payoff: the Levi problem, Ohsawa-Takegoshi extension, multiplier ideals and Nadel vanishing, and the sharp constants of the Suita conjecture.
- Cliffhanger: openness of the multiplier ideals themselves.

## Beats
1. [MOVE:EXTEND] Hartogs phenomenon; domains of holomorphy; holomorphic convexity; the Cartan-Thullen theorem (L2). Ball and bidisc are not biholomorphic, by Cartan's uniqueness theorem for circular domains (L2). Kernel: a Cauchy integral in one variable, depending holomorphically on the other variable, supplies the extension.
2. [NEW] Plurisubharmonic functions; the Levi form; pseudoconvexity; equivalence of the definitions for smooth domains (L2); the Levi problem stated.
3. [MOVE:DUALIZE] The $\bar\partial$-problem in one variable by the Cauchy transform; in several variables the compatibility $\bar\partial f=0$; Hormander's $L^2$ estimate for $\bar\partial$ on a pseudoconvex domain with weight $e^{-\varphi}$ and $\varphi$ strictly psh (L3). The proof: the Morrey-Kohn-Hormander identity bounds $\|\bar\partial^*_\varphi\alpha\|^2+\|\bar\partial\alpha\|^2$ below by $\int i\partial\bar\partial\varphi(\alpha,\alpha)e^{-\varphi}$; then Riesz representation gives the solution. Solves the Levi problem (L2).
4. [MOVE:BOUND] The Ohsawa-Takegoshi extension theorem: a holomorphic function on a hypersurface with finite weighted $L^2$ norm extends with a controlled norm (L2, idea through the twisted $\bar\partial$ equation); sharp constants (Blocki, Guan-Zhou, Berndtsson-Lempert) and the Suita conjecture relating the Bergman kernel to the logarithmic capacity (L1).
5. [MOVE:LOCALIZE] Multiplier ideal sheaves $\mathcal J(\varphi)$: the germs $f$ with $|f|^2e^{-\varphi}$ locally integrable; coherence by Hormander and Noetherianity of the local ring (L2); Nadel vanishing and Kodaira vanishing as consequences (L2). Demailly's openness conjecture, proved in the strong form by Guan and Zhou (L1).
6. [NEW] Kobayashi pseudometric and hyperbolicity: Schwarz-Pick as the one-variable case (RETURN:hyperbolic-plane); Brody's theorem (L2); the Green-Griffiths-Lang conjectures stated (L1).

## Problems
**P1** [forge · prove · tags: EXTEND] @beat-1 — Let $f$ be holomorphic on the bidisc $\mathbb D^2$ minus the closed smaller bidisc of radius $1/2$. Show by a Cauchy integral in the second variable that $f$ extends to $\mathbb D^2$. *Why:* the first genuine difference between one and several variables.
**P2** [probe · prove · tags: CPX-T-017] @beat-1 — Show that the ball and the bidisc in $\mathbb C^2$ are not biholomorphic. (Hint: both have transitive automorphism groups, so a biholomorphism may be normalized to fix $0$; by Cartan's theorem it is then linear.) *Why:* the Riemann mapping theorem fails in two variables; Poincare's argument.
**P3** [wield · compute · tags: EXTEND] @beat-2 — Compute the Levi form of $\{{\rm Im}\,w>|z|^2\}$ and of $\{\tfrac12<|z|<1\}\subseteq\mathbb C^2$ along each boundary component, and say which is pseudoconvex. *Why:* the criterion used on examples.
**P4** [forge · prove · tags: DUALIZE] @beat-3 — In one variable, for compactly supported smooth $a$ and smooth $\varphi$, show $\int|a_z-\varphi_za|^2e^{-\varphi}=\int|a_{\bar z}|^2e^{-\varphi}+\int\varphi_{z\bar z}|a|^2e^{-\varphi}$, and deduce the Hormander inequality for $\bar\partial$ on $\mathbb C$. *Why:* the kernel of the whole method, in the simplest case.
**P5** [wield · compute · tags: DUALIZE] @beat-3 — With $\varphi=|z|^2$ on $\mathbb C$, solve $\bar\partial u=1$ by $u=\bar z$ and check how close it comes to the bound $\int|u|^2e^{-\varphi}\le\int|f|^2e^{-\varphi}$. *Why:* a worked estimate, showing the constant is attained.
**P6** [wield · compute · tags: LOCALIZE] @beat-5 — Show the multiplier ideal of $\varphi=c\log|z|^2$ in $\mathbb C^n$ at the origin is the power $\mathfrak m^{\lfloor c-n\rfloor+1}$ of the maximal ideal. *Why:* the simplest multiplier ideals, and a model for the jumping numbers met in D-AG.
**P7** [connect · prove · tags: CPX-T-017] @beat-6 — From the Schwarz-Pick lemma show that the Kobayashi pseudometric of the disc is the Poincare metric, and that of $\mathbb C$ vanishes. *Why:* the one-variable origin of hyperbolicity.

## Leaves the reader with
- Terms: domain of holomorphy, pseudoconvex, plurisubharmonic, Levi form, weighted $L^2$ space, multiplier ideal, Kobayashi pseudometric.
- Results: Hartogs extension; Hormander's $L^2$ estimate (kernel: the Morrey-Kohn-Hormander identity plus Riesz representation); the solution of the Levi problem; Ohsawa-Takegoshi extension (statement and idea); Nadel vanishing; strong openness (statement).

## Removal test
Without it D-CV has no entry to its main modern subject; D-AG loses the analytic route to vanishing theorems and multiplier ideals; D-DG loses the analytic base of Kahler geometry.

## Builder notes
Hormander for beats 1 to 4; Demailly for beats 4 to 6. Pitfall: normalizations of $dd^c$ and of the weight ($e^{-\varphi}$ versus $e^{-2\varphi}$). Check the exact hypotheses of Ohsawa-Takegoshi in the sharp form against Berndtsson-Lempert.
