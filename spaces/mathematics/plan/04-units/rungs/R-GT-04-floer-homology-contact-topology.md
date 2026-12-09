---
id: R-GT-04
title: 'Floer homology and contact three-manifolds'
kind: field
hours: 24
requires: [R-GT-03, R-GT-02, S17]
destinations: [D-GT]
moves_used: [DEFORM, COMPACTIFY, OBSTRUCT, TRANSLATE, GLUE, COMPUTE]
cast: [three-sphere, torus, circle]
sources: ['Ozsvath and Szabo, Holomorphic disks and topological invariants for closed three-manifolds, arXiv:math/0101206 (Annals of Mathematics 159, 2004)', 'Kronheimer and Mrowka, Monopoles and Three-Manifolds, Cambridge University Press, 2007', 'Lipshitz, Ozsvath and Thurston, Bordered Heegaard Floer homology: invariance and pairing, arXiv:0810.0687', 'Hanselman, Rasmussen and Watson, Bordered Floer homology for manifolds with torus boundary via immersed curves, arXiv:1604.03466', 'Geiges, An Introduction to Contact Topology, Cambridge University Press, 2008', 'Hutchings, Taubes''s proof of the Weinstein conjecture in dimension three, arXiv:0906.2444']
---
# R-GT-04 Floer homology and contact three-manifolds

## Purpose
The reader learns what a Floer homology is and meets the three that organize three-dimensional topology: Heegaard, monopole and instanton. Then the reader learns bordered methods, which compute them by cutting along surfaces, and contact structures, which link 3-manifold topology to symplectic geometry and dynamics. After it the reader can read the frontier papers on homology cobordism, concordance and tight contact structures.

## Reader arrives knowing
- Seiberg-Witten equations, compactness, the moduli space (R-GT-03).
- Knot Floer homology and grid diagrams (R-GT-02).
- Symplectic manifolds, Lagrangian submanifolds, pseudoholomorphic curves and bubbling (S17).
- Morse homology and gradient flows (T08.02).
- Open books, mapping classes (R-GT-01).

## Narrative arc
- Hook: Morse homology counts flow lines of a function; a Floer homology counts flow lines of a function on an infinite-dimensional space, and the flow lines are solutions of a PDE.
- Turn: Ozsvath-Szabo's Heegaard Floer homology, built from holomorphic discs in a symmetric product, gives invariants of 3-manifolds with a combinatorial flavor, equivalent to monopole Floer homology.
- Payoff: bordered Floer homology and immersed curves reduce a 3-manifold with torus boundary to curves on a torus, and gluing is intersection of curves.
- Cliffhanger: contact structures on 3-manifolds come in two kinds, flexible and rigid; the rigid ones are detected by Floer theory.

## Beats
1. [MOVE:DEFORM] (L3 then L2) Morse homology of a closed manifold recast: critical points, flow lines, compactification by broken lines, $\partial^2=0$ by boundaries of 1-dimensional moduli spaces. Lagrangian intersection Floer homology (L2), with bubbling as the new obstruction. Kernel: $\partial^2$ counts the ends of a 1-manifold.
2. [NEW] Heegaard Floer homology (L2): Heegaard diagrams, tori in the symmetric product, $\widehat{HF}$ and the spin$^c$ decomposition; computations for $S^3$, lens spaces; the surgery exact triangle and the correction term $d$. Kernel: a surgery triangle is the long exact sequence of a cone of cobordism maps.
3. [MOVE:TRANSLATE] Monopole and instanton Floer homology (L1 to L2): equivalence $\widehat{HM}\cong\widehat{HF}$ (Kutluhan-Lee-Taubes; Colin-Ghiggini-Honda; Taubes); Pin(2) equivariance; instanton Floer homology; what each theory does best.
4. [MOVE:GLUE] Bordered Floer homology and immersed curves (L2): a 3-manifold with torus boundary gives a collection of curves in the punctured torus; the pairing theorem: $\widehat{HF}$ of a closed manifold is Lagrangian Floer homology of the two curves. Compute for knot complements and Dehn fillings of the trefoil.
5. [MOVE:OBSTRUCT] Homology cobordism and concordance via Floer theory (L1 to L2): the homology cobordism group, invariants $d$, involutive refinements; Dai-Hom-Stoffregen-Truong (arXiv:1810.06145): an infinite-rank summand; consequences for the Rokhlin homomorphism and Manolescu's disproof of the triangulation conjecture.
6. [NEW] Contact three-manifolds (L2): contact structures, Darboux, Legendrian and transverse knots with the Bennequin inequality; overtwisted structures and Eliashberg's classification as a homotopy statement (flexible); tight structures and convex surface theory (L2); Giroux correspondence between contact structures and open books (R-GT-01).
7. [MOVE:COMPACTIFY] Contact invariants and dynamics (L1): the Ozsvath-Szabo contact class in $\widehat{HF}$ and its vanishing on overtwisted structures; embedded contact homology and Taubes's proof of the Weinstein conjecture in dimension three (every Reeb vector field has a closed orbit); the Floer-theoretic meaning of tightness.

## Problems
**P1** [discover · compute · tags: COMPUTE] @beat-1 — Compute Morse homology of the height function on the torus and show the boundary map vanishes by counting flow lines. *Why:* the baseline for every Floer count.
**P2** [forge · prove · tags: OBSTRUCT] @beat-1 — Prove $\partial^2=0$ for Morse homology by identifying the ends of 1-dimensional moduli spaces. *Why:* the template for $\partial^2=0$ in all Floer theories.
**P3** [wield · compute · tags: COMPUTE] @beat-2 — Compute $\widehat{HF}$ of a lens space from a genus-1 Heegaard diagram. *Why:* the first honest Floer computation.
**P4** [wield · compute · tags: GLUE] @beat-4 — Draw the immersed curve of the trefoil complement, fill along slopes $0$ and $+1$ and read off the rank of $\widehat{HF}$. *Why:* the immersed-curve calculus in a worked case.
**P5** [forge · prove · tags: OBSTRUCT] @beat-6 — Prove the Bennequin inequality for a Legendrian knot in the standard contact $\mathbb{R}^3$ via Thurston-Bennequin and rotation numbers, in the form given in Geiges. *Why:* the simplest constraint on contact topology.
**P6** [connect · explain · tags: TRANSLATE] @beat-3 — Compare three Floer homologies of $S^3$ and of a homology sphere by what they count and what they are known to agree on. *Why:* keeps the three theories separate.
**P7** [probe · conjecture · tags: OBSTRUCT] @beat-7 — State the Weinstein conjecture and explain why the 3-dimensional proof does not extend to higher dimensions. *Why:* a boundary of current knowledge.

## Leaves the reader with
- Terms: Floer homology, Heegaard diagram, correction term, immersed curve, bordered algebra, contact structure, Legendrian knot, overtwisted, tight, open book, Reeb vector field.
- Results: surgery exact triangle; pairing theorem (statement); $d$ and homology cobordism; Eliashberg's overtwisted classification (statement); Giroux correspondence (statement).

## Removal test
D-GT loses Floer theory, contact topology and the entry to the 3-manifold invariants literature; D-SG loses its 3-dimensional contact corner.

## Builder notes
Beats 2 and 4 must be tied to opened sources, not paraphrase. Keep the analysis in beat 1 to compactness and gluing statements; no full transversality. Check the status of Floer theory on higher-dimensional contact manifolds before describing the Weinstein conjecture.
