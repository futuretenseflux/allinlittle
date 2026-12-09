# The Move Ledger

Twenty-four named moves. Each is a construction or proof pattern that recurs across all of
mathematics. The path teaches each move **once, slowly, at its first natural appearance**, gives
it a name, and from then on teaches every later appearance as *"the same move, applied to a new
object; here is what is new."* This is the main compression device of the plan
(see `strategy.md`, Invention 1).

**How builders use this file.** When a unit spec lists a move under `moves_used`, the builder
names the move in the text (small capitals, e.g. GLUE), recalls its recipe in one sentence, and
spends words only on the *delta*: what is new in this instance. When a spec lists a move under
`moves_introduced`, the builder teaches it in full from the concrete case and ends with the
move's card in a boxed aside. A move is learned from comparison, not from one example: at a
move's second appearance the builder sets the two cases side by side and asks the reader what
they share, before going on (see `evidence/learning-science.md`, section 1).

**Card format.** *Slogan* · *Recipe* (what to do, what to check) · *Tell* (how to notice the move
is called for) · *First met* (trunk unit) · *Returns* (representative later instances).

Unit IDs refer to `03-path/trunk-skeleton.md`.

---

## Family A: Build (making new objects)

### 1. EXTEND
- **Slogan:** When an operation fails, enlarge the world just enough that it succeeds, and keep the laws.
- **Recipe:** Name the failure. Adjoin formal solutions. Decide when two of them are equal. Check the old laws survive. Check the old world sits inside the new one.
- **Tell:** "This equation has no solution *here*."
- **First met:** T01.03 (negatives and fractions).
- **Returns:** real exponents (T01.08); complex numbers (T02.05); points at infinity (T02.08); adjoining a root, algebraic closure (T05.06); localization and fields of fractions (T05.04); distributions as generalized functions (T06.07); Riemann sphere (T07.01); Henkin witnesses (T12.01); sheafification (T10.12).

### 2. GLUE
- **Slogan:** Declare some things equal, then check that everything you care about respects the declaration.
- **Recipe:** State the equivalence relation. Form the classes. For every operation or map you want on the quotient, prove it is *well defined*. Record the universal property: maps out of the quotient are exactly maps that are constant on classes.
- **Tell:** "These differ only by something I want to ignore."
- **First met:** T01.03 (equal fractions), where it is named; consolidated in T01.07 (clock arithmetic) by comparing the two cases.
- **Returns:** quotient vector spaces (T03.03); the reals as Cauchy sequences modulo null sequences (T04.01); quotient groups, rings, modules and the isomorphism theorem (T05.01, T05.04, T05.07); $L^p$ modulo almost-everywhere equality (T06.04); gluing surfaces from polygons, projective space (T07.07); homology as cycles modulo boundaries (T07.09); homogeneous spaces $G/H$ (T08.04); schemes glued from affines (T10.12).

### 3. COMPLETE
- **Slogan:** Adjoin the limits that ought to exist.
- **Recipe:** Fix a notion of closeness. Take Cauchy sequences. GLUE those that approach each other. Extend the operations by continuity. The old space sits densely inside.
- **Tell:** "The approximations converge to something that is not in my set."
- **First met:** T04.01 (from $\mathbb{Q}$ to $\mathbb{R}$).
- **Returns:** $C(K)$ under uniform distance (T04.08); $L^1$ and $L^p$ (T06.02, T06.04); Hilbert space (T06.05); Sobolev spaces (T09.07); $\mathbb{Q}_p$ and $\mathbb{Z}_p=\varprojlim \mathbb{Z}/p^n$ (T10.02); formal power series, completion of a local ring (T10.04, T11.01); profinite Galois groups (T10.06).

### 4. CHARACTERIZE
- **Slogan:** Define a thing by what it does, not by what it is made of.
- **Recipe:** State the property: "the universal object with a map of such a kind." Prove uniqueness up to unique isomorphism by playing two candidates against each other. Only then construct one, any way you like.
- **Tell:** "There are several constructions and I do not care which."
- **First met:** T01.04 (gcd as the common divisor every other common divisor divides); named in T03.03.
- **Returns:** products, sums, quotients, dual (T03.03); determinant as the unique alternating multilinear normalized function (T03.04); free groups, presentations (T05.03); polynomial rings, localization (T05.04); tensor product (T05.12); limits, colimits, adjoints, Yoneda (T05.13); completion (T04.01 retrospectively); fiber products, functor of points (T10.12).

---

## Family B: Simplify (making the problem easier)

### 5. LINEARIZE
- **Slogan:** Replace the thing by its best linear approximation, solve the linear problem, then carry the answer back.
- **Recipe:** Find the linear object (derivative, tangent space, Lie algebra). Do linear algebra. Transfer back with an inverse-function, implicit-function, Newton or Hensel argument, controlling the error.
- **Tell:** "Near this point it looks almost like a straight line / a matrix."
- **First met:** T04.04 (the derivative).
- **Returns:** Newton's method (T04.05); inverse and implicit function theorems (T04.09); stability of equilibria (T04.12, T09.09); Cauchy-Riemann: complex derivative as a rotation-scaling (T07.01); tangent spaces of manifolds (T08.01); Lie algebra of a Lie group (T08.04); first variation, Euler-Lagrange (T08.06, T08.09); Hensel's lemma (T10.02); Zariski tangent space $\mathfrak m/\mathfrak m^2$, dual numbers (T10.04, T10.12).

### 6. SPLIT
- **Slogan:** Find coordinates in which the problem falls apart into independent pieces.
- **Recipe:** Find the commuting symmetry or operator. Find its eigen-objects (modes, characters, irreducibles, prime-power pieces). Expand everything in them. Solve piece by piece. Reassemble.
- **Tell:** "These parts do not talk to each other" or "this operator keeps appearing."
- **First met:** T01.07 (Chinese remainder theorem); T02.07 (Fibonacci by eigen-directions); named in T03.05.
- **Returns:** spectral theorem, SVD (T03.07); linear ODE systems (T04.12); structure theorem and Jordan form (T05.07); characters and the discrete Fourier transform, irreducible representations (T05.10); Fourier series and transform (T06.06, T06.07); spectral gap of Markov chains (T06.11); Sturm-Liouville, spectral theorem for operators (T09.03, T09.04); separation of variables (T09.05); Hodge decomposition (T08.08); von Neumann stability (T09.12); primary decomposition (T10.04).

### 7. LOCALIZE
- **Slogan:** Solve it locally, where it is easy; then ask what stops the local answers from fitting together.
- **Recipe:** Choose the "places" (points, primes, patches, scales). Solve at each. Glue with a partition of unity, the Chinese remainder theorem, compactness, or a sheaf. If gluing fails, the failure is an object: hand it to OBSTRUCT.
- **Tell:** "It is obviously true near every point."
- **First met:** T01.07 (work modulo each prime power); named in T04.11 (Stokes: local cancellations leave only the boundary).
- **Returns:** localization of rings, local properties (T05.04, T10.03); Mayer-Vietoris, van Kampen (T07.08, T07.10); partitions of unity (T08.01); Gauss-Bonnet (T08.07); local-global principle, Hasse-Minkowski (T10.02); decomposition of primes (T10.05); sheaves (T10.12); analytic continuation and monodromy (T07.06).

### 8. SYMMETRIZE
- **Slogan:** Find the group that acts; use orbits, stabilizers, invariants and averages.
- **Recipe:** Identify the symmetries. Count with orbit-stabilizer. Choose a convenient representative ("without loss of generality"). Look for invariants. Average over the group to produce invariant objects. Or quotient by the symmetry.
- **Tell:** "Nothing changes if I rotate / relabel / translate."
- **First met:** T02.06 (symmetry).
- **Returns:** Sylow theory by actions (T05.02); Galois theory (T05.08); Maschke by averaging (T05.10); translation-invariance and Fourier analysis (T06.06); automorphisms of the disc (T07.05); deck transformations (T07.03); Haar measure, homogeneous spaces (T08.04); Noether's theorem (T08.09); Polya counting (T11.01); geometry as the study of invariants of a group (T02.08).

---

## Family C: Compare (seeing one thing through another)

### 9. TRANSLATE
- **Slogan:** Carry the problem into a world where it is easier, in a way that respects structure; solve it there; carry the answer back.
- **Recipe:** Build the dictionary (a functor or an invariant). Check it respects composition. Compute on the easy side. Remember that the dictionary may lose information: equal invariants need not mean equal objects.
- **Tell:** "I cannot tell these two apart by looking; what number or group could tell them apart?"
- **First met:** T02.02 (coordinates turn geometry into algebra).
- **Returns:** a basis turns a vector space into $F^n$, classification by dimension (T03.02); fundamental group, homology, degree (T07.03, T07.09); representations turn groups into matrices (T05.10); characteristic functions turn distributions into functions (T06.09); reductions between problems (T11.07); classification theorems throughout (surfaces T07.07, finitely generated modules T05.07, root systems T08.05).

### 10. DUALIZE
- **Slogan:** Study a thing through the functions on it; swap the roles of points and tests.
- **Recipe:** Form the dual (maps to the scalars, to the circle, to a field). Find the pairing. Read each statement about the original as a statement about the dual with arrows reversed. Ask whether the double dual gives you back what you started with.
- **Tell:** "I understand the measurements better than the thing measured."
- **First met:** T02.08 (points and lines exchange in the projective plane); named in T03.03 (dual space).
- **Returns:** adjoints and transposes (T03.06); Galois correspondence (T05.08); Frobenius reciprocity (T05.11); $L^p$ and $L^q$, Riesz representation (T06.04, T06.05); distributions (T06.07); Pontryagin duality (T06.07); Poincare duality (T07.12); Hahn-Banach, weak topologies, convex and linear-programming duality (T09.01, T09.02, T09.13); Legendre transform (T08.09); Nullstellensatz: ideals and point sets (T10.03); planar duality (T11.02).

### 11. TRANSFER
- **Slogan:** Two theories with the same skeleton: learn one, read off the other from a dictionary.
- **Recipe:** Line up the two sides term by term (the Rosetta stones in `rosetta.md`). Carry each definition, theorem and proof across. Mark exactly where the dictionary breaks; the breaks are where the new mathematics is.
- **Tell:** "I have seen this proof before, with different nouns."
- **First met:** T01.09 (polynomials behave like integers).
- **Returns:** Euclidean domains (T05.05); finite and infinite dimensions (T06.05, T09.01); measure and probability (T06.01); Galois theory and covering spaces (T07.03); discrete and continuous (T06.11, T09.05, T09.12); real and $p$-adic (T10.02); number fields, function fields and Riemann surfaces (T10.05, T10.09); Lie groups and Lie algebras (T08.04); classical and quantum (T09.04); logic and geometry (T12.04).

### 12. ENCODE
- **Slogan:** Pack infinitely many numbers into one function, and let algebra and analysis act on the package.
- **Recipe:** Choose the package (power series, Dirichlet series, characteristic polynomial, transform). Translate the combinatorial or arithmetic structure into an equation for the package. Solve. Unpack coefficients, exactly or asymptotically.
- **Tell:** "A whole sequence of answers, indexed by $n$."
- **First met:** T01.05 (the binomial theorem packs a row of Pascal's triangle into $(1+x)^n$).
- **Returns:** characteristic polynomial (T03.05); power series (T04.07); branching processes (T06.10); characteristic functions (T06.09); zeta and $L$-functions, Euler products (T10.07); $q$-expansions (T10.11); generating functions in earnest (T11.01); symbolic dynamics (T09.10); Godel numbering (T12.02).

---

## Family D: Control (taming the infinite and the approximate)

### 13. APPROXIMATE
- **Slogan:** Get the hard thing as a limit of easy things, with the error under control.
- **Recipe:** Choose simple approximants. Write the error. Play the game: the adversary names a tolerance, you answer with a stage beyond which the error is smaller. Take care when two limits interact; uniformity is the licence for exchanging them.
- **Tell:** "I can get as close as I like."
- **First met:** T02.01 (Archimedes traps the circle between polygons); named in T04.02.
- **Returns:** derivative and integral (T04.04, T04.06); Taylor (T04.05); uniform convergence (T04.07, T04.08); convergence theorems (T06.02); mollifiers and approximate identities (T06.04); Weierstrass approximation (T04.08); numerical schemes and their error (T09.11, T09.12); asymptotic expansions (T09.14).

### 14. DENSIFY
- **Slogan:** Do it for the simple ones, prove one inequality, and the rest follows by continuity.
- **Recipe:** Find a dense set of simple objects. Define or prove the thing there. Prove a bound in the right norm. Extend to the whole space using completeness.
- **Tell:** "It is obvious for step functions / polynomials / smooth functions."
- **First met:** T01.08 (powers with rational exponents pin down real exponents); named in T04.06 (the integral, from step functions).
- **Returns:** the Lebesgue integral and the "standard machine" (T06.02); Plancherel and the Fourier transform on $L^2$ (T06.07); traces of Sobolev functions (T09.07); the Ito integral (T06.12); functional calculus (T09.04).

### 15. COMPACTIFY
- **Slogan:** Make the infinite behave like the finite: extract a convergent subsequence, a finite subcover, an attained extreme.
- **Recipe:** Find or manufacture compactness (bounded and closed; equicontinuous; weak topology; add points at infinity). Then: a sequence has a convergent subsequence; a continuous function attains its bounds; local facts become uniform; finitely many patches suffice.
- **Tell:** "I need *one* constant that works everywhere" or "I need a limit to exist."
- **First met:** T04.03 (continuity and compactness).
- **Returns:** Arzela-Ascoli (T04.08); tightness and Prokhorov (T06.09); normal families and the Riemann mapping theorem (T07.05); Tychonoff (T07.07); weak compactness, Banach-Alaoglu, the direct method (T09.02); Rellich (T09.07); projective closure and properness (T10.08, T10.12); compactness theorem of logic (T12.01).

### 16. BOUND
- **Slogan:** Find the quantity that cannot be negative, and squeeze.
- **Recipe:** Look for a square, a norm, an energy, a convex function, an entropy. Use its positivity to get an inequality. Equality cases tell you the extremal objects.
- **Tell:** "I do not need the exact value, only that it cannot be large."
- **First met:** T02.03 (Cauchy-Schwarz and the triangle inequality).
- **Returns:** convexity and Jensen (T04.05); Holder, Minkowski (T06.04); Bessel (T06.05); Chebyshev, concentration (T06.02, T06.10); Cramer-Rao (T06.13); maximum principle and energy estimates (T09.05, T09.08); Lyapunov functions (T09.09); a priori estimates (T09.07).

---

## Family E: Find (proving that something exists)

### 17. EXTREMIZE
- **Slogan:** Look at the biggest, the smallest, the best; it is forced to have special properties.
- **Recipe:** Show an extreme exists (well-ordering, compactness, Zorn). Then perturb it: because it is extreme, the perturbation cannot improve it, and that gives an equation or a contradiction.
- **Tell:** "Suppose there were a counterexample; take the smallest."
- **First met:** T01.04 (least element, descent).
- **Returns:** critical points, Lagrange multipliers (T04.05); orthogonal projection, least squares (T03.06); Rayleigh quotient (T03.07); maximal ideals by Zorn (T05.04); maximum modulus, Riemann mapping (T07.02, T07.05); geodesics, Euler-Lagrange (T08.06, T08.09); Dirichlet principle, direct method (T09.02, T09.05); optimization (T09.13); extremal combinatorics (T11.03); descent on elliptic curves (T10.10).

### 18. FIX
- **Slogan:** Turn the problem into "find a point that a map does not move." Its shadow: feed a thing to itself.
- **Recipe:** Write the unknown as a fixed point of a map. Then use contraction (iterate, with geometric convergence), compactness plus topology (Brouwer, Schauder), or order (monotone maps). Shadow form, the diagonal argument: if a list could describe all its own columns, build the column that disagrees with itself.
- **Tell:** "The solution is defined in terms of itself."
- **First met:** T01.10 (Cantor's diagonal); T04.03 (contraction mapping theorem).
- **Returns:** Picard's theorem (T04.08); inverse function theorem (T04.09); Brouwer (T07.03, T07.10); stationary distributions, Perron-Frobenius (T06.11); stochastic differential equations (T06.12); nonlinear PDE (T09.08); Nash equilibrium (T09.13); halting problem, Godel's diagonal lemma, hierarchy theorems (T11.07, T12.02).

### 19. INDUCT
- **Slogan:** Reduce the case at hand to a smaller one, and keep going.
- **Recipe:** Choose what to induct on (size, degree, dimension, length, an ordinal). Prove the step. For the transfinite, use Zorn or well-ordering. Variants: recursion as definition; bootstrapping, where each pass gains a little regularity.
- **Tell:** "If I remove one piece, what is left is the same kind of problem."
- **First met:** T01.05 (induction and recursion).
- **Returns:** elimination (T03.01); Gram-Schmidt (T03.06); composition series (T05.03); Zorn's lemma (T05.04, T09.01); cell-by-cell arguments (T07.10); elliptic bootstrapping (T09.08); induction on dimension (T10.08); transfinite recursion (T12.03).

### 20. DEFORM
- **Slogan:** Change the problem continuously into one you can solve, and watch what cannot change.
- **Recipe:** Build a path of problems from yours to a simple one. Find a quantity that is constant along the path (an integer, a homotopy class). Or perturb to general position, count there, and argue the count is stable.
- **Tell:** "An integer that depends continuously on something must be constant."
- **First met:** T02.05 (the winding picture of the fundamental theorem of algebra); named in T07.02.
- **Returns:** homotopy invariance of contour integrals (T07.02); homotopy and degree (T07.03, T07.10); Rouche (T07.04); transversality, Sard, Morse functions (T08.01, T08.02); invariance of the Fredholm index (T09.03); method of continuity (T09.08); Bezout by moving curves (T10.08); Baire-generic arguments (T07.07).

---

## Family F: Count and decide

### 21. DOUBLE-COUNT
- **Slogan:** Count one set in two ways; the two answers must agree.
- **Recipe:** Find a set of pairs (or an array, or an integral over a product). Sum by rows, then by columns. Or exhibit a bijection.
- **Tell:** "Both sides of this identity count something."
- **First met:** T01.01 (rows and columns of an array); T01.06.
- **Returns:** linearity of expectation (T01.11); Burnside's lemma (T02.06); the class equation (T05.02); character orthogonality (T05.10); Fubini (T04.10, T06.03); Euler characteristic (T07.10); Riemann-Hurwitz (T10.09); traces computed two ways (T07.10 Lefschetz).

### 22. RANDOMIZE
- **Slogan:** Choose at random; what is true on average is true somewhere, and what is true almost surely is true for the typical object.
- **Recipe:** Put a probability measure on the objects. Compute an expectation. Conclude existence (some object is at least average) or typicality (deviations are rare, by concentration).
- **Tell:** "I cannot construct one, but most of them should work."
- **First met:** T01.11 (chance by counting).
- **Returns:** Bernstein's proof of Weierstrass approximation (T04.08); Monte Carlo (T06.03); Brownian solution of the Dirichlet problem (T06.12); Markov chain Monte Carlo (T06.11); the probabilistic method (T11.04); randomized algorithms and primality testing (T11.06); random coding (T11.08); probabilistic models of the primes (T10.07).

### 23. OBSTRUCT
- **Slogan:** When the naive statement fails, the failure is itself an object. Compute it.
- **Recipe:** Write the naive statement as "this sequence is exact" or "this map is onto." Form kernel, cokernel, or cycles modulo boundaries. The resulting group or number measures the failure; it vanishes exactly when the naive statement holds.
- **Tell:** "It almost works; what is in the way?"
- **First met:** T03.02 (kernel and rank-nullity).
- **Returns:** non-unique factorization and ideals (T05.05), the class group (T10.05); group extensions (T05.03); Lie bracket (T08.02); homology and cohomology (T07.09, T07.12); Ext and Tor (T07.11); closed versus exact forms (T04.11, T08.03); curvature as failure of derivatives to commute (T08.07); Fredholm index (T09.03); first cohomology as failure to glue (T10.12).

### 24. COMPUTE
- **Slogan:** Do not only prove it exists; say how to find it, and at what cost.
- **Recipe:** Turn the proof into a procedure. Count its steps. Ask how errors in the data grow (conditioning) and how errors in the arithmetic grow (stability). Ask whether any procedure could do better, or whether none exists at all.
- **Tell:** "How would I actually get the number?"
- **First met:** T01.04 (Euclid's algorithm).
- **Returns:** elimination (T03.01); Gram-Schmidt, QR (T03.06); conditioning via singular values (T03.07); Newton (T04.05); quadrature (T04.06); Euler and Runge-Kutta (T04.12); Smith normal form (T05.07); fast Fourier transform (T05.10); Monte Carlo (T06.03); finite elements (T09.07); numerical analysis proper (T09.11, T09.12); simplex and interior point (T09.13); algorithms and complexity (T11.06, T11.07); computability (T12.02).

---

## Honest notes on the ledger

- **Not new as ideas.** Mathematicians know these patterns; Polya, Bourbaki, Mac Lane and Gowers's
  Tricki each catalogued some. What is new here is making them the *load-bearing codebook* of a
  whole curriculum: every unit declares which moves it introduces and uses, the builder writes
  only the delta, and a script checks that every move earns its place by recurrence.
- **Not disjoint.** COMPLETE is EXTEND plus GLUE; CHARACTERIZE underlies all of Family A. The
  ledger is tuned for recognition by a working reader, not for logical independence.
- **Tested, not asserted.** See `06-quality/experiments/` for the tagging-agreement test (do two
  independent taggers assign the same move to the same concept?) and the delta-encoding test
  (how much shorter is an exposition that may cite a move?).
