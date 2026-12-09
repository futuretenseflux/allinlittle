---
id: R-MP-02
title: 'Constructive and statistical field theory'
kind: field
hours: 22
requires: [S35, S28, S26, T06.12]
destinations: [D-MP]
moves_used: [BOUND, RANDOMIZE, LOCALIZE, APPROXIMATE, SYMMETRIZE, COMPLETE]
cast: [gaussian-bell, random-walk, function-spaces, harmonic-log]
sources: ['Glimm and Jaffe, Quantum Physics: A Functional Integral Point of View, 2nd ed., Springer, 1987', 'Simon, The P(phi)_2 Euclidean (Quantum) Field Theory, Princeton University Press, 1974', 'Friedli and Velenik, Statistical Mechanics of Lattice Systems, Cambridge University Press, 2017', 'Hairer, Introduction to regularity structures, arXiv:1401.3014', 'Rhodes and Vargas, Gaussian multiplicative chaos and applications: a review, arXiv:1305.6221', 'Berestycki and Powell, Gaussian free field and Liouville quantum gravity, arXiv:2404.16642']
---
# R-MP-02 Constructive and statistical field theory

## Purpose
The reader can say what it means to construct an interacting quantum field theory as a probability measure on distributions, can carry out the first construction (the $\Phi^4_2$ model) and can read the current papers on $\Phi^4_3$, triviality in four dimensions, Liouville theory and two-dimensional Yang-Mills. This is the on-ramp to constructive field theory, rigorous renormalization and the probabilistic side of conformal field theory.

## Reader arrives knowing
- Free fields, path integrals, perturbation theory and the idea of renormalization (S35).
- Gibbs measures, the Ising model, correlation inequalities, the random-cluster picture, Gaussian ensembles (S28).
- Self-adjoint operators and Schrodinger operators (S26).
- Gaussian processes, Brownian motion and conditional expectation (T06.12).

## Narrative arc
- Hook: The integral $\int e^{-\int(\frac12|\nabla\phi|^2+\frac12m^2\phi^2+\lambda\phi^4)}\,D\phi$ is used by physicists daily and has no meaning as written, because there is no Lebesgue measure on functions.
- Stakes: A mathematically sound theory in two, three and four dimensions with a nonlinear interaction would be a model satisfying the axioms of a quantum field theory.
- Turn: Replace the integral by a Gaussian measure times a density, once the divergent products of the field are renormalized by Wick ordering. In two dimensions this works at once; in three dimensions it needs infinitely many corrections; in four dimensions it fails.
- Payoff: The reader knows why $\Phi^4$ exists in dimensions 2 and 3, is trivial in dimension 4, and what the new tools (stochastic quantization, regularity structures, Gaussian multiplicative chaos) add.
- Cliffhanger: The Liouville field has an exponential interaction, $e^{\gamma\phi}$, and a probabilistic definition makes exact formulas of conformal field theory into theorems.

## Beats
1. [RETURN:gaussian-bell] The Gaussian free field: the measure on distributions with covariance $(-\Delta+m^2)^{-1}$; its regularity (in two dimensions it is only a distribution, and the variance of a smoothing diverges like $\log$); Wick ordering by Hermite polynomials (L3).
2. [NEW] Euclidean quantum field theory: the Osterwalder-Schrader axioms, in particular Euclidean invariance and reflection positivity, and the reconstruction of a Hilbert space with positive Hamiltonian (L2: statement and idea). Reflection positivity of the free field and of lattice models.
3. [MOVE:BOUND] $\Phi^4_2$ in finite volume: Nelson's hypercontractive estimate gives $e^{-\lambda\int{:}\Phi^4{:}}\in L^1$; existence of the interacting measure, removal of the cutoff, infinite volume by correlation inequalities (L3 for the finite-volume step, L2 for the rest).
4. [MOVE:LOCALIZE] Renormalization group: block spins, fixed points, relevant, marginal and irrelevant couplings by power counting; $\Phi^4$ is super-renormalizable below four dimensions, marginal at four. Cluster expansions as a convergent perturbation theory at weak coupling (L2). Statement: the scaling limits of critical Ising and $\Phi^4_4$ are Gaussian (triviality).
5. [MOVE:APPROXIMATE] Stochastic quantization: the field as the stationary state of $\partial_t\Phi=\Delta\Phi-m^2\Phi-\Phi^3+\xi$ with space-time white noise $\xi$. In two dimensions the Da Prato-Debussche decomposition works; in three dimensions products of distributions are undefined, and regularity structures or paracontrolled calculus supply them (L2 for the two-dimensional case, L1 for the three-dimensional one).
6. [NEW] Gaussian multiplicative chaos: how to define $e^{\gamma X}$ for a log-correlated field $X$ as a random measure by a limit of martingales, and when it is nontrivial. Liouville conformal field theory as a probabilistic object, the DOZZ formula and the conformal bootstrap (L1 for the last two).
7. [MOVE:SYMMETRIZE] Gauge fields: lattice Yang-Mills measure, Wilson loops, gauge invariance, large-$N$ limit; the two-dimensional continuum Yang-Mills measure and its Langevin dynamics as the open frontier (L1).

## Problems
**P1** [forge · compute · tags: COMPUTE] @beat-1 — For a centered Gaussian $X$ of variance $c$, put ${:}X^4{:}=X^4-6cX^2+3c^2$. Show $\mathbb E[{:}X^4{:}]=0$ and $\mathbb E[({:}X^4{:})^2]=24c^4$. *Why:* the reader meets Wick ordering as Hermite polynomials and sees why the ordered power has finite moments uniformly in a cutoff.
**P2** [wield · estimate · tags: BOUND, COMPUTE] @beat-1 — On the torus $(\mathbb R/\mathbb Z)^d$ let $\Phi_K$ keep the Fourier modes $|k|\le K$ of the free field. Show $\mathbb E[\Phi_K(x)^2]\sim\frac1{2\pi}\log K$ for $d=2$ and grows linearly in $K$ for $d=3$. *Why:* it fixes where renormalization is needed and how badly.
**P3** [wield · classify · tags: APM-T-025] @beat-4 — Count scaling dimensions: with $[\Phi]=(d-2)/2$, show $\Phi^4$ is relevant for $d<4$, marginal at $d=4$ and irrelevant above. Which of $\Phi^2$, $\Phi^3$, $\Phi^6$ are relevant in $d=3$? *Why:* power counting is the compass of all renormalization.
**P4** [forge · prove · tags: SYMMETRIZE] @beat-2 — Show the Ornstein-Uhlenbeck process with covariance $e^{-m|t-s|}$ is reflection positive: the matrix $(e^{-m(t_i+t_j)})_{i,j}$ with $t_i>0$ is positive semidefinite. Relate it to the one-dimensional free field. *Why:* reflection positivity in its smallest example.
**P5** [forge · explain · tags: DEFORM] @beat-5 — Write $\Phi=Z+v$ with $Z$ the stochastic convolution in $d=2$, expand ${:}(Z+v)^3{:}$, and count the regularity of each term. Say why the equation for $v$ is a well-posed PDE with a smooth enough right side. *Why:* the Da Prato-Debussche trick, and the place where $d=3$ breaks it.
**P6** [forge · compute · tags: COMPUTE] @beat-6 — For a field $X_\epsilon$ on $[0,1]^d$ with $\mathbb E[X_\epsilon(x)X_\epsilon(y)]\approx\log\frac1{|x-y|\vee\epsilon}$, show $M_\epsilon(dx)=e^{\gamma X_\epsilon-\gamma^2\mathbb E[X_\epsilon^2]/2}dx$ has mean $dx$ and uniformly bounded second moment exactly when $\gamma^2<d$. *Why:* the threshold in the existence theory of chaos.
**P7** [probe · critique · tags: OBSTRUCT] @beat-4 — A student argues that $\Phi^4_4$ with a fixed positive coupling exists because it exists for $d=2,3$. Find the flaw, using the statement of triviality and the dimension count. *Why:* separates what is proved in each dimension.

## Leaves the reader with
- Terms: Gaussian free field, Wick ordering, Osterwalder-Schrader axioms, reflection positivity, hypercontractivity, relevant, marginal and irrelevant, cluster expansion, stochastic quantization, regularity structure, Gaussian multiplicative chaos, Liouville field.
- Results: Existence of $\Phi^4_2$ by Nelson's estimate. Power counting. Statement of triviality of $\Phi^4_4$, existence of $\Phi^4_3$, the DOZZ formula and the 2D Yang-Mills Langevin results.

## Removal test
Without this rung, the constructive and statistical-field-theory threads of D-MP (and the probability destination's Liouville and random-field work) lose their language, and the reader cannot parse the stochastic quantization papers.

## Builder notes
Follow Glimm-Jaffe and Simon for beats 2 and 3; Friedli-Velenik for beat 4; Hairer's survey for beat 5; Rhodes-Vargas for beat 6. Check at build time which of the claimed results (existence of $\Phi^4_3$, 2D Yang-Mills Langevin invariance, triviality of $\Phi^4_4$ for all couplings) have since been extended. Keep L1 beats short; the reader reads the abstracts of the papers named in the destination file, not their proofs.
