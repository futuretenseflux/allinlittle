# Instrument: Surface Workshop (`surface-workshop`)

## Purpose
Surfaces built by gluing, with loops, lifts and curvature drawn on them.

## What it must do
- glue the edges of a polygon by a word and see the surface; triangulate and count $V-E+F$
- draw a loop; deform it; lift it to a covering
- three model geometries: sphere, plane, hyperbolic disc, with geodesics and triangles and their angle sums
- carry a vector round a loop by parallel transport and read off the turning

## Rule
The same surface can be shown as a polygon with identifications and as a shape in space; a point dragged in one view moves in the other.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (14, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T02.08 | hyperbolic disc: lines, parallels and triangles | the reader draws hyperbolic lines through a point missing a given line, and drags triangle vertices toward the boundary watching the angle sum fall toward 0. |
| T02.08 | spherical triangles | the reader measures angle excess against area. |
| T07.03 | lifts through exp and z^n | draw loops, watch lifts (P1, P11). |
| T07.03 | covers of the figure-eight | build labeled graphs and read off monodromy (P7, P9). |
| T07.07 | word to surface | the reader types a polygon word, watches the edges glue, and reads off vertex classes and orientability. |
| T07.08 | covers of the figure-eight | the reader assigns permutations to $a$ and $b$ and sees the covering graph and its loops. |
| T07.09 | triangulated torus: cycles and boundaries | the reader paints edges, sees whether the chain is a cycle and whether it bounds. |
| T08.01 | atlas of the torus | assign charts to patches of $T^2$ and inspect transition maps. |
| T08.06 | parallel transport around a latitude | the reader moves the latitude and reads the rotation angle against cap area (P5). |
| T08.06 | geodesics on the torus | flat against revolution; Clairaut's turning parallels. |
| T08.07 | holonomy per area | geodesic triangles on sphere, plane and hyperbolic plane; rotation angle plotted against area (P7). |
| T08.07 | Gauss map | a patch and its image on $S^2$, with signed area ratio (P2). |
| T08.08 | Mobius band versus cylinder | carry a fiber vector once around the core circle (P1). |
| T10.09 | hyperelliptic gluing | spheres slit along $g+1$ arcs glued into a surface of genus $g$, with $\chi$ counted. |

## Removal test
Used by 10 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
