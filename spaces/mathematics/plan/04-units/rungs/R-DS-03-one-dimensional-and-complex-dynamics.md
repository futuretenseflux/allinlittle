---
id: R-DS-03
title: 'One-dimensional and complex dynamics'
kind: field
hours: 22
requires: [T07.05, T09.10]
destinations: [D-DS]
moves_used: [COMPACTIFY, DEFORM, ENCODE, LINEARIZE, FIX, TRANSFER]
cast: [maps-of-circle, sphere, cantor-set, hyperbolic-plane]
sources: ['Milnor, Dynamics in One Complex Variable, 3rd edition, Annals of Mathematics Studies 160, Princeton University Press, 2006', 'Carleson and Gamelin, Complex Dynamics, Springer, 1993', 'de Melo and van Strien, One-Dimensional Dynamics, Springer, 1993', 'Kozlovski, Shen and van Strien, Density of hyperbolicity in dimension one, Ann. of Math. 166 (2007)', 'Buff and Cheritat, Quadratic Julia sets with positive area, arXiv:math/0605514', 'Avila and Lyubich, Lebesgue measure of Feigenbaum Julia sets, arXiv:1504.02986']
---
# R-DS-03 One-dimensional and complex dynamics

## Purpose
Iterating a single map of an interval or of the Riemann sphere is the simplest nonlinear dynamics and the best understood. The rung teaches the combinatorics of interval maps (Sharkovskii, kneading), the Fatou-Julia dichotomy, the Mandelbrot set, and the tools (holomorphic motions, quasiconformal surgery, renormalization) that connect the real and complex theories. Afterwards the reader can read about density of hyperbolicity, Julia sets of positive area and the local connectivity of the Mandelbrot set.

## Reader arrives knowing
- Normal families, Montel's theorem, the Riemann mapping theorem, automorphisms of the disc and the Riemann sphere (T07.05, T07.01).
- The doubling map, the logistic family, period doubling, the horseshoe (T09.10).
- Hyperbolic metrics and the Schwarz lemma (T07.05, T02.08).
- Newton's method and fixed-point multipliers (T04.05, T09.09).

## Narrative arc
- Hook: The family $z\mapsto z^2+c$ has a single parameter and a picture, the Mandelbrot set, that contains every phenomenon: periodic attractors, chaos, period doubling, infinitely many copies of itself.
- Turn: The real slice and the complex plane are two views of one family. Complex methods (normal families, conformal maps) prove real theorems; real combinatorics (kneading, renormalization) describes complex pictures.
- Payoff: hyperbolicity is dense among real quadratics; the Feigenbaum and Yoccoz theories explain universality and local connectivity; and Julia sets of positive area exist.

## Beats
1. [MOVE:ENCODE] Interval maps. Sharkovskii's theorem (a period-3 point forces all periods); kneading sequences of unimodal maps as an invariant; topological entropy and monotonicity of entropy in the real quadratic family (Milnor-Thurston, Douady-Hubbard, Sullivan) [from memory; check attribution]. Kernel (Sharkovskii): a periodic orbit forces covering relations among intervals, read as a directed graph. (L3 for the period-3 case, L2 in general.)
2. [NEW] Period doubling and renormalization. A unimodal map is renormalizable if some iterate restricted to a smaller interval is again unimodal; the Feigenbaum fixed point of the renormalization operator and its unstable manifold explain universal scaling constants (L2; Sullivan, McMullen, Lyubich).
3. [MOVE:COMPACTIFY] The Fatou-Julia dichotomy for rational maps $f\colon\hat{\mathbb C}\to\hat{\mathbb C}$: the Fatou set as the largest open set where iterates form a normal family; the Julia set is perfect and the closure of repelling cycles; the multiplier of a cycle. Kernel (Montel): three omitted values force normality, so the Julia set is exactly where a neighborhood covers all but two points. Classification of periodic Fatou components: attracting, parabolic, Siegel disc, Herman ring (L2); Sullivan's no wandering domains and the role of critical points (statement, L1).
4. [MOVE:DEFORM] Holomorphic motions and the $\lambda$-lemma; structural stability of hyperbolic rational maps; quasiconformal conjugacy and surgery, the straightening theorem for polynomial-like maps of Douady-Hubbard (L2). Parameter space: the Mandelbrot set $M=\{c:\text{the orbit of }0\text{ stays bounded}\}$ is compact and connected, via the Boettcher coordinate and the Green function; external rays; hyperbolic components and the conjecture that they are dense (hyperbolicity). Kernel (connectedness): the conformal map $\Phi_M\colon\hat{\mathbb C}\setminus M\to\hat{\mathbb C}\setminus\overline{\mathbb D}$ is built by $\Phi_M(c)=\phi_c(c)$. (L3.)
5. [NEW] Fine structure. Yoccoz puzzles: the Julia set of a non-renormalizable quadratic polynomial with only repelling cycles is locally connected, and so is $M$ at such parameters (statement); MLC as the open conjecture (L1). Real quadratics: Jakobson's theorem (positive measure of parameters with an absolutely continuous invariant measure), and density of hyperbolicity in the real quadratic family (Kozlovski-Shen-van Strien; Lyubich-Graczyk-Swiatek, L1-L2).
6. [MOVE:TRANSFER] Positive area. Buff-Cheritat: quadratic polynomials with Julia sets of positive Lebesgue measure (Siegel parameters, Cremer). Avila-Lyubich: Feigenbaum quadratics with Julia sets of positive Lebesgue measure; this gives rational maps whose hyperbolic dimension differs from the Hausdorff dimension of the Julia set. Dictionary: Kleinian groups and rational maps (Sullivan's dictionary), with its failures. (L1.)

## Problems
**P1** [forge · prove · tags: ENCODE] @beat-1 — Prove that a continuous map of an interval with a periodic point of period 3 has periodic points of every period. *Why:* the covering-graph argument in its first case.
**P2** [wield · compute · tags: COMPUTE] @beat-1 — For $f_c(x)=x^2+c$ list the parameters $c\in[-2,\frac14]$ with a superattracting cycle of period 1, 2, 3, 4, and compute the first Feigenbaum ratio from the period-doubling parameters. *Why:* universality as numerics.
**P3** [forge · prove · tags: COMPACTIFY] @beat-3 — Prove that for $f_c$ the filled Julia set is $\{z:\ |f_c^n(z)|\not\to\infty\}$, that it is compact, and that $J$ is the boundary. *Why:* the escape radius argument.
**P4** [forge · prove · tags: DEFORM] @beat-4 — Show $M$ is contained in the disc $|c|\le2$ and that $c\in M$ iff the orbit of $0$ is bounded by $2$, then show $\hat{\mathbb C}\setminus M$ is connected via the Boettcher coordinate $\phi_c$. *Why:* connectedness of $M$ from the dynamical plane.
**P5** [probe · counterexample · tags: LINEARIZE] @beat-3 — For $c=\frac14$ and $c=-\frac34$ identify the parabolic fixed point and the shape of the Julia set; compare with $c=0$ and $c=-2$. *Why:* the boundary of hyperbolicity.
**P6** [wield · compute · tags: LINEARIZE] @beat-3 — Find the Julia set of the Newton map $z\mapsto z-\frac{z^3-1}{3z^2}$ numerically, identify the basins, and find the number of free critical points. *Why:* an important application and the role of critical orbits.
**P7** [connect · explain · tags: TRANSFER] @beat-6 — State precisely the Sullivan dictionary line "no wandering domains $\leftrightarrow$ Ahlfors finiteness" and one place where it fails. *Why:* a Rosetta stone between rational maps and Kleinian groups.

## Leaves the reader with
- Terms: kneading sequence, renormalization, Fatou and Julia set, multiplier, attracting, parabolic and Siegel cycle, Boettcher coordinate, Mandelbrot set, holomorphic motion, polynomial-like map, hyperbolic parameter, Yoccoz puzzle, MLC.
- Results: Sharkovskii (kernel: covering graph); Montel gives the Fatou-Julia dichotomy; $M$ is connected (kernel: $\Phi_M(c)=\phi_c(c)$); density of hyperbolicity in the real quadratic family (statement); existence of Julia sets of positive area.

## Removal test
Without it, D-DS loses one-dimensional and holomorphic dynamics; D-CV loses complex dynamics (a destination in its own right); D-NTB and D-MP lose iteration over $p$-adic fields, and renormalization, at the end of the climb.

## Builder notes
Follow Milnor for beats 3-5, de Melo-van Strien for beats 1-2 and 5. The positive-area results should be stated with their setting, nothing more. Check at build time the status of density of hyperbolicity in the complex quadratic family (the Fatou conjecture is open).
