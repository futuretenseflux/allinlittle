# Instrument: Mode Bench (`mode-bench`)

## Purpose
Takes a function, a vector or a shape apart into independent modes and puts it back together.

## What it must do
- choose the object: a periodic function, a vector, a string or membrane shape, a signal on a graph
- choose the modes: Fourier exponentials, eigenvectors of a matrix, normal modes of a shape
- show the coefficients; switch modes on and off; play the partial sum
- evolve in time: each mode decays or oscillates at its own rate

## Rule
Coefficients are shown as numbers. The reader can always see the difference between the object and its partial reconstruction.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (17, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T05.10 | DFT on Z/n | the reader decomposes a signal on 8 points into characters and resynthesizes it; convolution becomes pointwise product on the spectrum. |
| T06.05 | Haar and Legendre expansions of |x| | the reader adds modes one at a time, watches the $L^2$ error fall, and tallies Bessel's sum against $\/f\/^2$. |
| T06.06 | partial sums versus Fejér means | square wave and triangle wave, $N$ adjustable; the reader watches the Gibbs overshoot persist and the Fejér means stay within the range of $f$. |
| T06.06 | heat on a ring | initial data drawn by the reader, modes decaying at rates $4\pi^2n^2$. |
| T06.07 | from series to transform | the period $L$ slider of P1, coefficients drawn at spacing $1/L$ converging to $\operatorname{sinc}$. |
| T08.08 | 1-forms on the torus | decompose a 1-form into harmonic, exact and coexact Fourier modes (P9). |
| T09.01 | Dirichlet kernel and partial sums at 0 | the reader plots $/D_N/$, watches $\/D_N\/_1$ grow like $\log N$. |
| T09.02 | oscillation against a test function | the reader multiplies $\sin(2\pi nx)$ by a chosen $g$ and watches the integral fall to $0$ as $n$ grows while the $L^2$ norm stays fixed. |
| T09.03 | Sturm-Liouville modes | modes of the Robin rod and a variable-density string, their interlacing zeros, and the resynthesis of $u(x,0)=x$. |
| T09.04 | Hermite functions | the reader synthesizes a state from $\psi_0,\dots,\psi_{10}$ and watches $e^{-itH}$ act on it, with coherent states moving like the classical oscillator. |
| T09.05 | heat on an interval and a disc | modes decaying at rates $\lambda_k$; corners vanish. |
| T09.06 | plucked string | d'Alembert's two traveling halves against the sum of modes. |
| T09.07 | drum of any shape | computed Dirichlet modes of an L-shaped and a disc-shaped drum. |
| T09.08 | regularity from decay | Fourier coefficients of $f$ and of the solution of $-u''+u=f$ on the circle; decay two powers faster is the gain of two derivatives. |
| T09.15 | Galerkin for heat | $N$-mode truncations and their energies, for P1. |
| T09.16 | interpolation and aliasing | choose nodes, see the interpolant and its Lebesgue function; on the circle, see a high mode fold onto a low one. |
| T09.12 | heat schemes by modes | amplification of each Fourier mode under FTCS, BTCS and Crank-Nicolson as $r$ crosses $\tfrac12$. |

## Removal test
Used by 16 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
