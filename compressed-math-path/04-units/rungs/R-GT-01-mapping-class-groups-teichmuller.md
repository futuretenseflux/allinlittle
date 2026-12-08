---
id: R-GT-01
title: 'Surfaces, mapping class groups and Teichmuller theory'
kind: field
hours: 22
requires: [S19, S18, T07.05, T08.07]
destinations: [D-GT, D-GR]
moves_used: [SYMMETRIZE, DEFORM, LINEARIZE, COMPACTIFY, TRANSLATE, GLUE]
cast: [torus, hyperbolic-plane, matrices-2x2, figure-eight]
sources: ['Farb and Margalit, A Primer on Mapping Class Groups, Princeton University Press, 2012', 'Fathi, Laudenbach and Poenaru, Thurston''s Work on Surfaces, Princeton University Press, 2012', 'Hubbard, Teichmuller Theory and Applications to Geometry, Topology and Dynamics, vol. 1, Matrix Editions, 2006', 'Wright, A tour through Mirzakhani''s work on moduli spaces of Riemann surfaces, arXiv:1905.01753']
---
# R-GT-01 Surfaces, mapping class groups and Teichmuller theory

## Purpose
Every 3-manifold is glued from surfaces and every fibered 3-manifold, open book and Lefschetz fibration is a surface plus a symmetry. The reader learns to work with the group of symmetries of a surface, the space of hyperbolic structures it acts on, and the curve complex that coarsens that action. Afterwards the reader can read papers on fibered knots, Heegaard splittings, big mapping class groups and Teichmuller dynamics.

## Reader arrives knowing
- Hyperbolic structures on closed surfaces, Gauss-Bonnet, the hyperbolic plane and its isometries (T07.05, T08.07, `hyperbolic-plane`).
- Cayley graphs, quasi-isometry, hyperbolic groups, groups acting on trees (S19).
- Heegaard splittings, mapping tori, hyperbolic structures on 3-manifolds, Mostow rigidity (S18).
- The fundamental group of a surface and van Kampen (T07.08).

## Narrative arc
- Hook: the torus has symmetry group $SL_2(\mathbb{Z})$, and a matrix is elliptic, parabolic or hyperbolic according to its trace. Does a genus-2 surface have a trichotomy of its own?
- Turn: Thurston's classification: every symmetry is periodic, reducible or pseudo-Anosov. The torus case is the template; the general case needs a space on which the group acts.
- Payoff: the mapping torus of a pseudo-Anosov map is hyperbolic, so dynamics of a surface map is geometry of a 3-manifold.
- Cliffhanger: the quotient of Teichmuller space by the group is the moduli space of curves; counting closed geodesics on it is a problem about ergodic theory of flows on moduli space.

## Beats
1. [NEW] (L3) Simple closed curves and geometric intersection number; the bigon criterion; the Alexander method (a symmetry is determined by its action on a finite set of curves). Kernel: a bigon between two curves can be removed by an isotopy that lowers intersection.
2. [NEW] (L2) The mapping class group $\operatorname{Mod}(S)$: Dehn twists, braid and lantern relations, the Dehn-Lickorish generation theorem, the Birman exact sequence and point pushing. Kernel: cut along a curve and induct on complexity. The Dehn-Nielsen-Baer theorem, $\operatorname{Mod}(S)\cong\operatorname{Out}(\pi_1 S)$, stated, with the idea via boundary at infinity.
3. [MOVE:LINEARIZE] The torus first: $\operatorname{Mod}(T^2)=SL_2(\mathbb{Z})$ (cast `matrices-2x2`) acts on the line of slopes; the three types of matrices. Then the Nielsen-Thurston classification (L2: statement, idea through the measured-foliation boundary of Teichmuller space). Kernel: a hyperbolic matrix has two invariant foliations stretched and shrunk.
4. [MOVE:DEFORM] Teichmuller space as marked hyperbolic metrics up to isotopy; Fenchel-Nielsen coordinates giving a cell of dimension $6g-6$; the Teichmuller metric through quadratic differentials (L2); the Weil-Petersson metric (L1). Mod acts properly discontinuously.
5. [MOVE:SYMMETRIZE] Mod acts on the curve complex; Masur-Minsky: it is Gromov hyperbolic (L1: statement), pseudo-Anosovs are exactly the loxodromic elements. Contrast with Mod being neither hyperbolic nor a lattice; Harer's virtual cohomological dimension; Ivanov's theorem that Aut of the curve complex is Mod (L1).
6. [MOVE:GLUE] Mapping tori and open books: Thurston's theorem that the mapping torus of $f$ is hyperbolic exactly when $f$ is pseudo-Anosov (statement; proof idea via double limit theorem is L1). Thurston norm and fibered faces (L2). Open book decompositions from a surface and a monodromy (needed in R-GT-04). Dehn twist factorizations and Lefschetz fibrations (L1).
7. [MOVE:COMPACTIFY] The moduli space and its dynamics: Mirzakhani's count of simple closed geodesics, growth like $L^{6g-6}$; the $SL_2(\mathbb{R})$ action on strata of abelian differentials and the Eskin-Mirzakhani-Mohammadi orbit-closure theorem (L1: statements only). Big mapping class groups of infinite-type surfaces (L1).

## Problems
**P1** [discover · compute · tags: SYMMETRIZE, LINEARIZE] @beat-3 — Classify the elements of $SL_2(\mathbb{Z})$ of trace $0$, $\pm1$, $\pm2$ and $>2$ by how they act on the torus; find the invariant foliations of $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and the stretch factor. *Why:* creates the three-way classification before the general theorem.
**P2** [forge · prove · tags: DEFORM] @beat-1 — Prove that two transverse simple closed curves on a surface that form no bigon realize their geometric intersection number. *Why:* the core lemma behind every curve argument in the field.
**P3** [wield · prove · tags: SYMMETRIZE] @beat-2 — Show that the twist about a nonseparating curve has infinite order and that twists about disjoint curves commute; derive the braid relation for twists about curves meeting once. *Why:* the relations are the language of every later factorization.
**P4** [wield · compute · tags: COMPUTE, GLUE] @beat-6 — Write the monodromy of the trefoil's fibration as a product of two twists on a once-punctured torus and compute its action on $H_1$. *Why:* connects `figure-eight` to fibered knots and prepares open books.
**P5** [probe · counterexample · tags: SYMMETRIZE] @beat-5 — Show that $\operatorname{Mod}(S)$ is not hyperbolic for genus at least 2 by finding a copy of $\mathbb{Z}^{3g-3}$ inside it. *Why:* marks where the analogy with the hyperbolic plane fails.
**P6** [connect · explain · tags: TRANSLATE] @beat-4 — Count parameters for Fenchel-Nielsen coordinates on a closed genus-$g$ surface and match with the dimension of the space of quadratic differentials. *Why:* ties hyperbolic structures to complex structures.
**P7** [probe · critique · tags: COMPACTIFY] @beat-7 — A claimed proof of Mirzakhani's count treats Mod-orbits of curves as lattice points in $\mathbb{R}^{6g-6}$ of a fixed norm. Say which structure is missing and what the actual counting measure is. *Why:* separates the geometric statement from its ergodic proof.

## Leaves the reader with
- Terms: geometric intersection number, Dehn twist, Mod, pseudo-Anosov, measured foliation, Teichmuller space, curve complex, moduli space, open book.
- Results: Dehn-Lickorish generation; Dehn-Nielsen-Baer; Nielsen-Thurston classification; the curve complex is hyperbolic (statement); mapping tori are hyperbolic exactly for pseudo-Anosov maps (statement).

## Removal test
Without it D-GT loses mapping-class-group and Teichmuller papers, open books (contact topology) and Lefschetz fibrations, and D-GR loses the main non-linear-group example beside lattices.

## Builder notes
Follow Farb-Margalit for beats 1 to 5, Fathi-Laudenbach-Poenaru for the foliation picture, Wright for beat 7. Pitfall: pseudo-Anosov means two transverse measured foliations with stretch factor, not just infinite order. Check current statements for the Masur-Minsky theorem and for what is known about residual finiteness and linearity of Mod (linearity is open in genus at least 3 at the time of writing; verify).
