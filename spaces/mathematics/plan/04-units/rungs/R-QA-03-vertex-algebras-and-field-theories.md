---
id: R-QA-03
title: 'Vertex algebras and topological field theories'
kind: field
hours: 26
requires: [R-QA-02, S35, S09, T07.12]
destinations: [D-QA]
moves_used: [ENCODE, TRANSLATE, CHARACTERIZE, LOCALIZE, TRANSFER, GLUE]
cast: [circle, three-sphere, roots-of-unity, torus]
sources: ['Kac, Vertex Algebras for Beginners, 2nd ed., AMS University Lecture Series 10 (1998)', 'Frenkel and Ben-Zvi, Vertex Algebras and Algebraic Curves, 2nd ed., AMS Mathematical Surveys and Monographs 88 (2004)', 'Kock, Frobenius Algebras and 2D Topological Quantum Field Theories, Cambridge University Press (2004)', 'Huang, Rigidity and modularity of vertex tensor categories, Commun. Contemp. Math. 10 (2008), arXiv:math/0502533', 'Lurie, On the classification of topological field theories, arXiv:0905.0465; Ayala and Francis, The cobordism hypothesis, arXiv:1705.02240']
---
# R-QA-03 Vertex algebras and topological field theories

## Purpose
The reader meets the two algebraic languages of quantum field theory in dimension two and three: vertex algebras, which axiomatize chiral conformal field theory, and extended topological field theories, which axiomatize what depends only on topology. The rung joins them to the modular categories of R-QA-02 and opens the literature on moonshine, vertex algebras from gauge theories, factorization homology and the cobordism hypothesis.

## Reader arrives knowing
- Fusion and modular categories, $S$ and $T$ matrices, Reshetikhin-Turaev (R-QA-02).
- Path integrals, free fields, Atiyah's axioms and Chern-Simons theory at the level of S35.
- Affine Lie algebras and highest-weight modules (S09), the circle and the torus (cast `circle`, `torus`).
- Cohomology and duality (T07.12).

## Narrative arc
- Hook: on a circle, the symmetry algebra of a free boson is an infinite-dimensional Lie algebra, and its characters are modular functions. Algebra of the circle is secretly geometry of the torus.
- Turn: a vertex algebra packs fields and their operator product expansions into one axiom, locality. Under finiteness hypotheses its modules form a modular category.
- Payoff: three theories meet. Chiral conformal field theory, modular tensor categories and 3-dimensional topological field theory give the same data.
- Cliffhanger: the same structures appear from 4-dimensional gauge theories, and categorified link homologies refine the quantum invariants.

## Beats
1. [MOVE:ENCODE] Fields as formal distributions $a(z)=\sum a_{(n)}z^{-n-1}$, locality, the operator product expansion and the vertex algebra axioms (L2: definition, Goddard uniqueness). Heisenberg, lattice vertex algebras, affine vertex algebras $V^k(\mathfrak g)$ and Virasoro (L2); the Heisenberg algebra and lattice case computed (L3).
2. [MOVE:TRANSLATE] Modules, characters and modularity: Zhu's algebra and Zhu's theorem on the modular invariance of characters (statement; L2); rationality and $C_2$-cofiniteness. Delta from beat 1: finiteness hypotheses make the representation theory finite and the characters modular functions on the torus.
3. [NEW] The category of modules and Huang's theorem: for a simple, self-dual, rational, $C_2$-cofinite vertex operator algebra of CFT type, the modules form a modular tensor category (Huang, 2008). Examples: Kazhdan-Lusztig and Finkelberg equivalence between $U_q(\mathfrak g)$ at a root of unity and affine modules (L1). Monstrous moonshine as the first major application (L1).
4. [MOVE:CHARACTERIZE] Topological field theories: a symmetric monoidal functor from a cobordism category; the 2-dimensional case, where theories are exactly commutative Frobenius algebras (L3, using the pair of pants, the cap and the cup). Extended theories and the cobordism hypothesis, as stated by Baez-Dolan and proved by Lurie and by Ayala-Francis (L2 statement, L1 proof; $\infty$-categories as in S12, which is optional).
5. [MOVE:LOCALIZE] Factorization algebras and factorization homology (Ayala-Francis): locally constant factorization algebras on a manifold from $E_n$-algebras, integration over manifolds (L2). Vertex algebras as chiral algebras on a curve, and Costello-Gwilliam factorization algebras for quantum field theory (L1).
6. [MOVE:TRANSFER] Reshetikhin-Turaev as a 3-dimensional theory built from a modular category: surfaces go to Hilbert spaces, $S$ and $T$ give the mapping class group action on the torus (L2); the Rosetta pattern R12 (classical to quantum) gives Chern-Simons as the quantization of flat connections. Quantum groups over surfaces (Ben-Zvi-Brochier-Jordan) and invertible braided categories (Brochier-Jordan-Safronov-Snyder) as the categorical frontier (L1).
7. [MOVE:GLUE] Where the subject goes: vertex algebras attached to 4-dimensional $\mathcal N=2$ superconformal field theories (Beem, Lemos, Liendo, Peelaers, Rastelli, van Rees, 2013), to 3d $\mathcal N=4$ theories (Costello-Gaiotto), the Creutzig-Gaiotto vertex algebras for S-duality; Khovanov homology as the categorification of the Jones polynomial (L1). These are read for statements, and F1 selects the threads.

## Problems
**P1** [forge · compute · tags: ENCODE] @beat-1 — For the Heisenberg vertex algebra compute the OPE $a(z)a(w)\sim 1/(z-w)^2$, find the Virasoro element $\omega=\tfrac12 a_{(-1)}a$ and verify central charge 1. *Why:* the first vertex algebra computed from scratch, and the source of the lattice examples.
**P2** [wield · compute · tags: ENCODE] @beat-2 — Compute the character $\operatorname{tr}q^{L_0-1/24}$ of the Heisenberg vertex algebra and show it is $1/\eta(\tau)$ up to a power of $q$; compute the character of the lattice algebra for $\sqrt2\,\mathbb Z$ and see theta functions. *Why:* makes modularity of characters visible by hand.
**P3** [forge · prove · tags: CHARACTERIZE] @beat-4 — Prove that a 2-dimensional TFT assigns a commutative Frobenius algebra to the circle, using the pair of pants and the cup. Compute the partition function of a genus-$g$ surface. *Why:* the classification theorem at the level of a proof, the model for the cobordism hypothesis.
**P4** [wield · compute · tags: GLUE] @beat-4 — For the group algebra $\mathbb C[G]$ viewed as a Frobenius algebra, compute the genus-$g$ partition function and recover the Frobenius-Mednykh count of homomorphisms from the surface group to $G$. *Why:* the class-and-character counting of T05.11 reappears as a 2d TFT.
**P5** [connect · explain · tags: TRANSFER] @beat-6 — Use the modular category of R-QA-02 to say what a Reshetikhin-Turaev theory assigns to the torus, the sphere with punctures, and why $S$ and $T$ give the mapping class group action. *Why:* ties the matrices to the surface.
**P6** [probe · critique · tags: LOCALIZE] @beat-3 — A proof claims every vertex operator algebra has a modular tensor category of modules. List the hypotheses of Huang's theorem it omits and find an example of a vertex algebra failing each. *Why:* locates the finiteness hypotheses doing the work.

## Leaves the reader with
- Terms: vertex algebra, OPE, locality, Zhu algebra, rational, $C_2$-cofinite, Frobenius algebra, extended TFT, cobordism hypothesis, factorization algebra, factorization homology.
- Results: Zhu's modular invariance of characters; Huang's modularity of the module category; 2d TFTs are commutative Frobenius algebras; the cobordism hypothesis (Lurie, Ayala-Francis).

## Removal test
Without it D-QA stops at algebra, and nothing connects the algebra to conformal field theory, topological field theory or the physics-inspired papers that now drive the field.

## Builder notes
Kac for beats 1 and 2, Frenkel-Ben-Zvi for geometry of vertex algebras, Kock for beat 4, the introductions of Lurie and Ayala-Francis for the rest of beat 4 and beat 5. Never prove Huang's theorem. Check at build time whether the hypotheses of Huang's theorem have been weakened, and read the named 2013 to 2018 papers by abstract only.
