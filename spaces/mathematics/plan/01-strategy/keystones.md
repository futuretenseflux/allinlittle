# Keystones and the Kernel Ledger

Two devices for making one piece of understanding do the work of many.

## 1. Keystones: one theorem, many proofs

Twelve results that the path proves again and again, each time with the tools of a different
Book. A return costs little, since the statement is already an old friend. It gives spaced
retrieval for free, and it shows the reader what each new theory *knows*. This is Invention 4 in
`strategy.md`.

**How builders use this.** When a spec lists a keystone, the builder recalls the earlier proofs
in two or three sentences, gives the new proof, and ends with one sentence on what the new proof
saw that the old ones did not.

| Slug | Keystone | Returns (unit: method) |
|---|---|---|
| `pythagoras` | Pythagoras' theorem | T02.01 rearrangement; T02.03 dot product; T03.06 orthogonality in any inner product space; T06.05 Parseval as Pythagoras in infinitely many dimensions |
| `fta` | Fundamental theorem of algebra | T02.05 statement and winding picture; T04.03 minimum modulus by compactness; T05.09 Galois theory plus Sylow; T07.02 Liouville; T07.03 degree of a loop |
| `two-squares` | Which primes are sums of two squares | T01.07 pattern found by experiment; T05.05 Gaussian integers; T10.01 Minkowski's lattice-point theorem; T10.11 counted exactly by theta functions |
| `basel` | $\sum 1/n^2=\pi^2/6$ | T04.02 posed; T04.07 Euler's product heuristic; T04.10 double integral; T06.06 Parseval; T07.04 residues; T10.07 as a zeta value |
| `euler-char` | $V-E+F$ and the Euler characteristic | T02.06 polyhedra; T07.07 surfaces; T07.10 alternating sum of Betti numbers; T08.02 zeros of vector fields; T08.07 total curvature; T08.08 Euler class from the curvature of a connection; T11.02 planar graphs |
| `primes-infinite` | There are infinitely many primes | T01.04 Euclid; T10.07 Euler's divergent sum, then Dirichlet and the prime number theorem |
| `irrational` | $\sqrt2$ is irrational | T01.08 descent; T05.06 degree of a field extension; T10.01 continued fractions |
| `brouwer` | Brouwer's fixed point theorem | T07.03 the disc, by the fundamental group; T07.10 all dimensions, by homology; T08.01 by smooth degree |
| `gaussian` | The Gaussian integral and Stirling's formula | T04.10 polar coordinates; T06.07 the Gaussian is its own Fourier transform; T06.09 central limit theorem; T09.14 Laplace's method |
| `reciprocity` | Quadratic reciprocity | T10.01 Gauss sums; T10.02 product formula for Hilbert symbols; T10.05 decomposition of primes in cyclotomic fields |
| `cayley` | There are $n^{n-2}$ labeled trees | T11.01 exponential formula and Lagrange inversion; T11.02 Prufer codes and the matrix-tree theorem |
| `heat` | Solving the heat equation | T06.06 Fourier series; T06.07 Fourier transform; T06.12 Brownian motion; T09.05 maximum principle and kernel; T09.12 by computation |
| `isoperimetric` | The isoperimetric inequality | T06.06 Fourier series; T08.09 calculus of variations (Dido's problem); T11.05 Brunn-Minkowski |

(Thirteen rows: `irrational` is a small keystone kept because it starts so early.)

## 2. The Kernel Ledger: every proof stored as one sentence

A working mathematician does not remember proofs; they remember the one idea from which the
proof can be regrown. The path makes this explicit.

- Every theorem taught at L3 has a **kernel**: a sentence of at most 25 words naming the one
  idea, usually a move plus one trick. Example: *Heine-Borel: bisect the interval; a bad cover
  would have to be bad on ever smaller halves, which shrink to a point with a good neighborhood.*
- Unit specs give the kernel for each L3 theorem in the Beats section and again under
  "Leaves the reader with".
- Builders present the proof as the growth of its kernel: the kernel first, as a plan; then the
  routine steps; then the kernel restated.
- "Connect" problems in later units ask the reader to regrow an earlier proof from its kernel.
- `tools/ledger.py` collects all kernels into one file, the reader's portable memory of the trunk.
