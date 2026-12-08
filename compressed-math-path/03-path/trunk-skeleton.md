# Trunk skeleton

The trunk is 127 units in 12 Books. This file is the authoritative statement of **what each
unit contains and depends on**. Unit specs in `04-units/trunk/` expand these entries; if a spec
and this file disagree, this file wins until it is deliberately changed.

**Reading an entry.** `hours` is planned reader time (reading, problems and scales).
`requires` lists direct prerequisites only; everything those units require is implied.
`moves+` are moves introduced (taught in full) here; `moves` are moves used by name.
`cast` uses the slugs in `01-strategy/cast.md`. Content is at level L3 unless a topic is
marked (L2) or (L1). Levels are defined in `05-builders-guide/conventions.md`.

---

# Book 1. The Laws of Number

*Driving question: why do the rules of arithmetic work, and how far can they be pushed?*
*Entry E0. The reader can add, subtract, multiply and divide whole numbers. Nothing else is assumed.*

### T01.01 Counting and the laws of arithmetic
- hours: 8 | requires: none
- moves+: DOUBLE-COUNT | moves: none
- cast: none
- content: Whole numbers arise from counting; what makes them numbers is the laws they obey. Addition and multiplication as joining and as arrays. The commutative, associative and distributive laws, each proved by a picture (an array read by rows and by columns). Place value as "a polynomial in ten" and why column arithmetic works. Order and the number line. Estimation and orders of magnitude. The idea of a proof: an argument that leaves no case unchecked.
- unlocks: every later unit; the habit of asking "why is that rule true?"

### T01.02 Unknowns: algebra as arithmetic with a blank
- hours: 10 | requires: T01.01
- moves+: none | moves: DOUBLE-COUNT
- cast: none
- content: Letters for numbers not yet known or not yet chosen. Expressions; expanding and factoring by the distributive law; identities $(a+b)^2$, $a^2-b^2$ by area. Solving linear equations by doing the same to both sides; what "=" asserts. Turning word problems into equations. Inequalities between positive quantities. Formulas as general statements; checking a claimed identity versus solving an equation.
- unlocks: all symbolic work. Scales: manipulation fluency.

### T01.03 New numbers: negatives and fractions
- hours: 10 | requires: T01.02
- moves+: EXTEND, GLUE | moves: none
- cast: none
- content: Subtraction fails; EXTEND to the integers; the laws force $(-1)(-1)=1$. Division fails; EXTEND to fractions; two fractions name the same number when $ad=bc$ (GLUE), and addition and multiplication must be checked to be well defined. $\mathbb{Q}$ as a number system in which all four operations work (the word *field*). Order, density, the number line; the sign rule for inequalities; absolute value as distance. Decimals and percentages as notation for fractions. Ratio and proportion; direct proportion $y=kx$ as the first linear function.
- unlocks: T01.07 (the same GLUE), T04.01, T05.04 (field of fractions).

### T01.04 Divisibility and the primes
- hours: 10 | requires: T01.03
- moves+: EXTREMIZE, COMPUTE, CHARACTERIZE | moves: DOUBLE-COUNT
- cast: integers
- content: Division with remainder. Divisors, primes, the sieve. Infinitely many primes (Euclid). Greatest common divisor, characterized as the common divisor that every common divisor divides; Euclid's algorithm and why it stops; Bezout's identity. Euclid's lemma and unique factorization, proved by least counterexample. Proof by contradiction; the well-ordering principle. How fast Euclid's algorithm runs.
- unlocks: T01.07, T01.09, T05.05. Keystone: infinitude of primes (first proof).

### T01.05 Induction and recursion
- hours: 10 | requires: T01.04
- moves+: INDUCT, ENCODE | moves: EXTREMIZE
- cast: fibonacci-catalan, geometric-series
- content: Induction as a proof engine, equivalent to well-ordering. Sums $1+\dots+n$, sums of squares, the finite geometric series. Definitions by recursion; Fibonacci numbers; Tower of Hanoi. Strong induction. Binomial coefficients, Pascal's triangle and the binomial theorem; $(1+x)^n$ as a package holding a whole row (ENCODE). Arithmetic and geometric sequences; compound growth.
- unlocks: everything; T11.01.

### T01.06 The art of counting
- hours: 12 | requires: T01.05
- moves+: none | moves: DOUBLE-COUNT, INDUCT
- cast: fibonacci-catalan, graphs
- content: Product and sum rules. Permutations and combinations. Counting by bijection. Double counting (handshakes; the first graphs). Pigeonhole principle. Inclusion-exclusion for two and three sets, then in general. Stars and bars. A first meeting with Catalan numbers. Problems where the difficulty is deciding *what* to count.
- unlocks: T01.11, T02.06, T11.01, T11.02.

### T01.07 Clock arithmetic
- hours: 12 | requires: T01.04, T01.06
- moves+: SPLIT, LOCALIZE | moves: GLUE, COMPUTE, CHARACTERIZE, EXTREMIZE, DOUBLE-COUNT
- cast: integers, finite-fields
- content: Congruence modulo $n$; $\mathbb{Z}/n$ as numbers GLUED together; arithmetic on classes is well defined. Units and inverses from Bezout; $\mathbb{Z}/p$ is a field. Fermat's little theorem and Euler's theorem by a counting argument. The Chinese remainder theorem: a number modulo $mn$ is a pair of independent numbers modulo $m$ and $n$ (SPLIT). Fast powering. RSA as the payoff. Experiments: which numbers are squares modulo $p$; which primes are sums of two squares (patterns recorded, proofs later).
- unlocks: T05.01, T05.04, T10.01. Keystone: sums of two squares (pattern found). Instrument: Number Lab.

### T01.08 Powers, roots and the irrational
- hours: 12 | requires: T01.03, T01.05
- moves+: DENSIFY | moves: EXTEND, EXTREMIZE
- cast: exponential
- content: Laws of exponents; negative and fractional exponents forced by the laws. Square roots; $\sqrt2$ is not a fraction (descent). Quadratic equations by completing the square; the discriminant; sum and product of roots. The number line has points that are not fractions: decimals that never repeat. Real exponents by squeezing between rational ones. Exponential growth and decay; logarithm as the inverse; laws of logarithms; scientific notation. The arithmetic-geometric mean inequality for two numbers.
- unlocks: T02.05, T04.01, T04.07. Keystone: irrationality (first proof). Scales: exponents and logarithms.

### T01.09 Polynomials, the other integers
- hours: 10 | requires: T01.04, T01.08, T01.07
- moves+: TRANSFER | moves: COMPUTE, INDUCT, SPLIT
- cast: polynomials, integers
- content: Polynomials as formal objects with their own arithmetic. Division with remainder; the factor and remainder theorems; a polynomial of degree $n$ has at most $n$ roots. Greatest common divisor by Euclid's algorithm, Bezout, unique factorization into irreducibles: the same proofs as for integers (the first Rosetta stone, TRANSFER). Rational root test. Polynomials with coefficients in $\mathbb{Z}/p$. Lagrange interpolation as the polynomial Chinese remainder theorem. Polynomial versus polynomial function.
- unlocks: T03.02, T05.05, T05.06, T11.08.

### T01.10 Sets, maps and infinity
- hours: 10 | requires: T01.06
- moves+: FIX | moves: GLUE, DOUBLE-COUNT
- cast: machines
- content: The working language: sets, subsets, products; maps, injective, surjective, bijective, composition, inverse. Relations; equivalence relations are the same thing as partitions and as surjections (GLUE made exact); orders. Quantifiers and how to negate a statement; contrapositive; the shapes of proofs. Comparing infinite sets by bijection: $\mathbb{Z}$ and $\mathbb{Q}$ are countable; Cantor's diagonal argument; no set surjects onto its power set. Paradox (Russell) as a warning.
- unlocks: all later rigor; T04.01, T12.02, T12.03.

### T01.11 Chance by counting
- hours: 12 | requires: T01.06, T01.10
- moves+: RANDOMIZE | moves: DOUBLE-COUNT, ENCODE
- cast: random-walk
- content: Outcomes, events, probabilities as weights summing to one. Conditional probability, Bayes' rule, independence. Random variables as functions on outcomes; expectation and its linearity (the one tool that solves surprising problems); variance; Markov's and Chebyshev's inequalities; a first law of large numbers. Binomial and geometric distributions. The simple random walk and gambler's ruin. Mean, variance and the misuse of averages in data. Experiments with the Sampler.
- unlocks: T06.01, T06.03, T11.04. Instrument: Sampler.

---

# Book 2. The Shape of Space

*Driving question: what is space, and when are two shapes the same?*

### T02.01 Measuring: length, area, angle
- hours: 12 | requires: T01.03, T01.08
- moves+: APPROXIMATE | moves: DOUBLE-COUNT
- cast: none
- content: Area by cutting and rearranging: rectangle, parallelogram, triangle, polygon. Pythagoras' theorem by rearrangement. Similar figures; scaling multiplies length by $k$, area by $k^2$, volume by $k^3$. Angles, measured by arc length; parallel lines; angle sum of a triangle; congruence criteria; isosceles triangles; the angle in a semicircle. The circle: $\pi$, and Archimedes trapping it between polygons. Volume of prisms, pyramids and the sphere by slicing (Cavalieri). What counts as a geometric proof.
- unlocks: T02.02 to T02.08, T04.06. Keystone: Pythagoras (first proof).

### T02.02 Coordinates and graphs
- hours: 10 | requires: T02.01, T01.02
- moves+: TRANSLATE | moves: none
- cast: cubics
- content: The plane as pairs of numbers: geometry becomes algebra and back (TRANSLATE). Lines, slope, linear equations; two lines meet in the solution of a $2\times2$ system. Distance formula; circles; parabolas. Functions and their graphs: domain, composition, inverse, shifting and scaling. Graphs of polynomials, $1/x$, exponential and logarithm. A first look at the curve $y^2=x^3-x$. Space as triples.
- unlocks: T02.03, T03.01, T04.04.

### T02.03 Vectors
- hours: 10 | requires: T02.02
- moves+: BOUND | moves: TRANSLATE
- cast: none
- content: Vectors as displacements; addition, scalar multiples, linear combinations. Dot product: length, perpendicularity, projection (its link with angle is completed in T02.04). Cauchy-Schwarz and the triangle inequality (BOUND). Lines and planes in parametric and normal form. Determinants $2\times2$ and $3\times3$ as signed area and volume; cross product. Pythagoras again, as orthogonality.
- unlocks: T02.07, T03.02, T03.06. Keystone: Pythagoras (second proof).

### T02.04 The circle and its functions
- hours: 10 | requires: T02.02
- moves+: none | moves: TRANSLATE, GLUE, APPROXIMATE, INDUCT
- cast: circle
- content: Angle measured by arc length. Cosine and sine as the coordinates of a point on the unit circle; their graphs, symmetry and periodicity. Right-triangle ratios as a special case. The law of cosines is the dot product; law of sines. Polar coordinates. Rotation of the plane, and the addition formulas read off from it. Inverse trigonometric functions. Deliberately few identities: only those the path uses.
- unlocks: T02.05, T04.07, T06.06. Scales: unit-circle values.

### T02.05 Complex numbers: the plane as a number system
- hours: 12 | requires: T02.04, T01.08
- moves+: DEFORM | moves: EXTEND, TRANSLATE, INDUCT
- cast: roots-of-unity, circle
- content: EXTEND the reals by a square root of $-1$; the laws survive. A complex number is a point of the plane, and multiplying by it rotates and scales (proved). Polar form; de Moivre; every trigonometric identity is an exponent law. Roots of unity and regular polygons. Conjugation. The cubic formula and why complex numbers were forced on mathematics. The fundamental theorem of algebra: statement, and the winding picture of why it is true (DEFORM, made rigorous in Book 7).
- unlocks: T03.05, T04.07, T07.01. Keystone: fundamental theorem of algebra (statement, first picture). Instrument: Plane Mapper.

### T02.06 Symmetry
- hours: 14 | requires: T02.03, T01.06
- moves+: SYMMETRIZE | moves: DOUBLE-COUNT, TRANSLATE
- cast: small-groups, solids
- content: Isometries of the plane: translations, rotations, reflections, glides; composing them. The symmetries of a figure can be composed and undone: a *group*, met first as a concrete collection of motions. Dihedral and cyclic groups. Permutations, cycle notation, sign. Euler's formula $V-E+F=2$; there are exactly five Platonic solids; their rotation groups. A group acting on a set; orbits and stabilizers; counting symmetries of the cube; Burnside's lemma and necklace counting. Sameness up to symmetry: congruence as an equivalence relation. The group axioms, extracted from the examples.
- unlocks: T05.01, T05.02. Keystone: Euler characteristic (first meeting). Instrument: Symmetry Table.

### T02.07 Linear maps of the plane
- hours: 12 | requires: T02.03, T02.05
- moves+: none | moves: SPLIT, TRANSLATE, SYMMETRIZE
- cast: matrices-2x2, fibonacci-catalan
- content: Maps of the plane that respect addition and scaling; a $2\times2$ matrix records where the basis goes. Rotation, reflection, scaling, shear, projection. Composition is matrix multiplication (derived, not decreed). Determinant as area factor and orientation; inverse. Directions a map does not turn: eigenvectors; the Fibonacci matrix and a closed formula for Fibonacci numbers (SPLIT). Complex multiplication as a special linear map. Conics as quadratic forms; rotating axes to remove the cross term.
- unlocks: T03.01 to T03.05. Instrument: Plane Mapper.

### T02.08 Other geometries: sphere, projective plane, hyperbolic plane
- hours: 10 | requires: T02.06, T02.07
- moves+: DUALIZE | moves: EXTEND, SYMMETRIZE, GLUE
- cast: sphere, projective-plane, hyperbolic-plane
- content: Geometry on the sphere: great circles, and the angle excess of a triangle equals its area. Perspective and the projective plane: EXTEND the plane by points at infinity; homogeneous coordinates; any two lines meet; points and lines exchange roles (DUALIZE); the seven-point plane over $\mathbb{Z}/2$. The hyperbolic plane in the disc model, explored with the Surface Workshop: many parallels, angle defect. Klein's idea: a geometry is a space together with a group, and its theorems are the invariants. (L2 throughout; these characters return in Books 7, 8, 10.)
- unlocks: T07.01, T07.05, T08.07, T10.08. Instrument: Surface Workshop.

---

# Book 3. Linearity

*Driving question: what can be said about the simplest kind of relationship, and why does everything reduce to it?*
*Entry E1 (school mathematics complete) starts here after Bridge B1.*

### T03.01 Linear systems and elimination
- hours: 8 | requires: T02.07, T01.07
- moves+: none | moves: COMPUTE, INDUCT
- cast: finite-fields
- content: Systems of linear equations over any field ($\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, $\mathbb{F}_p$). Gaussian elimination, echelon form, pivots and free variables. The solution set is one solution plus all solutions of the homogeneous system. Matrices as maps $F^n\to F^m$; matrix algebra; elementary matrices; $LU$. Operation count.
- unlocks: T03.02. Instrument: Matrix Bench.

### T03.02 Vector spaces and linear maps
- hours: 12 | requires: T03.01, T01.09, T01.10
- moves+: OBSTRUCT | moves: TRANSLATE, CHARACTERIZE
- cast: polynomials, function-spaces
- content: A vector space is anything you can add and scale: $F^n$, polynomials, functions, sequences satisfying a recurrence. Subspaces, span, independence, basis; the exchange lemma; dimension. Coordinates as an isomorphism with $F^n$; vector spaces are classified by dimension. Linear maps, kernel and image; rank-nullity, read as "the kernel measures the failure to be injective" (OBSTRUCT). The matrix of a map; change of basis; similar matrices.
- unlocks: all of linear algebra and its many heirs.

### T03.03 New spaces from old: quotients, duals, sums
- hours: 10 | requires: T03.02
- moves+: CHARACTERIZE, DUALIZE | moves: GLUE, OBSTRUCT, FIX
- cast: none
- content: Sums and direct sums; products. Quotient space $V/W$ (GLUE) and the isomorphism theorem $V/\ker T\cong \operatorname{im} T$, stated in the form that will return for groups, rings and modules. The dual space; dual basis; transpose; annihilators; row rank equals column rank; the double dual. $\operatorname{Hom}(V,W)$. Universal properties named. Exact sequences as a notation for "kernel equals image"; every short exact sequence of vector spaces splits.
- unlocks: T05.01 (isomorphism theorems by TRANSFER), T05.12, T06.04, T07.09.

### T03.04 Determinants and volume
- hours: 8 | requires: T03.02, T02.06
- moves+: none | moves: CHARACTERIZE, SYMMETRIZE
- cast: matrices-2x2
- content: The determinant as the factor by which a map scales signed volume; characterized as the unique alternating multilinear function equal to 1 on the identity. The permutation formula. Multiplicativity; invertibility; effect of row operations; expansion and Cramer's rule (L2). Orientation.
- unlocks: T03.05, T04.10, T08.03.

### T03.05 Eigenvalues: the modes of a map
- hours: 12 | requires: T03.04, T02.05
- moves+: SPLIT | moves: ENCODE, COMPUTE
- cast: matrices-2x2, fibonacci-catalan
- content: Eigenvectors and eigenvalues; the characteristic polynomial; eigenspaces are independent; diagonalizable maps and what diagonalizing buys (powers, recurrences, long-run behavior). Invariant subspaces; triangular form over $\mathbb{C}$; Cayley-Hamilton; minimal polynomial; the nilpotent and shear examples as obstructions. Markov matrices and their steady state (L2: Perron-Frobenius stated). Power iteration.
- unlocks: T03.07, T04.12, T05.07, T06.11. Instrument: Matrix Bench, Stepper.

### T03.06 Inner products and orthogonality
- hours: 10 | requires: T03.03
- moves+: none | moves: BOUND, EXTREMIZE, COMPUTE, DUALIZE
- cast: function-spaces
- content: Real and complex inner product spaces; norm; Cauchy-Schwarz in general. Orthonormal bases; Gram-Schmidt; $QR$. Orthogonal projection is the closest point; least squares. Orthogonal complement. The adjoint of a map. Isometries: orthogonal and unitary matrices. Expanding a vector in an orthonormal basis; the characters of $\mathbb{Z}/N$ as an orthonormal basis, a finite preview of Fourier analysis.
- unlocks: T03.07, T06.05, T06.06. Keystone: Pythagoras (third form).

### T03.07 The spectral theorem and the singular value decomposition
- hours: 14 | requires: T03.05, T03.06
- moves+: none | moves: SPLIT, EXTREMIZE, TRANSLATE, COMPUTE
- cast: matrices-2x2
- content: Self-adjoint and normal maps have orthonormal eigenbases; proof by maximizing the Rayleigh quotient (the proof borrows one fact about the real numbers, that a continuous function on a closed bounded set attains its maximum; the debt is repaid in T04.03 and is the bridge to Book 4). Positive definite matrices. Quadratic forms, principal axes, and Sylvester's law of inertia (classification by signature). Singular value decomposition and its geometry; polar decomposition; best low-rank approximation (L2); principal components. Operator norm and condition number: how much a linear system amplifies error.
- unlocks: T04.05, T09.03, T09.11.

---

# Book 4. The Infinite and the Infinitesimal

*Driving question: how can we reason exactly about processes that never end?*
*One pass: calculus is taught rigorously the first time, in the form that later generalizes.*

### T04.01 The real numbers
- hours: 10 | requires: T01.08, T01.10
- moves+: COMPLETE | moves: GLUE, EXTEND, FIX
- cast: none
- content: The rationals have gaps. Sequences of rationals that ought to converge (Cauchy sequences). COMPLETE: a real number is a Cauchy sequence, with two sequences GLUED when their difference tends to zero; decimals as the concrete model. Arithmetic and order extend. The least upper bound property, the Archimedean property, monotone bounded sequences converge, nested intervals. The reals are uncountable (again).
- unlocks: Book 4, and COMPLETE everywhere. Instrument: Epsilon Game.

### T04.02 Limits and distance
- hours: 12 | requires: T04.01, T02.05
- moves+: APPROXIMATE | moves: COMPLETE, BOUND
- cast: geometric-series, harmonic-log, zeta, padics, maps-of-circle
- content: Distance as the primitive notion: metric spaces, with $\mathbb{R}$, $\mathbb{C}$, $\mathbb{R}^n$, a space of functions, and the 2-adic distance on $\mathbb{Z}$ as examples. Convergence of a sequence as a game against a tolerance. Limit laws; subsequences; Cauchy sequences and completeness; lim sup and lim inf. Series: comparison, ratio and root tests, alternating series, absolute versus conditional convergence, rearrangement. The geometric series as master example (including $1+2+4+\dots=-1$ in the 2-adic world), the harmonic series, $\sum 1/n^2$ converges. Iterating a map.
- unlocks: T04.03 onward. Keystone: Basel sum (posed). Instrument: Epsilon Game, Stepper.

### T04.03 Continuity and compactness
- hours: 14 | requires: T04.02
- moves+: COMPACTIFY, FIX | moves: APPROXIMATE, EXTREMIZE
- cast: cantor-set, monsters
- content: Open and closed sets. Continuity three ways: by tolerances, by sequences, by preimages of open sets. Compactness: every sequence has a convergent subsequence, equivalently every open cover has a finite subcover; closed bounded subsets of $\mathbb{R}^n$ are compact. Continuous functions on compact sets attain their extremes and are uniformly continuous. Connectedness and the intermediate value theorem. Homeomorphism. The Cantor set. The contraction mapping theorem.
- unlocks: T04.04 onward, T07.07. Keystone: fundamental theorem of algebra (proof by minimum modulus).

### T04.04 The derivative as best linear approximation
- hours: 12 | requires: T04.03, T03.02
- moves+: LINEARIZE | moves: APPROXIMATE
- cast: delta-and-bump, monsters
- content: $f(a+h)=f(a)+L(h)+o(h)$ with $L$ linear: in one variable $L$ is a number, in several a matrix (the Jacobian); partial and directional derivatives, the gradient. Rules of differentiation; the chain rule says the derivative of a composite is the composite of the derivatives. Derivatives of polynomials and rational functions. Mean value theorem and its consequences. Continuously differentiable functions; equality of mixed partials (L2). Where differentiability fails.
- unlocks: T04.05 to T04.12, T07.01, T08.01. Scales: differentiation.

### T04.05 Extremes, convexity and Taylor
- hours: 12 | requires: T04.04, T03.07
- moves+: none | moves: EXTREMIZE, BOUND, LINEARIZE, COMPUTE
- cast: none
- content: Critical points; the second-derivative test via the Hessian. Convex functions and Jensen's inequality; the general arithmetic-geometric mean inequality. Constrained extremes and Lagrange multipliers (L2 here; proved in T04.09). Taylor's theorem in one and several variables; the language of $O$ and $o$. Newton's method and its quadratic convergence. L'Hopital as a corollary (L2).
- unlocks: T04.07, T09.13, T09.14.

### T04.06 The integral
- hours: 14 | requires: T04.04
- moves+: DENSIFY | moves: APPROXIMATE, BOUND, COMPUTE
- cast: none
- content: The integral of a step function. One inequality, $|\int f|\le (b-a)\sup|f|$, lets the integral extend to every uniform limit of step functions, in particular every continuous function (DENSIFY). Linearity, positivity, additivity. The fundamental theorem of calculus in both directions: accumulation and rate undo each other. Substitution and integration by parts (a pruned set of techniques). Improper integrals; the integral test. Length, area, volume. Numerical quadrature and its error.
- unlocks: T04.07, T04.10, T06.02 (the same move gives Lebesgue). Scales: integration.

### T04.07 Power series and the exponential
- hours: 14 | requires: T04.06, T04.05
- moves+: none | moves: APPROXIMATE, ENCODE, CHARACTERIZE
- cast: exponential, geometric-series, harmonic-log, circle, zeta
- content: Uniform convergence, and why it licenses exchanging limits; the Weierstrass test. Power series: radius of convergence; differentiate and integrate term by term. The exponential three ways (the solution of $f'=f$, a power series, a limit of compound interest) and why they agree. Logarithm, general powers. Euler's formula; sine and cosine as power series; $\pi$ defined analytically. Taylor series and analytic functions; a smooth function that is not analytic; the binomial series. Euler's heuristic for $\sum 1/n^2$. Wallis and a first Stirling estimate (L2). Integrating with the new functions: exponentials, logarithms, trigonometric functions; partial fractions.
- unlocks: T04.12, T06.06, T07.01. Keystone: Basel sum (Euler's argument).

### T04.08 Functions as points
- hours: 14 | requires: T04.07, T04.03
- moves+: none | moves: COMPLETE, COMPACTIFY, FIX, RANDOMIZE, APPROXIMATE
- cast: function-spaces, monsters
- content: The space $C(K)$ of continuous functions with the uniform distance is complete; normed spaces and the name Banach space. Pointwise versus uniform convergence, with the standard counterexamples. Weierstrass approximation theorem by Bernstein polynomials (a probabilistic proof); the Stone-Weierstrass theorem. Equicontinuity and Arzela-Ascoli: compact sets of functions. Picard's existence and uniqueness theorem for $y'=f(x,y)$ as a contraction in $C(K)$. Existence of a continuous nowhere-differentiable function (L2).
- unlocks: T04.12, T06.04, T09.01.

### T04.09 Inverse and implicit functions
- hours: 10 | requires: T04.08, T04.04
- moves+: none | moves: LINEARIZE, FIX
- cast: sphere, torus, matrices-2x2
- content: If the derivative at a point is invertible, the map is invertible nearby: the inverse function theorem by contraction. The implicit function theorem. Level sets of regular values are smooth: curves and surfaces in $\mathbb{R}^n$; tangent space as the kernel of the derivative. The sphere, the torus, and matrix groups $SO(n)$, $SL_n$ as level sets. Lagrange multipliers seen geometrically.
- unlocks: T08.01, T08.04.

### T04.10 Integration in several variables
- hours: 10 | requires: T04.06, T03.04
- moves+: none | moves: DOUBLE-COUNT, APPROXIMATE
- cast: gaussian-bell, harmonic-log
- content: Multiple integrals of continuous functions; iterated integrals and Fubini. Change of variables: the determinant of the derivative is the local volume factor. Polar, cylindrical and spherical coordinates. The Gaussian integral. Gamma and Beta functions; volume of the $n$-ball. Differentiating under the integral sign. Surface area; line and surface integrals of functions. A double-integral evaluation of $\sum 1/n^2$.
- unlocks: T04.11, T06.03. Keystones: Gaussian integral (first proof); Basel sum (first proof).

### T04.11 Vector calculus and the one theorem
- hours: 12 | requires: T04.10, T04.09
- moves+: LOCALIZE | moves: OBSTRUCT, DOUBLE-COUNT
- cast: string-drum-rod
- content: Vector fields; work and flux. Gradient fields and path independence; a field with zero curl that is not a gradient, because the domain has a hole. Divergence and curl as flux and circulation per unit volume and area. Green, Gauss and Stokes as one statement, $\int_{\partial\Omega}\omega=\int_\Omega d\omega$: interior contributions cancel (LOCALIZE). Differential forms in two and three dimensions, the operator $d$, $d^2=0$ (L2 here; in full in T08.03). Conservation laws; deriving the heat equation and Laplace's equation; Maxwell's equations as an example.
- unlocks: T07.02, T08.03, T09.05. Instrument: Flow Field.

### T04.12 Differential equations: a first encounter
- hours: 14 | requires: T04.08, T03.05
- moves+: none | moves: SPLIT, LINEARIZE, COMPUTE, FIX
- cast: oscillator, exponential, string-drum-rod
- content: Modeling with differential equations: growth, cooling, oscillator, pendulum, predator and prey. Separable and first-order linear equations. Linear systems $x'=Ax$ solved by eigenvectors and the matrix exponential; the phase portraits of the plane classified by eigenvalues. Second-order linear equations, resonance. Existence and uniqueness (from T04.08) and continuous dependence. Euler's method and Runge-Kutta; order of accuracy. Equilibria, linearization and stability. Conserved quantities and the pendulum's phase portrait. The Wronskian, Abel's formula and reduction of order.
- unlocks: T08.02, T09.03, T09.09, T09.12. Instrument: Flow Field, Stepper.

---

# Book 5. Structure

*Driving question: which equations can be solved, and what does symmetry have to do with it?*
*Entry E2 (calculus and matrix algebra known) starts here or at Book 4 after Bridge B2.*

### T05.01 Groups
- hours: 12 | requires: T02.06, T01.07, T03.03
- moves+: none | moves: GLUE, TRANSFER, SYMMETRIZE, CHARACTERIZE, DOUBLE-COUNT
- cast: small-groups, integers, matrices-2x2
- content: The axioms, now taken as the starting point. Examples side by side: $\mathbb{Z}/n$, units modulo $n$, $S_n$, $D_n$, matrix groups, symmetry groups. Subgroups; cyclic groups; order. Homomorphisms, kernel, image. Cosets and Lagrange's theorem. Normal subgroups and quotient groups (GLUE); the isomorphism theorems, carried over from vector spaces (TRANSFER) and stated once for all later uses. Direct products. Every group is a group of permutations (Cayley).
- unlocks: Book 5; T07.03.

### T05.02 Groups in action
- hours: 12 | requires: T05.01
- moves+: none | moves: SYMMETRIZE, DOUBLE-COUNT, EXTREMIZE
- cast: small-groups, solids
- content: Actions, orbits, stabilizers; orbit-stabilizer; the class equation. Conjugacy classes; cycle type in $S_n$. Groups of prime-power order have nontrivial center. Cauchy's theorem. The Sylow theorems, proved by letting the group act. Using Sylow counting: groups of order $pq$, $p^2$, 12, 30; no simple group of various orders. $A_5$ is simple, and so is $A_n$ for $n\ge5$. Automorphisms; semidirect products.
- unlocks: T05.03, T05.08, T05.10.

### T05.03 Building and breaking groups
- hours: 10 | requires: T05.02
- moves+: none | moves: CHARACTERIZE, OBSTRUCT, INDUCT, TRANSLATE
- cast: figure-eight, small-groups
- content: Composition series and the Jordan-Holder theorem: every finite group has a well-defined list of simple pieces. Solvable and nilpotent groups; commutators and the derived series. Free groups by their universal property; generators and relations; the free group on two letters. Short exact sequences of groups; extensions that split and extensions that do not ($\mathbb{Z}/4$, $Q_8$). Finitely generated abelian groups: statement of the classification (proof in T05.07). The classification of finite simple groups, as a map of the territory (L1).
- unlocks: T05.09, T07.08, T07.11.

### T05.04 Rings and ideals
- hours: 14 | requires: T05.01, T01.09
- moves+: none | moves: GLUE, EXTEND, SPLIT, LOCALIZE, CHARACTERIZE, INDUCT, EXTREMIZE
- cast: integers, polynomials, gaussian, finite-fields
- content: Rings: $\mathbb{Z}$, $k[x]$, $\mathbb{Z}[i]$, $\mathbb{Z}/n$, matrices, functions on a set, $k[x,y]$. Homomorphisms; ideals as kernels; quotient rings (GLUE, the third time, now recognized as one theorem). Prime and maximal ideals and what the quotient looks like. Chinese remainder theorem in general. Field of fractions and localization (EXTEND): inverting a chosen set; local rings. Characteristic. The polynomial ring by its universal property: a homomorphism out of $R[x]$ is a choice of where $x$ goes. Zorn's lemma, introduced to show maximal ideals exist (the transfinite form of INDUCT).
- unlocks: T05.05 to T05.07, T10.03.

### T05.05 Factorization
- hours: 10 | requires: T05.04
- moves+: none | moves: TRANSFER, OBSTRUCT, COMPUTE
- cast: gaussian, integers, polynomials
- content: Euclidean domains are principal ideal domains are unique factorization domains: one proof serving $\mathbb{Z}$, $k[x]$ and $\mathbb{Z}[i]$. Primes of the Gaussian integers and the theorem on sums of two squares. Unique factorization fails in $\mathbb{Z}[\sqrt{-5}]$; ideals restore it (first sight of the class group, OBSTRUCT). Gauss's lemma; $\mathbb{Z}[x]$ and $k[x,y]$ have unique factorization. Irreducibility tests: Eisenstein, reduction modulo $p$. Noetherian rings and Hilbert's basis theorem.
- unlocks: T05.06, T10.01, T10.05. Keystone: sums of two squares (first proof).

### T05.06 Fields and their extensions
- hours: 14 | requires: T05.05, T03.02
- moves+: none | moves: EXTEND, TRANSLATE, CHARACTERIZE
- cast: finite-fields, roots-of-unity, polynomials
- content: Adjoining a root: $k[x]/(f)$ (EXTEND). Degree of an extension and the tower law, by counting dimensions. Algebraic and transcendental elements; minimal polynomial. Ruler-and-compass numbers: why the cube cannot be doubled nor the angle trisected. Splitting fields; algebraic closure (L2: existence by Zorn). Finite fields: one of each prime-power size, cyclic unit group, Frobenius. Separability; perfect fields. Irrationality again, by degree.
- unlocks: T05.08, T10.05, T11.08.

### T05.07 Modules and the structure theorem
- hours: 12 | requires: T05.05, T03.05
- moves+: none | moves: TRANSLATE, SPLIT, COMPUTE, TRANSFER, GLUE
- cast: integers, polynomials, matrices-2x2
- content: Modules are vector spaces over a ring: abelian groups are $\mathbb{Z}$-modules, and a vector space with a chosen operator is a $k[x]$-module. Submodules, quotients, homomorphisms, exact sequences; free modules; torsion. The structure theorem for finitely generated modules over a principal ideal domain, by Smith normal form. Three classifications from one theorem: finitely generated abelian groups, rational canonical form, Jordan normal form. Using Jordan form: functions of a matrix, $e^{tA}$ in general, similarity classes.
- unlocks: T05.12, T07.09, T08.04.

### T05.08 Galois theory
- hours: 12 | requires: T05.06, T05.02
- moves+: none | moves: SYMMETRIZE, DUALIZE, TRANSLATE
- cast: roots-of-unity, small-groups, finite-fields
- content: The symmetries of a field extension. Normal and separable extensions; Galois extensions; counting automorphisms. The Galois correspondence: intermediate fields and subgroups, order reversed, normal matching normal. Worked families: quadratic, biquadratic, cubic (discriminant), $x^4-2$ with group $D_4$, cyclotomic fields with group $(\mathbb{Z}/n)^\times$, finite fields with the Frobenius. Computing a Galois group: discriminant, reduction modulo primes (L2).
- unlocks: T05.09, T07.03 (the same theorem for coverings), T10.06.

### T05.09 Solving equations, or not
- hours: 10 | requires: T05.08, T05.03
- moves+: none | moves: SYMMETRIZE, TRANSLATE, EXTREMIZE
- cast: small-groups, roots-of-unity
- content: A polynomial is solvable by radicals exactly when its Galois group is solvable; the general quintic is not. Why the cubic and quartic formulas exist. Gauss: which regular polygons can be constructed. The fundamental theorem of algebra from Galois theory and Sylow. Norm and trace; primitive element theorem; Hilbert 90 and cyclic extensions (L2). Transcendence of $e$ and $\pi$ stated (L1); transcendence degree (L2). The inverse Galois problem (L1).
- unlocks: closes the driving question of Book 5. Keystone: fundamental theorem of algebra (algebraic proof).

### T05.10 Symmetry made linear: representations
- hours: 14 | requires: T05.02, T03.07, T05.07
- moves+: none | moves: SPLIT, SYMMETRIZE, TRANSLATE, DOUBLE-COUNT, COMPUTE, DUALIZE
- cast: small-groups, roots-of-unity, graphs
- content: First the abelian case: characters of $\mathbb{Z}/n$ and of any finite abelian group; the discrete Fourier transform; orthogonality, Plancherel, convolution becomes multiplication; the fast Fourier transform. Then any finite group acting linearly: representations, subrepresentations, complete reducibility by averaging (Maschke), Schur's lemma. Characters; orthogonality relations; the number of irreducibles equals the number of conjugacy classes; character tables of $S_3$, $S_4$, $A_5$, and of $D_4$ against $Q_8$. The regular representation and the group algebra.
- unlocks: T05.11, T06.06, T08.04, T10.01, T11.05.

### T05.11 Representations II and semisimple algebras
- hours: 12 | requires: T05.10
- moves+: none | moves: DUALIZE, SPLIT, RANDOMIZE
- cast: small-groups
- content: Restriction and induction; Frobenius reciprocity; Mackey's criterion (L2). Semisimple rings and modules; Artin-Wedderburn; the group algebra as a product of matrix algebras; Jacobson radical (L2). Algebraic integers in character theory; dimensions divide the group order; Burnside's $p^aq^b$ theorem (L2). Real and quaternionic representations (L2). Representations of $S_n$ and Young diagrams: statement and the hook length formula (L2). Card shuffling as Fourier analysis on $S_n$ (L2).
- unlocks: T11.05, ladders RT and CO.

### T05.12 Tensor products and multilinear algebra
- hours: 10 | requires: T05.07, T03.04
- moves+: none | moves: CHARACTERIZE, GLUE, DUALIZE, TRANSLATE
- cast: none
- content: Bilinear maps and the tensor product by its universal property, for modules over a commutative ring, with vector spaces as the main case; construction as a quotient. $\operatorname{Hom}(V,W)\cong V^*\otimes W$; extension of scalars; complexification. Symmetric and exterior powers; the determinant as the top exterior power; trace. Bilinear forms: symmetric, alternating, Hermitian; classification of alternating forms (symplectic bases) and of quadratic forms over $\mathbb{R}$, $\mathbb{C}$ and finite fields (L2). Tensors in index notation, as used in geometry and physics.
- unlocks: T05.13, T07.11, T08.02, T08.03.

### T05.13 Categories and exactness
- hours: 12 | requires: T05.12, T05.03
- moves+: none | moves: CHARACTERIZE, DUALIZE, OBSTRUCT, TRANSLATE, TRANSFER
- cast: none
- content: Categories, functors, natural transformations, drawn entirely from examples the reader owns. Universal properties organized: products and coproducts, kernels and cokernels, limits and colimits; free constructions as adjoints; the Hom-tensor adjunction. The Yoneda lemma: an object is known by the maps into it. Equivalence of categories; the Galois correspondence restated. Exact functors; Hom is left exact, tensor is right exact; projective, injective and flat modules. A look back: every GLUE, EXTEND and COMPLETE so far is a colimit, a limit, or an adjoint.
- unlocks: T07.11, T10.03, T10.12, T12.05.

---

# Book 6. Measure and Chance

*Driving question: how do we measure size and chance when there are infinitely many possibilities, and what survives of geometry in infinitely many dimensions?*
*Measure theory and probability are taught as one subject. Entry E3 (mathematics degree) may start here after Bridge B3.*

### T06.01 Measure: from coin flips to Lebesgue
- hours: 14 | requires: T04.08, T01.11
- moves+: none | moves: TRANSFER, EXTEND, DENSIFY, APPROXIMATE
- cast: cantor-set, random-walk, monsters
- content: Tossing a coin forever is the same as choosing a point of $[0,1]$; which sets of outcomes can be given a probability? Sigma-algebras and measures. Outer measure and Caratheodory's extension; uniqueness by the pi-lambda (monotone class) argument. Lebesgue measure on $\mathbb{R}^n$; null sets; Borel sets; a non-measurable set (using choice). The Cantor set and Cantor function. A probability space is a measure space of total mass one; the dictionary between the two languages (TRANSFER) begins.
- unlocks: T06.02 onward.

### T06.02 The integral, completed
- hours: 14 | requires: T06.01, T04.06
- moves+: none | moves: DENSIFY, COMPLETE, APPROXIMATE, BOUND
- cast: monsters, random-walk
- content: Measurable functions are random variables; the integral is the expectation. Construction by the standard machine: indicators, simple functions, nonnegative functions, integrable functions. The three limit theorems (monotone convergence, Fatou, dominated convergence) as licences to exchange limit and integral. Almost everywhere. $L^1$ as the completion of the continuous functions (COMPLETE), closing the story begun in T04.06; Riemann integrable means continuous almost everywhere. Borel-Cantelli. Modes of convergence and the implications among them; Egorov, Lusin. Markov and Chebyshev.
- unlocks: T06.03 onward.

### T06.03 Products, independence and the law of large numbers
- hours: 14 | requires: T06.02, T04.10
- moves+: none | moves: DOUBLE-COUNT, RANDOMIZE, COMPUTE, TRANSFER
- cast: random-walk, gaussian-bell
- content: Product measures; Tonelli and Fubini, with the counterexamples that show the hypotheses matter. Independence is product measure. Distributions as push-forwards; densities; change of variables; convolution as the law of a sum. Infinite product spaces (L2: Kolmogorov's extension theorem). Weak and strong laws of large numbers; Kolmogorov's zero-one law. Monte Carlo integration and its error.
- unlocks: T06.09 to T06.14.

### T06.04 $L^p$ spaces and the great inequalities
- hours: 12 | requires: T06.02, T04.05
- moves+: none | moves: BOUND, COMPLETE, GLUE, DENSIFY, DUALIZE, APPROXIMATE
- cast: function-spaces, delta-and-bump
- content: $L^p$ as functions GLUED when equal almost everywhere. Holder, Minkowski, Jensen. Completeness. Density of step functions and of smooth compactly supported functions. Convolution, Young's inequality, approximate identities and mollification. The dual of $L^p$ is $L^q$ (statement; proof in T06.05). Sequence spaces; inclusions between $L^p$ spaces. Interpolation: Riesz-Thorin stated and used (L2).
- unlocks: T06.05 to T06.08, T09.01.

### T06.05 Hilbert space
- hours: 14 | requires: T06.04, T03.06
- moves+: none | moves: TRANSFER, EXTREMIZE, DUALIZE, COMPLETE, TRANSLATE
- cast: function-spaces
- content: $L^2$ and $\ell^2$: geometry in infinitely many dimensions, and what carries over from T03.06 (TRANSFER). Closest point in a closed convex set; orthogonal projection. Orthonormal bases, Bessel, Parseval; all separable Hilbert spaces are $\ell^2$. Riesz representation: every bounded functional is an inner product. The Radon-Nikodym theorem by von Neumann's Hilbert-space proof; signed measures; Hahn, Jordan and Lebesgue decompositions; proof that $(L^p)^*=L^q$. Conditional expectation as orthogonal projection.
- unlocks: T06.06, T06.10, T09.01 to T09.04. Keystone: Pythagoras (infinite form).

### T06.06 Fourier series
- hours: 14 | requires: T06.05, T05.10
- moves+: none | moves: SPLIT, SYMMETRIZE, APPROXIMATE, TRANSFER, BOUND
- cast: circle, string-drum-rod, zeta, maps-of-circle
- content: Fourier's problem: heat in a ring. The functions $e^{2\pi i n x}$ are the characters of the circle $\mathbb{R}/\mathbb{Z}$ and the eigenfunctions of translation and of $d/dx$ (the circle's version of T05.10). $L^2$ theory: they form an orthonormal basis; Parseval; $\sum1/n^2=\pi^2/6$. Convolution and kernels: Dirichlet, Fejer, Poisson; summability; convergence at a point under Dini's condition; Gibbs phenomenon; divergence can happen (L1), Carleson's theorem (L1). Smoothness against decay of coefficients. Applications: the heat and wave equations on a ring and a string; the isoperimetric inequality; Weyl's equidistribution of irrational rotations.
- unlocks: T06.07, T09.05, T09.10. Keystones: Basel sum (second proof); heat equation (first solution); isoperimetric inequality (first proof). Instrument: Mode Bench.

### T06.07 The Fourier transform and distributions
- hours: 14 | requires: T06.06, T04.10
- moves+: none | moves: SPLIT, DENSIFY, DUALIZE, EXTEND, TRANSFER, BOUND
- cast: gaussian-bell, delta-and-bump
- content: The Fourier transform on $L^1(\mathbb{R}^n)$; Schwartz functions; inversion; the Gaussian is its own transform. Plancherel: extension to $L^2$ by DENSIFY. Differentiation becomes multiplication. Uncertainty principle. Poisson summation and the theta-function identity. Tempered distributions: generalized functions defined by their action on test functions (EXTEND through DUALIZE); derivatives of everything; the delta function; transforms of distributions; fundamental solutions of the Laplace and heat operators (first look). Sampling theorem (L2). The pattern across $\mathbb{Z}/n$, the circle and the line: Pontryagin duality (L2).
- unlocks: T06.09, T09.05, T09.07, T10.07. Keystone: Gaussian integral (second proof); heat equation (second solution).

### T06.08 Differentiation and the fine structure of functions
- hours: 14 | requires: T06.05
- moves+: none | moves: BOUND, DOUBLE-COUNT, APPROXIMATE, DUALIZE, DENSIFY
- cast: cantor-set, monsters
- content: Can the fundamental theorem of calculus be saved for the Lebesgue integral? The Hardy-Littlewood maximal function and a covering lemma; the Lebesgue differentiation theorem. Monotone functions are differentiable almost everywhere; bounded variation; absolute continuity is exactly what the fundamental theorem needs. Distribution functions and Lebesgue-Stieltjes measures. The dual of $C(K)$ is the space of measures (Riesz; L2 with proof idea). Change of variables for Lebesgue measure. Hausdorff measure and dimension, with the Cantor set (L2).
- unlocks: T06.09, T09.07, T09.10.

### T06.09 Limit laws: the central limit theorem
- hours: 16 | requires: T06.07, T06.03
- moves+: none | moves: TRANSLATE, ENCODE, COMPACTIFY, DUALIZE, BOUND, EXTREMIZE
- cast: gaussian-bell, random-walk, harmonic-log
- content: Characteristic functions: the Fourier transform of a distribution. Convergence in distribution; the portmanteau theorem; tightness and Prokhorov; Levy's continuity theorem. The central limit theorem by characteristic functions, and by Lindeberg's replacement argument (L2). Poisson limit. The multivariate normal. Stirling's formula from the local limit theorem. Large deviations: Cramer's theorem and the Legendre transform (L2). Entropy, relative entropy, maximum entropy; Shannon's source coding theorem (L2). Stable laws and Berry-Esseen (L1).
- unlocks: T06.12, T06.13, T11.04, T11.08. Keystone: Gaussian integral and Stirling (the Gaussian explained).

### T06.10 Conditional expectation and martingales
- hours: 14 | requires: T06.05, T06.03
- moves+: none | moves: TRANSLATE, BOUND, ENCODE, EXTREMIZE, TRANSFER
- cast: random-walk
- content: Conditional expectation given a sigma-algebra: existence, properties, the tower rule. Filtrations and stopping times. Martingales as fair games; optional stopping; exact solution of gambler's ruin and hitting times. Doob's maximal and $L^p$ inequalities; upcrossings and the martingale convergence theorem; uniform integrability. Applications: Polya's urn, branching processes with generating functions, a martingale proof of the strong law (L2), the three-series theorem (L2). Azuma-Hoeffding: concentration from bounded differences.
- unlocks: T06.11, T06.12, T11.04.

### T06.11 Markov chains and random walks
- hours: 16 | requires: T06.10, T03.05
- moves+: none | moves: SPLIT, FIX, TRANSFER, COMPUTE, RANDOMIZE
- cast: random-walk, graphs
- content: The Markov property; transition matrices; classes of states; recurrence and transience. Polya's theorem: the walk on $\mathbb{Z}^d$ returns for $d\le2$ and not for $d\ge3$. Stationary distributions; existence and uniqueness; convergence to equilibrium by coupling and by the spectral gap. Reversible chains and electrical networks (L2). Harmonic functions on graphs and the discrete Dirichlet problem: the discrete side of a Rosetta stone whose continuous side is Laplace's equation. Markov chain Monte Carlo; the Ising model as an example (L1). Ergodic theorem for chains. The Poisson process; continuous-time chains (L2).
- unlocks: T06.12, T09.05, T09.10, T11.05. Instrument: Sampler, Stepper.

### T06.12 Brownian motion and stochastic calculus
- hours: 16 | requires: T06.11, T06.09
- moves+: none | moves: DENSIFY, TRANSFER, FIX, APPROXIMATE
- cast: random-walk, gaussian-bell, string-drum-rod
- content: Brownian motion as the limit of rescaled random walks and as a Gaussian process; construction; continuity and nowhere differentiability; scaling; the strong Markov property and the reflection principle; Donsker's theorem (L2). Quadratic variation. The Ito integral, defined on simple processes and extended by an isometry (DENSIFY). Ito's formula. Stochastic differential equations: existence by Picard iteration (L2). Brownian motion and partial differential equations: the heat equation, the Dirichlet problem solved by exit points, Feynman-Kac (L2). Black-Scholes as an example (L1); Girsanov (L1).
- unlocks: T09.05, ladders PR, AP, MP. Keystone: heat equation (third solution).

### T06.13 Statistics I: likelihood and estimation
- hours: 14 | requires: T06.09, T06.10
- moves+: none | moves: EXTREMIZE, BOUND, TRANSLATE, APPROXIMATE, LINEARIZE
- cast: gaussian-bell
- content: The inverse problem: from data to the law that produced it. Statistical models; likelihood. Sufficiency and the factorization theorem; minimal sufficiency; completeness; exponential families. Estimators: bias, variance, mean squared error, consistency. Method of moments; maximum likelihood. Fisher information and the Cramer-Rao bound (Cauchy-Schwarz again). Rao-Blackwell and Lehmann-Scheffe, with conditional expectation as projection. Asymptotics: consistency and asymptotic normality of maximum likelihood, the delta method. Confidence intervals.
- unlocks: T06.14, ladder ST.

### T06.14 Statistics II: testing, Bayes and linear models
- hours: 16 | requires: T06.13, T03.07
- moves+: none | moves: EXTREMIZE, DUALIZE, SPLIT, RANDOMIZE
- cast: gaussian-bell
- content: Hypothesis tests: errors, power, the Neyman-Pearson lemma, uniformly most powerful tests, likelihood ratio tests and Wilks' theorem, chi-square tests; $p$-values and how they are misread; multiple testing (L2). Duality of tests and confidence sets. Bayesian inference: prior to posterior, conjugate families, credible sets; decision theory: risk, admissibility, minimax, Bayes rules (L2). The linear model as orthogonal projection: least squares, Gauss-Markov, $t$ and $F$ tests, analysis of variance (L2). Nonparametric ideas: empirical distribution and Glivenko-Cantelli, bootstrap, permutation tests (L2). Regularization, bias against variance (L2). Simultaneous intervals (Bonferroni; Scheffe and Tukey, L1); leverage and residual diagnostics (L1).
- unlocks: ladder ST; closes Book 6.

---

# Book 7. The Plane and Its Holes

*Driving question: why does a hole in a domain change everything, and how can algebra detect shape?*
*Complex analysis and the fundamental group are taught as one story; topology grows out of it.*

### T07.01 Holomorphic functions
- hours: 10 | requires: T04.11, T02.05
- moves+: none | moves: LINEARIZE, EXTEND, SYMMETRIZE
- cast: exponential, sphere, matrices-2x2
- content: A complex derivative is a real derivative that happens to be a rotation-scaling: the Cauchy-Riemann equations, and why holomorphic maps preserve angles. Power series are holomorphic. The exponential, logarithm and powers as maps of the plane; the logarithm cannot be defined continuously around the origin: the first hole. Mobius transformations; the Riemann sphere (EXTEND by one point); cross-ratio; circles go to circles. Harmonic functions as real parts.
- unlocks: T07.02. Instrument: Plane Mapper.

### T07.02 Cauchy's theorem
- hours: 14 | requires: T07.01
- moves+: DEFORM | moves: LOCALIZE, OBSTRUCT, EXTREMIZE, APPROXIMATE
- cast: circle
- content: Integrating $f(z)\,dz$ along a path. $f\,dz$ is a closed form exactly when $f$ is holomorphic; Cauchy's theorem from Green's theorem, and Goursat's argument for full rigor. The integral does not change when the path is deformed without crossing a hole (DEFORM). Winding number. Cauchy's integral formula, and what cascades from it: holomorphic functions are analytic; Cauchy's estimates; Liouville and the fundamental theorem of algebra; the identity theorem; Morera; maximum modulus; open mapping; the mean value property.
- unlocks: T07.03 to T07.06. Keystone: fundamental theorem of algebra (analytic proof).

### T07.03 Loops, lifts and coverings
- hours: 14 | requires: T07.02, T05.08, T05.03
- moves+: none | moves: TRANSLATE, TRANSFER, DEFORM, DUALIZE, SYMMETRIZE
- cast: circle, exponential, torus, figure-eight
- content: Loops up to deformation form a group, the fundamental group (TRANSLATE). The circle: lifting paths through $t\mapsto e^{2\pi it}$ gives $\pi_1(S^1)=\mathbb{Z}$; winding number as degree. Consequences: Brouwer's fixed point theorem for the disc, the fundamental theorem of algebra once more, Borsuk-Ulam for the sphere. Covering spaces: $z\mapsto z^n$, the exponential map, the plane over the torus. Lifting of paths and homotopies; deck transformations; the universal cover. The correspondence between coverings and subgroups of $\pi_1$: the Galois correspondence again (TRANSFER, with the dictionary written out). Monodromy; the Riemann surfaces of $\sqrt z$ and $\log z$.
- unlocks: T07.06, T07.08, T10.09. Keystones: Brouwer (first proof); fundamental theorem of algebra (topological proof). Instrument: Surface Workshop.

### T07.04 Singularities and residues
- hours: 12 | requires: T07.02
- moves+: none | moves: DEFORM, DOUBLE-COUNT, ENCODE, COMPUTE
- cast: zeta, harmonic-log
- content: Laurent series. Removable singularities, poles, essential singularities; Casorati-Weierstrass; Picard (L1). The residue theorem. Evaluating real integrals and sums by residues: a working repertoire of contours. The argument principle; Rouche's theorem; counting zeros; Hurwitz. Meromorphic functions on the sphere are rational. The Gamma function; the zeta function continued to the right half-plane. $\sum1/n^2$ by residues.
- unlocks: T07.06, T09.14, T10.07. Keystone: Basel sum (third proof). Scales: residue calculus.

### T07.05 Conformal maps and the geometry of the disc
- hours: 14 | requires: T07.04, T02.08
- moves+: none | moves: SYMMETRIZE, COMPACTIFY, EXTREMIZE, TRANSLATE
- cast: hyperbolic-plane, sphere, matrices-2x2
- content: The Schwarz lemma. Automorphisms of the disc, half-plane, plane and sphere. Schwarz-Pick: holomorphic maps contract the hyperbolic metric; the disc as the hyperbolic plane. Normal families and Montel's theorem (COMPACTIFY). The Riemann mapping theorem, proved by an extremal problem. Reflection principle. A working stock of conformal maps. Harmonic functions on the disc: Poisson integral and the Dirichlet problem; conformal invariance. Uniformization: statement (L1).
- unlocks: T07.06, T09.05, T10.09.

### T07.06 Entire functions, continuation and elliptic functions
- hours: 16 | requires: T07.05, T07.03
- moves+: none | moves: LOCALIZE, ENCODE, SYMMETRIZE, GLUE
- cast: torus, cubics, harmonic-log, matrices-2x2
- content: Building functions with prescribed zeros and poles: Weierstrass products (the product for sine; Gamma), Mittag-Leffler; Hadamard factorization and order (L2); Runge (L2). Analytic continuation along paths; the monodromy theorem; a Riemann surface as the natural home of a multivalued function. Doubly periodic functions: lattices, the Weierstrass function $\wp$, its differential equation, and the identification of the torus $\mathbb{C}/\Lambda$ with a cubic curve. Lattices up to scaling and the action of $SL_2(\mathbb{Z})$ on the upper half-plane (first look).
- unlocks: T10.09 to T10.11.

### T07.07 Topological spaces
- hours: 16 | requires: T07.03, T04.03
- moves+: none | moves: GLUE, COMPACTIFY, TRANSLATE, CHARACTERIZE, DEFORM
- cast: projective-plane, torus, cantor-set, sphere
- content: Keeping only the open sets: topological spaces; bases; subspace, product and quotient topologies. GLUING spaces: the circle, torus, Mobius band, Klein bottle and projective plane from polygons; cell complexes. Hausdorff; compactness in general; Tychonoff's theorem (L2: proof). Connected and path-connected. Urysohn and Tietze (L2). Baire category theorem and arguments by genericity. One-point compactification. Topological groups (first look). Surfaces: triangulation, Euler characteristic, orientability, and the classification of compact surfaces.
- unlocks: T07.08, T08.01, T09.01. Keystone: Euler characteristic (surfaces).

### T07.08 The fundamental group, computed
- hours: 14 | requires: T07.07
- moves+: none | moves: LOCALIZE, TRANSLATE, SYMMETRIZE, CHARACTERIZE
- cast: figure-eight, torus, projective-plane, three-sphere
- content: Van Kampen's theorem: the fundamental group of a union. Graphs have free fundamental groups; subgroups of free groups are free, proved with coverings. Fundamental groups of surfaces, of cell complexes, of the trefoil complement. The classification of covering spaces, with proof; group actions and quotients. Homotopy equivalence; deformation retraction; contractible spaces. Higher homotopy groups: definition, $\pi_n(S^n)$, the Hopf map (L1); fibrations and their long exact sequence (L2). The fundamental group of a topological group is abelian.
- unlocks: T07.09, ladders AT, GT, GR.

### T07.09 Homology: cycles and boundaries
- hours: 12 | requires: T07.08, T05.07
- moves+: none | moves: OBSTRUCT, GLUE, TRANSLATE, COMPUTE
- cast: torus, sphere, projective-plane
- content: Which closed curves bound a region? Chains, cycles and boundaries on a triangulated space; $\partial^2=0$; homology as cycles modulo boundaries, computed by linear algebra over $\mathbb{Z}$ (Smith normal form). Sphere, torus, projective plane, Klein bottle; torsion and what it sees. Singular homology: definition; functoriality; chain homotopy (first use) and homotopy invariance. $H_0$ and components; $H_1$ is the fundamental group made abelian. Homology with coefficients.
- unlocks: T07.10.

### T07.10 Homology: the machinery
- hours: 14 | requires: T07.09
- moves+: none | moves: LOCALIZE, OBSTRUCT, DOUBLE-COUNT, DEFORM, INDUCT
- cast: sphere, projective-plane, graphs
- content: Chain complexes and chain maps; exact sequences; the snake lemma and the long exact sequence; diagram chasing as a technique. Relative homology; excision; Mayer-Vietoris. Homology of spheres; degree of a map. Cellular homology, the practical engine; projective spaces. Euler characteristic as an alternating sum, two ways. Applications: Brouwer in every dimension; no nonvanishing vector field on the 2-sphere; invariance of dimension; Jordan-Brouwer separation (L2); the Lefschetz fixed point theorem (L2).
- unlocks: T07.11, T07.12, T08.03. Keystones: Brouwer (second proof); Euler characteristic (homological).

### T07.11 Homological algebra
- hours: 12 | requires: T07.10, T05.13
- moves+: none | moves: OBSTRUCT, CHARACTERIZE, INDUCT, TRANSLATE
- cast: integers, polynomials
- content: Chain complexes on their own terms; chain homotopy; the homology functor. Projective and injective resolutions; derived functors; Tor and Ext as the measured failure of tensor and Hom to be exact, computed over $\mathbb{Z}$ and $k[x]$. Universal coefficient theorems; Kunneth formula. Ext and extensions. Group cohomology in low degrees (L2). Abelian categories (L1). Spectral sequences exist and what they are for (L1).
- unlocks: T07.12, T10.12, ladders AT, AG, KT.

### T07.12 Cohomology and duality
- hours: 14 | requires: T07.11
- moves+: none | moves: DUALIZE, TRANSLATE, OBSTRUCT
- cast: projective-plane, torus, sphere
- content: Cohomology by dualizing chains; the cup product makes it a ring, a finer invariant than homology. Cohomology rings of tori and projective spaces; consequences (Borsuk-Ulam in general; maps between projective spaces). Orientation; fundamental class; Poincare duality, proved through dual cell structures (L2 for the general proof); the intersection form; signature (L1). Alexander and Lefschetz duality (L2). Cohomology as maps into Eilenberg-MacLane spaces (L1). A first look at characteristic classes (L1). The Hurewicz and Whitehead theorems: statements and standard uses (L2).
- unlocks: T08.03, T08.08, ladders AT, GT, AG.

---

# Book 8. Smooth Worlds

*Driving question: how do you do calculus on a curved space, and what is curvature?*

### T08.01 Manifolds
- hours: 16 | requires: T07.07, T04.09
- moves+: none | moves: LINEARIZE, LOCALIZE, GLUE, DEFORM
- cast: sphere, torus, projective-plane, matrices-2x2
- content: Spaces that look locally like $\mathbb{R}^n$: charts and atlases; spheres, tori, projective spaces, matrix groups, level sets, quotients. Smooth maps. The tangent space at a point, as velocities of curves and as derivations (LINEARIZE); the differential of a map; the tangent bundle. Immersions, submersions, embeddings; the regular value theorem. Partitions of unity (LOCALIZE). Sard's theorem and transversality (statements, with use); Whitney embedding (L2). Manifolds with boundary. Degree of a smooth map; Brouwer by smooth methods. Oriented intersection numbers: perturb to transversality and count with signs (L2).
- unlocks: Book 8. Keystone: Brouwer (third proof).

### T08.02 Vector fields, flows and Morse functions
- hours: 12 | requires: T08.01, T04.12, T05.12
- moves+: none | moves: OBSTRUCT, DEFORM, LINEARIZE, DOUBLE-COUNT, LOCALIZE, GLUE
- cast: sphere, torus, projective-plane
- content: Vector fields as derivations and as differential equations; flows. The Lie bracket as the failure of two flows to commute; Lie derivative. Distributions and the Frobenius theorem. Vector bundles: tangent, cotangent, the Mobius line bundle; sections; duals, tensor and exterior powers of bundles; tensor fields. Index of a zero of a vector field and the Poincare-Hopf theorem. Morse functions: a manifold assembled cell by cell from the critical points of a height function; Morse inequalities stated (L2).
- unlocks: T08.03, T08.04. Keystone: Euler characteristic (vector fields).

### T08.03 Differential forms and Stokes
- hours: 14 | requires: T08.02, T07.10
- moves+: none | moves: OBSTRUCT, LOCALIZE, DUALIZE, TRANSFER
- cast: sphere, torus, circle
- content: Differential forms on a manifold; pullback; the exterior derivative; $d^2=0$. Orientation; integration of forms; Stokes' theorem in final form, containing the fundamental theorem of calculus, Green, Gauss, classical Stokes and Cauchy. De Rham cohomology: closed modulo exact; the Poincare lemma; Mayer-Vietoris; computation for spheres and tori. De Rham's theorem: the same numbers as singular cohomology (L2: proof by induction on a good cover). Degree by integration. Poincare duality as the wedge-and-integrate pairing (L2). Maxwell's equations in two lines.
- unlocks: T08.07 to T08.09, ladders DG, AT, SG.

### T08.04 Lie groups and Lie algebras
- hours: 16 | requires: T08.02, T05.10
- moves+: none | moves: LINEARIZE, TRANSFER, SYMMETRIZE, GLUE, SPLIT
- cast: matrices-2x2, three-sphere, circle, hyperbolic-plane, exponential
- content: Groups that are manifolds: the classical matrix groups. The Lie algebra as the tangent space at the identity, with bracket (LINEARIZE); the exponential map; one-parameter subgroups. The dictionary between Lie groups and Lie algebras (statements of Lie's theorems; L2). $SU(2)$, the unit quaternions, the 3-sphere, and the double cover of $SO(3)$; the Hopf fibration. Adjoint representation. Homogeneous spaces $G/H$: spheres, projective spaces, Grassmannians, the hyperbolic plane. Invariant integration on a compact group. Representations of $SU(2)$ and $\mathfrak{sl}_2$ by weights; spherical harmonics. Peter-Weyl: Fourier analysis on a compact group (L2 statement). Fundamental vector fields of an action (L2). The Maurer-Cartan form and its structure equation (L2).
- unlocks: T08.05, T08.08, T09.04, ladders RT, DG, MP.

### T08.05 Root systems and the ADE pattern
- hours: 12 | requires: T08.04
- moves+: none | moves: TRANSLATE, SPLIT, SYMMETRIZE, TRANSFER
- cast: solids, matrices-2x2
- content: Solvable, nilpotent and semisimple Lie algebras; Killing form (L2: Engel, Lie, Cartan criteria stated). $\mathfrak{sl}_3$ worked completely: Cartan subalgebra, roots, root spaces, weights. Abstract root systems; Weyl group; simple roots; Dynkin diagrams; the classification of root systems, with its elementary proof. Semisimple Lie algebras are classified by their diagrams (L2: statement). Highest-weight representations (L2: statement; Weyl character formula L1). Where else the same diagrams appear: finite reflection groups, Platonic solids, singularities, quivers (L1).
- unlocks: ladders RT, MP, AG, QA. (Judgment call: off most qualifying syllabi; kept for its unifying power. See `06-quality/weaknesses.md`.)

### T08.06 Riemannian metrics and geodesics
- hours: 14 | requires: T08.03, T07.05
- moves+: none | moves: EXTREMIZE, LINEARIZE, CHARACTERIZE, COMPLETE, COMPACTIFY
- cast: sphere, hyperbolic-plane, torus
- content: A smoothly varying inner product on tangent spaces: length, angle, distance, volume. Surfaces in space; the round sphere, flat torus, hyperbolic plane. Shortest paths: the first variation of length and energy; the geodesic equation. The Levi-Civita connection, characterized uniquely; covariant derivative; Christoffel symbols; parallel transport and holonomy. Exponential map; normal coordinates; Gauss lemma. Completeness and Hopf-Rinow. Isometries and Killing fields (L2).
- unlocks: T08.07, T08.09. Instrument: Surface Workshop.

### T08.07 Curvature
- hours: 18 | requires: T08.06, T07.07, T08.04
- moves+: none | moves: OBSTRUCT, LOCALIZE, TRANSLATE, DOUBLE-COUNT, LINEARIZE, EXTREMIZE
- cast: sphere, hyperbolic-plane, torus, three-sphere
- content: Curves in space: curvature, torsion and the Frenet frame. Curvature as the failure of covariant derivatives to commute, equivalently of parallel transport round a small loop to return a vector unchanged. The curvature tensor and its symmetries; sectional, Ricci and scalar curvature. Surfaces: Gauss map, second fundamental form, Gauss curvature, and the Theorema Egregium. Gauss-Bonnet, local and global: total curvature is $2\pi$ times the Euler characteristic. Jacobi fields and conjugate points. Spaces of constant curvature. The second variation formula and Bonnet-Myers: positive curvature forces compactness. Cartan-Hadamard (L2).
- unlocks: T08.08, T08.09, ladders DG, GT. Keystone: Euler characteristic (curvature).

### T08.08 Bundles, connections and Hodge theory
- hours: 12 | requires: T08.07, T07.12, T08.04
- moves+: none | moves: OBSTRUCT, SPLIT, EXTREMIZE, LOCALIZE, GLUE, BOUND
- cast: projective-plane, three-sphere, torus, sphere
- content: Vector bundles and principal bundles; transition functions; the Hopf bundle. Connections on a bundle; curvature of a connection; parallel transport and holonomy. Characteristic classes from curvature: the first Chern class of a line bundle; the Euler class and Gauss-Bonnet again (L2). The Hodge star and the Laplacian on forms; harmonic forms; the Hodge theorem, stated in general and proved on the torus by Fourier series (L2); consequences for cohomology. Complex manifolds and the Kahler condition (L1).
- unlocks: ladders DG, AG, MP, SG, AT.

### T08.09 Mechanics, symplectic geometry and relativity
- hours: 14 | requires: T08.06, T08.03, T08.04
- moves+: none | moves: EXTREMIZE, DUALIZE, SYMMETRIZE, TRANSFER, SPLIT
- cast: oscillator, three-sphere, hyperbolic-plane
- content: The calculus of variations in its classical form: Euler-Lagrange equations, the brachistochrone, constraints. Lagrangian mechanics; Noether's theorem: symmetries give conserved quantities. The Legendre transform and Hamilton's equations (DUALIZE). Phase space as a symplectic manifold: the cotangent bundle, Darboux (statement), Hamiltonian flows, Poisson bracket, Liouville's theorem. Completely integrable systems (L1). Special relativity: Minkowski space and the Lorentz group (L2). General relativity: the Einstein equation and what it says (L1). Electromagnetism as a connection; Yang-Mills (L1).
- unlocks: T09.04, T09.09, ladders SG, MP, DG.

---

# Book 9. Equations of Change

*Driving question: does the equation have a solution, and what does the solution do in the long run?*
*Functional analysis is taught through the differential equations that created it. Numerical methods appear as the computational shadow of each theory, then are gathered.*

### T09.01 Banach spaces and the big theorems
- hours: 16 | requires: T06.05, T07.07
- moves+: none | moves: DUALIZE, INDUCT, DEFORM, TRANSFER, GLUE
- cast: function-spaces, monsters
- content: Normed and Banach spaces: $C(K)$, $L^p$, $\ell^p$, $C^k$, Holder spaces. Bounded operators; operator norm; dual spaces. What fails in infinite dimensions: the unit ball is not compact (Riesz's lemma). Hahn-Banach, analytic form (extension, by Zorn) and geometric form (separating convex sets). Baire's theorem and its three consequences: uniform boundedness, open mapping, closed graph; uses, including a continuous function whose Fourier series diverges. Quotient spaces. Reflexivity. Adjoint operators.
- unlocks: T09.02 to T09.04, T09.07.

### T09.02 Weak convergence, compactness and convex duality
- hours: 12 | requires: T09.01
- moves+: none | moves: COMPACTIFY, DUALIZE, EXTREMIZE, BOUND
- cast: function-spaces, monsters
- content: Weak and weak-star topologies: weaken the topology until bounded sets become compact (COMPACTIFY). Banach-Alaoglu; weak sequential compactness in reflexive and Hilbert spaces. How weak limits fail to be strong: oscillation, concentration, escape to infinity. Mazur's lemma. The direct method of the calculus of variations: a coercive, weakly lower semicontinuous functional attains its minimum; the role of convexity. Convex functions on Banach spaces; subgradients; the Legendre-Fenchel transform and duality (L2). Locally convex spaces and distributions revisited (L2); Krein-Milman (L2).
- unlocks: T09.07, T09.08, T09.13.

### T09.03 Compact operators and Fredholm theory
- hours: 18 | requires: T09.01, T04.12
- moves+: none | moves: SPLIT, OBSTRUCT, TRANSFER, COMPACTIFY, DEFORM
- cast: function-spaces, string-drum-rod, geometric-series
- content: Spectrum and resolvent of a bounded operator; spectral radius; the shift and multiplication operators as examples. Compact operators: limits of finite-rank operators; integral operators (by Arzela-Ascoli). The Fredholm alternative: for identity plus compact, uniqueness implies existence, as in finite dimensions; index (OBSTRUCT). The spectral theorem for compact self-adjoint operators; Hilbert-Schmidt operators. Sturm-Liouville problems: Green's function, eigenfunction expansions, the vibrating string and drum by modes. Integral equations of Volterra and Fredholm type. Sturm's separation and comparison theorems; oscillation and the Prufer angle (L2).
- unlocks: T09.04, T09.05, T09.07.

### T09.04 The spectral theorem and quantum mechanics
- hours: 12 | requires: T09.03, T06.07
- moves+: none | moves: SPLIT, TRANSFER, DENSIFY, DUALIZE
- cast: oscillator, function-spaces, gaussian-bell
- content: The spectral theorem for bounded self-adjoint operators: every one is a multiplication operator in disguise; continuous functional calculus; spectral measures (L2: proof outline). Unbounded operators: domains, closed and self-adjoint operators, $d/dx$ and the Laplacian; Stone's theorem (L2). Quantum mechanics as the application: states, observables, Schrodinger's equation; position and momentum; the uncertainty principle as a Fourier fact; the harmonic oscillator by ladder operators; angular momentum and $SU(2)$ (L2). $C^*$-algebras and the Gelfand transform: commutative algebras are algebras of functions (L1-L2).
- unlocks: ladders FA, OA, MP, SP.

### T09.05 Laplace and heat
- hours: 14 | requires: T06.07, T04.11, T06.12
- moves+: none | moves: BOUND, EXTREMIZE, SPLIT, TRANSFER, SYMMETRIZE
- cast: string-drum-rod, gaussian-bell, random-walk
- content: The classification of second-order equations into elliptic, parabolic, hyperbolic. Laplace and Poisson equations: mean value property, maximum principle, uniqueness; fundamental solution; Green's function; Poisson formula for the ball; Harnack; Liouville; removable singularities; Dirichlet's principle as energy minimization; Perron's method (L2). The heat equation: fundamental solution, maximum principle, uniqueness (and Tychonoff's caution), smoothing, irreversibility, energy decay. Separation of variables in a box and a disc. The three faces of the Laplacian: random walk and Brownian motion, minimal energy, mean value.
- unlocks: T09.06 to T09.08. Keystone: heat equation (unified).

### T09.06 Waves, characteristics and shocks
- hours: 14 | requires: T09.05
- moves+: none | moves: BOUND, SYMMETRIZE, LOCALIZE, EXTEND
- cast: string-drum-rod
- content: The wave equation: d'Alembert's formula; spherical means and Kirchhoff's formula; Huygens' principle and its failure in even dimensions; energy conservation; domain of dependence and finite speed. Duhamel's principle. First-order equations: characteristics; the transport equation; quasilinear equations; when characteristics cross. Burgers' equation: shocks, weak solutions, the Rankine-Hugoniot condition, entropy condition and uniqueness (L2); rarefaction waves; Riemann problems. Fully nonlinear first-order equations: characteristic strips, complete integrals and envelopes (L2). Hamilton-Jacobi equations and the Hopf-Lax formula; the Lax-Oleinik formula for convex flux (L2). Well-posedness in Hadamard's sense; a non-characteristic Cauchy problem and Cauchy-Kovalevskaya (L1).
- unlocks: T09.08, T09.12.

### T09.07 Sobolev spaces and weak solutions
- hours: 14 | requires: T09.02, T09.03, T09.05
- moves+: none | moves: COMPLETE, DENSIFY, DUALIZE, COMPACTIFY, BOUND, COMPUTE
- cast: function-spaces, delta-and-bump
- content: Weak derivatives. Sobolev spaces $W^{k,p}$ and $H^k$ (COMPLETE); approximation by smooth functions; extension; traces (DENSIFY). Sobolev inequalities: Gagliardo-Nirenberg-Sobolev, Morrey; Rellich-Kondrachov compactness; Poincare inequality. $H^s$ by the Fourier transform. Weak formulation of elliptic boundary value problems; Lax-Milgram; existence and uniqueness. Fredholm alternative for elliptic operators. Eigenvalues and eigenfunctions of the Laplacian on a bounded domain; Weyl's law (L1). Galerkin's method and finite elements; Cea's lemma: the computed solution is nearly the best possible. Gagliardo-Nirenberg interpolation inequalities (L2).
- unlocks: T09.08, T09.12, ladders AP, NA, DG.

### T09.08 Regularity and maximum principles
- hours: 12 | requires: T09.07, T09.06
- moves+: none | moves: INDUCT, BOUND, FIX, DEFORM, EXTREMIZE
- cast: string-drum-rod
- content: Is a weak solution a true solution? Interior $H^2$ regularity by difference quotients; bootstrapping to smoothness; regularity up to the boundary (L2). Maximum principles for general elliptic operators: weak, strong, Hopf's lemma; comparison and uniqueness; the parabolic maximum principle (L2). A priori estimates as a method. Schauder and De Giorgi-Nash-Moser estimates (L1). The harmonic analysis behind regularity: Calderon-Zygmund, Littlewood-Paley (L1).
- unlocks: T09.15, ladders AP, DG.

### T09.15 Evolution equations and nonlinear problems
- hours: 12 | requires: T09.08
- moves+: none | moves: FIX, BOUND, DEFORM, EXTREMIZE, APPROXIMATE, COMPACTIFY
- cast: string-drum-rod
- content: (Split from T09.08 after review; it keeps the next free number but sits here in the path.) Gronwall's inequality. Parabolic equations by energy estimates and Galerkin approximation, with functions of time valued in a Banach space (L2 for these spaces); hyperbolic equations by the same method (L2). Semigroups of operators: generators, the Hille-Yosida theorem for contractions, the heat and wave semigroups. Nonlinear problems, a sampler: fixed-point methods (Banach, Schauder); the method of continuity; variational problems and their Euler-Lagrange equations; the minimal surface equation (L1); blow-up against global existence. The Navier-Stokes problem (L1). Dispersive equations and the Schrodinger equation (L2).
- unlocks: ladders AP, DG, MP.

### T09.09 Dynamics I: flows, stability, bifurcation
- hours: 14 | requires: T04.12, T08.02
- moves+: none | moves: LINEARIZE, BOUND, DEFORM, TRANSLATE, COMPACTIFY, FIX
- cast: oscillator, maps-of-circle
- content: Maximal solutions, blow-up, Gronwall's inequality and dependence on data. The qualitative view: flows and maps, orbits, invariant sets, limit sets. Hyperbolic equilibria: Hartman-Grobman (statement), stable and unstable manifolds (L2). Lyapunov functions. Planar flows: index, the Poincare-Bendixson theorem, limit cycles, the van der Pol oscillator; Poincare maps and Floquet theory. Bifurcations in one dimension: saddle-node, transcritical, pitchfork; the Hopf bifurcation (L2). Gradient and Hamiltonian systems; integrable against chaotic behavior; the KAM theorem (L1). Circle homeomorphisms and the rotation number (L2). Structural stability (L1).
- unlocks: T09.10, ladder DS. Instrument: Flow Field.

### T09.10 Dynamics II: chaos and ergodic theory
- hours: 14 | requires: T09.09, T06.08, T06.11
- moves+: none | moves: ENCODE, TRANSLATE, SPLIT, RANDOMIZE, BOUND, COMPACTIFY
- cast: maps-of-circle, cantor-set, random-walk, fibonacci-catalan
- content: The doubling map and the shift: symbolic dynamics, dense orbits, sensitive dependence. The logistic family and period doubling (L2). Smale's horseshoe. Hyperbolic sets and the cat map (L2). Topological entropy (L2). Measure-preserving systems; Poincare recurrence. Ergodicity and mixing, checked by Fourier series for rotations and toral automorphisms and by independence for shifts. Von Neumann's mean ergodic theorem (Hilbert space) and Birkhoff's pointwise theorem (maximal inequality). Unique ergodicity and equidistribution. Kolmogorov-Sinai entropy (L2). Continued fractions and the Gauss map (L2). Furstenberg's bridge to combinatorics (L1).
- unlocks: ladders DS, PR, NT-B.

### T09.11 Numerical linear algebra
- hours: 12 | requires: T03.07, T04.08
- moves+: none | moves: COMPUTE, BOUND, EXTREMIZE, SPLIT, APPROXIMATE, FIX
- cast: matrices-2x2
- content: Floating-point arithmetic. Conditioning of a problem against stability of an algorithm; backward error analysis; perturbation theory for linear systems and eigenvalues. Direct solvers: $LU$ with pivoting, Cholesky; $QR$ by Householder; least squares; the SVD in practice. Iterative solvers: Jacobi, Gauss-Seidel, successive over-relaxation, conjugate gradients as minimization over Krylov spaces, GMRES (L2); preconditioning. Eigenvalue algorithms: power and inverse iteration, the $QR$ algorithm, Lanczos (L2). Randomized methods (L1).
- unlocks: T09.16, T09.12, ladder NA. Instrument: Matrix Bench.

### T09.16 Approximation, interpolation and quadrature
- hours: 12 | requires: T09.11, T04.07
- moves+: none | moves: APPROXIMATE, BOUND, EXTREMIZE, COMPUTE, SPLIT
- cast: function-spaces, harmonic-log
- content: (Split from T09.11 after review; it keeps the next free number but sits here in the path.) Polynomial interpolation: Lagrange and Newton forms, the error formula, the Runge phenomenon, Chebyshev points and the Lebesgue constant. Piecewise polynomials and splines (L2). Best approximation: in the uniform norm (equioscillation; L2 for the proof) and in $L^2$ (orthogonal polynomials, three-term recurrence). Trigonometric interpolation and the fast Fourier transform revisited. Quadrature: Newton-Cotes, Gaussian quadrature and its exactness, convergence; Euler-Maclaurin and Richardson extrapolation; Romberg. Adaptive quadrature (L1).
- unlocks: T09.12, ladder NA.

### T09.12 Numerical solution of differential equations
- hours: 16 | requires: T09.11, T09.16, T09.07, T09.06
- moves+: none | moves: COMPUTE, SPLIT, APPROXIMATE, BOUND, FIX, LINEARIZE, TRANSFER
- cast: string-drum-rod, oscillator
- content: One-step and multistep methods for ordinary differential equations: local and global error, consistency, zero-stability, convergence (Dahlquist); absolute stability and stiffness; implicit methods; symplectic integrators (L2). The governing principle: consistency plus stability gives convergence (Lax). Finite differences for the heat, wave and transport equations; the CFL condition; von Neumann analysis by Fourier modes; upwinding and conservation-law schemes (L2). Finite elements revisited: error estimates, the stiffness matrix. Spectral methods and the fast Fourier transform. Multigrid (L1). Solving nonlinear systems: Newton and quasi-Newton.
- unlocks: ladder NA. Keystone: heat equation (computed).

### T09.13 Optimization and convexity
- hours: 14 | requires: T09.02, T03.07
- moves+: none | moves: EXTREMIZE, DUALIZE, COMPUTE, FIX, BOUND, LINEARIZE
- cast: graphs
- content: Convex sets and functions in finite dimensions; separation; extreme points. Linear programming: geometry of polyhedra, the simplex idea, the duality theorem and complementary slackness, Farkas' lemma as finite-dimensional Hahn-Banach. Lagrangian duality; the Karush-Kuhn-Tucker conditions; constraint qualification. Algorithms and their rates: gradient descent, accelerated and stochastic gradient, Newton, interior-point methods (L2). Semidefinite programming (L1). Zero-sum games and the minimax theorem; Nash equilibria by a fixed-point argument (L2). Optimal control: Pontryagin's principle and dynamic programming (L1). Optimal transport: Monge, Kantorovich duality (L1).
- unlocks: T11.02, T11.06, ladders OC, ST.

### T09.14 Asymptotics and perturbation
- hours: 14 | requires: T07.04, T04.12
- moves+: none | moves: APPROXIMATE, DEFORM, LOCALIZE, SYMMETRIZE, TRANSFER
- cast: harmonic-log, gaussian-bell, oscillator, delta-and-bump
- content: Asymptotic series: what they are, and why a divergent series can be the best approximation. Integrals with a large parameter: Watson's lemma, Laplace's method and Stirling's formula, stationary phase, steepest descent. Dimensional analysis and scaling; similarity solutions. Regular perturbation of algebraic and differential equations. Singular perturbation: boundary layers and matched asymptotic expansions; the WKB method and turning points; multiple scales and averaging; Poincare-Lindstedt. Transform methods for linear problems: Laplace transform; Green's functions as a unifying device.
- unlocks: ladders AP, MP, NA. Keystone: Gaussian integral and Stirling (asymptotic proof).

---

# Book 10. Arithmetic and Geometry

*Driving question: what do the whole-number solutions of polynomial equations know about geometry, and geometry about them?*
*Number rings and algebraic curves are taught side by side: one theory, two faces.*

### T10.01 Quadratic reciprocity and the arithmetic of squares
- hours: 14 | requires: T05.10, T05.05
- moves+: none | moves: SPLIT, SYMMETRIZE, EXTREMIZE, COMPUTE, DOUBLE-COUNT
- cast: integers, gaussian, roots-of-unity, matrices-2x2
- content: Which numbers are squares modulo a prime? Legendre symbol; Euler's criterion; the law of quadratic reciprocity, proved with Gauss sums (finite Fourier analysis); Jacobi symbol and fast computation. Which primes have the form $x^2+ny^2$; binary quadratic forms, equivalence under $SL_2(\mathbb{Z})$, reduction, class number (first look). Sums of two and four squares by Minkowski's lattice-point theorem. Pell's equation and continued fractions. Approximating irrationals by rationals: Dirichlet, Liouville; Roth (L1).
- unlocks: T10.05, T10.06. Keystones: quadratic reciprocity (first proof); sums of two squares (second proof). Instrument: Number Lab.

### T10.02 $p$-adic numbers and local methods
- hours: 12 | requires: T05.04, T04.02
- moves+: none | moves: COMPLETE, LINEARIZE, LOCALIZE, TRANSFER, CHARACTERIZE
- cast: padics, cantor-set, integers
- content: A different way to COMPLETE the rationals: $\mathbb{Q}_p$; and $\mathbb{Z}_p$ as the limit of the rings $\mathbb{Z}/p^n$. Analysis where the strong triangle inequality holds: a series converges exactly when its terms tend to zero. Hensel's lemma is Newton's method (LINEARIZE). Squares and units in $\mathbb{Q}_p$. Ostrowski: the real and $p$-adic completions are all there are. The local-global principle: Hasse-Minkowski for quadratic forms (statement; proof for three variables, L2); a cubic that fails it (L1). Hilbert symbol and the product formula: reciprocity as a global constraint on local data (L2). Adeles and ideles defined (L1). Newton polygons (L2). Weak approximation (L2).
- unlocks: T10.05, T10.06, ladder NT-A. Keystone: quadratic reciprocity (as product formula).

### T10.03 Rings as spaces
- hours: 14 | requires: T05.13, T05.05
- moves+: none | moves: DUALIZE, TRANSFER, LOCALIZE, TRANSLATE, GLUE, EXTREMIZE
- cast: polynomials, integers, cubics
- content: The dictionary between algebra and geometry. Affine algebraic sets and ideals; Hilbert's Nullstellensatz, weak and strong; radical ideals correspond to algebraic sets, prime ideals to irreducible ones, maximal ideals to points. Zariski topology. Coordinate rings; polynomial maps correspond to ring homomorphisms, arrows reversed. The spectrum of a ring: pictures of $\operatorname{Spec}\mathbb{Z}$, $\operatorname{Spec} k[x]$, $\operatorname{Spec}\mathbb{Z}[x]$. Localization as restriction to an open set or to the neighborhood of a point; local properties. Modules as families of vector spaces; Nakayama's lemma. Noetherian rings and decomposition into irreducible components; primary decomposition (L2).
- unlocks: T10.04, T10.08, T12.04.

### T10.04 Integrality, dimension and local rings
- hours: 12 | requires: T10.03
- moves+: none | moves: LINEARIZE, COMPLETE, TRANSLATE, INDUCT
- cast: cubics, padics, polynomials
- content: Integral extensions and integral closure; finite maps; lying over and going up. Noether normalization: every variety is a finite cover of affine space; a proof of the Nullstellensatz. Dimension: chains of primes, transcendence degree, Krull's principal ideal theorem (statement). Discrete valuation rings: order of vanishing at a point, divisibility by a prime. Regular local rings; the tangent space $(\mathfrak m/\mathfrak m^2)^*$; smooth and singular points on the node and cusp. Completion of a local ring; power series (L2). Artinian rings; length (L2). Flatness, by examples (L1).
- unlocks: T10.05, T10.08, ladders AC, AG.

### T10.05 Dedekind domains: number rings and curves at once
- hours: 14 | requires: T10.04, T05.08
- moves+: none | moves: TRANSFER, OBSTRUCT, LOCALIZE, SPLIT
- cast: gaussian, cubics, integers, polynomials
- content: Number fields and their rings of integers; discriminant; integral bases. Beside them, coordinate rings of smooth affine curves. Both are Dedekind domains: every nonzero ideal is uniquely a product of primes. Fractional ideals and the class group, which measures the failure of unique factorization of elements (OBSTRUCT); its geometric twin, the divisor class group of a curve. How a prime decomposes in an extension: ramification index, residue degree, $\sum e_if_i=n$; the same formula for a branched cover of curves. Explicit decomposition in quadratic and cyclotomic fields; quadratic reciprocity reappears. Norms of ideals.
- unlocks: T10.06, T10.09. Keystone: quadratic reciprocity (second proof).

### T10.06 Finiteness theorems and the Galois theory of primes
- hours: 16 | requires: T10.05, T10.01, T10.02
- moves+: none | moves: BOUND, SYMMETRIZE, LOCALIZE, COMPLETE, TRANSFER
- cast: torus, gaussian, roots-of-unity, padics
- content: The geometry of numbers: lattices and Minkowski's theorem. Finiteness of the class group, with computations for small fields; Dirichlet's unit theorem; Pell's equation explained. Galois extensions of number fields: decomposition and inertia groups; the Frobenius element of a prime. Chebotarev's density theorem (statement). Cyclotomic fields; Kronecker-Weber (statement). Extensions of $\mathbb{Q}_p$: unramified, totally ramified (L2). What class field theory says: abelian extensions are described by the base field alone; Artin reciprocity; the Hilbert class field (L1-L2). Dedekind zeta function and the class number formula (L2 statement). Infinite Galois groups as profinite groups (L2).
- unlocks: T10.07, T10.10, ladder NT-A.

### T10.07 Primes and analysis
- hours: 14 | requires: T07.04, T06.07, T05.10
- moves+: none | moves: ENCODE, SPLIT, DEFORM, RANDOMIZE, BOUND
- cast: zeta, integers, harmonic-log, roots-of-unity
- content: Arithmetic functions, Dirichlet convolution, Mobius inversion; Dirichlet series (ENCODE). Euler's product; $\sum1/p$ diverges; Chebyshev's estimates; partial summation. Dirichlet characters, $L$-functions, and Dirichlet's theorem on primes in arithmetic progressions, with the non-vanishing of $L(1,\chi)$. The zeta function: analytic continuation and functional equation from the theta identity; zeros and the explicit formula (L2). The prime number theorem by Newman's argument. The Riemann hypothesis: what it says and why it matters (L1). Partitions and Euler's identities; Hardy-Ramanujan (L1). Sieves: Brun (L2). The circle method (L1). The primes modeled as random (L1).
- unlocks: T10.11, ladder NT-B. Keystone: infinitude of primes (analytic proofs); Basel sum (zeta values).

### T10.08 Algebraic varieties
- hours: 14 | requires: T10.04, T02.08
- moves+: none | moves: COMPACTIFY, LINEARIZE, DEFORM, DOUBLE-COUNT, TRANSLATE
- cast: cubics, projective-plane, finite-fields
- content: Affine varieties and their morphisms. Projective space and projective varieties; homogeneous ideals; projective closure (COMPACTIFY). Regular and rational functions; rational maps; birational equivalence; rational curves and parametrization. Products; the Segre and Veronese maps; images of projective varieties are closed (L2). Dimension of varieties and of fibers. Tangent spaces and smoothness; the Jacobian criterion. Blowing up a point; resolving the node and the cusp. Plane curves: intersection multiplicity and Bezout's theorem. Grassmannians (L2); degree and Hilbert polynomial (L2); the 27 lines (L1). Varieties over finite fields and counting points.
- unlocks: T10.09, T10.12. Instrument: Curve Plotter.

### T10.09 Curves and Riemann surfaces
- hours: 18 | requires: T10.08, T10.05, T07.06
- moves+: none | moves: TRANSFER, DOUBLE-COUNT, DUALIZE, OBSTRUCT, TRANSLATE
- cast: cubics, sphere, torus, hyperbolic-plane, finite-fields
- content: Three descriptions of one object: a compact Riemann surface, a smooth projective curve over $\mathbb{C}$, a function field of transcendence degree one. Maps between curves; degree; ramification; the Riemann-Hurwitz formula. Divisors; linear equivalence; the space $L(D)$; maps to projective space. Differentials; the canonical divisor; genus, topological and algebraic. The Riemann-Roch theorem: statement, the strategy of proof, and its uses (genus 0 is the line; genus 1 is a cubic with a group law; hyperelliptic curves; the canonical map, L2). Periods and the Jacobian; Abel's theorem (L2). Curves over finite fields: zeta function, Hasse-Weil bound, the Riemann hypothesis for curves and the Weil conjectures (L1).
- unlocks: T10.10 to T10.12, ladders AG, NT-A, CV.

### T10.10 Elliptic curves
- hours: 14 | requires: T10.09, T10.06
- moves+: none | moves: EXTREMIZE, LOCALIZE, TRANSFER, COMPUTE, SYMMETRIZE
- cast: cubics, torus, finite-fields, integers
- content: A running question: which whole numbers are areas of rational right triangles? Cubic curves and the chord-tangent group law, three ways (geometry, Riemann-Roch, $\mathbb{C}/\Lambda$). Isogenies; torsion points; the Tate module (L2). Reduction modulo $p$; Hasse's bound. Rational points: Nagell-Lutz; the Mordell-Weil theorem, with descent carried out for curves with full 2-torsion; heights. Rank; the Birch and Swinnerton-Dyer conjecture (L1). Elliptic curves in cryptography and in factoring. Complex multiplication (L1).
- unlocks: T10.11, T11.08, ladder NT-A.

### T10.11 Modular forms and the unity of number theory
- hours: 14 | requires: T10.10, T10.07
- moves+: none | moves: SYMMETRIZE, ENCODE, SPLIT, TRANSFER
- cast: hyperbolic-plane, matrices-2x2, torus, zeta
- content: The modular group and its fundamental domain; the quotient as the space of all lattices, hence of all elliptic curves. Modular forms; Eisenstein series; the discriminant and the $j$-function; the valence formula and dimensions of spaces of forms. $q$-expansions and what their coefficients count; theta functions and sums of squares. Hecke operators and Euler products (L2). $L$-functions of modular forms and of elliptic curves; the modularity theorem and how Fermat's last theorem follows (L1). The Langlands program as a vast extension of reciprocity (L1).
- unlocks: ladders NT-A, NT-B, RT. Keystone: sums of two squares (counted by theta functions).

### T10.12 Sheaves and schemes
- hours: 16 | requires: T10.09, T07.11
- moves+: none | moves: LOCALIZE, GLUE, EXTEND, CHARACTERIZE, OBSTRUCT, LINEARIZE
- cast: polynomials, integers, projective-plane, cubics
- content: (L2 throughout.) Presheaves and sheaves: the formal language of local-to-global; stalks; sheafification. Ringed spaces. The affine scheme of a ring with its sheaf of functions; schemes by gluing; projective space as a scheme. What schemes add: nilpotents as infinitesimals, generic points, arithmetic (a curve over $\operatorname{Spec}\mathbb{Z}$ and its reductions modulo primes). Fiber products and base change; fibers. Separated and proper morphisms as the algebraic Hausdorff and compact. Quasi-coherent sheaves and modules; line bundles, divisors and the Picard group. Cech cohomology; $H^1$ as the obstruction to gluing; cohomology of line bundles on projective space (statement); Riemann-Roch and Serre duality reinterpreted. The functor of points; what a moduli space is (L1).
- unlocks: ladders AG, NT-A, AC, RT.

---

# Book 11. The Discrete and the Computable

*Driving question: how many are there, does one exist, and how hard is it to find?*

### T11.01 Generating functions and enumeration
- hours: 14 | requires: T04.07, T05.02
- moves+: none | moves: ENCODE, DOUBLE-COUNT, SYMMETRIZE, DUALIZE, COMPLETE, TRANSFER
- cast: fibonacci-catalan, geometric-series, graphs, finite-fields
- content: Formal power series as a ring. Ordinary generating functions; linear recurrences and rational functions; Catalan numbers by several bijections and by an algebraic equation; Lagrange inversion. Partitions and Euler's product identities. Exponential generating functions and the exponential formula: sets, permutations by cycles, set partitions, labeled trees (Cayley's formula). Twelvefold way; Stirling numbers. Inclusion-exclusion as Mobius inversion on a poset; the incidence algebra. Polya's counting theorem. $q$-binomial coefficients and subspaces over a finite field (L2). Coefficient asymptotics from singularities (L2); the transfer-matrix method (L2).
- unlocks: T11.02 to T11.05. Keystone: Cayley's formula (first proofs).

### T11.02 Graphs
- hours: 16 | requires: T11.01, T09.13
- moves+: none | moves: EXTREMIZE, DUALIZE, INDUCT, COMPUTE, DOUBLE-COUNT
- cast: graphs
- content: Trees; spanning trees; Prufer codes and the matrix-tree theorem. Euler tours; Hamilton cycles and Dirac's theorem. Matchings: Hall, Konig, Tutte; stable matchings. Connectivity and Menger's theorem; flows; max-flow min-cut as linear-programming duality. Planar graphs: Euler's formula, Kuratowski (statement), duality; the five-color theorem and the four-color theorem (L1). Coloring: greedy bounds, Brooks, chromatic polynomial, Vizing, perfect graphs (L1). Graph algorithms: search, shortest paths, minimum spanning trees and the greedy principle. Graph minors (L1). Blocks and ear decompositions of 2-connected graphs (L2).
- unlocks: T11.03, T11.06. Keystones: Cayley's formula (two more proofs); Euler characteristic (planar graphs).

### T11.03 Extremal combinatorics and Ramsey theory
- hours: 12 | requires: T11.02
- moves+: none | moves: EXTREMIZE, DOUBLE-COUNT, INDUCT, BOUND, COMPACTIFY
- cast: graphs, projective-plane, finite-fields
- content: How large can a structure be while avoiding a pattern? Mantel and Turan, with several proofs; Erdos-Stone (statement); bipartite Turan problems by double counting. Ramsey's theorem, finite and infinite; upper bounds; van der Waerden and Hales-Jewett (L2). Extremal set theory: Sperner and the LYM inequality; Erdos-Ko-Rado by Katona's cycle method; sunflowers (L2); shifting (L2). The linear algebra method: odd-town, Fisher's inequality, Frankl-Wilson (L2). Szemeredi's regularity lemma and triangle removal (L2: statement and use). Posets: Dilworth and Mirsky.
- unlocks: T11.04, ladder CO.

### T11.04 The probabilistic method and additive combinatorics
- hours: 12 | requires: T11.03, T06.10
- moves+: none | moves: RANDOMIZE, BOUND, SPLIT, EXTREMIZE
- cast: graphs, random-walk, roots-of-unity, finite-fields
- content: Existence by chance: Erdos's lower bound for Ramsey numbers; linearity of expectation; alterations; the second moment method; the Lovasz local lemma; concentration (Chernoff, Azuma, Talagrand L1). Random graphs: thresholds, the giant component, connectivity (L2). Graphs of high girth and high chromatic number. Derandomization (L1). Additive combinatorics: sumsets, Cauchy-Davenport, Plunnecke-Ruzsa (L2), Freiman (L1); Roth's theorem on three-term progressions by Fourier analysis (L2); Szemeredi's theorem and Green-Tao (L1). The polynomial method: finite-field Kakeya and cap sets (L2).
- unlocks: T11.07, ladders CO, NT-B, TCS.

### T11.05 Algebraic combinatorics and discrete geometry
- hours: 16 | requires: T11.01, T05.11, T06.11
- moves+: none | moves: SPLIT, TRANSLATE, DUALIZE, SYMMETRIZE, BOUND, RANDOMIZE
- cast: graphs, small-groups, finite-fields, solids, projective-plane
- content: Spectral graph theory: eigenvalues of adjacency and Laplacian matrices; expansion and Cheeger's inequality; mixing of random walks; strongly regular graphs; expanders (L2). Symmetric functions: the classical bases, Schur functions; Young tableaux; the RSK correspondence; the hook length formula; the link to representations of symmetric and general linear groups (L2). Lattices and Mobius functions; matroids: independence, greedy algorithm, duality (L2). Designs, finite projective planes, Latin squares (L2). Convexity: Radon, Helly, Caratheodory; polytopes, Euler's relation and face numbers (L2). Lattice points: Pick and Ehrhart (L2). Incidences: Szemeredi-Trotter (L2). Brunn-Minkowski and the isoperimetric inequality.
- unlocks: ladders CO, MG, RT. Keystone: isoperimetric inequality (second proof).

### T11.06 Algorithms
- hours: 12 | requires: T11.02, T05.10
- moves+: none | moves: COMPUTE, INDUCT, RANDOMIZE, EXTREMIZE
- cast: machines, graphs
- content: What an algorithm is and how its cost is measured; asymptotic notation; recurrences. Design paradigms: divide and conquer (sorting, fast multiplication, the fast Fourier transform, Strassen), dynamic programming, greedy algorithms and exchange arguments, network flow as a tool. Data structures that matter mathematically: heaps, hashing, union-find (L2). Randomized algorithms: quicksort, hashing, primality testing, polynomial identity testing, random walks. Number-theoretic algorithms. Linear programming as an algorithmic tool. Approximation algorithms (L2). Lower bounds: decision trees, adversary arguments.
- unlocks: T11.07, ladder TCS.

### T11.07 Complexity and quantum computation
- hours: 12 | requires: T11.06, T01.10
- moves+: none | moves: TRANSLATE, FIX, RANDOMIZE, COMPUTE
- cast: machines, graphs
- content: Turing machines; time and space. P and NP; reductions (TRANSLATE between problems); NP-completeness; the Cook-Levin theorem; a web of reductions. Hierarchy theorems by diagonalization. Space classes; Savitch; PSPACE-completeness (L2). Randomized classes. The polynomial hierarchy (L1). Circuit complexity; why P versus NP is hard: the barriers (L1). Interactive proofs, zero knowledge, the PCP theorem and hardness of approximation (L1). Quantum computation: qubits, unitary gates, measurement; Deutsch-Jozsa; Grover; Shor's algorithm as period-finding by the quantum Fourier transform (L2).
- unlocks: T12.02, ladder TCS.

### T11.08 Information, codes and cryptography
- hours: 14 | requires: T11.04, T05.06, T06.09
- moves+: none | moves: RANDOMIZE, BOUND, COMPUTE, SPLIT
- cast: finite-fields, graphs, polynomials, cubics
- content: Entropy, mutual information, relative entropy. Shannon's source coding and noisy channel coding theorems, with random coding (L2 for full proofs). Error-correcting codes: linear codes over finite fields; Hamming codes; bounds (Hamming, Singleton, Gilbert-Varshamov, Plotkin); Reed-Solomon codes from polynomial interpolation, and their decoding; cyclic and BCH codes as ideals. Sphere packing, the Golay code, and the lattices $E_8$ and Leech (L1). Modern codes: LDPC and polar (L1). Cryptography: one-way functions; RSA and Diffie-Hellman; discrete logarithms; elliptic-curve cryptography; lattice problems and post-quantum schemes (L1-L2); signatures and zero knowledge (L1). Kolmogorov complexity (L2).
- unlocks: ladders IT, TCS.

---

# Book 12. Foundations

*Driving question: what is a proof, what is a set, and what can never be known?*
*Placed last on purpose: foundations are a reflection on mathematics the reader now owns.*

### T12.01 Formal logic and completeness
- hours: 14 | requires: T05.13, T07.07
- moves+: none | moves: EXTEND, COMPACTIFY, TRANSLATE, GLUE, EXTREMIZE
- cast: machines, integers
- content: Propositional logic: truth tables, normal forms, compactness. First-order languages, structures, truth in a structure. Formal proofs; soundness. Godel's completeness theorem by Henkin's construction (EXTEND by witnesses, then GLUE terms). The compactness theorem and its uses: nonstandard models of arithmetic, infinitesimals (L1), coloring infinite graphs, a polynomial map of $\mathbb{C}^n$ that is injective is surjective. Lowenheim-Skolem and Skolem's paradox. Elementary equivalence and elementary embeddings; ultraproducts and Los's theorem.
- unlocks: T12.02 to T12.04.

### T12.02 Computability and incompleteness
- hours: 16 | requires: T12.01, T11.07
- moves+: none | moves: FIX, ENCODE, TRANSLATE, COMPUTE, INDUCT
- cast: machines
- content: Computable functions: Turing machines, recursive functions, and why all definitions agree; the universal machine. The halting problem; computably enumerable sets; reductions and degrees (L2); Rice's theorem; the recursion theorem (L2). Undecidable problems inside mathematics: the word problem, Hilbert's tenth problem, tilings (L1-L2). Arithmetization of syntax (ENCODE); representability; the diagonal lemma (FIX). Godel's first incompleteness theorem, proved; the second, with the idea of its proof (L2). Tarski's undefinability of truth. Consistency strength and reverse mathematics (L1). Finite automata and regular languages: Kleene's theorem, the pumping lemma, Myhill-Nerode (L2); context-free languages (L1).
- unlocks: T12.03, T12.04, ladder LO.

### T12.03 Set theory
- hours: 14 | requires: T12.01
- moves+: none | moves: INDUCT, EXTREMIZE, FIX, CHARACTERIZE, SYMMETRIZE
- cast: machines, figure-eight, cantor-set
- content: The axioms of Zermelo-Fraenkel set theory with choice, and what each is for. Ordinals; transfinite induction and recursion. Cardinals; Cantor-Bernstein; cardinal arithmetic; cofinality; Konig's theorem. The axiom of choice, Zorn's lemma and the well-ordering theorem are equivalent (proved); the price of choice: Banach-Tarski through the free group in $SO(3)$. The continuum hypothesis. The cumulative hierarchy; Godel's constructible universe (L2). Forcing and Cohen's independence proof: the idea (L1-L2). Large cardinals and determinacy (L1). Descriptive set theory: Borel hierarchy, analytic sets, the perfect set property (L2). Absoluteness of simple formulas between transitive models (L2).
- unlocks: T12.04, ladder LO.

### T12.04 Model theory and the logic of proof
- hours: 16 | requires: T12.02, T10.03
- moves+: none | moves: TRANSFER, TRANSLATE, COMPACTIFY, DUALIZE, SYMMETRIZE, INDUCT
- cast: integers, polynomials, machines
- content: Quantifier elimination: dense linear orders by back-and-forth; algebraically closed fields (Chevalley's theorem and the Nullstellensatz again); real closed fields (Tarski-Seidenberg). Definable sets as geometry: constructible and semialgebraic sets (TRANSFER between logic and geometry). Complete theories; categoricity; Los-Vaught; Morley's theorem (L1). Types; the omitting types theorem; atomic, prime and saturated models; countable categoricity (Ryll-Nardzewski). O-minimality and applications in number theory and geometry (L1). Proofs as objects: natural deduction, cut elimination (L1), the Curry-Howard correspondence between proofs and programs (L2). Dependent type theory and proof assistants; a small formalization carried out in Lean (L2). Toposes and homotopy type theory (L1).
- unlocks: ladder LO; T12.05.

### T12.05 The architecture of mathematics
- hours: 8 | requires: T12.04, T10.12, T09.15, T08.08, T11.05
- moves+: none | moves: all twenty-four, in review
- cast: all, in review
- content: The trunk's capstone and the gate to the ladders. The twenty-four moves revisited with every instance the reader has met, several now recognizable as one categorical notion. The Rosetta stones completed. The keystones gathered: one theorem, many proofs, and what each proof knew. A map of the research frontier and of the ladders. How research is done: reading a paper, working examples first, forming and killing conjectures, using the literature, writing. Choosing a ladder.
- unlocks: every ladder. (No new mathematics; kept because it teaches regeneration and research practice. See removal test.)
