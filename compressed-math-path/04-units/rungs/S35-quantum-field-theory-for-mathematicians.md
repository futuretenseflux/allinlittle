---
id: S35
title: 'Quantum field theory for mathematicians'
kind: shared
hours: 24
requires: [T09.04, T08.09, T08.08]
destinations: [D-MP, D-QA, D-GT, D-SG, D-AG, D-RT]
moves_used: [SYMMETRIZE, ENCODE, DOUBLE-COUNT, APPROXIMATE, TRANSFER, CHARACTERIZE, BOUND]
cast: [oscillator, gaussian-bell, string-drum-rod, figure-eight, torus]
sources: ['Folland, Quantum Field Theory: A Tourist Guide for Mathematicians, Mathematical Surveys and Monographs 149, AMS, 2008', 'Deligne, Etingof, Freed, Jeffrey, Kazhdan, Morgan, Morrison and Witten (eds.), Quantum Fields and Strings: A Course for Mathematicians, AMS and IAS, 1999', 'Atiyah, Topological quantum field theories, Publications Mathematiques de l''IHES 68 (1988) 175-186', 'Witten, Quantum field theory and the Jones polynomial, Communications in Mathematical Physics 121 (1989) 351-399', 'Frenkel and Ben-Zvi, Vertex Algebras and Algebraic Curves, 2nd ed., Mathematical Surveys and Monographs 88, AMS, 2004', 'Schottenloher, A Mathematical Introduction to Conformal Field Theory, 2nd ed., Lecture Notes in Physics 759, Springer, 2008', 'Hori, Katz, Klemm, Pandharipande, Thomas, Vafa, Vakil and Zaslow, Mirror Symmetry, Clay Mathematics Monographs 1, AMS, 2003']
---
# S35 Quantum field theory for mathematicians

## Purpose
The reader learns what physicists mean by a quantum field theory and which parts of it are mathematics today: free fields and Fock space, Gaussian integrals and Feynman diagrams as combinatorics, the idea of renormalization, gauge theory, two-dimensional conformal field theory and vertex algebras, and topological field theories. Afterwards the reader can follow the physical motivation in papers on knot invariants, mirror symmetry, vertex algebras, gauge-theoretic invariants and geometric Langlands, and knows what is proved and what is not.

## Reader arrives knowing
- Lagrangian and Hamiltonian mechanics, Noether's theorem, Minkowski space and the Lorentz group (T08.09).
- Self-adjoint operators, Stone's theorem, the harmonic oscillator by ladder operators (T09.04).
- Connections, curvature, gauge transformations, Chern classes (T08.08).
- Multivariate normal laws and characteristic functions (T06.09); distributions (T06.07).

## Narrative arc
- Hook: A vibrating string is infinitely many oscillators. Quantize each, and the vacuum has infinite energy. Something must be thrown away, and the rules for throwing it away are the subject.
- Turn: The path integral is not defined, but its Gaussian part is: all of perturbation theory is Wick's theorem, and Feynman diagrams are the bookkeeping of pairings.
- Payoff: When the theory does not see a metric, the path integral becomes a functor from cobordisms to vector spaces; Chern-Simons theory explains the Jones polynomial of S18 as a three-dimensional invariant.

## Beats
1. [MOVE:SYMMETRIZE] Classical field theory: action functionals, Euler-Lagrange equations as PDE (Klein-Gordon, Maxwell), Noether currents and the stress-energy tensor; Poincare symmetry.
2. [TRANSFER:R12] Canonical quantization of the free scalar field as an infinite family of oscillators; Fock space, creation and annihilation operators, normal ordering; the vacuum energy divergence. Kernel: each Fourier mode is an independent oscillator.
3. [MOVE:ENCODE] Gaussian integrals and Wick's theorem in finite dimensions; the perturbative expansion of $\int e^{-S(x)/\hbar}dx$; Feynman diagrams with weights $1/|\operatorname{Aut}\Gamma|$; logarithm keeps connected diagrams. Kernel: moments of a Gaussian are sums over pairings.
4. [MOVE:APPROXIMATE] Path integrals as heuristic; Euclidean and Minkowski signature; divergent loop integrals, regularization, counterterms, running couplings; Wilson's effective field theory view (L1); Osterwalder-Schrader axioms (L1).
5. [MOVE:BOUND] Gauge theories: the Yang-Mills action, gauge invariance, instantons as self-dual connections, the instanton number as a Chern class; Faddeev-Popov (L1). Donaldson and Seiberg-Witten invariants as outcomes (L1).
6. [NEW] Two-dimensional conformal field theory (L2): the Witt algebra and its central extension, the Virasoro algebra; operator product expansions; vertex algebra axioms; the Heisenberg vertex algebra; lattice vertex algebras (L1).
7. [MOVE:CHARACTERIZE] Topological field theories by Atiyah's axioms: symmetric monoidal functors from cobordisms to vector spaces; two-dimensional TQFTs are commutative Frobenius algebras (L3 with the cobordism generators stated). Chern-Simons theory and Witten's account of the Jones polynomial (L1 to L2); Reshetikhin-Turaev as the rigorous construction (L1). Mirror symmetry stated (L1).

## Problems
**P1** [forge · compute · tags: ENCODE] @beat-3 — For a centered Gaussian on $\mathbb{R}^n$ with covariance $C$, prove that $\mathbb E[x_{i_1}\cdots x_{i_{2k}}]$ is the sum over pairings of products of entries of $C$. Count the pairings, $(2k-1)!!$. *Why:* the whole of perturbation theory rests on this.
**P2** [wield · compute · tags: DOUBLE-COUNT] @beat-3 — For $Z(g)=\int e^{-x^2/2-gx^4/24}\,dx/\sqrt{2\pi}$ as a formal series, show the coefficient of $g$ is $-1/8$ and that of $g^2$ is $35/384=1/128+1/48+1/16$, and match each term to a graph with four-valent vertices and weight $1/|\operatorname{Aut}\Gamma|$. *Why:* Feynman diagrams as a double count, checked by hand.
**P3** [connect · compute · tags: TRANSFER] @beat-2 — Write the free scalar field on a circle of length $L$ as oscillators of frequency $\omega_k=\sqrt{(2\pi k/L)^2+m^2}$, compute the formal vacuum energy $\sum\omega_k/2$, see that it diverges, and explain what normal ordering does. *Why:* the string of the cast, quantized.
**P4** [forge · prove · tags: SYMMETRIZE] @beat-1 — Derive the conserved current of the complex scalar field $\mathcal L=|\partial\phi|^2-m^2|\phi|^2$ under $\phi\mapsto e^{i\theta}\phi$ and verify conservation from the field equations. *Why:* Noether's theorem from T08.09, now for fields.
**P5** [wield · compute · tags: BOUND] @beat-5 — On a closed oriented 4-manifold, split $F=F^++F^-$ into self-dual and anti-self-dual parts and show $\|F\|^2\ge c\,\bigl|\int\operatorname{tr}(F\wedge F)\bigr|$ for a constant $c>0$, with equality exactly when $F=\pm{*F}$. *Why:* instantons minimize the Yang-Mills action in their topological class.
**P6** [wield · prove · tags: CHARACTERIZE] @beat-6 — Verify that $[L_m,L_n]=(m-n)L_{m+n}+\tfrac{c}{12}(m^3-m)\delta_{m+n,0}$ satisfies the Jacobi identity. *Why:* the central extension that makes conformal field theory interesting.
**P7** [forge · prove · tags: CHARACTERIZE] @beat-7 — Show that a two-dimensional TQFT gives a commutative Frobenius algebra $A=Z(S^1)$, and compute $Z(T^2)=\dim A$. *Why:* the classification of 2D TQFTs, the first theorem of the functorial view.

## Leaves the reader with
- Terms: action, field, Noether current, Fock space, normal ordering, Wick's theorem, Feynman diagram, symmetry factor, regularization, counterterm, renormalization, effective field theory, Yang-Mills, instanton, Virasoro algebra, central charge, vertex algebra, TQFT, Frobenius algebra, Chern-Simons theory, mirror symmetry.
- Notation: $S[\phi]$, $a_k$, $a_k^*$, $:\ :$, $\langle\ \rangle$, $|\operatorname{Aut}\Gamma|$, $F^\pm$, $L_n$, $c$, $Y(a,z)$, $Z\colon\operatorname{Cob}_n\to\operatorname{Vect}$.
- Results: Wick's theorem (differentiate the Gaussian generating function). Diagram expansion (expand the exponential; pairings become graphs). Instanton bound (Pythagoras for $F^\pm$). Virasoro is the unique nontrivial central extension of Witt (L2). 2D TQFT equals commutative Frobenius algebra (pants and discs generate). Witten's Jones polynomial and mirror symmetry (statements).

## Removal test
D-MP loses its standard entry to field theory; D-QA loses the source of vertex algebras and TQFTs; D-GT loses the origin of quantum invariants and gauge-theoretic invariants; D-SG and D-AG lose the motivation for Gromov-Witten theory and mirror symmetry; D-RT loses the physics behind geometric Langlands.

## Builder notes
Folland for beats 1 to 4 (it says plainly what is and is not rigorous); the Deligne et al. volumes (Etingof's and Kazhdan's lectures) for beat 3 and for perspective; Frenkel and Ben-Zvi chapters 1 to 5 and Schottenloher for beat 6; Atiyah's paper and Witten's paper for beat 7. Pitfall: the rung must mark which statements are theorems, which are physics predictions now proved (for example the mirror-symmetry count of rational curves on the quintic), and which remain conjectural. Fix the normalization of the instanton number in P5 before building.
