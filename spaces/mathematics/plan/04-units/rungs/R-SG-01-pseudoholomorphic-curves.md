---
id: R-SG-01
title: 'Pseudoholomorphic curves and Gromov-Witten theory'
kind: field
hours: 22
requires: [S17, S08, S07]
destinations: [D-SG]
moves_used: [LINEARIZE, COMPACTIFY, OBSTRUCT, DOUBLE-COUNT, DEFORM]
cast: [sphere, projective-plane, torus]
sources: ['McDuff and Salamon, J-holomorphic Curves and Symplectic Topology (2nd ed., AMS Colloquium Publications 52, 2012)', 'Gromov, Pseudo holomorphic curves in symplectic manifolds, Invent. Math. 82 (1985)', 'Fulton and Pandharipande, Notes on stable maps and quantum cohomology (1997), arXiv:alg-geom/9608011', 'Pardon, An algebraic approach to virtual fundamental cycles on moduli spaces of pseudo-holomorphic curves, Geom. Topol. 20 (2016), arXiv:1309.2370']
---
# R-SG-01 Pseudoholomorphic curves and Gromov-Witten theory

## Purpose
After this rung the reader can set up the moduli space of $J$-holomorphic curves, say when it is a manifold and when it is compact, and use it two ways: to prove rigidity theorems (non-squeezing, classification in dimension four) and to define counts (Gromov-Witten invariants, quantum cohomology). It opens the literature on Floer theory, Fukaya categories and curve counting.

## Reader arrives knowing
- Symplectic manifolds, Darboux, almost complex structures compatible with $\omega$, and non-squeezing stated (S17, T08.09).
- Fredholm operators, elliptic regularity and the Hodge theorem on compact manifolds (S07).
- Riemann surfaces, holomorphic line bundles, Riemann-Roch on a curve (T07.06, S08).
- Chern classes (S06) and the Gromov-Hausdorff-style compactness idea (COMPACTIFY).

## Narrative arc
- Hook: in $\mathbb{CP}^2$, two points determine one line. Replace the standard complex structure by any nearby almost complex structure $J$ and the same statement stays true, with "line" meaning $J$-holomorphic sphere in the line class. The count is stable under deformation.
- Turn: a count that does not change when $J$ changes is an invariant of the symplectic form. Two points of difficulty: when is the moduli space smooth (transversality), and when is it compact (bubbling)?
- Payoff: Gromov's theorems on $\mathbb{CP}^2$ and non-squeezing by curves; the Gromov-Witten invariants of $\mathbb{CP}^2$ and Kontsevich's recursion for rational curves.
- Cliffhanger: for general $M$ the count cannot be defined by perturbing $J$ alone. Virtual cycles are needed, and the 2026 Fields Medal went in part for making them algebraic.

## Beats
1. [NEW] $J$-holomorphic curves: the equation $\bar\partial_Ju=0$, energy equal to symplectic area for tame $J$, contractibility of the space of tame $J$, monotonicity and energy quantization (L2). Kernel: for tame $J$, $\omega(v,Jv)>0$, so area is nonnegative and vanishes only for constants.
2. [MOVE:LINEARIZE] The linearized operator is a real Cauchy-Riemann operator, Fredholm of index $n\chi(\Sigma)+2c_1(A)$ on a $2n$-manifold (Riemann-Roch from S07 and S08, L3); Sard-Smale gives a manifold for generic $J$ for simple curves (L2). Dimension count for lines in $\mathbb{CP}^2$ (RETURN:projective-plane).
3. [MOVE:COMPACTIFY] Gromov compactness: an energy bound gives a convergent subsequence after bubbling; limits are trees of curves, i.e. stable maps (L2, statement and the bubble-off idea). Minimal classes admit no bubbling.
4. [NEW] Rigidity applications: non-squeezing proved by a family of curves in $B^{2n}(r)\times$ a closed manifold (L2); Gromov's characterization of $\mathbb{CP}^2$ by a sphere of self-intersection $+1$ (L2); the classification of ruled surfaces by McDuff (L1).
5. [MOVE:DOUBLE-COUNT] Counting: Gromov-Witten invariants in the semipositive case, quantum cohomology as a deformation of the cup product (L2; RETURN:sphere); associativity from the WDVV equation, giving Kontsevich's recursion for rational plane curves through $3d-1$ points (L2). Kernel: two ways to degenerate a four-pointed moduli space of spheres give the same boundary.
6. [MOVE:OBSTRUCT] Where transversality fails: multiple covers of exceptional curves; Kuranishi structures and polyfolds (L1); Pardon's algebraic virtual cycles; the unified answer in the language of derived or virtual classes (L1).
7. [NEW] The research edge (L1): the Gromov-Witten and Donaldson-Thomas correspondence of Maulik, Nekrasov, Okounkov and Pandharipande, and its proof for nef anti-canonical threefolds by Pardon through a generic transversality result for holomorphic curves in complex manifolds (arXiv:2308.02948).

## Problems
**P1** [forge · prove · tags: LINEARIZE] @beat-1 — Show that for an $\omega$-tame $J$ and a $J$-holomorphic $u\colon\Sigma\to M$ one has $\int u^*\omega\ge0$ with equality only for constant $u$. *Why:* energy equals area, the fact that makes compactness possible.
**P2** [wield · compute · tags: LINEARIZE] @beat-2 — Compute the index of the linearized operator for a line in $\mathbb{CP}^2$ (using $c_1=3$ for the line class), subtract the dimension of the group of reparametrizations of the sphere, and match the answer to the dimension of the space of lines. *Why:* the dimension formula in the one example the reader knows.
**P3** [forge · explain · tags: COMPACTIFY] @beat-3 — Show that the moduli space of $J$-holomorphic spheres in the line class of $\mathbb{CP}^2$ cannot bubble, because the class cannot be split into two classes of positive area. Conclude that the moduli space is compact for every tame $J$. *Why:* the simplest case of compactness without virtual techniques.
**P4** [wield · prove · tags: COMPACTIFY, LINEARIZE] @beat-4 — Fill in the proof of non-squeezing: if $B^4(r)$ embeds symplectically in $S^2(a)\times T^2$ then $\pi r^2\le a$, using the evaluation map on spheres through a point. *Why:* the signature theorem of symplectic rigidity, proved from the machinery.
**P5** [wield · compute · tags: DOUBLE-COUNT] @beat-5 — From Kontsevich's recursion, with $N_1=1$, compute $N_2$ (conics through 5 points) and $N_3$ (nodal rational cubics through 8 points), and check against enumerative geometry. *Why:* the payoff of associativity: a count that is hard directly is easy recursively.
**P6** [probe · counterexample · tags: OBSTRUCT] @beat-6 — Let $E$ be an embedded sphere of self-intersection $-1$. Show that the $d$-fold branched covers of $E$ form a moduli space of larger dimension than the index predicts when $d\ge2$. *Why:* transversality fails by a dimension count, so virtual classes are needed.
**P7** [connect · compute · tags: DOUBLE-COUNT] @beat-5 — In the quantum cohomology of $\mathbb{CP}^1$ show $[{\rm pt}]*[{\rm pt}]=q\cdot1$ by counting spheres through two points, and compare with the formula for $\mathbb{CP}^n$ (hyperplane class to the $(n+1)$st power equals $q$). *Why:* the deformation of the cup product, computed from the line count that began the rung.

## Leaves the reader with
- Terms: tame and compatible almost complex structure, $J$-holomorphic curve, energy, bubbling, stable map, moduli space, evaluation map, Gromov-Witten invariant, quantum product, virtual fundamental class.
- Results: index formula and generic transversality for simple curves; Gromov compactness; non-squeezing by curves; quantum cohomology of projective space (kernel: lines through two points); Kontsevich's recursion.

## Removal test
Without it D-SG has no entry to Floer or Fukaya theory; D-AG loses the symplectic definition of Gromov-Witten theory; D-MP loses the A-model.

## Builder notes
Follow McDuff-Salamon for beats 1 to 5 and Fulton-Pandharipande for the algebraic parallel. Pitfall: simple versus multiply covered curves; sign and orientation conventions. At build time, refresh beat 7 from the literature on Pardon's results.
