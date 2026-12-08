# Build brief for T07.03 Loops, lifts and coverings

Read `05-builders-guide/conventions.md` and `05-builders-guide/style-guide.md` first. Follow `05-builders-guide/build-procedure.md`. You may assume exactly what Part 2 lists.

## Part 1. The spec

---
id: T07.03
title: 'Loops, lifts and coverings'
book: 7
hours: 14
requires: [T07.02, T05.08, T05.03]
moves_introduced: []
moves_used: [TRANSLATE, TRANSFER, DEFORM, DUALIZE, SYMMETRIZE]
cast: [circle, exponential, torus, figure-eight]
instruments: [surface-workshop]
keystones: [brouwer, fta]
rosetta: [R5]
covers: [TOP-C-014, TOP-C-034, TOP-C-035, TOP-C-036, TOP-C-037, TOP-C-046, TOP-C-048, TOP-C-049, TOP-C-050, TOP-C-052, TOP-C-053, TOP-C-054, TOP-C-055, TOP-C-057, TOP-T-012, TOP-T-013, TOP-T-015, TOP-T-016, TOP-P-007, TOP-P-010, CPX-C-138]
---
# T07.03 Loops, lifts and coverings

## Purpose
The reader turns "loops up to deformation" into a group, computes it for the circle by lifting paths through $t\mapsto e^{2\pi it}$, and uses it to prove Brouwer's fixed point theorem in the plane, the fundamental theorem of algebra and Borsuk-Ulam. Covering spaces are introduced with their lifting theory, and their classification is presented as Galois theory over again, by the Rosetta stone R5.

## Reader arrives knowing
- Homotopy invariance of holomorphic integrals (DEFORM), winding numbers, simply connected domains, logarithms and roots on them (T07.02); $\exp\colon\mathbb{C}\to\mathbb{C}\setminus\{0\}$ and the failure of a continuous $\log$ on the circle (T07.01).
- Metric spaces, compactness, connectedness, homeomorphism (T04.03); not yet topological spaces.
- Groups, normal subgroups, quotients, conjugacy, normalizers, actions, orbit-stabilizer (T05.01, T05.02).
- Free groups by universal property; the free group $F_2$ and the figure-eight as its cast picture (T05.03).
- The Galois correspondence: intermediate fields and subgroups, inclusion reversed, normal matching normal, $\operatorname{Gal}(M/K)\cong G/H$ for normal $H$; the example $\mathbb{Q}(\sqrt[3]2,\omega)/\mathbb{Q}$ with group $S_3$ (T05.08).

## Narrative arc
- Hook: Crumple a map of a country onto a copy of itself inside the country: some point lies on top of itself. Why?
- Stakes: The winding number of T07.02 becomes topology: a group that detects holes in any space.
- Turn: Lifting. A loop in the circle lifts to a path in the line, and the endpoint of the lift is an integer that cannot change under deformation. Every covering space is a machine for lifting, and the machines are classified exactly as field extensions are.
- Payoff: $\pi_1(S^1)=\mathbb{Z}$; Brouwer, FTA and Borsuk-Ulam from one computation; coverings classified by reading Galois theory.
- Cliffhanger: $\sqrt z$ lives on a two-sheeted covering; $\log z$ on the universal one. Can we continue any holomorphic function along any path, and when does the result come back single-valued?

## Beats
1. [MOVE:TRANSLATE] Paths and homotopy of paths with fixed endpoints, in subsets of $\mathbb{R}^n$. Concatenation and reversal; $\pi_1(X,x_0)$ is a group; a path from $x_0$ to $x_1$ gives an isomorphism of fundamental groups; continuous maps induce homomorphisms, functorially (the TRANSLATE dictionary from spaces to groups respects composition). Convex sets are simply connected; $\pi_1(X\times Y)\cong\pi_1(X)\times\pi_1(Y)$. Kernel (group laws): each law compares two reparametrizations of one path, joined by a straight-line homotopy in the parameter.
2. [NEW] Covering maps: $p\colon\tilde X\to X$ with every point having an evenly covered neighborhood. Examples: $\mathbb{R}\to S^1$, $z\mapsto z^n$ on $\mathbb{C}\setminus\{0\}$, $\exp\colon\mathbb{C}\to\mathbb{C}\setminus\{0\}$, $\mathbb{R}^2\to T^2$, $S^2\to\mathbb{RP}^2$, covers of the figure-eight drawn as labeled graphs. Quotients by free properly discontinuous actions are coverings (L2). Non-examples: $z\mapsto z^2$ on $\mathbb{C}$; $\mathbb{R}\to S^1$ restricted to $(0,3/2)$. The number of sheets is constant over a connected base.
3. [NEW] Lifting: unique path lifting and homotopy lifting, with the Lebesgue number lemma proved on the way. Kernel: a Lebesgue number cuts the path (or square) into pieces inside evenly covered sets; lift piece by piece; lifts agreeing at one point agree on connected sets.
4. [RETURN:circle] $\pi_1(S^1)\cong\mathbb{Z}$ via the endpoint of the lift (degree); the winding number of T07.02 is the degree of $(\gamma-a)/|\gamma-a|$. Also $\pi_1(T^2)\cong\mathbb{Z}^2$, and $\pi_1(S^n)=0$ for $n\ge2$ (a loop is homotopic to one missing a point; the punctured sphere is $\mathbb{R}^n$). Kernel: lift to $\mathbb{R}$; the endpoint is an integer, fixed under homotopy lifting, additive under concatenation.
5. [RETURN:brouwer] No retraction of the closed disc onto its boundary circle; Brouwer's fixed point theorem for the disc (first proof). Kernel: a retraction would factor $\mathrm{id}_{\mathbb{Z}}=\pi_1(S^1)\to\pi_1(D^2)=0\to\pi_1(S^1)$.
6. [RETURN:fta] Topological proof: on a huge circle $p(z)$ winds $n$ times (DEFORM to $z^n$); if $p$ had no zero, shrinking the circle would deform this loop to a constant. Unlike Liouville (T07.02), this proof sees only degree. Borsuk-Ulam for $S^2$: every map $S^2\to\mathbb{R}^2$ identifies an antipodal pair; ham sandwich in the plane (L2). Kernel (Borsuk-Ulam): an odd map $S^1\to S^1$ has odd degree, but the equator bounds a hemisphere, forcing degree zero.
7. [MOVE:SYMMETRIZE] Deck transformations; the lifting criterion: $f\colon(Y,y_0)\to(X,x_0)$, $Y$ path-connected and locally path-connected, lifts iff $f_*\pi_1(Y)\subseteq p_*\pi_1(\tilde X)$, uniquely. Hence $p_*$ is injective, sheets $=$ index of $p_*\pi_1(\tilde X)$, two covers with conjugate subgroups are isomorphic, $\operatorname{Deck}\cong N(H)/H$, and $\cong\pi_1/H$ when $H$ is normal (regular cover). The universal cover (L2: exists when $X$ is locally path-connected and semilocally simply connected, built from path classes; full proof in T07.08) has deck group $\pi_1(X)$. Kernel (criterion): lift $f$ along paths from $y_0$; the subgroup condition makes the endpoint independent of the path.
8. [TRANSFER:R5] The classification of coverings as the Galois correspondence. Builder sets the table and lets the reader predict the right column: base field $K$ / base space $X$; separable closure / universal cover; $\operatorname{Gal}(K^{sep}/K)$ / $\pi_1(X,x_0)$; intermediate field $M$ / intermediate cover $Y\to X$; subgroup fixing $M$ / $p_*\pi_1(Y)$; degree $[M:K]$ / number of sheets $=$ index; conjugate fields / conjugate subgroups; Galois extension / regular cover; $\operatorname{Aut}(M/K)\cong N(H)/H$ / $\operatorname{Deck}\cong N(H)/H$. Statement: connected based covers correspond to subgroups of $\pi_1$, unbased ones to conjugacy classes. Proved here: the injective half and the existence of $\tilde X/H$ given the universal cover. Fibers as $\pi_1$-sets (L1). The breaks: arrows reverse (DUALIZE: the base's functions sit inside the cover's, as $\mathbb{C}(z)\subseteq\mathbb{C}(w)$ with $w^n=z$, where Galois group and deck group are both $\mathbb{Z}/n$), and topology has base points, paths and local niceness hypotheses that fields lack.
9. [NEW] Monodromy: $\pi_1(X,x_0)$ acts on the fiber by lifting loops; transitive for connected covers, stabilizer $p_*\pi_1(\tilde X)$. Riemann surfaces of $\sqrt z$ (the two-sheeted cover $\{w^2=z\}$ of $\mathbb{C}\setminus\{0\}$, monodromy $-1$) and of $\log z$ ($\{e^w=z\}\cong\mathbb{C}$, the universal cover), glued from sheets along a cut; branch points as where covering fails (L2).

## Problems
**P1** [discover · conjecture · tags: TOP-T-012] @beat-3 — On the Surface Workshop, lift several loops in $\mathbb{C}\setminus\{0\}$ through $\exp$ and record the difference of endpoints of the lift; compare with the winding numbers of T07.02. Conjecture what the difference measures and why it cannot change under deformation. *Why:* lifting is seen before it is proved.
**P2** [forge · prove · tags: TOP-T-012] @beat-4 — Prove the Lebesgue number lemma, path and homotopy lifting for $\mathbb{R}\to S^1$, and that the degree map $\pi_1(S^1)\to\mathbb{Z}$ is a well-defined isomorphism. *Why:* the reader builds the central computation.
**P3** [forge · prove · tags: TOP-T-015, TOP-P-010] @beat-2 — Prove that $z\mapsto z^n$ on $\mathbb{C}\setminus\{0\}$, $\exp$, and $\mathbb{R}^2\to T^2$ are coverings; that $z\mapsto z^2$ on $\mathbb{C}$ is not; and that $t\mapsto e^{2\pi it}$ on $(0,2)$ is a surjective local homeomorphism but not a covering. *Why:* the reader checks the definition where it holds and where it just fails.
**P4** [wield · compute · tags: TOP-T-012, TOP-P-006] @beat-4 — Compute the degree of $z\mapsto z^m\bar z^n$ on $S^1$ (answer $m-n$); show it is null-homotopic iff $m=n$; show every map $S^1\to S^1$ that extends to the disc has degree $0$. *Why:* degree as the invariant that separates maps.
**P5** [wield · prove · tags: TOP-T-013, TOP-P-007] @beat-5 — Using Brouwer, show every $3\times3$ matrix with positive entries has an eigenvector with positive entries (map the triangle $\{x_i\ge0,\sum x_i=1\}$ to itself by $v\mapsto Av/\sum_i(Av)_i$). *Why:* a fixed point theorem doing linear algebra; previews Perron-Frobenius (T06.11).
**P6** [connect · prove · tags: TOP-P-007, TOP-T-013] @beat-6 — Regrow the T02.05 winding picture of the fundamental theorem of algebra into a proof from the kernel of beat 6. Then prove Borsuk-Ulam for $S^2$ and deduce that $S^2$ is homeomorphic to no subset of $\mathbb{R}^2$. *Why:* the Book 2 picture becomes a theorem; the keystone returns.
**P7** [wield · compute · tags: TOP-T-016, TOP-P-010] @beat-7 — Compute deck groups of $z\mapsto z^n$, $\exp$ and $\mathbb{R}^2\to T^2$. For the 3-sheeted covers of the figure-eight with monodromy (i) $a=(1\,2\,3)$, $b=(2\,3)$ and (ii) $a=b=(1\,2\,3)$, show (i) has trivial deck group and is not regular, (ii) has deck group $\mathbb{Z}/3$ and is regular (deck maps are permutations commuting with the monodromy). *Why:* regular and nonregular covers side by side.
**P8** [wield · classify · tags: TOP-T-014, TOP-P-009] @beat-8 — Classify the connected covers of $S^1$ and of $T^2$ up to isomorphism; list the three connected 2-sheeted covers of $T^2$ as quotients $\mathbb{R}^2/\Lambda$ and count the 3-sheeted ones (four: index-$n$ subgroups of $\mathbb{Z}^2$ number $\sigma(n)$). *Why:* the classification used as a calculator.
**P9** [connect · explain · tags: TOP-P-009, TOP-P-011] @beat-8 — The 6-sheeted cover of the figure-eight given by the Cayley graph of $S_3$ with $a=(1\,2\,3)$, $b=(2\,3)$ is regular with deck group $S_3$. Match its intermediate covers with the intermediate fields of $\mathbb{Q}(\sqrt[3]2,\omega)/\mathbb{Q}$ from T05.08, identifying cover (i) of P7 with $\mathbb{Q}(\sqrt[3]2)$ and the 2-sheeted one with $\mathbb{Q}(\omega)$. *Why:* the Galois correspondence of Book 5 and the covering one become a single table.
**P10** [probe · counterexample · tags: TOP-P-007] @beat-5 — Give fixed-point-free continuous self-maps of the open disc, the annulus $1\le|z|\le2$, the sphere $S^2$ and the circle. Which hypothesis fails? *Why:* locates exactly what the theorem needs.
**P11** [wield · compute · tags: CPX-T-029, TOP-T-012] @beat-9 — The Riemann surface of $w^2=z(z-1)$ is a 2-sheeted cover of $\mathbb{C}\setminus\{0,1\}$. Compute the monodromy of loops around $0$, around $1$, and around both; conclude that $\sqrt{z(z-1)}$ has a single-valued branch on $\mathbb{C}\setminus[0,1]$. *Why:* monodromy chooses branch cuts, as T07.04 integrals require.

## Scales
Reading covers of the figure-eight: from a labeled graph, find the monodromy permutations, the index, whether the cover is regular, and the deck group. Gate: four covers in twenty minutes without error.

## Diagrams and instruments
- diagram: the two-column R5 table, the right column hidden until the reader has predicted it.
- instrument `surface-workshop`, preset "lifts through exp and z^n": draw loops, watch lifts (P1, P11).
- instrument `surface-workshop`, preset "covers of the figure-eight": build labeled graphs and read off monodromy (P7, P9).

## Gate
1. Give the kernel of the proof that $\pi_1(S^1)\cong\mathbb{Z}$.
2. Is $z\mapsto z^3-3z$ a covering map $\mathbb{C}\to\mathbb{C}$? Why not?
3. How many connected 2-sheeted covers has the torus?
4. Prove there is no retraction of the disc onto its boundary.
5. What is the deck group of a regular cover with subgroup $H$?

## Leaves the reader with
- Terms: path homotopy; fundamental group; induced homomorphism; simply connected; degree of a circle map; covering map; sheet; lift; deck transformation; regular cover; universal cover; monodromy action.
- Notation: $\pi_1(X,x_0)$; $f_*$; $p\colon\tilde X\to X$; $\operatorname{Deck}(\tilde X/X)$; $\deg$.
- Results: Lebesgue number lemma. Path and homotopy lifting (cut by a Lebesgue number, lift piece by piece). $\pi_1(S^1)\cong\mathbb{Z}$ (endpoint of the lift). No retraction and Brouwer for the disc (identity of $\mathbb{Z}$ through $0$). FTA (degree $n$ on large circles, $0$ on small). Borsuk-Ulam for $S^2$ (odd maps have odd degree). Lifting criterion (subgroup condition makes the lift path-independent). Sheets equal index; $\operatorname{Deck}\cong N(H)/H$. Classification of coverings as the Galois correspondence (statement; existence L2, proof in T07.08).
- Keystones: Brouwer (first proof); fundamental theorem of algebra (topological proof).

## Removal test
Without it the fundamental group has no entry point, T07.06, T07.08 and T10.09 lose their language, R5 is cited once, and twenty map items lose their home.

## Builder notes
Work in subsets of $\mathbb{R}^n$; say once that the arguments hold verbatim for the spaces of T07.07. Do not prove existence of the universal cover in full; T07.08 does. Show the R5 dictionary as a table and stop for prediction before the reveal; spend words on the breaks. Keep "covering" for genuine coverings: $z^2$ on $\mathbb{C}$ is a branched cover, named but not defined.


## Part 2. The reader's state on arrival

The reader has completed 44 earlier units (496 planned hours). Direct prerequisites are given in full; nearest first.

### T07.02 Cauchy's theorem (direct prerequisite)
- Terms: path integral; primitive; homotopy of paths; simply connected domain; winding number; order of a zero; harmonic conjugate; period.
- Notation: $\int_\gamma f\,dz$; $L(\gamma)$; $n(\gamma,a)$; $\oint$.
- Results: Goursat (quarter, nest, linearize at the limit point). Cauchy's theorem, homotopy form (cut the homotopy into squares with local primitives). Winding number is an integer. Cauchy integral formula (shrink the circle; bounded difference quotient). Analyticity, Cauchy estimates, Morera, Weierstrass convergence. Liouville (estimate on huge circles). Identity theorem (all-derivatives-vanish set is open and closed). Maximum modulus (mean value). Local mapping and open mapping ($k$-th root of a zero-free factor). Harmonic functions are real parts on simply connected domains (primitive of $u_x-iu_y$). General Cauchy theorem (L2). Cauchy-Pompeiu (L1).
- Moves: DEFORM named.

### T07.01 Holomorphic functions
- Terms: complex differentiable; holomorphic; entire; conformal; branch of the logarithm; principal branch; branch point and branch cut; Riemann sphere; stereographic projection; Mobius transformation; cross-ratio; harmonic function; harmonic conjugate.

### T05.08 Galois theory (direct prerequisite)
- Terms: automorphism group of an extension, normal extension, Galois extension, fixed field, Galois group of a polynomial, discriminant, resolvent cubic, cyclotomic polynomial, Gauss period, compositum.
- Notation: $\operatorname{Gal}(K/k)$, $K^H$, $\Phi_n$, $\sigma_a$, $\operatorname{Frob}_p$.
- Results: counting embeddings (extend one generator at a time; distinct roots give exact counts). Artin's theorem (a shortest relation over the fixed field, moved by $g$, becomes shorter). Fundamental theorem (Artin plus normality; degrees force the maps to be inverse). Discriminant test (the root-difference product changes sign under odd permutations). Irreducibility of $\Phi_n$ ($p$-th powers of roots stay roots, or reduction mod $p$ has a repeated root). Finite fields: Galois group cyclic, generated by Frobenius.

### T05.06 Fields and their extensions
- Terms: field extension, degree, finite and algebraic extension, transcendental element, minimal polynomial, simple extension, compositum, constructible number, splitting field, algebraic closure, prime subfield, Frobenius, finite field, primitive root, cyclotomic polynomial, separable polynomial, perfect field, purely inseparable (L2).

### T05.05 Factorization
- Terms: Euclidean domain, norm, associate, irreducible, prime element, PID, UFD, content, primitive polynomial, Noetherian ring, ascending chain condition, Gaussian prime, class group (named).

### T05.04 Rings and ideals
- Terms: ring, homomorphism, unit, zero divisor, nilpotent, idempotent, domain, field, characteristic, ideal, quotient ring, principal ideal, prime ideal, maximal ideal, comaximal, field of fractions, multiplicative set, localization, local ring, residue field, nilradical, Jacobson radical, chain, Zorn's lemma.

### T05.03 Building and breaking groups (direct prerequisite)
- Terms: composition series, composition factor, commutator, commutator subgroup, abelianization, derived series, solvable, central series, nilpotent, free group, presentation, relation, free product, extension, split extension.
- Notation: $[G,G]$, $G^{(i)}$, $F_n$, $\langle S\mid R\rangle$, $1\to N\to G\to Q\to1$.
- Results: Jordan-Holder (compare through $N\cap M$, induct). Abelianization is universal (commutators die in abelian targets). Solvability closed under extensions. Finite nilpotent equals product of Sylows (Frattini plus normalizers grow). Von Dyck (relations bound above, a model bounds below). Split equals semidirect (a homomorphic section gives a complement). Groups of order 8 classified.

### T05.02 Groups in action
- Terms: action, permutation representation, kernel of an action, conjugacy class, centralizer, normalizer, center, $p$-group, Sylow $p$-subgroup, simple group, automorphism, inner automorphism, characteristic subgroup, semidirect product.

### T05.01 Groups
- Terms: group, subgroup, cyclic group, order of an element, coset, index, homomorphism, isomorphism, kernel, image, normal subgroup, quotient group, direct product (internal and external), $Q_8$.

### T04.11 Vector calculus and the one theorem
- Terms: vector field; work; flux; conservative (gradient) field; potential; divergence; curl; Laplacian; orientation of a boundary; differential form (in $\mathbb{R}^2$, $\mathbb{R}^3$); closed and exact forms; conservation law.

### T04.10 Integration in several variables
- Terms: multiple integral; iterated integral; Jacobian determinant; volume element; arc length; surface area element; Gamma function; Beta function.

### T04.09 Inverse and implicit functions
- Terms: local diffeomorphism; regular value; regular level set; smooth surface (local graph); tangent space; normal space; matrix group.

### T04.08 Functions as points
- Terms: uniform distance; normed space; Banach space; equicontinuous; relatively compact; Bernstein polynomial; Lipschitz condition; integral equation; Picard iterates.

### T04.07 Power series and the exponential
- Terms: uniform convergence; radius of convergence; power series; analytic function; Taylor series; binomial series; $\pi$ (analytic definition).

### T04.06 The integral
- Terms: step function, partition, refinement, regulated function, Riemann sum, mesh, Darboux sums, antiderivative, improper integral, quadrature rule, degree of exactness, composite rule.

### T04.05 Extremes, convexity and Taylor
- Terms: critical point, local and global extremum, saddle point, Taylor polynomial, remainder, convex and concave function, Lagrange multiplier, order of convergence, linear and quadratic convergence, asymptotic error constant, Newton's method, multiple root.

### T04.04 The derivative as best linear approximation
- Terms: differentiable, derivative (as a linear map), Jacobian matrix, partial derivative, directional derivative, gradient, tangent plane, level curve, $C^1$, $C^k$, Hessian, critical point, Lipschitz bound.

### T04.03 Continuity and compactness
- Terms: open set, closed set, interior, closure, boundary, dense, limit of a function, continuity, discontinuity (removable, jump, essential), compact, sequentially compact, totally bounded, open cover, uniformly continuous, connected, path-connected, homeomorphism, Cantor set, contraction.

### T04.02 Limits and distance
- Terms: metric, metric space, open ball, convergent sequence, Cauchy sequence, complete metric space, completion, subsequence, $\limsup$, $\liminf$, series, partial sum, absolute and conditional convergence, rearrangement, 2-adic distance, ultrametric, orbit, fixed point.

### T04.01 The real numbers
- Terms: Cauchy sequence, null sequence, real number (as a class of Cauchy sequences of rationals), complete, upper bound, supremum, infimum, Archimedean property, dense subset, nested intervals, subsequence, transcendental number.

### T03.07 The spectral theorem and the singular value decomposition
- Terms: self-adjoint, Hermitian, normal, unitarily diagonalizable, Rayleigh quotient, spectral decomposition, Schur form, positive (semi)definite, Cholesky factorization, quadratic form, congruence, signature, principal axes, singular values and vectors, polar decomposition, operator norm, spectral radius, condition number, low-rank approximation, principal components, pseudoinverse.

### T03.06 Inner products and orthogonality
- Terms: inner product, norm, orthogonal, orthonormal basis, Gram-Schmidt, $QR$ factorization, orthogonal complement, orthogonal projection, least squares, normal equations, adjoint, isometry, orthogonal and unitary matrix, Householder reflection.

### T03.05 Eigenvalues: the modes of a map
- Terms: eigenvector, eigenvalue, eigenspace, characteristic polynomial, algebraic and geometric multiplicity, diagonalizable, companion matrix, invariant subspace, triangular form, minimal polynomial, nilpotent, Markov matrix, steady state, power iteration, Gershgorin disc.

### T03.04 Determinants and volume
- Terms: multilinear, alternating, determinant of a matrix and of a map, permutation formula, leading principal minor, cofactor, adjugate, Cramer's rule, orientation.

### T03.03 New spaces from old: quotients, duals, sums
- Terms: direct sum, product, complement, projection, coset, quotient space, universal property, dual space, functional, dual basis, transpose (dual map), annihilator, double dual, exact sequence, cokernel, split.

### T03.02 Vector spaces and linear maps
- Terms: vector space, subspace, span, linear combination, linear independence, basis, dimension, coordinates, linear map, kernel, image, rank, nullity, isomorphism, matrix of a map, change of basis, similar matrices, trace.

### T03.01 Linear systems and elimination
- Terms: linear system, homogeneous system, augmented matrix, row operation, (reduced) row echelon form, pivot, free variable, elementary matrix, invertible matrix, $LU$ factorization, permutation matrix, operation count.

### T02.07 Linear maps of the plane
- Terms: linear map, matrix (of a map), composition, determinant as area factor, invertible, trace, eigenvector, eigenvalue, characteristic equation, diagonalization, quadratic form, principal axes.

### T02.06 Symmetry
- Terms: isometry, symmetry group, group, dihedral group, cyclic group, permutation, cycle, transposition, sign, even permutation, isomorphism, action, orbit, stabilizer, Platonic solid.

### T02.05 Complex numbers: the plane as a number system
- Terms: complex number, real and imaginary part, modulus, argument, conjugate, polar form, root of unity, winding number (informal).

### T02.04 The circle and its functions
- Terms: radian, arc-length angle, unit circle, period, even and odd function, polar coordinates, principal value, rotation.

### T02.03 Vectors
- Terms: vector (displacement), linear combination, collinear, coplanar, length, dot product, perpendicular, projection, normal vector, signed area, signed volume, orientation, cross product.

### T02.02 Coordinates and graphs
- Terms: coordinate system, distance formula, midpoint, slope, locus, tangent line, parabola, focus, graph, monotone, transformation of a graph, rational parametrization, node, cusp.

### T02.01 Measuring: length, area, angle
- Terms: congruence, rigid motion, similarity, area, volume, Cavalieri's principle, circle, tangent, inscribed and central angle, radian, $\pi$, sector.

### T01.10 Sets, maps and infinity
- Terms: set, subset, power set, product, map (function), domain, codomain, graph, image, preimage, injective, surjective, bijective, inverse, relation, equivalence relation, partition, quotient set, partial and total order, quantifier, contrapositive, countable, uncountable.

### T01.09 Polynomials, the other integers
- Terms: polynomial over a field, coefficient, degree, monic, polynomial function, root, multiplicity, irreducible polynomial, interpolation, partial fractions, formal derivative.

### T01.08 Powers, roots and the irrational
- Terms: power, root, rational exponent, irrational number, real number (as an infinite decimal), discriminant, arithmetic, geometric and harmonic means, exponential function, logarithm, half-life, doubling time.

### T01.07 Clock arithmetic
- Terms: congruence modulo $n$; residue class; unit; zero divisor; inverse modulo $n$; Euler's function; order of an element; public-key encryption.

### T01.06 The art of counting
- Terms: product rule; sum rule; permutation; combination; multiset; multinomial coefficient; bijective proof; composition; graph, vertex, edge, degree, complete graph $K_n$, $K_{3,3}$, Petersen graph; pigeonhole principle; inclusion-exclusion; derangement; surjection; Dyck path; Catalan number; reflection principle.

### T01.05 Induction and recursion
- Terms: induction, base case, inductive step; strong induction; sequence; recursion; arithmetic and geometric sequence; telescoping sum; factorial; binomial coefficient; Fibonacci numbers.

### T01.04 Divisibility and the primes
- Terms: divisor; multiple; prime; composite; well-ordering; remainder; floor, ceiling, fractional part; greatest common divisor; least common multiple; coprime; Euclid's algorithm; Bezout coefficients; proof by contradiction; least counterexample.

### T01.03 New numbers: negatives and fractions
- Terms: integer; negative; additive inverse; fraction; equivalence relation; well defined; field; absolute value; distance on the line; density; terminating and repeating decimal; proportion.

### T01.02 Unknowns: algebra as arithmetic with a blank
- Terms: unknown; variable; parameter; expression; identity; equation; solution; factoring; reversible step; inequality.

### T01.01 Counting and the laws of arithmetic
- Terms: whole number; one-to-one matching; array; commutative, associative and distributive laws; identity elements 0 and 1; place value; order; estimate; proof; counterexample.

## Part 3. Strategy cards named by the spec

### TRANSLATE
- **Slogan:** Carry the problem into a world where it is easier, in a way that respects structure; solve it there; carry the answer back.
- **Recipe:** Build the dictionary (a functor or an invariant). Check it respects composition. Compute on the easy side. Remember that the dictionary may lose information: equal invariants need not mean equal objects.
- **Tell:** "I cannot tell these two apart by looking; what number or group could tell them apart?"
- **First met:** T02.02 (coordinates turn geometry into algebra).
- **Returns:** a basis turns a vector space into $F^n$, classification by dimension (T03.02); fundamental group, homology, degree (T07.03, T07.09); representations turn groups into matrices (T05.10); characteristic functions turn distributions into functions (T06.09); reductions between problems (T11.07); classification theorems throughout (surfaces T07.07, finitely generated modules T05.07, root systems T08.05).

### TRANSFER
- **Slogan:** Two theories with the same skeleton: learn one, read off the other from a dictionary.
- **Recipe:** Line up the two sides term by term (the Rosetta stones in `rosetta.md`). Carry each definition, theorem and proof across. Mark exactly where the dictionary breaks; the breaks are where the new mathematics is.
- **Tell:** "I have seen this proof before, with different nouns."
- **First met:** T01.09 (polynomials behave like integers).
- **Returns:** Euclidean domains (T05.05); finite and infinite dimensions (T06.05, T09.01); measure and probability (T06.01); Galois theory and covering spaces (T07.03); discrete and continuous (T06.11, T09.05, T09.12); real and $p$-adic (T10.02); number fields, function fields and Riemann surfaces (T10.05, T10.09); Lie groups and Lie algebras (T08.04); classical and quantum (T09.04); logic and geometry (T12.04).

### DEFORM
- **Slogan:** Change the problem continuously into one you can solve, and watch what cannot change.
- **Recipe:** Build a path of problems from yours to a simple one. Find a quantity that is constant along the path (an integer, a homotopy class). Or perturb to general position, count there, and argue the count is stable.
- **Tell:** "An integer that depends continuously on something must be constant."
- **First met:** T02.05 (the winding picture of the fundamental theorem of algebra); named in T07.02.
- **Returns:** homotopy invariance of contour integrals (T07.02); homotopy and degree (T07.03, T07.10); Rouche (T07.04); transversality, Sard, Morse functions (T08.01, T08.02); invariance of the Fredholm index (T09.03); method of continuity (T09.08); Bezout by moving curves (T10.08); Baire-generic arguments (T07.07).

### DUALIZE
- **Slogan:** Study a thing through the functions on it; swap the roles of points and tests.
- **Recipe:** Form the dual (maps to the scalars, to the circle, to a field). Find the pairing. Read each statement about the original as a statement about the dual with arrows reversed. Ask whether the double dual gives you back what you started with.
- **Tell:** "I understand the measurements better than the thing measured."
- **First met:** T02.08 (points and lines exchange in the projective plane); named in T03.03 (dual space).
- **Returns:** adjoints and transposes (T03.06); Galois correspondence (T05.08); Frobenius reciprocity (T05.11); $L^p$ and $L^q$, Riesz representation (T06.04, T06.05); distributions (T06.07); Pontryagin duality (T06.07); Poincare duality (T07.12); Hahn-Banach, weak topologies, convex and linear-programming duality (T09.01, T09.02, T09.13); Legendre transform (T08.09); Nullstellensatz: ideals and point sets (T10.03); planar duality (T11.02).

### SYMMETRIZE
- **Slogan:** Find the group that acts; use orbits, stabilizers, invariants and averages.
- **Recipe:** Identify the symmetries. Count with orbit-stabilizer. Choose a convenient representative ("without loss of generality"). Look for invariants. Average over the group to produce invariant objects. Or quotient by the symmetry.
- **Tell:** "Nothing changes if I rotate / relabel / translate."
- **First met:** T02.06 (symmetry).
- **Returns:** Sylow theory by actions (T05.02); Galois theory (T05.08); Maschke by averaging (T05.10); translation-invariance and Fourier analysis (T06.06); automorphisms of the disc (T07.05); deck transformations (T07.03); Haar measure, homogeneous spaces (T08.04); Noether's theorem (T08.09); Polya counting (T11.01); geometry as the study of invariants of a group (T02.08).

### Cast
| Slug | Character | Debut | Arc |
|---|---|---|---|
| `circle` | $S^1=\mathbb{R}/\mathbb{Z}=U(1)$ | T02.04 | angles; unit complex numbers; a quotient; a group; home of Fourier series; $\pi_1=\mathbb{Z}$; covered by the line; a Lie group; rotations as dynamics |
| `torus` | $T^2=\mathbb{R}^2/\mathbb{Z}^2=\mathbb{C}/\Lambda$ | T04.09 | a level set; a quotient; $\pi_1=\mathbb{Z}^2$; flat metric; double Fourier series; elliptic curve; lattice |
| `figure-eight` | wedge of two circles, the free group $F_2$, the trefoil knot | T05.03 | free group; fundamental group; coverings are trees; knot group; Banach-Tarski |
| `exponential` | $e^x$, $e^{i\theta}$, $e^{tA}$ | T01.08 | growth; the function that is its own derivative; Euler's formula; a homomorphism; matrix exponential; covering map; exponential map of a Lie group |

### Rosetta stones
| ID | Left | Right | Sample entries | Where it breaks | Units |
|---|---|---|---|---|---|
| R5 | Galois theory of fields | Covering spaces | extension / covering; Galois group / deck group; intermediate field / intermediate covering; separable closure / universal cover; normal / regular | arrows reverse in one and not the other; topology has base points and paths | T05.08, T07.03, T07.08, T10.09, T12.05 |

### Keystones
| Slug | Keystone | Returns |
|---|---|---|
| `fta` | Fundamental theorem of algebra | T02.05 statement and winding picture; T04.03 minimum modulus by compactness; T05.09 Galois theory plus Sylow; T07.02 Liouville; T07.03 degree of a loop |
| `brouwer` | Brouwer's fixed point theorem | T07.03 the disc, by the fundamental group; T07.10 all dimensions, by homology; T08.01 by smooth degree |

## Part 4. Acceptance checklist

- [ ] Every beat of the spec is present, in order.
- [ ] Every problem of the spec is present at its marked place, and the text after it uses its result where the spec says so.
- [ ] Every term and symbol is defined in this unit or appears in the reader's state.
- [ ] Notation matches the conventions.
- [ ] Every L3 theorem has its kernel stated before and after its proof; kernel is at most 25 words.
- [ ] Each move used is named, with its recipe recalled in one sentence.
- [ ] No forbidden word; no bullet list in the narrative.
- [ ] Every statement given without proof is marked with its level.
- [ ] Every problem has been solved by the builder; the solution uses only this unit and the reader's state.
- [ ] Length within 6,000 to 9,000 words of narrative (rungs: 8,000 to 14,000).
