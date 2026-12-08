# Instrument: Curve Plotter (`curve-plotter`)

## Purpose
Algebraic curves over the real numbers and over finite fields.

## What it must do
- enter a polynomial in two variables; plot its real points; list its points over $\mathbb{F}_p$
- tangent line at a point; singular points; the intersection of two curves with multiplicities
- the chord-and-tangent law on a cubic
- the projective view (points at infinity) and the blow-up of a point

## Rule
Real pictures are labeled as pictures of the real points only. Counts over finite fields are exact.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (11, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T02.02 | y^2 = x^3 - x and the node | both curves with movable lines through a chosen point, showing where the parametrization works (P10). |
| T07.06 | Weierstrass cubic | the real points of $y^2=4x^3-g_2x-g_3$ for a rectangular lattice, with $(\wp(t),\wp'(t))$ traced as $t$ runs along a real period. |
| T10.03 | real points of V(I) | real pictures of $V(xy)$, $V(x^2-yz,xz-x)$ (projected) and the node and cusp. |
| T10.04 | node and cusp with tangent cones | real pictures with tangent cones drawn at the origin, zoomed until the node's two branches separate and the cusp's do not. |
| T10.05 | y^2 = x^3 - x over the x-line | the two sheets and the four branch points, three finite and one at infinity. |
| T10.08 | conic and moving line | the two intersection points merging at tangency and turning complex, with the count shown. |
| T10.08 | blow-up charts | $y^2=x^3$, $x^4$, $x^5$ and their strict transforms in the chart $y=xt$. |
| T10.08 | cubics over F_p | points of $y^2=x^3-x$ and of the node and cusp modulo small primes, with counts. |
| T10.10 | group law on y^2 = x^3 - n^2 x | add and double points over $\mathbb{R}$ and $\mathbb{Q}$, with the corresponding triangle displayed. |
| T10.10 | points mod p | the points of $E(\mathbb{F}_p)$ as a scatter, the count against $p+1\pm2\sqrt p$ for $p<500$. |
| T10.12 | reductions mod p | $y^2=x^3-x$ over $\mathbb{F}_p$ for $p\le13$, showing the singular point at $p=2$. |

## Removal test
Used by 8 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
