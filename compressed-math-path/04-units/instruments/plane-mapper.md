# Instrument: Plane Mapper (`plane-mapper`)

## Purpose
Applies a map of the plane (or of $\mathbb{C}$) to a grid, a curve or a region and shows input and output side by side.

## What it must do
- choose the map: a $2\times2$ matrix, a complex function, a general smooth map
- choose what is mapped: square grid, polar grid, a circle, a region, a single moving point
- zoom about a linked point, by any factor, on a mapped grid or on the graph of a function of one variable
- show the derivative at a point as the linear map acting on a small square
- domain coloring for complex functions; a path and its image, with winding number

## Rule
Input on the left, output on the right, a dragged point linked between them. No three-dimensional rendering.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (19, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T02.02 | shift and scale acting on the graph of x^2 | the reader applies maps of the plane to a graph and composes them in both orders (P7). |
| T02.05 | multiplication by w | the reader drags $w$ and watches a grid rotate and scale. |
| T02.05 | image of circles under a polynomial | for P8; the reader varies $r$ and watches the winding count jump. |
| T02.07 | 2x2 matrix acting on a grid | the reader enters a matrix, watches a smiley face transform, and finds eigen-directions by dragging a vector until its image is parallel to it. |
| T02.07 | rotate axes of a conic | the level set of a quadratic form with a slider for the angle of the axes. |
| T03.04 | area factor | apply a $2\times2$ matrix to a grid, display the signed area of the image square and the orientation of a marked corner; vary one entry continuously and watch the sign change through zero. |
| T03.07 | circle to ellipse | apply a $2\times2$ matrix to the unit circle, display the ellipse's semi-axes ($\sigma_1,\sigma_2$) and, for symmetric input, the eigenvectors along them. |
| T04.04 | zoom on a graph | the reader magnifies the graphs of $x^2$ at $1$ and $/x/$ at $0$ by factors up to $1000$ and says which becomes straight (P1). |
| T04.04 | zoom on a map | the reader applies $z\mapsto z^2$ and $(x,y)\mapsto(x^2-y^2,2xy+x)$ to grids of shrinking size around chosen points and compares with the Jacobian image. |
| T04.09 | polar coordinates | the image of a small grid square near $(r,\theta)$ is nearly a parallelogram, the image of the whole strip wraps around; reader compares with the squaring map near $0$. |
| T04.10 | polar grid | a small rectangle $dr\times d\theta$ maps to a curved patch of area nearly $r\,dr\,d\theta$; the reader shrinks the rectangle and watches the ratio tend to $r$. |
| T07.01 | conformal or not | grids under $z^2$, $\bar z$, $e^z$, $z/z/$ (P1). |
| T07.01 | Mobius maps on the sphere | choose three points and their images; watch circles go to circles. |
| T07.02 | winding number | draw a loop; the instrument shades each region by $n(\gamma,a)$. |
| T07.04 | argument principle | trace $f(\gamma)$ for $f=z^4-6z+3$ on $/z/=1$ and $/z/=2$, count windings about $0$ (P10). |
| T07.05 | disc automorphisms | $\varphi_a$ on a polar grid, geodesics drawn (P1, P12). |
| T07.06 | partial products | phase portraits of $\pi z\prod_{n\le N}(1-z^2/n^2)$ against $\sin\pi z$ (P1). |
| T08.01 | z^3 and conj(z)^2 on the Riemann sphere | count preimages of a chosen point and read the local orientation. |
| T10.11 | SL2(Z) on the upper half-plane | apply $S$, $T$ and words in them to points and to $F$, for P1. |

## Removal test
Used by 15 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
