# The Cast

A novel has characters who return and develop. This one has thirty-two: mathematical objects
that the reader meets early, in concrete form, and meets again whenever a new idea needs an
example. Each return costs little, because the character is already known, and each return
deepens the character. This is Invention 2 in `strategy.md`.

**How builders use this file.** A unit spec lists its cast members. The builder reaches for
those objects first when an example is needed, recalls in a phrase what the reader already knows
about them, and adds the new trait. Introduce an outside example only when no cast member will do.

Slugs (in `code font`) are the identifiers used in unit specs. "Debut" is the first trunk unit.
"Arc" lists what the reader learns about the character over time.

## Numbers and algebra

| Slug | Character | Debut | Arc |
|---|---|---|---|
| `integers` | $\mathbb{Z}$, its primes, and $\mathbb{Z}/n$ | T01.04 | unique factorization; clock arithmetic and CRT; cyclic groups; the model principal ideal domain; $\operatorname{Spec}\mathbb{Z}$ as a curve; a decidable/undecidable theory |
| `polynomials` | $k[x]$, the other integers | T01.09 | Euclid again; interpolation as CRT; vector space; $k[x]$-modules are operators; the affine line; codes |
| `gaussian` | $\mathbb{Z}[i]$ and its foil $\mathbb{Z}[\sqrt{-5}]$ | T05.04 | sums of two squares; a lattice in the plane; unique factorization kept and lost; ideals; class group; splitting of primes |
| `padics` | $\mathbb{Q}_p$, $\mathbb{Z}_p$ | T04.02 | a strange distance on $\mathbb{Z}$; $1+2+4+\dots=-1$; completion; Hensel as Newton; a Cantor set; local-global |
| `finite-fields` | $\mathbb{F}_p$, $\mathbb{F}_4$, $\mathbb{F}_8$, $\mathbb{F}_9$ | T01.07 | fields where arithmetic is finite; Frobenius; cyclic unit group; classification by size; codes; point counts on curves |
| `small-groups` | $S_3$, $S_4$, $S_5$, $A_5$, $D_4$, $Q_8$ | T02.06 | symmetries of triangle, cube, icosahedron; conjugacy classes; Sylow; Galois groups; character tables; $D_4$ versus $Q_8$ |
| `matrices-2x2` | the Fibonacci matrix, rotation, shear, nilpotent; $SL_2(\mathbb{Z})$, $SL_2(\mathbb{R})$, $SO(3)$, $SU(2)$ | T02.07 | linear maps of the plane; eigen-directions; Jordan form; Mobius maps; Lie groups; double cover; modular group |
| `roots-of-unity` | $e^{2\pi i k/n}$ | T02.05 | regular polygons; cyclic groups; characters; cyclotomic fields; Gauss sums; discrete Fourier transform |
| `zeta` | $\sum 1/n^s$ and the Basel sum | T04.02 | divergence at 1; $\pi^2/6$; Euler product; continuation; primes; zeta of a curve over a finite field |
| `fibonacci-catalan` | Fibonacci numbers, Catalan numbers, binomial coefficients, partitions | T01.05 | recursion; eigenvalues; generating functions; bijections; asymptotics |

## Shapes

| Slug | Character | Debut | Arc |
|---|---|---|---|
| `circle` | $S^1=\mathbb{R}/\mathbb{Z}=U(1)$ | T02.04 | angles; unit complex numbers; a quotient; a group; home of Fourier series; $\pi_1=\mathbb{Z}$; covered by the line; a Lie group; rotations as dynamics |
| `sphere` | $S^2=\mathbb{CP}^1$ | T02.08 | angle excess; Riemann sphere; simply connected; no nonvanishing vector field; constant curvature $+1$; $SO(3)$ acts |
| `torus` | $T^2=\mathbb{R}^2/\mathbb{Z}^2=\mathbb{C}/\Lambda$ | T04.09 | a level set; a quotient; $\pi_1=\mathbb{Z}^2$; flat metric; double Fourier series; elliptic curve; lattice |
| `projective-plane` | $\mathbb{RP}^2$, the Fano plane, $\mathbb{CP}^2$, and the Mobius band | T02.08 | points at infinity; duality; a finite geometry; non-orientable; gluing; Bezout's home; a nontrivial line bundle |
| `hyperbolic-plane` | the disc and the upper half-plane | T02.08 | a geometry where parallels fail; Mobius maps as isometries; curvature $-1$; modular tessellation; universal cover of most surfaces |
| `three-sphere` | $S^3$, quaternions, the Hopf fibration | T07.08 | unit quaternions; $SU(2)$; double cover of $SO(3)$; circles over a sphere; $\pi_3(S^2)$ |
| `figure-eight` | wedge of two circles, the free group $F_2$, the trefoil knot | T05.03 | free group; fundamental group; coverings are trees; knot group; Banach-Tarski |
| `cantor-set` | the Cantor set and coin-flip space $\{0,1\}^{\mathbb{N}}$ | T04.03 | closed, uncountable, length zero; coin flips; $\mathbb{Z}_2$; symbolic dynamics; Hausdorff dimension |
| `cubics` | $y^2=x^3-x$, the node $y^2=x^2(x+1)$, the cusp $y^2=x^3$ | T02.02 | graphs; singular points; parametrization; group law; torus; points modulo $p$; blow-up |
| `solids` | the five Platonic solids | T02.06 | Euler's formula; rotation groups; finite subgroups of $SO(3)$; the ADE pattern |
| `graphs` | $K_5$, $K_{3,3}$, the Petersen graph, cycles, the hypercube $Q_n$ | T01.06 | counting; planarity; coloring; spectra; $\mathbb{F}_2^n$ and codes; random walks |

## Analysis and chance

| Slug | Character | Debut | Arc |
|---|---|---|---|
| `exponential` | $e^x$, $e^{i\theta}$, $e^{tA}$ | T01.08 | growth; the function that is its own derivative; Euler's formula; a homomorphism; matrix exponential; covering map; exponential map of a Lie group |
| `gaussian-bell` | $e^{-x^2}$ | T04.10 | its integral; its own Fourier transform; heat kernel; central limit theorem; ground state |
| `geometric-series` | $1+x+x^2+\dots$ | T01.05 | finite sum; convergence; prototype power series; $p$-adic convergence; Neumann series; generating function |
| `harmonic-log` | harmonic series, $\log$, $n!$, $\Gamma$ | T04.02 | divergence; integral comparison; Stirling; Gamma function; $\sum 1/p$ |
| `delta-and-bump` | $|x|$, the step, the bump function, the Dirac delta | T04.04 | where smoothness fails; smooth but not analytic; approximate identities; distributions; fundamental solutions |
| `monsters` | $\mathbf 1_{\mathbb{Q}}$, $x^n$ on $[0,1]$, moving bumps, $x^2\sin(1/x)$, a nowhere-differentiable function | T04.03 | each kills one false belief; pointwise versus uniform; the three ways weak limits fail |
| `random-walk` | coin flips and the simple random walk | T01.11 | binomial; law of large numbers; gambler's ruin; recurrence; martingale; Brownian motion; harmonic functions |
| `string-drum-rod` | vibrating string, drum, heat in a rod, Laplace on the disc | T04.11 | modeling; Fourier's method; eigenfunctions; maximum principle; weak solutions; numerics |
| `oscillator` | pendulum and harmonic oscillator | T04.12 | phase plane; energy; linearization; Hamiltonian; elliptic functions; Hermite functions and the quantum oscillator |
| `maps-of-circle` | doubling map, rotation, logistic map, cat map | T04.02 | iteration; equidistribution; chaos; symbolic coding; ergodicity; entropy |
| `function-spaces` | $\ell^2$, $L^2[0,1]$, $C[0,1]$; shift, $d/dx$, multiplication and Volterra operators | T03.02 | functions as points; completeness; orthonormal bases; what breaks in infinite dimensions; spectra |

## Logic and computation

| Slug | Character | Debut | Arc |
|---|---|---|---|
| `machines` | the natural numbers under Peano's axioms, the Turing machine, the halting set, SAT | T01.10 | counting infinity; diagonal argument; universal machine; undecidability; incompleteness; NP-completeness |

## Rule of economy

A character earns its place by returning. The validator (`tools/validate.py`) reports how many
units and how many Books each cast member appears in; any member appearing in fewer than four
units or two Books is cut or merged at the next revision.
