---
id: S18
title: 'Three-manifolds and hyperbolic geometry'
kind: shared
hours: 22
requires: [T07.12, T08.07]
destinations: [D-GT, D-GR, D-DG]
moves_used: [GLUE, SPLIT, TRANSLATE, SYMMETRIZE, DEFORM, COMPUTE]
cast: [three-sphere, torus, hyperbolic-plane, figure-eight, sphere]
sources: ['Rolfsen, Knots and Links, Publish or Perish, 1976', 'Lickorish, An Introduction to Knot Theory, GTM 175, Springer, 1997', 'Thurston, Three-Dimensional Geometry and Topology, Vol. 1, Princeton University Press, 1997', 'Scott, The geometries of 3-manifolds, Bulletin of the London Mathematical Society 15 (1983) 401-487', 'Hatcher, Notes on Basic 3-Manifold Topology, online notes', 'Purcell, Hyperbolic Knot Theory, Graduate Studies in Mathematics 209, AMS, 2020', 'Hempel, 3-Manifolds, Annals of Mathematics Studies 86, Princeton University Press, 1976']
---
# S18 Three-manifolds and hyperbolic geometry

## Purpose
The reader learns how three-manifolds are built (Heegaard splittings, Dehn surgery), how they are cut into pieces (prime, torus and Seifert decompositions), how hyperbolic structures are put on them (ideal triangulations) and why those structures are rigid (Mostow). Geometrization is stated and understood. Knots are studied through Seifert surfaces and the Alexander and Jones polynomials. This opens low-dimensional topology, knot theory and the study of 3-manifold groups.

## Reader arrives knowing
- Fundamental groups, van Kampen, lens spaces $L(p,q)$, knot groups (T07.08).
- Homology, cohomology, Poincare duality, linking (T07.10, T07.12).
- Curvature, space forms, Gauss-Bonnet, Cartan-Hadamard at level L2 (T08.07).
- The hyperbolic plane and Mobius maps as its isometries (T02.08, T07.05).

## Narrative arc
- Hook: Two solid tori glued along their boundary can give $S^3$, $S^2\times S^1$ or a lens space, depending only on where one meridian goes. Every closed orientable 3-manifold is two handlebodies glued.
- Turn: Cutting along essential spheres and tori splits a 3-manifold into pieces, and each piece carries one of eight geometries; most are hyperbolic.
- Payoff: The complement of the figure-eight knot is two regular ideal tetrahedra glued; by Mostow, its hyperbolic volume is a topological invariant.

## Beats
1. [MOVE:GLUE] Every closed 3-manifold is triangulable (Moise, stated); Heegaard splittings from a triangulation. Genus one: $S^3$, $S^2\times S^1$, lens spaces. Stabilization (L1).
2. [NEW] Dehn surgery on knots and links; framings and slopes $p/q$; the Lickorish-Wallace theorem (L2, idea: Dehn twists generate the mapping class group); Kirby calculus (L1). The Poincare homology sphere by $\pm1$ surgery on a trefoil.
3. [MOVE:SPLIT] Alexander's theorem on spheres in $\mathbb{R}^3$ (L2); prime decomposition (Kneser-Milnor, L2: existence by Kneser's finiteness, uniqueness stated); incompressible surfaces; JSJ decomposition (statement). Seifert fibered spaces as circle fibrations over orbifolds; lens spaces and $S^3$ modulo the binary icosahedral group as examples.
4. [MOVE:SYMMETRIZE] Hyperbolic 3-space in the upper half-space model; $PSL_2(\mathbb{C})$ acting on $\hat{\mathbb{C}}$ by Mobius maps as its isometries; ideal tetrahedra and shape parameters; gluing and completeness equations (L2). The figure-eight knot complement (Thurston); volume via the Lobachevsky function (L1).
5. [MOVE:DEFORM] Mostow rigidity (statement; proof idea, L1: quasi-isometry, boundary map, ergodicity forces conformality); volume as invariant; Thurston's hyperbolic Dehn surgery theorem (L1).
6. [MOVE:TRANSLATE] Thurston's eight geometries; the geometrization theorem (Thurston for Haken manifolds, Perelman in general) stated; the Poincare conjecture as a corollary. Which geometries carry which Seifert and torus-bundle examples.
7. [NEW] Knots: Seifert surfaces by Seifert's algorithm, genus; Seifert matrix; Alexander polynomial $\Delta(t)=\det(V-tV^{\mathsf T})$; the Kauffman bracket and the Jones polynomial by skein relations; chirality detected.

## Problems
**P1** [wield · compute · tags: GLUE] @beat-1 — Show $S^3\subseteq\mathbb{C}^2$ is the union of the solid tori $|z|\le|w|$ and $|z|\ge|w|$, and that the meridian of each is the longitude of the other. Show that gluing two solid tori meridian to meridian gives $S^2\times S^1$. *Why:* the genus one Heegaard splittings seen concretely.
**P2** [wield · compute · tags: TRANSLATE] @beat-2 — Show $p/q$ surgery on the unknot gives a lens space, and that $p/q$ surgery on any knot in $S^3$ has $H_1\cong\mathbb{Z}/p$. *Why:* surgery computations with van Kampen and Mayer-Vietoris.
**P3** [forge · prove · tags: SPLIT] @beat-3 — Show $S^2\times S^1$ is prime but not irreducible. *Why:* the one exception in the prime decomposition, and the difference between the two notions.
**P4** [probe · counterexample · tags: TRANSLATE] @beat-3 — Show $L(5,1)$ and $L(5,2)$ have isomorphic homotopy and homology groups. Using the classification ($L(p,q)\cong L(p,q')$ iff $q'\equiv\pm q^{\pm1}\pmod p$, stated), show they are not homeomorphic. *Why:* the algebraic invariants of T07 stop short; finer invariants are needed.
**P5** [wield · compute · tags: SYMMETRIZE] @beat-4 — Show an ideal tetrahedron in $\mathbb{H}^3$ is determined up to isometry by one complex number $z$ with positive imaginary part, and that its edges carry $z$, $1/(1-z)$, $(z-1)/z$. For the figure-eight complement (two tetrahedra, two edge classes of six edges each) check that $z=e^{i\pi/3}$ makes the angles around each edge sum to $2\pi$. *Why:* the gluing equations in the first case where they can be done by hand.
**P6** [wield · compute · tags: COMPUTE] @beat-7 — Compute $\Delta(t)$ for the trefoil from the Seifert matrix $\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$ and for the figure-eight from $\begin{pmatrix}-1&1\\0&1\end{pmatrix}$, obtaining $t^2-t+1$ and $t^2-3t+1$ up to units. *Why:* the Alexander polynomial from a surface, and a lower bound for genus.
**P7** [wield · compute · tags: DEFORM] @beat-7 — Compute the Kauffman bracket and the Jones polynomial of the Hopf link and of both trefoils, and show the Jones polynomial distinguishes the trefoil from its mirror. *Why:* a skein computation, and an invariant the Alexander polynomial lacks.

## Leaves the reader with
- Terms: handlebody, Heegaard splitting, Dehn surgery, slope, framing, prime, irreducible, incompressible surface, JSJ decomposition, Seifert fibered space, ideal tetrahedron, shape parameter, gluing equations, hyperbolic volume, Mostow rigidity, Thurston geometries, Seifert surface, Seifert matrix, Alexander polynomial, Kauffman bracket, Jones polynomial.
- Notation: $L(p,q)$, $M_K(p/q)$, $\mathbb{H}^3$, $PSL_2(\mathbb{C})$, $\Delta_K(t)$, $\langle D\rangle$, $V_K(t)$.
- Results: genus one splittings (where the meridian goes). Prime decomposition (L2). Figure-eight complement is hyperbolic (two regular ideal tetrahedra). Alexander polynomial from a Seifert matrix (S-equivalence invariance, L2). Jones polynomial is an invariant (Reidemeister moves change the bracket by a power of $A$). Mostow, geometrization, Lickorish-Wallace (statements).

## Removal test
D-GT loses its core: 3-manifold topology, knot theory and hyperbolic structures. D-GR loses 3-manifold groups, the motivating examples for hyperbolic and special cubulated groups. D-DG loses the main application of Ricci flow.

## Builder notes
Rolfsen for beats 1, 2 and 7 (rich in pictures; the surgery chapter is the standard); Hatcher's notes for beat 3; Thurston and Purcell for beats 4 and 5 (Purcell chapters 1 to 4 are a model of what this reader can follow); Scott's survey for beat 6. Lickorish for the Jones polynomial. Pitfalls: sign conventions for surgery coefficients and for $L(p,q)$ differ between sources; fix them and keep the Poincare sphere statement up to sign. Check at build time whether a newer standard text on geometrization should replace Scott for beat 6.
