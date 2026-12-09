# Build brief for T04.04 The derivative as best linear approximation

Read `05-builders-guide/conventions.md` and `05-builders-guide/style-guide.md` first. Follow `05-builders-guide/build-procedure.md`. You may assume exactly what Part 2 lists.

## Part 1. The spec

---
id: T04.04
title: 'The derivative as best linear approximation'
book: 4
hours: 12
requires: [T04.03, T03.02]
moves_introduced: [LINEARIZE]
moves_used: [APPROXIMATE]
cast: [delta-and-bump, monsters]
instruments: [plane-mapper]
keystones: []
rosetta: []
covers: [ANA-C-033, SCH-C-077, SCH-C-224, SCH-C-225, SCH-C-226, SCH-C-227, SCH-C-228, SCH-C-231, SCH-C-232, SCH-C-237, SCH-C-239, SCH-C-252, SCH-C-254, SCH-C-255, SCH-C-256, SCH-C-257, SCH-C-258, SCH-C-259, SCH-T-039, SCH-T-051, SCH-T-053, SCH-P-041]
---
# T04.04 The derivative as best linear approximation

## Purpose
The reader learns the derivative in its final form, the linear map $Df(a)$ with $f(a+h)=f(a)+Df(a)h+o(|h|)$, in every dimension from the start. Slopes, partials, gradients and Jacobians become coordinates of this one object, and the chain rule says the derivative of a composite is the composite of the derivatives. The mean value theorem turns local information into global inequalities. The unit introduces LINEARIZE.

## Reader arrives knowing
- Metric spaces, limits of functions, continuity, compactness, the extreme value theorem, the intermediate value theorem (T04.02, T04.03).
- Linear maps $\mathbb{R}^n\to\mathbb{R}^m$ and their matrices; composition is matrix multiplication; kernel and image (T02.07, T03.02).
- Determinant as volume factor (T03.04); inner products, Cauchy-Schwarz, the adjoint (T03.06); operator norm (T03.07).
- Polynomials and the binomial theorem (T01.05, T01.09); the cusp $y^2=x^3$ and node from the cast `cubics` (T02.02).
- $\sin$, $\cos$, $e^x$ are known as functions but not yet differentiable by proof (T02.04, T01.08).

## Narrative arc
- Hook: Zoom in on $y=x^2$ near $x=1$ and it becomes a line of slope 2; $|x|$ at $0$ stays a corner; $z\mapsto z^2$ sends a tiny square grid near $1+i$ to a rotated, scaled square grid. Smoothness means "looks linear under the microscope".
- Stakes: Linear problems are the ones we can fully solve (Book 3). If a map is linear up to a small error near each point, linear algebra reaches the nonlinear world.
- Turn: Define the derivative as the linear map that approximates $f$ with error $o(|h|)$, not as a slope. Then one definition covers every dimension, and the chain rule is forced.
- Payoff: The chain rule, the mean value theorem, a usable test for differentiability, and inequalities proved by bounding a derivative.
- Cliffhanger: At an interior maximum the derivative vanishes. What decides between a maximum, a minimum and a saddle when it does, and how good is the linear approximation, quantitatively? (T04.05.)

## Beats
1. [NEW] LINEARIZE introduced through the derivative. For $f\colon U\to\mathbb{R}^m$, $U\subseteq\mathbb{R}^n$ open, $f$ is differentiable at $a$ if some linear $L$ satisfies $|f(a+h)-f(a)-Lh|/|h|\to0$; then $Df(a)=L$. Uniqueness (kernel: two such maps differ by a linear map that is $o(|h|)$, and scaling $h$ forces it to be zero). In one variable $L$ is multiplication by $f'(a)=\lim (f(a+h)-f(a))/h$, the slope and rate of change, now a consequence. Differentiable implies continuous. Examples: affine maps; $x^n$ by the binomial theorem; the quadratic form $x^{\mathsf T}Ax$. Box the move's card.
2. [NEW] Coordinates of the derivative. The Jacobian matrix of partial derivatives; directional derivatives $D_vf(a)=Df(a)v$; the gradient $\nabla f(a)$ as the vector representing $Df(a)$ through the inner product, pointing in the direction of steepest increase (Cauchy-Schwarz); level curves and graphs of functions of two variables; the tangent plane to a graph.
3. [NEW] Rules. Linearity, product and quotient rules. The chain rule $D(g\circ f)(a)=Dg(f(a))\circ Df(a)$; kernel: the error of a composite is the image of a small error under a bounded linear map plus a small error of a small increment. In coordinates it is the product of Jacobians. Consequences: the derivative of an inverse function in one variable, hence of $x^{p/q}$; parametric differentiation $dy/dx=y'(t)/x'(t)$ where $x'(t)\ne0$. Implicit differentiation (L2): differentiate $F(x,y(x))=0$ assuming $y$ differentiable; the justification is T04.09.
4. [RETURN:monsters] Where differentiability fails. $|x|$ and the step function (the `delta-and-bump` debut) at $0$; $x|x|$ is differentiable with a corner in its derivative; $x^2\mathbf 1_{\mathbb{Q}}(x)$ is differentiable only at $0$. In two variables: $xy/(x^2+y^2)$ has both partial derivatives at the origin but is not even continuous there; $x^3y/(x^6+y^2)$ has every directional derivative equal to $0$ at the origin yet is not continuous. Partial derivatives do not make a derivative.
5. [NEW] The mean value theorem. Fermat: at an interior extremum of a differentiable function the derivative vanishes. Rolle (kernel: a continuous function on a closed interval attains an extreme, interior unless the function is constant, where the derivative must vanish). Mean value theorem and Cauchy's mean value theorem (subtract the chord, apply Rolle). Consequences: $f'=0$ on an interval gives a constant; the sign of $f'$ gives monotonicity; $|f'|\le M$ gives a Lipschitz bound; inequalities proved by MVT. Several variables: the mean value inequality $|f(b)-f(a)|\le\sup_{[a,b]}\|Df\|\,|b-a|$ (kernel: apply Rolle's corollary to $t\mapsto\langle f(a+t(b-a)),u\rangle$ with $u$ the unit vector along $f(b)-f(a)$).
6. [MOVE:APPROXIMATE] Continuous partial derivatives imply differentiability. Delta: the error is controlled one coordinate at a time. Kernel: walk from $a$ to $a+h$ along coordinate directions, apply the one-variable MVT on each leg, and continuity of the partials makes each error $o(|h|)$. The class $C^1$.
7. [NEW] Higher derivatives. $C^k$ functions; the second derivative as a bilinear map, recorded by the Hessian matrix. Equality of mixed partials for $C^2$ functions (L2: statement, proof idea by applying the MVT to a second difference in two orders, and the counterexample $xy(x^2-y^2)/(x^2+y^2)$).
8. [MOVE:LINEARIZE] Looking through the microscope with the Plane Mapper. Delta: the move is now applied to a map of the plane rather than to a graph. Near $1+i$, $z\mapsto z^2$ acts on a small grid like its Jacobian $\begin{pmatrix}2x&-2y\\2y&2x\end{pmatrix}$, a rotation-scaling by $2z$ (preview of T07.01). $|\det Df|$ is the local area factor (preview of T04.10). Where $Df$ is invertible the map looks invertible (preview of T04.09); at $0$ it folds.

## Problems
**P1** [discover · explain · tags: LINEARIZE] @beat-1 — With the Plane Mapper, zoom in on the graph of $x^2$ at $1$ and of $|x|$ at $0$; then apply $z\mapsto z^2$ to a grid of side $0.01$ centered at $1+i$. Which pictures look linear, and which linear map does the last one look like? *Why:* the reader sees the derivative as a linear map before it is defined.
**P2** [forge · prove · tags: SCH-T-039, LINEARIZE] @beat-3 — From the $o(|h|)$ definition prove that the derivative is unique, that differentiability implies continuity, and the chain rule. *Why:* the reader builds the rule every later computation uses.
**P3** [wield · compute · tags: SCH-T-053] @beat-3 — For $F(x,y)=(x^2-y^2,2xy)$ and $G(u,v)=(u+v,uv)$ compute $D(G\circ F)(1,1)$ twice: by the chain rule and directly. For $f(x,y,z)=x^2y+yz^3$ find the directional derivative at $(1,2,1)$ along $(1,2,2)/3$ and the direction of steepest increase. Find the tangent plane to $z=x^2+3xy$ at $(1,1,4)$. *Why:* fluency with Jacobians, gradients and tangent planes.
**P4** [forge · prove · tags: SCH-T-053] @beat-1 — Show that $q(x)=x^{\mathsf T}Ax$ has $Dq(x)h=x^{\mathsf T}(A+A^{\mathsf T})h$. Show that $\det(I+H)=1+\operatorname{tr}H+o(\|H\|)$, so the derivative of $\det$ at $I$ is the trace. Show that the derivative of $X\mapsto X^{-1}$ at $I$ is $H\mapsto-H$, using $(I+H)^{-1}-I+H=H^2(I+H)^{-1}$. *Why:* derivatives of maps on spaces of matrices, needed for matrix groups in T04.09 and T08.04.
**P5** [probe · counterexample · tags: SCH-P-050] @beat-4 — Show that $f(x,y)=xy/(x^2+y^2)$, $f(0,0)=0$, has both partial derivatives at the origin but is not differentiable there. Show that $g(x,y)=x^3y/(x^6+y^2)$, $g(0,0)=0$, has all directional derivatives equal to $0$ at the origin, yet $g(x,x^3)=\tfrac12$. Show that $x^2\mathbf 1_{\mathbb{Q}}(x)$ is differentiable only at $0$. *Why:* shows exactly where the coordinate picture of the derivative breaks down.
**P6** [wield · prove · tags: SCH-T-051, SCH-P-041] @beat-5 — Prove $na^{n-1}(b-a)\le b^n-a^n\le nb^{n-1}(b-a)$ for $0<a<b$, and deduce $10.04<\sqrt{101}<10.05$ from the MVT for $\sqrt x$. Prove that if $f\colon[a,b]\to[a,b]$ is differentiable with $|f'|\le q<1$ then $f$ is a contraction. *Why:* inequalities from the MVT, and the bridge to the contraction theorem of T04.03.
**P7** [wield · prove · tags: SCH-P-041] @beat-5 — Prove that $f'>0$ on an interval implies $f$ strictly increasing and that $f'=0$ implies $f$ constant; show that $x^3$ is strictly increasing although $f'(0)=0$. Prove that $x^3-3x+1$ has exactly three real roots. *Why:* monotonicity from the derivative and the count of roots, a standard examination combination.
**P8** [forge · prove · tags: SCH-T-053, APPROXIMATE] @beat-6 — Prove that a function on an open subset of $\mathbb{R}^2$ whose partial derivatives exist and are continuous is differentiable. *Why:* the reader proves the criterion that makes the Jacobian a practical test.
**P9** [connect · compute · tags: SCH-T-039] @beat-3 — Return to the cubics of T02.02. Parametrize the cusp $y^2=x^3$ by $(t^2,t^3)$ and the node $y^2=x^2(x+1)$ by $(t^2-1,t(t^2-1))$. Compute $dy/dx$ where the parametrization allows it, and explain what happens to the velocity at the singular point of each curve. *Why:* parametric differentiation meets the singular points of the cast's cubics, which return in T10.08.
**P10** [wield · compute · tags: SCH-T-053] @beat-7 — Compute the Hessian of $x^3y^2+xy^4$ and check that the mixed partials agree. For $f=xy(x^2-y^2)/(x^2+y^2)$, $f(0,0)=0$, show $\partial_x\partial_yf(0,0)=-1$ and $\partial_y\partial_xf(0,0)=1$ (with the order convention stated). *Why:* the symmetry of second derivatives and its hypothesis.

## Scales
Differentiation of polynomial, rational and algebraic functions of one and several variables, with product, quotient and chain rules; Jacobians and gradients. Gate: twelve items in twenty minutes without error. Exponential, logarithmic and trigonometric functions join the scales in T04.07.

## Diagrams and instruments
- diagram: a small disc around $a$ mapped by a nonlinear $f$ to a slightly curved ellipse, overlaid with its image under $f(a)+Df(a)h$. It shows the $o(|h|)$ error as the gap between the two shapes.
- instrument `plane-mapper`, preset "zoom on a map": the reader applies $z\mapsto z^2$ and $(x,y)\mapsto(x^2-y^2,2xy+x)$ to grids of shrinking size around chosen points and compares with the Jacobian image.

## Gate
1. Define $Df(a)$ for $f\colon\mathbb{R}^n\to\mathbb{R}^m$ and compute it for $f(x,y)=(xy,x+y^2)$ at $(1,2)$.
2. State and prove the chain rule in one variable from the definition.
3. Prove Rolle's theorem and use the mean value theorem to show $|\sqrt{x}-\sqrt{y}|\le|x-y|/2$ for $x,y\ge1$.
4. Give a function of two variables with both partial derivatives at $0$ that is not differentiable at $0$.
5. In which direction does $f(x,y)=x^2-3xy$ increase fastest at $(1,1)$, and at what rate?

## Leaves the reader with
- Terms: differentiable, derivative (as a linear map), Jacobian matrix, partial derivative, directional derivative, gradient, tangent plane, level curve, $C^1$, $C^k$, Hessian, critical point, Lipschitz bound.
- Notation: $Df(a)$, $f'(a)$, $\partial_if$, $D_vf$, $\nabla f$, $o(|h|)$, $C^k(U)$.
- Results: uniqueness of the derivative (a linear map that is $o(|h|)$ vanishes). Differentiable implies continuous. Chain rule (a bounded linear map of a small error is small). Derivative of an inverse function in one variable. Rolle (an interior extreme of a continuous function). Mean value theorem and Cauchy's version (subtract the chord). Mean value inequality in several variables (Rolle along a segment after projecting on the right unit vector). Continuous partials imply differentiable (one coordinate at a time). Symmetry of mixed partials for $C^2$ (L2).
- Moves: LINEARIZE met and named.

## Removal test
Without this unit there is no derivative: Taylor and Newton (T04.05), the fundamental theorem of calculus (T04.06), the inverse function theorem (T04.09), differential equations (T04.12), holomorphic functions (T07.01) and manifolds (T08.01) start here, as does LINEARIZE.

## Builder notes
Never define the derivative as a tangent slope (conventions, section 4). Differentiate only polynomial, rational and algebraic functions; do not use $\sin'=\cos$ or $(e^x)'=e^x$, which are proved in T04.07, and choose every example accordingly (the cast's $x^2\sin(1/x)$ also waits for T04.07). Use $Df(a)$ for the linear map and $f'(a)$ only in one variable. The bump function $e^{-1/x}$ also waits for T04.07; here `delta-and-bump` appears only as $|x|$ and the step. Implicit differentiation is a computation here; do not state the implicit function theorem. Keep the gradient tied to the inner product (it generalizes in T08.06). Taylor and second-derivative tests are T04.05.


## Part 2. The reader's state on arrival

The reader has completed 21 earlier units (226 planned hours). Direct prerequisites are given in full; nearest first.

### T04.03 Continuity and compactness (direct prerequisite)
- Terms: open set, closed set, interior, closure, boundary, dense, limit of a function, continuity, discontinuity (removable, jump, essential), compact, sequentially compact, totally bounded, open cover, uniformly continuous, connected, path-connected, homeomorphism, Cantor set, contraction.
- Notation: $A^\circ$, $\overline A$, $\partial A$, $\lim_{x\to a}f(x)$, $\lim_{x\to a^+}$, $f^{-1}(U)$.
- Results: closed iff sequentially closed. Three definitions of continuity agree (a failure yields a bad sequence). Compact iff sequentially compact iff complete and totally bounded (pigeonhole into small balls). Heine-Borel (bisect a bad cover). Extreme value theorem. Uniform continuity on compacts (bad pairs converge). Fundamental theorem of algebra (minimum modulus). Intermediate value theorem (intervals are connected). Contraction mapping theorem (geometric steps make a Cauchy orbit).
- Moves: COMPACTIFY met and named; FIX met in contraction form.
- Keystone: fundamental theorem of algebra, proved by minimum modulus.

### T04.02 Limits and distance
- Terms: metric, metric space, open ball, convergent sequence, Cauchy sequence, complete metric space, completion, subsequence, $\limsup$, $\liminf$, series, partial sum, absolute and conditional convergence, rearrangement, 2-adic distance, ultrametric, orbit, fixed point.

### T04.01 The real numbers
- Terms: Cauchy sequence, null sequence, real number (as a class of Cauchy sequences of rationals), complete, upper bound, supremum, infimum, Archimedean property, dense subset, nested intervals, subsequence, transcendental number.

### T03.02 Vector spaces and linear maps (direct prerequisite)
- Terms: vector space, subspace, span, linear combination, linear independence, basis, dimension, coordinates, linear map, kernel, image, rank, nullity, isomorphism, matrix of a map, change of basis, similar matrices, trace.
- Notation: $F[x]_{\le n}$; $\operatorname{span}$; $\dim V$; $\ker T$, $\operatorname{im}T$, $\operatorname{rank}$; $[T]$ for the matrix of $T$; $P^{-1}AP$; $\operatorname{tr}$.
- Results: Exchange lemma (express the long list in the short one; more unknowns than equations gives a dependency). Classification by dimension (a basis is an isomorphism with $F^n$). Rank-nullity (extend a kernel basis; the new vectors map to a basis of the image). Injective iff surjective in equal finite dimension. A finite field has prime-power size.
- Moves: OBSTRUCT met and named; CHARACTERIZE used for bases.

### T03.01 Linear systems and elimination
- Terms: linear system, homogeneous system, augmented matrix, row operation, (reduced) row echelon form, pivot, free variable, elementary matrix, invertible matrix, $LU$ factorization, permutation matrix, operation count.

### T02.07 Linear maps of the plane
- Terms: linear map, matrix (of a map), composition, determinant as area factor, invertible, trace, eigenvector, eigenvalue, characteristic equation, diagonalization, quadratic form, principal axes.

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

### LINEARIZE
- **Slogan:** Replace the thing by its best linear approximation, solve the linear problem, then carry the answer back.
- **Recipe:** Find the linear object (derivative, tangent space, Lie algebra). Do linear algebra. Transfer back with an inverse-function, implicit-function, Newton or Hensel argument, controlling the error.
- **Tell:** "Near this point it looks almost like a straight line / a matrix."
- **First met:** T04.04 (the derivative).
- **Returns:** Newton's method (T04.05); inverse and implicit function theorems (T04.09); stability of equilibria (T04.12, T09.09); Cauchy-Riemann: complex derivative as a rotation-scaling (T07.01); tangent spaces of manifolds (T08.01); Lie algebra of a Lie group (T08.04); first variation, Euler-Lagrange (T08.06, T08.09); Hensel's lemma (T10.02); Zariski tangent space $\mathfrak m/\mathfrak m^2$, dual numbers (T10.04, T10.12).

### APPROXIMATE
- **Slogan:** Get the hard thing as a limit of easy things, with the error under control.
- **Recipe:** Choose simple approximants. Write the error. Play the game: the adversary names a tolerance, you answer with a stage beyond which the error is smaller. Take care when two limits interact; uniformity is the licence for exchanging them.
- **Tell:** "I can get as close as I like."
- **First met:** T02.01 (Archimedes traps the circle between polygons); named in T04.02.
- **Returns:** derivative and integral (T04.04, T04.06); Taylor (T04.05); uniform convergence (T04.07, T04.08); convergence theorems (T06.02); mollifiers and approximate identities (T06.04); Weierstrass approximation (T04.08); numerical schemes and their error (T09.11, T09.12); asymptotic expansions (T09.14).

### Cast
| Slug | Character | Debut | Arc |
|---|---|---|---|
| `delta-and-bump` | $|x|$, the step, the bump function, the Dirac delta | T04.04 | where smoothness fails; smooth but not analytic; approximate identities; distributions; fundamental solutions |
| `monsters` | $\mathbf 1_{\mathbb{Q}}$, $x^n$ on $[0,1]$, moving bumps, $x^2\sin(1/x)$, a nowhere-differentiable function | T04.03 | each kills one false belief; pointwise versus uniform; the three ways weak limits fail |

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
