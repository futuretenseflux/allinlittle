---
id: R-AP-02
title: 'Dispersive and wave equations at the frontier'
kind: field
hours: 20
requires: [S24, S22]
destinations: [D-AP]
moves_used: [COMPACTIFY, EXTREMIZE, SPLIT, RANDOMIZE, LINEARIZE, SYMMETRIZE]
cast: [oscillator, gaussian-bell, function-spaces]
sources: ['Kenig and Merle, Global well-posedness, scattering and blow-up for the energy-critical focusing nonlinear Schrodinger equation in the radial case, Inventiones Mathematicae 166 (2006)', 'Tao, Nonlinear Dispersive Equations: Local and Global Analysis, CBMS 106, AMS, 2006', 'Jendrej and Lawrie, Soliton resolution for energy-critical wave maps in the equivariant case, arXiv:2106.10738', 'Deng and Hani, Derivation of the wave kinetic equation: full range of scaling laws, arXiv:2301.07063', 'Duyckaerts, Kenig and Merle, Soliton resolution for the radial critical wave equation in all odd space dimensions, arXiv:1912.07664']
---
# R-AP-02 Dispersive and wave equations at the frontier

## Purpose
The reader learns the two big ideas that organize critical dispersive problems, concentration-compactness with rigidity and soliton resolution, and the new probabilistic programme of deriving kinetic equations from waves. Afterwards the reader can read the energy-critical literature and the Deng-Hani papers on wave turbulence.

## Reader arrives knowing
- Strichartz estimates, local and global well-posedness, scattering, criticality (S24).
- Littlewood-Paley theory, Fourier multipliers and bilinear estimates (S22).
- Compactness arguments in Hilbert space (T09.02), and conserved quantities (T08.09).

## Narrative arc
- Hook: A focusing wave or Schrödinger flow with large data either scatters, blows up, or stays near a stationary solution (a soliton). Which, and why?
- Turn: Argue by contradiction with a minimal counterexample. Compactness forces it to be a special, almost periodic object; rigidity kills it. Then go one step further: describe every solution as a sum of solitons plus radiation.
- Payoff: Kenig-Merle, soliton resolution for wave maps and the critical wave equation, and the Deng-Hani derivation of the wave kinetic equation, where Feynman diagrams make an appearance inside a PDE proof.

## Beats
1. [NEW] The energy-critical focusing equation $\partial_t^2u-\Delta u=|u|^{4/(d-2)}u$ and NLS analog; the ground state $W$ and the threshold theorem below the energy of $W$. (L2.)
2. [MOVE:COMPACTIFY] Linear profile decomposition (Bahouri-Gerard, Keraani): bounded sequences split into concentrating profiles, with orthogonality of parameters. Kernel: dispersion kills what is not a profile. (L2.)
3. [MOVE:EXTREMIZE] Kenig-Merle roadmap: a minimal energy blow-up or non-scattering solution exists; it is a critical element with compact orbit modulo symmetries; rigidity (virial or channel-of-energy arguments) shows none exists. (L2, proof architecture.)
4. [NEW] Soliton resolution: statements for radial energy-critical wave equation (Duyckaerts-Kenig-Merle) and for equivariant wave maps (Jendrej-Lawrie); multi-bubble interactions and modulation. What is known for continuous time versus a sequence of times. (L1-L2.)
5. [NEW] Random data and invariant measures: Gibbs measures for NLS on the circle and torus (Bourgain), randomization improving regularity. (L1.)
6. [MOVE:RANDOMIZE] Wave turbulence: NLS on a large torus with random data, the kinetic time scale, the wave kinetic equation; the diagrammatic expansion of the solution (Feynman trees), the bad diagrams and their cancellations. The result of Deng-Hani: derivation up to a small multiple of the kinetic time. (L1-L2.)
7. [NEW] The map: threshold phenomena, large-data global behavior, quasilinear problems (water waves, Einstein) as the next layer. (L1.)

## Problems
**P1** [forge · prove · tags: SYMMETRIZE] @beat-1 — Find the scaling symmetry of $\partial_t^2u-\Delta u=|u|^{p-1}u$ in $\mathbb R^{1+d}$, the critical exponent for $\dot H^{1}$, and verify that $W(x)=(1+|x|^2/(d(d-2)))^{-(d-2)/2}$ solves $-\Delta W=W^{(d+2)/(d-2)}$ for $d=3$. *Why:* fixes the notion of criticality and the first stationary solution.
**P2** [forge · construct · tags: COMPACTIFY] @beat-2 — For $\varphi\in C_c^\infty(\mathbb R^3)$ nonzero, show that $f_n(x)=n^{1/2}\varphi(nx)$ and $g_n(x)=\varphi(x-x_n)$ with $|x_n|\to\infty$ are bounded in $\dot H^1(\mathbb R^3)$, weakly null, and have $L^6$ norms bounded below. *Why:* the two ways compactness fails (concentration, translation) are exactly the profiles of the decomposition.
**P3** [wield · explain · tags: EXTREMIZE] @beat-3 — State the Kenig-Merle strategy as four steps and say for each step which of the earlier tools (Strichartz, profile decomposition, conservation law, virial identity) is used. *Why:* the reader owns the template used in dozens of later papers.
**P4** [probe · counterexample · tags: LINEARIZE] @beat-4 — Show that $W$ is a nonscattering global solution (stationary). Explain why this prevents a scattering theorem for all data of energy $\ge E(W)$. *Why:* the threshold in the theorem is sharp for a reason.
**P5** [wield · prove · tags: SPLIT] @beat-6 — For cubic NLS the Fourier modes interact through $k_1-k_2+k_3=k$. Prove $|k_1|^2-|k_2|^2+|k_3|^2-|k|^2=-2(k_2-k_1)\cdot(k_2-k_3)$, deduce that in one dimension the resonant interactions are only the trivial ones ($k_2\in\{k_1,k_3\}$), and say what changes in dimension two. *Why:* sees why kinetic collisions need dimension at least two and how a four-wave resonance enters.
**P6** [connect · explain · tags: SPLIT] @beat-6 — Compare the abstracts of arXiv:2301.07063 and arXiv:2408.07818. Name the common method and the physical equation derived in each. *Why:* places both derivations in one pattern (long-time expansion by diagrams).

## Leaves the reader with
- Terms: critical element, profile decomposition, rigidity, soliton resolution, kinetic time, wave kinetic equation.
- Results: Kenig-Merle theorem and strategy (L2); soliton resolution statements (L1-L2); Deng-Hani derivation (L1).

## Removal test
D-AP loses the dispersive thread; D-MP and D-DS lose the long-time-behavior vocabulary used in soliton and turbulence papers.

## Builder notes
Use Tao's CBMS book for beats 1 to 3 and the original papers for beats 4 and 6. Check the status of the identifier arXiv:1912.07664 (surfaced by title search, abstract page not opened) before citing. Keep proofs of Strichartz out; they live in S24.
