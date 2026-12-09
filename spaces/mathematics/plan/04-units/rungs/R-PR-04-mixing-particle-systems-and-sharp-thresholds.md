---
id: R-PR-04
title: 'Mixing times, interacting particle systems and sharp thresholds'
kind: field
hours: 22
requires: [T06.11, S28, S29]
destinations: [D-PR]
moves_used: [RANDOMIZE, BOUND, DUALIZE, SPLIT, LOCALIZE, TRANSFER]
cast: [graphs, random-walk]
sources: ['Levin and Peres, Markov Chains and Mixing Times, 2nd edition, AMS, 2017', 'Liggett, Interacting Particle Systems, Springer, 1985', 'Kipnis and Landim, Scaling Limits of Interacting Particle Systems, Springer, 1999', 'Salez, Cutoff for non-negatively curved Markov chains, arXiv:2102.05597', 'Duminil-Copin, Sixty years of percolation, arXiv:1712.04651', 'Easo and Hutchcroft, The critical percolation probability is local, arXiv:2310.10983', 'Park and Pham, A proof of the Kahn-Kalai conjecture, arXiv:2203.17207']
---
# R-PR-04 Mixing times, interacting particle systems and sharp thresholds

## Purpose
Three neighboring topics share one question: how fast, and how abruptly, does a large random system change? Mixing times ask how long a Markov chain takes to forget its start. Particle systems are Markov chains on huge state spaces whose large-scale behavior is a PDE. Sharp thresholds ask when a monotone property switches from unlikely to certain. Afterwards the reader can read the cutoff literature, hydrodynamic limit proofs, and the recent work on percolation on general graphs.

## Reader arrives knowing
- Markov chains, coupling, spectral gap, reversibility, the hypercube walk (T06.11).
- Percolation, the Ising model, Peierls arguments, random graphs (S28).
- Concentration of measure and the entropy method (S29).
- Entropy and relative entropy (T06.09).

## Narrative arc
- Hook: Shuffle a deck by riffle shuffles. For six or so shuffles it is far from random, and one shuffle later it is almost uniform. Why is the transition so sharp?
- Turn: Sharpness is a theme, not an accident: cutoff in mixing, thresholds in random graphs, sharp phase transitions in percolation, and the same inequalities drive each.
- Payoff: the recent theorems that the critical probability of percolation is a local quantity and that the supercritical phase is sharp on every transitive graph.

## Beats
1. [MOVE:BOUND] Total-variation mixing time $t_{\rm mix}(\varepsilon)$, relaxation time, and the sandwich $t_{\rm rel}\log\frac1{2\varepsilon}\le t_{\rm mix}\le t_{\rm rel}\log\frac1{\varepsilon\pi_{\min}}$. Conductance and Cheeger's inequality (easy direction proved). Canonical paths and comparison. Kernel (upper bound): expand in the orthonormal eigenbasis of $L^2(\pi)$ for a reversible chain. (L3.)
2. [MOVE:RANDOMIZE] Coupling and path coupling; Glauber dynamics of the Ising model on a graph of bounded degree and the high-temperature regime where mixing takes order $n\log n$; Dobrushin's uniqueness condition; colorings. Kernel (path coupling): contraction for neighboring states implies contraction for the whole space by summing along a geodesic. (L3.)
3. [NEW] Cutoff: the hypercube walk and the riffle shuffle (Bayer-Diaconis); Lubetzky-Sly for random regular graphs; Salez's theorem that Markov chains with non-negative curvature cut off under a suitably refined product condition (a gap between mixing and relaxation times), proved by an entropic concentration principle. Ollivier-Ricci curvature as a Wasserstein contraction (link S34). (L1-L2.)
4. [MOVE:DUALIZE] Interacting particle systems on $\mathbb Z^d$: the symmetric and asymmetric exclusion processes, the voter model, the contact process, constructed from Poisson clocks. Duality: the SSEP is self-dual, the voter model is dual to coalescing random walks; correlation functions solve closed finite equations. Kernel: an identity $\mathbb E_\eta H(\eta,A)=\mathbb E_AH(\eta,A_t)$ between two Markov processes and a function $H$. (L3.)
5. [MOVE:TRANSFER] Hydrodynamic limits. Local equilibrium, the entropy method and the relative-entropy method of Yau; SSEP gives the heat equation, ASEP the Burgers equation with shocks selected by the entropy condition (T09.06), with fluctuations in the KPZ class (R-PR-03). Dictionary with kinetic theory: particles with exclusion $\leftrightarrow$ Boltzmann gas; limits differ in scaling. (L2.)
6. [MOVE:LOCALIZE] Sharp thresholds. The Margulis-Russo formula, influences, KKL, and the OSSS inequality, which gives sharpness of Bernoulli percolation (Duminil-Copin-Raoufi-Tassion). Easo-Hutchcroft: $p_c$ of transitive graphs is locally determined; Diskin-Easo-Radhakrishnan-Sudakov-Tassion: supercritical sharpness on all transitive graphs. The Kahn-Kalai conjecture (Park-Pham): the threshold is within a logarithm of the "expectation threshold". (L1-L2.)

## Problems
**P1** [forge · prove · tags: SPLIT] @beat-1 — Prove the upper bound $t_{\rm mix}(\varepsilon)\le t_{\rm rel}\log\frac1{\varepsilon\pi_{\min}}$ for a reversible chain and find the chain on the cycle $\mathbb Z/n$ where it is close to sharp. *Why:* the spectral side of mixing.
**P2** [wield · compute · tags: SPLIT] @beat-3 — For the lazy walk on the hypercube $Q_n$ compute the eigenvalues by characters of $\mathbb F_2^n$ and show $t_{\rm mix}\sim\frac12n\log n$ with window of order $n$. *Why:* the standard picture of cutoff.
**P3** [forge · prove · tags: RANDOMIZE] @beat-2 — Use path coupling to show that Glauber dynamics for proper colorings of a graph with maximum degree $\Delta$ and $q>2\Delta$ colors mixes in $O(n\log n)$ steps. *Why:* the coupling method end to end.
**P4** [forge · prove · tags: DUALIZE] @beat-4 — Prove the duality of the voter model with coalescing random walks and deduce that on $\mathbb Z^2$ the voter model clusters, while on $\mathbb Z^3$ it does not. *Why:* duality converts a many-body problem into recurrence, and recurrence (T06.11) decides.
**P5** [wield · compute · tags: LINEARIZE] @beat-5 — For the SSEP find the equation satisfied by $\rho(t,x)=\mathbb E\eta_t(x)$ and the limit of its diffusively rescaled version. *Why:* the first hydrodynamic limit, exact because of duality.
**P6** [probe · counterexample · tags: DOUBLE-COUNT] @beat-6 — Show that the Margulis-Russo identity $\frac{d}{dp}\mathbb P_p(A)=\sum_e\mathbb P_p(e\text{ pivotal})$ fails to give a sharp threshold when influences are not small, using the dictator and the parity functions. *Why:* the role of small influences in sharpness.

## Leaves the reader with
- Terms: mixing time, relaxation time, cutoff, path coupling, Ollivier-Ricci curvature, exclusion process, duality, local equilibrium, hydrodynamic limit, pivotal edge, influence.
- Results: the spectral bounds on mixing time (kernel: eigenbasis expansion); path coupling; duality for SSEP and the voter model; Russo's formula and the idea of sharp thresholds.

## Removal test
Without it, D-PR loses Markov chain theory at research level and interacting particles; D-CO and D-CS lose their sampling and threshold toolkit.

## Builder notes
Follow Levin-Peres for beats 1-3, Liggett and Kipnis-Landim for beats 4-5, and Duminil-Copin's survey for beat 6. The newest results in beats 3 and 6 are one to three years old: check statements against the arXiv versions at build time.
