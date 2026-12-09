# The Rosetta Stones

Fourteen dictionaries between pairs (or triples) of theories that share a skeleton. The path
teaches one side in full and the other largely **by reading the dictionary** (the move TRANSFER).
Each dictionary also records where it breaks, because the breaks are where the second theory has
content of its own. This is Invention 3 in `strategy.md`.

**How builders use this file.** When a spec marks a beat `[TRANSFER:Rn]`, the builder sets the
two columns side by side in the text, lets the reader predict the right-hand entries before
revealing them, and spends words only where the dictionary breaks.

| ID | Left (taught in full) | Right (taught by transfer) | Sample entries | Where it breaks | Units |
|---|---|---|---|---|---|
| R1 | Integers $\mathbb{Z}$ | Polynomials $k[x]$ | prime / irreducible; size / degree; division with remainder; Euclid; unique factorization; CRT / interpolation | polynomials have derivatives and no carrying; $\mathbb{Z}$ has no "ground field" | T01.09, T05.05, T05.07, T07.11, T12.05 |
| R2 | Finite-dimensional linear algebra | Hilbert and Banach spaces, operators | basis / orthonormal basis; matrix / operator; eigenvalue / spectrum; transpose / adjoint; rank-nullity / Fredholm index | unit ball not compact; not every operator bounded; spectrum can be continuous | T06.05, T09.01, T09.03, T09.04, T12.05 |
| R3 | Discrete | Continuous | sum / integral; difference / derivative; recurrence / differential equation; generating function / transform; Markov chain / diffusion; graph Laplacian / Laplacian | regularity questions appear only on the continuous side | T04.12, T06.11, T06.12, T09.05, T09.12, T09.14, T11.01, T12.05 |
| R4 | Measure theory | Probability | measurable function / random variable; integral / expectation; almost everywhere / almost surely; product measure / independence; push-forward / distribution; Radon-Nikodym / conditional expectation | probability adds independence, conditioning and time; these have no natural measure-theoretic motive | T06.01, T06.02, T06.03, T06.05, T06.10, T12.05 |
| R5 | Galois theory of fields | Covering spaces | extension / covering; Galois group / deck group; intermediate field / intermediate covering; separable closure / universal cover; normal / regular | arrows reverse in one and not the other; topology has base points and paths | T05.08, T07.03, T07.08, T10.09, T12.05 |
| R6 | Commutative rings | Geometric spaces | ring / functions on a space; maximal ideal / point; prime ideal / irreducible subvariety; localization / shrinking to a neighborhood; module / family of vector spaces; quotient ring / closed subspace | nilpotents and non-closed points have no classical picture | T10.03, T10.04, T10.12, T12.05 |
| R7 | Characters of $\mathbb{Z}/n$ | Fourier series, Fourier transform, characters of nonabelian groups | character / $e^{inx}$ / $e^{i\xi x}$ / irreducible character; orthogonality / Parseval / Plancherel / Schur orthogonality; convolution becomes product | convergence on the analytic side; irreducibles of dimension above 1 on the nonabelian side | T05.10, T06.06, T06.07, T08.04, T12.05 |
| R8 | Lie groups | Lie algebras | subgroup / subalgebra; homomorphism / homomorphism; commutator / bracket; one-parameter subgroup / element; representation / representation | global topology (coverings, components) is invisible to the algebra | T08.04, T08.05, T12.05 |
| R9 | Real numbers | $p$-adic numbers | completion at infinity / at $p$; Newton / Hensel; absolute value / $p$-adic absolute value; interval / coset of $p^n\mathbb{Z}_p$ | strong triangle inequality; totally disconnected; no order | T04.02, T10.02, T10.06, T12.05 |
| R10 | Number fields | Function fields of curves, and Riemann surfaces | prime / point; ring of integers / coordinate ring; ramification / branching; class group / divisor classes; zeta of a field / zeta of a curve; units / nonvanishing functions | number fields have archimedean places and no base field; the Riemann hypothesis is proved only on the right | T10.05, T10.06, T10.09, T10.10, T10.11, T12.05 |
| R11 | Random processes | Partial differential equations | random walk / discrete Laplacian; Brownian motion / heat equation; exit distribution / harmonic measure; expected payoff / solution of Dirichlet problem; generator / elliptic operator | PDE has regularity theory; probability has path properties | T06.11, T06.12, T09.05, T12.05 |
| R12 | Classical mechanics | Quantum mechanics | phase-space function / self-adjoint operator; Poisson bracket / commutator; point / state vector; Hamiltonian flow / unitary group | operators do not commute; measurement is new | T08.09, T09.04, T12.05 |
| R13 | Logic | Geometry and algebra | definable set / constructible set; quantifier elimination / Chevalley, Tarski-Seidenberg; complete theory / "all models look alike"; proof / program | most theories have no quantifier elimination | T12.01, T12.04, T12.05 |
| R14 | Homology by triangles | Singular, cellular, de Rham, Cech and sheaf cohomology | chain / singular chain / cell / form / cochain on a cover; boundary / $d$; cycle mod boundary / closed mod exact | each version sees extra structure (smooth, analytic, arithmetic) the others do not | T07.09, T07.10, T08.03, T10.12, T12.05 |

## Rule of economy

A dictionary earns its place if the validator finds it cited by at least two units, and if the
right-hand theory is taught in materially fewer words than a from-scratch treatment would need
(checked in the delta-encoding experiment, `06-quality/experiments/`).
