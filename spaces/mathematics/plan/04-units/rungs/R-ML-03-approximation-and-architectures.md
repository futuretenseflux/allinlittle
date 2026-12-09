---
id: R-ML-03
title: 'Approximation theory and architectures'
kind: field
hours: 20
requires: [S29, T09.07]
destinations: [D-ML]
moves_used: [APPROXIMATE, DUALIZE, DENSIFY, RANDOMIZE, BOUND, ENCODE]
cast: [function-spaces, delta-and-bump]
sources: ['Pinkus, Approximation theory of the MLP model in neural networks, Acta Numerica 8 (1999)', 'Barron, Universal approximation bounds for superpositions of a sigmoidal function, IEEE Trans. Inform. Theory 39 (1993)', 'Yarotsky, Error bounds for approximations with deep ReLU networks, Neural Networks 94 (2017), arXiv:1610.01145', 'DeVore, Hanin and Petrova, Neural network approximation, Acta Numerica 30 (2021), arXiv:2012.14501', 'Telgarsky, Benefits of depth in neural networks, COLT 2016, arXiv:1602.04485', 'Schmidt-Hieber, Nonparametric regression using deep neural networks with ReLU activation function, Annals of Statistics 48 (2020), arXiv:1708.06633']
---
# R-ML-03 Approximation theory and architectures

## Purpose
What can a network represent, and at what size? The reader learns the universal approximation theorem, Barron's dimension-free rate, the sharp rates of deep ReLU networks, depth separation, and what is known about the expressivity of attention. These results tie to estimation (R-ST-03) and to scaling laws.

## Reader arrives knowing
- Hahn-Banach, Riesz representation, density arguments (T09.01, T06.05); Sobolev spaces (T09.07).
- Fourier transform and approximate identities (T06.07).
- Maurey-type sampling arguments and VC dimension (S29, T11.04).

## Narrative arc
- Hook: one hidden layer can approximate any continuous function, yet the theorem says nothing about size.
- Turn: size is the question. Smoothness buys rates exponentially bad in dimension, the curse; function classes with structure (Barron, compositional) escape it; depth buys exponentially fewer units for some functions.
- Payoff: a complete picture for ReLU networks: matching upper and lower bounds on parameters against error over Sobolev balls, and a theorem that depth strictly helps.

## Beats
1. [MOVE:DUALIZE] Universal approximation. Cybenko and Hornik for sigmoids; Leshno-Lin-Pinkus-Schocken: a continuous activation is universal iff it is not a polynomial (statement). Proof for sigmoids: if the span were not dense, a nonzero measure annihilates all ridge functions; Fourier analysis forces it to be zero. Kernel: not dense means a separating functional exists.
2. [MOVE:RANDOMIZE] Barron spaces. Functions whose Fourier transform has $\int|\omega||\hat f(\omega)|\,d\omega<\infty$ are mixtures of ridge functions; sampling neurons from the mixing measure and Maurey's lemma give a squared error $O(1/m)$ with $m$ neurons, independent of dimension; lower bounds show the class is small; Barron and variation-norm spaces (L2).
3. [NEW] Deep ReLU networks. Construct $x^2$ on $[0,1]$ by composing sawtooth functions with error $4^{-L}$; multiplication, polynomials, then local Taylor approximation with a partition of unity gives Yarotsky's bound of order $\epsilon^{-d/s}$ parameters for $W^{s,\infty}$. Kernel: composition doubles the number of linear pieces, so depth buys exponentially many pieces for linearly many units.
4. [NEW] Lower bounds. VC-dimension and covering arguments show $\epsilon^{-d/s}$ is optimal for continuous weight selection (Yarotsky, DeVore-Hanin-Petrova, L2); bit-extraction constructions beat it with discontinuous selection (L1).
5. [NEW] Depth separation. Telgarsky's sawtooth: a network of depth $k^3$ with constant width computes a function with $2^{k^3}$ pieces that a network with $O(k)$ layers and $o(2^{k})$ units cannot approximate; Eldan-Shamir: a radial function approximable by three layers needs exponential width in two (statement, L2).
6. [NEW] Structure beats the curse. Compositional and hierarchical functions, functions on a low-dimensional manifold, and the estimation rate of Schmidt-Hieber (link to R-ST-03).
7. [NEW] Transformers and expressivity. What fixed-depth attention cannot compute: hard-attention limitations (Hahn), log-precision transformers in uniform $\mathsf{TC}^0$ (Merrill-Sabharwal); positive results for sequence-to-sequence approximation (L1). Scaling laws as the empirical counterpart of approximation rates: neural scaling laws with data-manifold dimension (Bahri et al.), and solvable models (Paquette et al.) (L1).

## Problems
**P1** [discover · construct · tags: APPROXIMATE] @beat-3 — Build, by hand, a ReLU network that approximates $x^2$ on $[0,1]$ to error $4^{-L}$ with $O(L)$ units. Conjecture how many units a one-hidden-layer net needs. *Why:* the reader finds why depth helps.
**P2** [forge · prove · tags: DUALIZE, DENSIFY] @beat-1 — Show that the span of $\{\sigma(a\cdot x+b)\}$ for $\sigma$ a bounded sigmoid is dense in $C([0,1]^d)$, via Hahn-Banach and Fourier uniqueness. *Why:* the classical proof as an instance of DUALIZE.
**P3** [forge · prove · tags: RANDOMIZE, BOUND] @beat-2 — Prove Maurey's lemma and deduce the $O(m^{-1/2})$ rate for functions of the form $\int \sigma(\langle w,x\rangle)\,d\mu(w)$ with $\|\mu\|\le1$. *Why:* the probabilistic method returning in approximation.
**P4** [wield · compute · tags: BOUND] @beat-3 — Count parameters and depth in the construction of multiplication of two numbers from squares, to error $\epsilon$. *Why:* the building block for polynomial approximation.
**P5** [forge · prove · tags: BOUND, STA-T-022] @beat-5 — Show that a network of $k$ ReLU layers with $n$ units total computes at most $(2n/k)^k$ pieces; deduce a depth-separation statement for the sawtooth function. *Why:* the counting step of Telgarsky's theorem.
**P6** [probe · counterexample · tags: STA-P-030] @beat-1 — Show that polynomial activation functions give a finite-dimensional space for fixed degree, so universality needs width growth with degree. *Why:* shows why "not a polynomial" is needed.
**P7** [connect · explain · tags: STA-P-026] @beat-6 — Using the lower bound of beat 4 and the minimax rate of R-ST-03, explain why the same exponent $s/d$ appears and where the equivalence breaks. *Why:* ties approximation to estimation.

## Leaves the reader with
- Terms: ridge function, universal approximation, Barron space, variation norm, linear region, sawtooth, depth separation, $\mathsf{TC}^0$.
- Results: universality iff non-polynomial (kernel: a separating functional vanishes); Barron rate $O(m^{-1/2})$ by sampling; Yarotsky's rate and its optimality; depth separation.

## Removal test
Without this rung D-ML cannot meet approximation and expressivity results, and R-ST-03's final beat and the F1 threads on transformers lose their basis.

## Builder notes
Follow Pinkus for beat 1, DeVore-Hanin-Petrova for beats 2-4, Telgarsky for beat 5. Pitfall: Yarotsky's $\epsilon^{-d/s}$ counts weights, not neurons; keep the two straight. Check P5's counting bound against the paper.
