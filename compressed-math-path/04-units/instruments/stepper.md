# Instrument: Stepper (`stepper`)

## Purpose
Iterates a rule one step at a time: the reader watches a process, predicts its fate, and then is asked to prove it.

## What it must do
- the rule: a function to iterate, a recurrence, a transition matrix, a numerical scheme, a machine table
- step, run, reset; change the starting value
- views: the list of values, a cobweb diagram, an orbit in the plane, a histogram of visits, a tape
- two runs side by side from nearby starting values

## Rule
The state after each step is shown as numbers as well as a picture. Step size and precision are always visible.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (22, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T01.05 | recursions | the reader iterates Hanoi, Fibonacci and $a_{n+1}=1.05a_n+100$, watching growth and the fixed value of the last. |
| T02.01 | Archimedes doubling | iterates the side recurrence and both half-perimeters, in the naive and the stable forms, for P7. |
| T03.05 | power iteration | iterate $v\mapsto Av/\/Av\/$ for the Fibonacci matrix and for P11, plotting the angle to the dominant eigenvector on a log scale. |
| T04.02 | partial sums and orbits | partial sums for P1 and P9; orbits of the doubling and logistic maps for P11. |
| T04.03 | bisection and contraction | bisection on $x^5-x-1$ and orbits of the contractions in P10. |
| T04.05 | fixed point and Newton | iterate $g(x)$ or the Newton map of a chosen $f$, with columns for $x_n$, the error, and $\log_{10}$ of the error, so linear and quadratic convergence look different. |
| T04.07 | compound interest $(1+x/n)^n$ | iterates for $n=1,2,4,\dots$ approaching $e^x$, with the error plotted against $1/n$. |
| T04.08 | Picard iterates | plots $y_0,y_1,y_2,\dots$ for $y'=x^2+y^2$ converging on a short interval and separating beyond it. |
| T04.12 | Euler and RK on the oscillator | numerical orbits against the true circle, with error plotted against $h$ on log scales. |
| T06.11 | distribution of a chain | iterate $\mu P^n$ for the P5 chain and its periodic variant; watch convergence and oscillation. |
| T08.09 | bead races | descent times along a line, polygons and the cycloid (P1). |
| T09.05 | discrete Dirichlet problem on a grid | Jacobi averaging for P1. |
| T09.15 | monotone iteration | P9's iterates rising to the solution. |
| T09.15 | Kaplan ODE | $a'=a^2-a$ from several $a_0$; the threshold of P12. |
| T09.10 | logistic bifurcation diagram | the reader sweeps $r$ and locates the doublings. |
| T09.10 | cobweb | iterate $f_r$ graphically near the 2-cycle. |
| T09.12 | stability regions | plot $/R(z)/\le1$ for a chosen method, drop eigenvalues $h\lambda$ onto it. |
| T09.13 | descent on a quadratic | gradient descent, exact line search and Newton on $\tfrac12(x^2+\kappa y^2)$ for adjustable $\kappa$. |
| T11.01 | coefficients of a rational series | watch $a_{n+1}/a_n$ approach the reciprocal of the smallest pole. |
| T11.06 | algorithm trace | merge sort, heap Dijkstra, union-find, with the invariant shown each step. |
| T11.07 | Turing machine | run a palindrome machine on one and two tapes and compare step counts. |
| T12.02 | Turing machine | run small machines, including a 2-state busy beaver and a machine that searches for a counterexample to a statement; watch which ones halt. |

## Removal test
Used by 20 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
