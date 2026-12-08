# Instrument: Sampler (`sampler`)

## Purpose
Random experiments run many times, so that the reader sees a law before proving it.

## What it must do
- choose the experiment: coin flips, dice, a random walk, a Markov chain, a random graph, a random matrix, a Monte Carlo estimate
- number of trials and a seed
- views: one outcome in detail, a histogram, a running average, a path
- overlay a predicted curve after the reader has guessed its shape

## Rule
The seed is shown and can be fixed, so every picture in the text can be reproduced. Sample size is always visible.

## Build notes
One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. A preset is a named set of parameters; the text of a unit links to a preset, and the reader may change every parameter afterwards. Each preset opens with a question for the reader to answer before touching anything.

## Presets (21, collected from the unit specs)

| Unit | Preset | What the reader does with it |
|---|---|---|
| T01.11 | Monty Hall | repeated games with both host rules, running frequencies. |
| T01.11 | coin flips: frequency of heads | running frequency with the Chebyshev band $\pm\varepsilon$ overlaid, for P7. |
| T01.11 | gambler's ruin | paths of the walk from 3 to absorption at 0 or 10, with the empirical probability of ruin. |
| T04.08 | Bernstein | histogram of $S_n/n$ for bias $x$, with $f$ evaluated at the samples; watch the average converge to $f(x)$ as $n$ grows. |
| T05.11 | random transpositions on S_n | the reader shuffles decks of 3 to 10 cards and watches the distance to uniform drop sharply near $\frac12n\log n$ steps. |
| T06.01 | coin flips as a point of [0,1] | the reader tosses, watches the dyadic interval shrink to a point, and tracks the running proportion of heads. |
| T06.03 | running averages | the reader compares running means of fair coins, of exponentials and of Cauchy draws, and sees the strong law hold twice and fail once. |
| T06.03 | Monte Carlo in dimension d | error against $N$ on log-log axes for $d=1,5,10$. |
| T06.09 | sums of IID variables | choose the step law and the scaling; histograms with the normal density overlaid. |
| T06.10 | martingale paths | Polya urn fractions, the product martingale of P9 and the doubling gambler; the reader sees convergence, collapse to zero, and a sure win bought with unbounded credit. |
| T06.11 | walks in dimension d | return frequencies for P1; and "Metropolis" for P9. |
| T06.12 | rescaled walks and Brownian paths | zoom in on a path and see the same roughness; quadratic variation sums converging to $t$ while total variation sums blow up. |
| T06.13 | estimators compared | histograms of competing estimators of $\theta$ from repeated samples (P1), and coverage of Wald intervals (P12). |
| T06.14 | power and $p$-values | $p$-values under null and alternative; preset "bootstrap": histograms for P12. |
| T09.04 | measuring energy | the reader samples outcomes $n+\frac12$ with probabilities $/\langle\psi,\psi_n\rangle/^2$ and compares the sample mean with $\langle H\psi,\psi\rangle$. |
| T09.05 | Brownian exit from an annulus | empirical frequencies against P10's formula. |
| T10.07 | Cramer primes | random sets with density $1/\log n$, their counting functions and twin counts against the true primes. |
| T11.03 | random 2-colorings of $K_n$ | count monochromatic triangles for $n=5,6$; a check on P5 and a preview of T11.04. |
| T11.04 | random graph $G(n,p)$ | sweep $p$ through $\log n/n$ for $n=500$ and watch isolated vertices and connectivity disappear and appear together; sweep $p=c/n$ for the giant component. |
| T11.06 | randomized algorithms | quicksort comparison counts for $n=1000$ against the formula; Karger's success rate on $C_8$ against $1/28$. |
| T11.08 | binary symmetric channel | random linear codes at rates above and below capacity; empirical block error as $n$ grows. |

## Removal test
Used by 18 units. Without it each of those units needs its own one-off simulation, which costs more to build and gives the reader a new interface to learn each time.
