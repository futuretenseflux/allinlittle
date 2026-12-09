---
id: S05
title: 'Cohomology of schemes'
kind: shared
hours: 24
requires: [S04, S01]
destinations: [D-AG, D-NTA, D-AC]
moves_used: [OBSTRUCT, COMPUTE, DUALIZE, DEFORM, INDUCT]
cast: [cubics, projective-plane, torus]
sources: ['Hartshorne, Algebraic Geometry, GTM 52, Springer, 1977, ch. III and V.1', 'Vakil, The Rising Sea: Foundations of Algebraic Geometry (lecture notes, math.stanford.edu/~vakil/216blog), chapters on cohomology, flatness and cohomology and base change', 'Liu, Algebraic Geometry and Arithmetic Curves, Oxford Graduate Texts in Mathematics 6, 2002, ch. 5-7', 'Mumford, Abelian Varieties, Tata Institute / Oxford University Press, 1970, section 5', 'Beauville, Complex Algebraic Surfaces, 2nd ed., LMS Student Texts 34, Cambridge, 1996, ch. I']
---
# S05 Cohomology of schemes

## Purpose
The reader turns the cohomology theorems that T10.12 stated (L2) into proved tools (L3 on the
core), and learns how cohomology behaves in families. Afterwards they can compute cohomology of
line bundles on projective space and on products, prove and use Serre duality and Riemann-Roch
on curves, use Riemann-Roch on surfaces, and apply flatness, semicontinuity and cohomology and
base change, the tools behind every construction of a moduli space.

## Reader arrives knowing
- Sheaf cohomology as a derived functor; acyclic resolutions; Leray's theorem on covers; Leray spectral sequence stated (S01).
- Morphism properties, Proj, quasi-coherent and coherent sheaves (S03).
- Divisors, line bundles, ampleness, differentials, canonical sheaf, adjunction (S04).
- Statements of the cohomology of $\mathcal O(d)$, Serre vanishing and duality, Riemann-Roch on curves (T10.12, L2).
- Ext, Koszul and spectral-sequence basics (T07.11; S02 helps but is not required).

## Narrative arc
- Hook: in the family of plane cubics $y^2=x^3+t$, the dimension of $H^0$ of a fixed-looking line bundle can jump. When can it, and what stays constant?
- Turn: affine schemes have no higher cohomology, so Čech complexes of affine covers compute everything; projective space is a computation with Laurent monomials, and everything projective is a quotient of sums of $\mathcal O(-m)$.
- Payoff: Serre duality, Riemann-Roch on curves and surfaces, and the base change theorems that make $h^i$ behave in flat families.

## Beats
1. [MOVE:OBSTRUCT] Quasi-coherent cohomology: on a Noetherian affine scheme $H^i(X,\mathcal F)=0$ for $i>0$ and quasi-coherent $\mathcal F$ (L3; kernel: $\tilde I$ for injective $I$ is flasque). Serre's criterion for affineness (L2).
2. [MOVE:COMPUTE] Čech cohomology of an affine cover computes $H^*$ on a separated scheme (L3; kernel: intersections of affines are affine, so the Čech resolution is acyclic). Cohomology of $\mathcal O(d)$ on $\mathbb P^n_A$ in full (L3; kernel: Laurent monomials, each Čech piece is a graded slice of a localized polynomial ring).
3. [MOVE:INDUCT] Serre finiteness and vanishing for coherent sheaves on projective schemes (L3; kernel: surject a sum of $\mathcal O(-m)$ onto $\mathcal F$ and descend in degree). Euler characteristic; the Hilbert polynomial $P(n)=\chi(\mathcal F(n))$.
4. [MOVE:DUALIZE] Ext sheaves and local-to-global Ext; Serre duality on $\mathbb P^n$ (L3) and on projective Cohen-Macaulay schemes with dualizing sheaf $\omega^\circ$ (L2); $\omega^\circ=\omega_X$ for smooth $X$.
5. [NEW] Higher direct images $R^if_*$; vanishing for affine morphisms; projection formula; the Leray spectral sequence used. Flatness: definition, flat over a DVR means no component in the special fiber (torsion-free), constant Hilbert polynomial in flat projective families; flat base change (L3; kernel: Čech complexes commute with flat tensor).
6. [MOVE:DEFORM] Semicontinuity of $h^i$ in flat projective families; Grauert's theorem and cohomology and base change (L2, via Mumford's complex of finite free modules computing all fibers); $\chi$ constant, $h^i$ jumps on closed sets.
7. [RETURN:cubics] Riemann-Roch on curves proved with Serre duality; consequences: degree $\ge2g+1$ is very ample, genus-one curves with a point are plane cubics, the canonical embedding of non-hyperelliptic curves (L2). Surfaces: intersection pairing via $\chi$, Riemann-Roch $\chi(\mathcal L)=\chi(\mathcal O)+\tfrac12\mathcal L\cdot(\mathcal L-K)$, genus formula (L2), Noether's formula (L1). Theorem on formal functions and Zariski's connectedness (L1).

## Problems
**P1** [wield · compute · tags: COMPUTE] @beat-2 — Compute all $H^i(\mathbb P^1\times\mathbb P^1,\mathcal O(a,b))$ by Künneth. For which $(a,b)$ does all cohomology vanish? *Why:* fluency with the basic computation; the answer ($a=-1$ or $b=-1$) reappears in derived-category arguments.
**P2** [forge · prove · tags: INDUCT] @beat-3 — Prove Serre vanishing: for coherent $\mathcal F$ on $\mathbb P^n_A$, $H^i(\mathcal F(m))=0$ for $i>0$ and $m\gg0$. *Why:* the reader runs the descending-induction pattern used throughout the field.
**P3** [wield · compute · tags: DEFORM] @beat-3 — Find the Hilbert polynomial of the twisted cubic, and of three points in $\mathbb P^2$, collinear or not. Compare $h^0(\mathcal I(1))$ in the two point configurations. *Why:* the Hilbert polynomial is constant while the Hilbert function jumps, a first sight of semicontinuity.
**P4** [forge · prove · tags: DUALIZE] @beat-4 — Verify Serre duality on $\mathbb P^n$ for $\mathcal O(d)$ by pairing Laurent monomials into $H^n(\omega)\cong A$. *Why:* the explicit perfect pairing behind the abstract theorem.
**P5** [probe · counterexample · tags: DEFORM] @beat-5 — Show $\operatorname{Spec}k[x,t]/(tx)\to\mathbb A^1_t$ is not flat, and that the blow-up of $\mathbb A^2$ at a point is not flat over $\mathbb A^2$. Show a family over a DVR is flat if and only if the structure sheaf has no torsion. *Why:* flatness forbids fibers from jumping, and the reader sees how it fails.
**P6** [probe · counterexample · tags: DEFORM] @beat-6 — On an elliptic curve $E$ with origin $O$, let $\mathcal L_Q=\mathcal O(Q-O)$ for $Q\in E$. Show $h^0(\mathcal L_Q)$ is $1$ at $Q=O$ and $0$ elsewhere while $\chi=0$ throughout. *Why:* semicontinuity is sharp; $h^0$ jumps, $\chi$ does not.
**P7** [wield · compute · tags: COMPUTE] @beat-7 — Show a smooth projective genus-one curve with a rational point $P$ embeds by $|3P|$ as a plane cubic; and find the genus of a smooth curve of bidegree $(a,b)$ on $\mathbb P^1\times\mathbb P^1$ by adjunction and by Riemann-Roch on the surface. *Why:* Riemann-Roch on curves and surfaces as working tools.

## Leaves the reader with
- Terms: Serre's affineness criterion; Hilbert polynomial; Ext sheaf; dualizing sheaf; higher direct image; projection formula; flat, faithfully flat; flat base change; semicontinuity; cohomology and base change; intersection number on a surface; arithmetic genus; formal functions (L1).
- Notation: $R^if_*\mathcal F$, $\mathcal{E}xt^i$, $\omega^\circ_X$, $P_{\mathcal F}(n)$, $D\cdot E$, $p_a$, $\mathcal F|_{X_y}$.
- Results: affine vanishing (injectives give flasque sheaves); Čech computes on separated schemes (affine intersections); $H^*(\mathbb P^n,\mathcal O(d))$ (Laurent monomials); Serre finiteness and vanishing (resolve by $\mathcal O(-m)$, descend); Serre duality on $\mathbb P^n$ and for Cohen-Macaulay schemes (L2); flat base change (Čech commutes with flat tensor); semicontinuity and cohomology and base change (L2); Riemann-Roch on curves (L3) and surfaces (L2).

## Removal test
D-AG loses the tools to build and study moduli spaces, linear systems and surfaces; D-NTA loses the cohomological base for étale cohomology (S14) and for arithmetic surfaces; D-AC loses the link between local cohomology (S16) and sheaf cohomology of projective schemes.

## Builder notes
Hartshorne III.1-III.12 is the spine; use Vakil's notes for the more conceptual proof of
cohomology and base change; Mumford, Abelian Varieties section 5, for the finite free complex;
Beauville ch. I for surfaces. Keep the theorem on formal functions to a statement and one use.
Pitfall: semicontinuity needs flatness and properness; state both every time.
