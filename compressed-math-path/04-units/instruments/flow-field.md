# Instrument: Flow Field (`flow-field`)

## Purpose
Vector fields and what flows along them: phase portraits, level sets, characteristics.

## What it must do
- enter a planar vector field or a system of two differential equations
- drop a point and watch its trajectory; drop many at once
- overlay level curves of a function, nullclines, the linearization at an equilibrium
- a parameter slider for families, to watch a portrait change

## Rule
Trajectories are computed by a named method with a visible step size, so that numerical error is part of the lesson.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (14, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T04.09 | level sets | contours of $x^2-y^2$ and of $x^3+y^3-3xy$, showing smooth curves at regular values and crossings at critical points. |
| T04.11 | vortex and gradient | the fields $G$ and $F$ of P1 with a draggable loop; the instrument displays the circulation, which stays $0$ for $G$ and jumps between $0$ and $2\pi$ for $F$ as the loop crosses the origin. |
| T04.11 | divergence boxes | a grid of small boxes colored by net outward flux, compared with the computed divergence. |
| T04.12 | trace-determinant plane | the reader drags a point $(\tau,\Delta)$ and watches the planar linear portrait change type across the parabola $\tau^2=4\Delta$ and the axes. |
| T04.12 | pendulum | the phase portrait with energy contours, the separatrix highlighted, and damping switchable. |
| T08.02 | fields on the sphere | draw fields on $S^2$, read zeros and indices, deform a field and watch the index sum stay fixed. |
| T08.02 | torus height function | sublevel sets of the height on an upright torus, cells attached at each critical value. |
| T08.03 | angular form | draw closed loops in the punctured plane and read off $\int\omega/2\pi$ as the loop is deformed. |
| T08.09 | pendulum with transported blob | a disc of initial conditions keeps its area while it shears (P10). |
| T09.06 | characteristics of a scalar conservation law | edit $g$, watch crossings and fans. |
| T09.09 | van der Pol with slider $\mu$ | orbits from inside and outside converge to one cycle. |
| T09.09 | Hopf normal form | the cycle grows like $\sqrt\mu$; flip the cubic sign for the subcritical case. |
| T09.14 | steepest paths | level sets of $\operatorname{Im}\phi$ for a chosen polynomial phase. |
| T09.14 | weakly nonlinear oscillator | van der Pol at $\varepsilon=0.1$ with the slow amplitude curve overlaid. |

## Removal test
Used by 9 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
