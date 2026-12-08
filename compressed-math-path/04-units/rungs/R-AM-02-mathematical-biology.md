---
id: R-AM-02
title: 'Mathematical biology'
kind: field
hours: 22
requires: [S23, S27, T09.09, T06.12]
destinations: [D-AM]
moves_used: [LINEARIZE, RANDOMIZE, DEFORM, APPROXIMATE, OBSTRUCT]
cast: [oscillator, random-walk, exponential]
sources: ['Murray, Mathematical Biology I and II, 3rd ed., Springer, 2002 and 2003', 'Keener and Sneyd, Mathematical Physiology, 2nd ed., Springer, 2009', 'Diekmann, Heesterbeek and Britton, Mathematical Tools for Understanding Infectious Disease Dynamics, Princeton University Press, 2013', 'Brauer, Castillo-Chavez and Feng, Mathematical Models in Epidemiology, Springer, 2019', 'Britton, Ball and Trapman, A mathematical model reveals the influence of population heterogeneity on herd immunity to SARS-CoV-2, Science 369 (2020), doi:10.1126/science.abc6810']
---
# R-AM-02 Mathematical biology

## Purpose
The reader can build, analyze and calibrate mathematical models of populations, infections, cells and tissues: deterministic and stochastic, in time and in space. They can read papers on epidemic modeling, excitable systems, pattern formation and model identification. The rung is the biological branch of applied mathematics.

## Reader arrives knowing
- Reaction-diffusion equations, traveling waves and the maximum principle (S23).
- Stochastic differential equations, Markov processes and generators (S27).
- Phase portraits, linearization, bifurcations and Lyapunov functions (T09.09).
- Gaussian processes and conditional expectation (T06.12).

## Narrative arc
- Hook: A single infected person at the start of an epidemic either infects many others and starts a wave, or fizzles out. The same number, the basic reproduction number, decides both the deterministic growth and the chance of a major outbreak.
- Stakes: Biological models are never exact. The skill is to know which qualitative conclusions survive the unknown details.
- Turn: Move between three views of one process: ODE for large populations, branching process for small ones, PDE when space matters. They are tied together by the same threshold.
- Payoff: The reader derives the final-size relation of an epidemic, the Turing instability for pattern formation, the speed of a Fisher-KPP front, and finds what data can and cannot identify.
- Cliffhanger: Heterogeneity changes everything. Herd immunity thresholds fall when the susceptible are more connected, and the earlier models were not wrong, only too homogeneous.

## Beats
1. [MOVE:LINEARIZE] Population dynamics: logistic growth, Lotka-Volterra predation and competition; equilibria, stability by the Jacobian, first integrals, structural instability (L3).
2. [NEW] Compartmental epidemic models: SIR, $R_0$ as the spectral radius of the next-generation operator, the final-size relation $s_\infty=s_0e^{-R_0(1-s_\infty)}$ (with $s_0=1$ in the limit of a small seed), vaccination and herd immunity (L3); heterogeneity and the effect of contact structure (L2).
3. [MOVE:RANDOMIZE] Stochastic models: branching process for the start of an epidemic, extinction probability as a fixed point of the generating function; chemical master equation and Gillespie's algorithm; the diffusion limit of density-dependent Markov chains (L2).
4. [NEW] Excitable media: Hodgkin-Huxley, the FitzHugh-Nagumo reduction, fast-slow systems and slow manifolds, relaxation oscillations, traveling pulses (L2).
5. [MOVE:DEFORM] Pattern formation: Turing's diffusion-driven instability, the dispersion relation, selection of wavelength; chemotaxis and the Keller-Segel system, critical mass in two dimensions (statement; L2).
6. [MOVE:APPROXIMATE] Space and age: Fisher-KPP fronts with speed $2\sqrt{rD}$, age-structured McKendrick-von Foerster equations, epidemics on networks (L2).
7. [MOVE:OBSTRUCT] Fitting models to data: structural and practical identifiability, sloppy parameter spaces, what a time series of case counts cannot tell you; Bayesian calibration (L2).

## Problems
**P1** [forge · prove · tags: DYN-T-016] @beat-1 — For $\dot x=x(a-by)$, $\dot y=y(-c+dx)$ find a first integral, prove orbits are closed, and show that adding a logistic term to the prey destroys the closed orbits. *Why:* a conservative model that is structurally unstable, and the first lesson on robustness.
**P2** [forge · prove · tags: DYN-T-010] @beat-2 — For SIR with $s+i+r=1$ derive $s=s_0e^{-R_0 r}$ along orbits and the final-size equation $s_\infty=s_0e^{-R_0(1-s_\infty)}$. For $R_0=2$ find the fraction ever infected. *Why:* an exact result from a nonlinear system, by an integral of motion.
**P3** [wield · compute · tags: LINEARIZE] @beat-2 — A population of two groups has next-generation matrix $K=\begin{pmatrix}2&1\\ 0.5&1\end{pmatrix}$. Compute $R_0$ as the spectral radius and the associated eigenvector. Interpret the eigenvector. *Why:* $R_0$ for heterogeneous populations.
**P4** [forge · prove · tags: RANDOMIZE] @beat-3 — For a Poisson($R_0$) offspring branching process show the survival probability $\pi$ solves $1-\pi=e^{-R_0\pi}$. Compare with the equation for $1-s_\infty$ in P2 and explain the coincidence. *Why:* the two views of an epidemic share an equation.
**P5** [wield · compute · tags: DYN-T-009] @beat-5 — For $u_t=Du_{xx}+f(u,v)$, $v_t=\delta Dv_{xx}+g(u,v)$ with Jacobian $\begin{pmatrix}a&b\\c&d\end{pmatrix}$, show a Turing instability needs $a+d<0$, $ad-bc>0$, $\delta a+d>0$ and $(\delta a+d)^2>4\delta(ad-bc)$. *Why:* the algebra of diffusion-driven instability.
**P6** [wield · prove · tags: PDE-T-038] @beat-6 — For $u_t=Du_{xx}+ru(1-u)$ look for traveling waves $u(x-ct)$ and show linearization at $u=0$ forces $c\ge2\sqrt{rD}$. *Why:* the minimal speed of Fisher-KPP from a discriminant.
**P7** [wield · algorithm · tags: RANDOMIZE, COMPUTE] @beat-3 — Implement Gillespie's algorithm for production at rate $k$ and degradation at rate $\gamma$ per molecule. Check that the stationary law is Poisson with mean $k/\gamma$. *Why:* the stochastic and deterministic pictures meet.
**P8** [probe · counterexample · tags: OBSTRUCT] @beat-7 — Observing only $y$ in $\dot y=-(k_1+k_2)y$, show $k_1,k_2$ cannot be separately identified. Give a second observation that fixes both. *Why:* structural nonidentifiability in its smallest form.

## Leaves the reader with
- Terms: compartmental model, basic reproduction number, next-generation matrix, final size, branching process, master equation, excitable system, slow manifold, Turing instability, chemotaxis, Fisher-KPP front, identifiability.
- Results: Final-size relation (proved). Extinction probability and its relation to $R_0$. Turing conditions. Minimal front speed $2\sqrt{rD}$. Gillespie's algorithm.

## Removal test
Without this rung, D-AM loses its biological branch; the reader cannot read epidemic-model, neuroscience or tissue-patterning papers.

## Builder notes
Follow Murray for beats 1, 4 and 5, Diekmann-Heesterbeek-Britton for 2 and 3, Keener-Sneyd for 4. Take Britton-Ball-Trapman as the worked example of heterogeneity in beat 2. Check at build time current literature on epidemic model calibration after 2020; treat the Flaxman et al. and other COVID-19 policy models as examples of how to read, not as authorities. Gillespie's paper is J. Phys. Chem. 81 (1977), 2340-2361.
