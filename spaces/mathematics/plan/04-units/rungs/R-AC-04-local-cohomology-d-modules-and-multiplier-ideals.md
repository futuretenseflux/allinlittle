---
id: R-AC-04
title: 'Local cohomology, D-modules and multiplier ideals'
kind: field
hours: 22
requires: [S16, S03, R-AC-01]
destinations: [D-AC]
moves_used: [DUALIZE, LOCALIZE, TRANSFER, OBSTRUCT, DEFORM, BOUND]
cast: [polynomials, cubics, finite-fields]
sources: ['Iyengar, Leuschke, Leykin, Miller, Miller, Singh and Walther, Twenty-Four Hours of Local Cohomology, GSM 87, AMS, 2007', 'Brodmann and Sharp, Local Cohomology, 2nd ed., Cambridge Studies in Adv. Math. 136, Cambridge University Press, 2013', 'Coutinho, A Primer of Algebraic D-modules, LMS Student Texts 33, Cambridge University Press, 1995', 'Lazarsfeld, Positivity in Algebraic Geometry II, ch. 9 to 11, Springer, 2004', 'Hara and Yoshida, A generalization of tight closure and multiplier ideals, Trans. AMS 355 (2003), arXiv:math/0211008', 'Bhatt, Blickle, Lyubeznik, Singh and Zhang, Stabilization of the cohomology of thickenings, arXiv:1605.09492', 'Ma and Schwede, Singularities in mixed characteristic via perfectoid big Cohen-Macaulay algebras, arXiv:1806.09567']
---
# R-AC-04 Local cohomology, D-modules and multiplier ideals

## Purpose
The reader meets the three places where commutative algebra touches differential operators and analytic singularity theory: local cohomology as a measure of how an ideal fails to be a complete intersection, holonomic D-modules as the finiteness engine in characteristic $0$, and multiplier ideals as the characteristic-$0$ twin of test ideals. Afterwards the reader can read papers on Lyubeznik numbers, Bernstein-Sato polynomials, uniform symbolic powers, and the comparison of singularities across characteristics.

## Reader arrives knowing
- Local cohomology, depth and Cohen-Macaulay modules, Matlis duality (S16).
- Schemes, blow-ups and the language of resolutions of singularities, canonical sheaf (S03).
- Frobenius, F-purity, test ideals, F-regularity (R-AC-01).
- Derivatives and differential operators as operators on polynomial rings (T04.04, T10.03).

## Narrative arc
- Hook: for a prime ideal $I$ in a polynomial ring, how many equations cut out $V(I)$ set-theoretically? Local cohomology $H^i_I(R)$ vanishes above that number, so its nonvanishing is a lower bound. The classical example is a pair of skew lines in $\mathbb{P}^3$, which no two surfaces cut out, detected by $H^3_I\neq0$.
- Turn: $H^i_I(R)$ is not finitely generated, yet in characteristic $0$ it is a holonomic D-module, hence has finite length and finitely many associated primes. In characteristic $p$ the same finiteness comes from Frobenius.
- Payoff: Bernstein-Sato polynomials, multiplier ideals defined by a log resolution, Skoda and Briancon-Skoda, uniform bounds on symbolic powers (Ein-Lazarsfeld-Smith and Hochster-Huneke), and the comparison $\tau(\mathfrak a^t)=\mathcal J(\mathfrak a^t)$ after reduction modulo large $p$ (Hara-Yoshida).
- Cliffhanger: in mixed characteristic neither a log resolution nor Frobenius is available, and perfectoid big Cohen-Macaulay algebras (R-AC-02) supply a candidate definition of a multiplier ideal.

## Beats
1. [MOVE:DUALIZE] Local cohomology as derived functor of $\Gamma_I$, by Cech complexes (L3) and by $\varinjlim\operatorname{Ext}(R/I^n,-)$; Matlis duality and the local duality theorem (L2); Hartshorne-Lichtenbaum vanishing and the cohomological dimension (statement); Hartshorne's example: $H^3_I(R)\neq0$ for the ideal of two skew lines (L2).
2. [NEW] The Weyl algebra $A_n$, D-modules, characteristic variety and holonomic modules (Bernstein inequality, L2); holonomic modules have finite length (L2); $R_f$ and local cohomology are holonomic over a polynomial ring in characteristic $0$, hence have finitely many associated primes (L2: statement, with the case of one equation proved). Lyubeznik numbers as invariants of a singularity (L1).
3. [MOVE:TRANSFER] The characteristic-$p$ counterpart: F-modules and F-finite modules, the theorem that $H^i_I(R)$ has finitely many associated primes and finite Bass numbers over a regular ring (statement, L2); the failure of finiteness in general (Katzman's example, L1); the dictionary between D-modules and F-modules.
4. [NEW] The Bernstein-Sato polynomial $b_f(s)$ of a function: existence, roots negative rational, the relation to the log canonical threshold as the largest root (statement, L2); computing $b_f$ for $f=x^2+y^3$ (L3).
5. [MOVE:LOCALIZE] Multiplier ideals $\mathcal J(\mathfrak a^c)=\pi_*\mathcal O_Y(K_{Y/X}-\lfloor c\cdot F\rfloor)$ via a log resolution (L3 definition); jumping numbers and the log canonical threshold; Nadel vanishing from Kawamata-Viehweg (statement, L2); Skoda and Briancon-Skoda; the subadditivity theorem; uniform symbolic power containment $I^{(hn)}\subseteq I^n$ with $h$ the big height (L2 statement and proof idea).
6. [MOVE:BOUND] Test ideals versus multiplier ideals: Hara-Yoshida's theorem that $\tau(\mathfrak a^c)$ agrees with $\mathcal J(\mathfrak a^c)$ for $p\gg0$, for $\mathbb{Q}$-Gorenstein normal rings (statement, L2); F-pure thresholds and the connection of the log canonical threshold to the limit of F-pure thresholds (L1). The delta from R-AC-01: reduction modulo $p$ and its limits.
7. [MOVE:OBSTRUCT] What is open and what is new (L1): cohomology of thickenings and Kodaira vanishing for them (Bhatt-Blickle-Lyubeznik-Singh-Zhang); Ma-Schwede's perfectoid multiplier and test ideals in mixed characteristic; the relation of the Bernstein-Sato polynomial to Hodge-theoretic invariants. Check the current state at build time.

## Problems
**P1** [forge · prove · tags: DUALIZE] @beat-1 — Show that $H^i_I(R)=0$ for $i>n$ when $I$ is generated up to radical by $n$ elements, using the Cech complex. Then for $I=(x,y)\cap(z,w)\subseteq k[x,y,z,w]$ use Mayer-Vietoris and $H^4_{\mathfrak m}\neq0$ to show $H^3_I(R)\neq0$, so the two skew lines are not a set-theoretic complete intersection. *Why:* the reader uses local cohomology as a lower bound on the number of equations.
**P2** [wield · compute · tags: DUALIZE] @beat-1 — Compute $H^i_{(x,y)}(k[x,y,z])$ for all $i$ and describe it as a module over $k[x,y,z]$. *Why:* the first computation, showing non-finite generation.
**P3** [forge · prove · tags: LOCALIZE] @beat-2 — Show that $R_f$ for $f\in k[x_1,\dots,x_n]$ in characteristic $0$ is a holonomic $A_n$-module when $n=1$, and find its composition series for $f=x$. *Why:* the base case of holonomicity of localization.
**P4** [wield · compute · tags: LOCALIZE] @beat-4 — Compute the Bernstein-Sato polynomial of $x^2+y^3$ and read off the log canonical threshold. *Why:* the standard example of a non-smooth singularity with explicit roots.
**P5** [wield · compute · tags: LOCALIZE] @beat-5 — Compute $\mathcal J(\mathfrak a^c)$ for $\mathfrak a=(x^a,y^b)$ in two variables via a log resolution, and find its jumping numbers. *Why:* the explicit definition used on a case where the answer is a monomial ideal.
**P6** [probe · counterexample · tags: TRANSFER] @beat-6 — Compute the F-pure thresholds of $x^2+y^3$ for small primes $p$ and compare with $5/6$. *Why:* shows the dependence on $p$ and the limit statement.
**P7** [connect · explain · tags: OBSTRUCT] @beat-5 — Show that $I^{(2n)}\subseteq I^n$ for a prime ideal of codimension $2$ in a regular ring using multiplier ideals or test ideals, and say what the proof needs of the ring. *Why:* the Ein-Lazarsfeld-Smith theorem in its simplest case.

## Leaves the reader with
- Terms: local cohomology; cohomological dimension; Weyl algebra, D-module, holonomic; F-module; Lyubeznik number; Bernstein-Sato polynomial; log canonical threshold; multiplier ideal; jumping number; F-pure threshold; symbolic power.
- Results: finiteness of associated primes of local cohomology over regular rings; Bernstein-Sato existence (statement); Nadel vanishing (statement); uniform symbolic powers; test ideal equals multiplier ideal for large $p$ (statement).
- Moves: DUALIZE through local duality; LOCALIZE via resolutions; TRANSFER between characteristics.

## Removal test
Without it D-AC loses its analytic and characteristic-$0$ link and the reader cannot read papers that compare singularity invariants across characteristics. D-AG loses multiplier ideals (R-AG-04 refers to them).

## Builder notes
Follow Iyengar et al. for beats 1 to 3 and Lazarsfeld II for beat 5. For D-modules use Coutinho or the book of Hotta, Takeuchi and Tanisaki (check citation) for the holonomic theory. Pitfalls: the definition of the multiplier ideal depends on $\lfloor\cdot\rfloor$ conventions; test ideals in the non-$\mathbb{Q}$-Gorenstein case need care. Check at build time the Mayer-Vietoris computation in P1 against Iyengar et al.
