# Bridge B2. From calculus and matrix algebra

**Entry E2.** For a reader who uses calculus, differential equations and matrices fluently, as
a scientist or engineer does, and has written few proofs. About 14 reader-hours, of which the
first 10 are Bridge B1. Reader's state: as for B1, plus the *computational* content of
T03.01, T03.04, T03.05, T04.04 to T04.07 and T04.10 to T04.12, each confirmed by its gate and
its scales.

## Purpose
This reader can compute almost everything in Books 3 and 4 and can prove almost none of it.
The bridge shows what the computations were approximations to, names the four moves that
Books 3 and 4 add, and tells the reader exactly which units carry ideas they have not met.

## What the bridge teaches (after all of B1)

1. **Three definitions in lasting form.** The derivative as the best linear approximation
   (the gradient and Jacobian the reader knows are its matrix); the integral as a positive
   linear functional extended from step functions; a vector as an element of a vector space
   (functions and polynomials are vectors). For each, one computation the reader already does
   is re-read in the new form.
2. **Four moves, by comparison.** COMPLETE (decimals that never end; a Taylor series as a limit
   of polynomials), LINEARIZE (tangent-line approximation; the Jacobian in a change of
   variables; small-angle pendulum), COMPACTIFY (a continuous function on a closed interval has
   a maximum; why the interval must be closed), OBSTRUCT (a linear system with no solution or
   many: the kernel and the rank measure the failure).
3. **What calculus courses leave out.** A map of Books 3 and 4 in three columns: units the
   reader may gate past (T03.01, T03.04, T03.05 in part, T04.04 to T04.07, T04.10 to T04.12);
   units that are new (T03.02, T03.03, T03.06, T03.07 in part, T04.01 to T04.03, T04.08,
   T04.09); and, for the first column, the single idea in each that the reader probably lacks
   (for example in T04.06: why the integral exists at all).
4. **The cast of Books 3 and 4**: $2\times2$ matrices as characters, the torus and sphere as
   level sets, function spaces, the Gaussian, the oscillator, the monsters.
5. **Why rigor now.** Three statements the reader believes that are false without hypotheses:
   a limit of continuous functions is continuous; the integral of a limit is the limit of the
   integrals; mixed partial derivatives are equal. Each fails on a named monster.

## Problems (6, in addition to B1's)
- **P1** [discover] Find a sequence of continuous functions on $[0,1]$ whose pointwise limit is not continuous. What went wrong with the "obvious" proof?
- **P2** [forge] Show that the Jacobian matrix is the matrix of the best linear approximation, for $f(x,y)=(x^2-y^2,\,2xy)$ at a point of your choice, by estimating the error.
- **P3** [connect] Recast "solutions of $y''+y=0$ form a two-dimensional space" in the language of T03.02: what are the vectors, a basis, the linear map whose kernel this is?
- **P4** [probe] A function with all partial derivatives at a point that is not differentiable there.
- **P5** [wield] Use a linearization to estimate $\sqrt{4.1}\cdot\sqrt[3]{7.9}$ and bound the error.
- **P6** [explain] In one paragraph: what does "the real numbers are complete" let you do that the rationals do not?

## Then read
The six units listed in B1. Then, taking each gate first: T01.04 to T01.06 (proof); T03.02,
T03.03, T03.06, T03.07; T04.01 to T04.03, T04.08, T04.09. Then begin Book 5.

## Removal test
Without the bridge an E2 reader must choose between rereading two Books of computations they
know and entering Book 5 without the ideas of completeness, compactness and linearization on
which Books 6 to 9 rest.
