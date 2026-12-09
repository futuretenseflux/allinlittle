---
id: R-SP-03
title: 'Eigenfunctions, quantum chaos and resonances'
kind: field
hours: 22
requires: [S26, S07, T09.10]
destinations: [D-SP]
moves_used: [LOCALIZE, APPROXIMATE, SYMMETRIZE, BOUND, OBSTRUCT]
cast: [hyperbolic-plane, maps-of-circle, torus]
sources: ['Dyatlov, Around quantum ergodicity, arXiv:2103.08093', 'Dyatlov and Zworski, Mathematical Theory of Scattering Resonances, GSM 200, AMS 2019', 'Zworski, Semiclassical Analysis, GSM 138, AMS 2012', 'Sogge, Hangzhou Lectures on Eigenfunctions of the Laplacian, Annals of Math. Studies 188, 2014', 'Logunov, arXiv:1605.02587 and arXiv:1605.02589 (Ann. Math. 2018)']
---
# R-SP-03 Eigenfunctions, quantum chaos and resonances

## Purpose
The reader learns what is known about the shape of high-energy eigenfunctions of the Laplacian on a manifold, how chaotic geodesic flow forces equidistribution, how zero sets behave, and how scattering resonances replace eigenvalues on noncompact surfaces. It prepares the reader for the fractal uncertainty principle literature and for the nodal-set results of the last decade.

## Reader arrives knowing
- Elliptic operators, Sobolev spaces, heat kernel and the Weyl law on a manifold (S07).
- Unbounded self-adjoint operators, pseudodifferential operators, wavefront sets, propagation of singularities, semiclassical basics (S26).
- Ergodicity and mixing of geodesic flow at the level of definitions (T09.10).

## Narrative arc
- Hook: hear the shape of a drum? Eigenvalues cannot determine the shape; but what do the eigenfunctions look like at high energy?
- Turn: on a surface with ergodic geodesic flow, almost all eigenfunctions equidistribute (Shnirelman, Zelditch, Colin de Verdiere). Whether all do is open.
- Payoff: nodal sets and the Yau conjecture; the essential spectral gap of hyperbolic surfaces from a fractal uncertainty principle.
- Cliffhanger: the exponents in most of these results are not known to be sharp.

## Beats
1. [NEW] Weyl's law and the wave trace (L2): the remainder, the Duistermaat-Guillemin trace formula relating eigenvalues to closed geodesics (statement); isospectral non-isometric manifolds (L1). Check the flat torus by hand.
2. [MOVE:BOUND] Eigenfunction bounds (L2): Sogge's $L^p$ bounds via spectral clusters, sharp on the sphere by zonal and highest-weight spherical harmonics; Courant's nodal domain theorem (L3). Kernel: an eigenfunction with too many nodal domains yields a test function below the $k$-th eigenvalue.
3. [MOVE:APPROXIMATE] Quantum ergodicity (L3 for the proof outline): semiclassical measures; Egorov's theorem (propagation of pseudodifferential operators by the geodesic flow); ergodicity of the flow gives a density-one sequence of eigenfunctions equidistributing. Kernel: average over the flow and the variance vanishes by the ergodic theorem.
4. [NEW] Quantum unique ergodicity (L1-L2): the Rudnick-Sarnak conjecture; arithmetic cases; entropy bounds of Anantharaman-Nonnenmacher; Dyatlov-Jin on full support of semiclassical measures on hyperbolic surfaces, using the fractal uncertainty principle.
5. [MOVE:LOCALIZE] Nodal sets (L2): Yau's conjecture that the nodal set of an eigenfunction has $(n-1)$-dimensional measure comparable to $\sqrt\lambda$; Donnelly-Fefferman in the analytic case; the frequency function and three-ball inequality (L2); Logunov's lower bound and polynomial upper bound in the smooth case (L1).
6. [MOVE:OBSTRUCT] Resonances (L2): scattering on a convex co-compact hyperbolic surface; resonances as poles of the continued resolvent; the Patterson-Sullivan exponent $\delta$; essential spectral gap; the fractal uncertainty principle and the Bourgain-Dyatlov gap for all $\delta$; random covers and near-optimal gaps (Hide-Magee). The obstruction is that scattering destroys self-adjointness; microlocal analysis replaces it.

## Problems
**P1** [wield · compute · tags: APPROXIMATE] @beat-1 — Verify Weyl's law on the flat torus $\mathbb R^2/\mathbb Z^2$ by counting lattice points in a disc and estimate the remainder. *Why:* the simplest case; also shows how number theory enters.
**P2** [forge · prove · tags: SYMMETRIZE] @beat-2 — Prove Courant's nodal domain theorem for the Dirichlet Laplacian. *Why:* the first rigorous statement about the zero set of eigenfunctions.
**P3** [probe · explain · tags: BOUND] @beat-2 — Show that zonal spherical harmonics on $S^2$ have sup norm of size $\lambda^{1/4}$ and explain why this makes Sogge's bound sharp. *Why:* a sharpness example that shapes later conjectures.
**P4** [forge · prove · tags: APPROXIMATE] @beat-3 — From a local Weyl law and Egorov, show that the average over eigenvalues below $\lambda$ of $\langle A\varphi_j,\varphi_j\rangle$ tends to the Liouville average of the symbol of $A$. *Why:* the first half of the quantum ergodicity proof.
**P5** [wield · prove · tags: OBSTRUCT] @beat-6 — Show that the $L^2$ spectrum of the Laplacian on $\mathbb H$ is $[1/4,\infty)$ using test functions $y^{1/2+ir}$ truncated suitably. *Why:* explains the $1/4$ threshold seen in every spectral gap statement.
**P6** [connect · critique · tags: LOCALIZE] @beat-4 — From the abstracts of Bourgain-Dyatlov and Dyatlov-Jin, say what the fractal uncertainty principle is used for in each. *Why:* locating one tool in two different results.
**P7** [probe · explain · tags: LOCALIZE] @beat-5 — Explain why nodal sets of $\sin(mx)\sin(ny)$ on the torus have length proportional to $\sqrt\lambda$, and why the lower bound is not easier for smooth metrics. *Why:* the example behind Yau's conjecture and what Logunov's theorem addresses.

## Leaves the reader with
- Terms: Weyl law, wave trace, spectral cluster, nodal domain, semiclassical measure, quantum ergodicity, quantum unique ergodicity, resonance, essential spectral gap, fractal uncertainty principle.
- Results: Courant (L3); quantum ergodicity (L3 outline); Yau's lower bound (L1) and polynomial upper bound (L1); Bourgain-Dyatlov gap (L1).

## Removal test
Without this rung the reader cannot read the quantum-chaos and nodal-set literature, nor connect spectral theory with dynamics (D-DS) and PDE (D-AP).

## Builder notes
Follow Dyatlov's survey for beats 3 and 4, Sogge for beat 2, Dyatlov-Zworski for beat 6. At build time check later developments on QUE and nodal sets; the sources cited here are the verified ones, not the full literature. Logunov's upper bound is arXiv:1605.02587 and the lower bound is arXiv:1605.02589.
