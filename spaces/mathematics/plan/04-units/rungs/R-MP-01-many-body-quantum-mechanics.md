---
id: R-MP-01
title: 'Many-body quantum mechanics and stability of matter'
kind: field
hours: 22
requires: [S26, S35, T09.04]
destinations: [D-MP]
moves_used: [BOUND, APPROXIMATE, SYMMETRIZE, EXTREMIZE, DUALIZE]
cast: [oscillator, gaussian-bell, function-spaces]
sources: ['Lieb and Seiringer, The Stability of Matter in Quantum Mechanics, Cambridge University Press, 2010', 'Bratteli and Robinson, Operator Algebras and Quantum Statistical Mechanics 1 and 2, Springer', 'Nachtergaele, Sims and Young, Quasi-locality bounds for quantum lattice systems I, J. Math. Phys. 60 (2019), arXiv:1810.02428', 'Lieb, Seiringer, Solovej and Yngvason, The Mathematics of the Bose Gas and its Condensation, Birkhauser, 2005']
---
# R-MP-01 Many-body quantum mechanics and stability of matter

## Purpose
The reader can set up a system of many identical quantum particles, in Fock space or on a lattice of spins, and prove the first honest theorems about it: matter does not collapse, ground-state energy is extensive, interactions between distant spins propagate with a light cone. This opens the literature on dilute Bose gases (the Lee-Huang-Yang formula), Bogoliubov theory, lattice quantum spin systems and the classification of gapped phases.

## Reader arrives knowing
- Unbounded self-adjoint operators, quadratic forms, essential spectrum and bound states of Schrodinger operators (S26).
- Canonical quantization, Fock space for a free field, creation and annihilation operators (S35).
- The spectral theorem and the harmonic oscillator as a self-adjoint operator (T09.04).
- Sobolev inequalities and the Rayleigh quotient (T09.07; used in S26).

## Narrative arc
- Hook: Why does a table not collapse? Each atom is stable, but is a kilogram of atoms? Dyson showed in 1967 that if electrons were bosons, the energy of $N$ particles would fall like $-N^{7/5}$ and matter would shrink to a point.
- Stakes: Stability of matter is the first theorem of many-body physics, and its proof is the Pauli principle turned into an inequality.
- Turn: Two quadratic Hamiltonians, one for a single oscillator and one for a Bose gas, are diagonalized by the same trick, a Bogoliubov transformation.
- Payoff: The Lee-Huang-Yang formula for the energy of a dilute Bose gas, now a theorem, and the statement of what is still open.
- Cliffhanger: On a lattice the particles cannot move far. Why should correlations then be exponentially local, and what does this say about phases of matter?

## Beats
1. [NEW] Identical particles: symmetric and antisymmetric subspaces, Fock space, creation and annihilation operators, canonical commutation and anticommutation relations, second quantization of one-body and two-body operators (L3). Kernel: a symmetric tensor is a function of the number of particles in each orbital.
2. [MOVE:BOUND] Stability of the first kind: Hardy's inequality shows the hydrogen energy is bounded below (L3). Stability of the second kind: the Lieb-Thirring inequality, a lower bound on the kinetic energy of orthonormal orbitals by $\int\rho^{5/3}$, with the proof idea through the Birman-Schwinger principle (L2). Kernel: the Pauli principle forces orbitals to fill in momentum space, and filling costs $\rho^{5/3}$.
3. [MOVE:SYMMETRIZE] Why bosons fail: scaling argument and Dyson's $-N^{7/5}$; the Dyson-Lenard theorem that fermionic matter has energy at least $-CN$ (L2: statement and idea).
4. [RETURN:oscillator] Quadratic Hamiltonians: Bogoliubov transformations as symplectic matrices acting on $(a,a^*)$; diagonalization of $\alpha a^*a+\tfrac\beta2(a^2+a^{*2})$; implementability of a Bogoliubov map on Fock space (Shale; L2).
5. [MOVE:APPROXIMATE] The dilute Bose gas: gas parameter $\rho a^3$, scattering length, Bose-Einstein condensation, the Gross-Pitaevskii functional and the Bogoliubov approximation. Statement: energy density $4\pi a\rho^2\bigl(1+\tfrac{128}{15\sqrt\pi}\sqrt{\rho a^3}+o(\sqrt{\rho a^3})\bigr)$ (units $\hbar=2m=1$); where each term comes from (L2, no proof).
6. [NEW] Quantum spin systems: local algebras, quasi-local algebra as a $C^*$-algebra (S25, light), finite-range Hamiltonians, Heisenberg dynamics; the Lieb-Robinson bound with a proof for finite-range interactions (L2) and exponential clustering of gapped ground states (statement).
7. [MOVE:EXTREMIZE] Thermodynamic limit: subadditivity gives existence of the ground-state energy per site (Fekete); variational principles for free energy; gapped phases, the area law in one dimension and symmetry-protected phases classified by an index in one and two dimensions (L1).

## Problems
**P1** [forge · prove · tags: OBSTRUCT] @beat-1 — Show that no bounded operators $a,a^*$ on a Hilbert space satisfy $aa^*-a^*a=1$. Then construct them on $\ell^2$. *Why:* the reader sees at once why quantum mechanics needs unbounded operators and domains.
**P2** [forge · compute · tags: LINEARIZE] @beat-4 — For $\alpha>|\beta|$ diagonalize $H=\alpha a^*a+\tfrac\beta2(a^2+a^{*2})$ by $b=\cosh\theta\,a+\sinh\theta\,a^*$; find the frequency $\sqrt{\alpha^2-\beta^2}$ and the ground-state energy shift $\tfrac12(\sqrt{\alpha^2-\beta^2}-\alpha)$. *Why:* the one-mode model of Bogoliubov theory, with its energy correction.
**P3** [wield · prove · tags: BOUND, PDE-T-026] @beat-2 — Using Hardy's inequality $\int|\nabla\psi|^2\ge\tfrac14\int|\psi|^2/|x|^2$ in $\mathbb R^3$, show $-\Delta-Z/|x|\ge-Z^2$. *Why:* the base case of stability, with a constant that is not sharp.
**P4** [probe · estimate · tags: EXTREMIZE, APM-T-025] @beat-3 — For $N$ non-interacting fermions in a box of volume $V$, estimate the minimal kinetic energy and compare it with $N$ bosons. Deduce the scaling $N^{5/3}V^{-2/3}$. *Why:* the quantitative form of the Pauli principle used in stability.
**P5** [forge · prove · tags: BOUND] @beat-7 — Let $E(L)$ be the ground-state energy of a classical nearest-neighbor Ising model on a cube of side $L$ with free boundary. Prove $E(L)/L^d$ converges. *Why:* Fekete's lemma on a real example; the template for every thermodynamic limit.
**P6** [wield · explain · tags: APM-T-025] @beat-5 — Check by dimensional analysis that the ground-state energy density of a Bose gas depends on $\rho$ and $a$ through $\rho a^3$ times $\rho^2 a$, and explain why the next term is of relative order $\sqrt{\rho a^3}$. *Why:* the reader learns to read the Lee-Huang-Yang formula.
**P7** [connect · prove · tags: INDUCT] @beat-6 — For the transverse-field Ising chain with $N$ sites, find a finite-speed bound on $\|[\tau_t(\sigma^x_0),\sigma^z_j]\|$ by expanding in $t$ and counting nested commutators. *Why:* the proof idea of Lieb-Robinson with a combinatorial count.

## Leaves the reader with
- Terms: Fock space, CCR and CAR, second quantization, Bogoliubov transformation, scattering length, gas parameter, Lieb-Thirring inequality, quasi-local algebra, Lieb-Robinson bound, thermodynamic limit.
- Results: Hardy bound for hydrogen. Stability of the second kind (statement, idea). Bogoliubov diagonalization of quadratic Hamiltonians. The Lee-Huang-Yang formula (statement). The Lieb-Robinson bound (proved) and exponential clustering (statement).

## Removal test
Without this rung, D-MP loses its entry to many-body analysis: the Bose gas, spin systems and the classification of phases cannot be read, and F1 on quantum many-body threads has no start.

## Builder notes
Follow Lieb-Seiringer chs. 1 to 4 for beats 2 and 3, and the Lieb-Seiringer-Solovej-Yngvason Oberwolfach lectures for beat 5. For beat 6 follow Nachtergaele-Sims-Young; check the current form of the bound. Do not prove Lieb-Thirring in full; the Birman-Schwinger route is an L2 outline. Check against the literature at build time what is proved about the Bose gas: the upper and lower bounds for the LHY term are recent (see the destination file).
