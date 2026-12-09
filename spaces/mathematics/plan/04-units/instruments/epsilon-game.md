# Instrument: Epsilon Game (`epsilon-game`)

## Purpose
The definition of a limit as a game against an adversary who names a tolerance; the reader must answer with a stage or a distance that works.

## What it must do
- choose the statement being played: convergence of a sequence, continuity at a point, uniform continuity, uniform convergence
- the adversary sets the tolerance; the reader sets the response
- the tool checks the response on the whole relevant range and shows a failing point if there is one
- swap roles: the reader plays the adversary against a false claim

## Rule
The quantifier order of the statement is displayed and the game follows it exactly. Winning the game is not a proof; the text says so each time.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (7, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T04.01 | sequence limit in Q | the reader names $\varepsilon$, the game shows the tail of the Babylonian sequence and the reader must produce $N$; then the same game asks for a rational limit and the reader cannot win. |
| T04.02 | sequence limit in a metric space | the reader chooses the distance ($/\cdot/$, $/\cdot/_2$) and plays for $2^n\to0$, which can be won in one distance and not the other. |
| T04.03 | uniform continuity | the reader names $\delta$ for $\varepsilon$ and a point; for $1/x$ on $(0,1]$ the adversary wins by moving toward $0$. |
| T04.06 | uniform approximation by step functions | the adversary names $\varepsilon$; the reader places steps until the step function lies within $\varepsilon$ of $x^2$, then tries and fails for $\mathbf 1_{\mathbb{Q}}$. |
| T04.07 | uniform convergence of geometric partial sums | the adversary names a tolerance; the reader must choose one $N$ for all $x$ in $[-r,r]$, and sees that no $N$ works on $(-1,1)$. |
| T04.08 | uniform band | the reader draws a band of width $\varepsilon$ around a limit function and must find $N$ after which every $f_n$ lies inside; play $x^n$ on $[0,1]$ and on $[0,\tfrac12]$. |
| T06.02 | Egorov | the adversary names $\varepsilon$ and a tolerance; the reader removes a set of measure below $\varepsilon$ on which $x^n$, then the typewriter sequence, converges uniformly, and sees why the second cannot be beaten. |

## Removal test
Used by 7 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
