---
id: R-MP-04
title: 'Integrable systems and exactly solved models'
kind: field
hours: 22
requires: [S09, S26, T08.09, T09.09]
destinations: [D-MP]
moves_used: [TRANSLATE, LINEARIZE, SYMMETRIZE, ENCODE, FIX]
cast: [oscillator, matrices-2x2, torus]
sources: ['Babelon, Bernard and Talon, Introduction to Classical Integrable Systems, Cambridge University Press, 2003', 'Faddeev and Takhtajan, Hamiltonian Methods in the Theory of Solitons, Springer, 1987', 'Drazin and Johnson, Solitons: an Introduction, Cambridge University Press, 1989', 'Baxter, Exactly Solved Models in Statistical Mechanics, Academic Press, 1982', 'Deift, Orthogonal Polynomials and Random Matrices: a Riemann-Hilbert Approach, Courant Lecture Notes 3, 1999', 'Arnold, Mathematical Methods of Classical Mechanics, 2nd ed., Springer, 1989']
---
# R-MP-04 Integrable systems and exactly solved models

## Purpose
The reader understands what makes a classical or quantum system exactly solvable, can use a Lax pair, the inverse scattering transform and the Yang-Baxter equation, and can read current work on integrable probability, Bethe ansatz, Riemann-Hilbert problems and the integrable structures hidden in gauge theory. It is the on-ramp to integrable systems in mathematical physics.

## Reader arrives knowing
- Hamiltonian mechanics, Poisson brackets, symplectic manifolds and conserved quantities (T08.09, T09.09).
- Schrodinger operators on the line, spectrum and bound states (S26).
- Semisimple Lie algebras, roots, the standard representations of $\mathfrak{sl}_2$ and $\mathfrak{sl}_n$ (S09).
- The harmonic oscillator, as the first system with a complete set of conserved quantities.

## Narrative arc
- Hook: In 1834 Russell followed a solitary wave on a canal for miles without it changing shape. The equation behind it, KdV, is nonlinear and has no business behaving like a linear wave.
- Stakes: A system with as many independent conserved quantities as degrees of freedom is solved by quadrature (Liouville-Arnold). The surprise is that infinite-dimensional systems such as KdV also have enough.
- Turn: The hidden conserved quantities are spectral. A Lax pair $\dot L=[B,L]$ makes the spectrum of $L$ an invariant, and for KdV the scattering data of $L=-\partial_x^2+u$ evolves linearly.
- Payoff: Solitons, and the same architecture in quantum mechanics: the Yang-Baxter equation, commuting transfer matrices and the Bethe ansatz for spin chains and vertex models.
- Cliffhanger: The distributions of the largest eigenvalues of random matrices solve Painleve equations. Is that the same story?

## Beats
1. [RETURN:oscillator] Liouville-Arnold theorem: a Hamiltonian system with $n$ independent commuting integrals on a $2n$-dimensional symplectic manifold has compact level sets that are tori, and action-angle coordinates (L3 statement, L2 proof idea). Kepler and the oscillator as examples.
2. [MOVE:FIX] Lax pairs: if $\dot L=[B,L]$ then $L(t)$ is conjugate to $L(0)$ and the spectrum is conserved. The Toda chain in Flaschka variables; conserved quantities $\operatorname{tr}L^k$; the algebraic reason through a splitting of a Lie algebra (Adler-Kostant-Symes; L2).
3. [MOVE:TRANSLATE] The KdV equation $u_t-6uu_x+u_{xxx}=0$: the soliton solution, the Lax pair with $L=-\partial_x^2+u$, scattering data and their linear evolution, the inverse scattering method and reflectionless potentials (L2).
4. [MOVE:ENCODE] Riemann-Hilbert problems: the inverse problem as a matrix factorization on the real line; nonlinear steepest descent and the long-time asymptotics of KdV (L1). Link to orthogonal polynomials, random matrices and the Painleve equations (L1).
5. [MOVE:SYMMETRIZE] Quantum integrability: the Yang-Baxter equation for $R(u)=u+\eta P$ on $\mathbb C^2\otimes\mathbb C^2$; the monodromy matrix and commuting transfer matrices; the six-vertex model and the XXZ spin chain (L2). Where the quantum group $U_q(\mathfrak{sl}_2)$ of S36 enters (optional).
6. [NEW] Bethe ansatz: coordinate form for one and two magnons in the XXX chain, the Bethe equations and their solutions; algebraic Bethe ansatz in outline (L2); string solutions and the thermodynamic limit (L1).
7. [NEW] Integrability in geometry and gauge theory: Hitchin systems, Seiberg-Witten curves and Calogero-Moser systems as integrable systems on moduli spaces; why the same curve appears on both sides (L1). Classical limits, quantization conditions and spectral curves.

## Problems
**P1** [forge · prove · tags: DYN-T-016] @beat-2 — If $L$ and $B$ are matrices with $B$ skew-adjoint and $\dot L=[B,L]$, show $L(t)=U(t)L(0)U(t)^{-1}$ with $U$ unitary and conclude that $\operatorname{tr}L^k$ is conserved. *Why:* the engine of the whole approach in two lines.
**P2** [forge · compute · tags: COMPUTE] @beat-2 — For $H=\tfrac12\sum p_n^2+\sum e^{q_n-q_{n+1}}$ put $a_n=\tfrac12e^{(q_n-q_{n+1})/2}$, $b_n=-\tfrac12p_n$ and show $\dot a_n=a_n(b_{n+1}-b_n)$, $\dot b_n=2(a_n^2-a_{n-1}^2)$. *Why:* the change of variables that exposes the Lax pair.
**P3** [wield · compute · tags: PDE-T-038] @beat-3 — Check that $u=-\tfrac c2\operatorname{sech}^2\bigl(\tfrac{\sqrt c}{2}(x-ct)\bigr)$ solves $u_t-6uu_x+u_{xxx}=0$. Find how speed depends on height. *Why:* the first soliton and the nonlinear fact that taller means faster.
**P4** [wield · compute · tags: COMPUTE] @beat-3 — Show $\operatorname{sech}x$ is an eigenfunction of $-\partial_x^2-2\operatorname{sech}^2x$ with eigenvalue $-1$. Relate it to the soliton of P3 at $c=4$. *Why:* the soliton is a bound state of its own Lax operator.
**P5** [forge · compute · tags: COMPUTE] @beat-3 — With $L=-\partial_x^2+u$ and $B=-4\partial_x^3+6u\partial_x+3u_x$, compute $[B,L]$ and show $L_t=[B,L]$ is equivalent to $u_t=6uu_x-u_{xxx}$. *Why:* the Lax pair for KdV, verified by hand once.
**P6** [forge · prove · tags: SYMMETRIZE] @beat-5 — Let $P$ swap the two factors of $\mathbb C^2\otimes\mathbb C^2$ and $R(u)=u+\eta P$. Prove the Yang-Baxter equation $R_{12}(u-v)R_{13}(u)R_{23}(v)=R_{23}(v)R_{13}(u)R_{12}(u-v)$ on $(\mathbb C^2)^{\otimes3}$. *Why:* the algebraic identity behind every exactly solved vertex model.
**P7** [wield · compute · tags: LINEARIZE] @beat-6 — On a ring of $L$ sites let $H=\sum_j(1-P_{j,j+1})$ act on states with one flipped spin. Find all eigenvalues $2-2\cos k$ and the allowed $k$. Then write the two-magnon ansatz and see where the two-body interaction enters. *Why:* the base case of the Bethe ansatz.

## Leaves the reader with
- Terms: action-angle variables, Lax pair, isospectral flow, soliton, scattering data, inverse scattering, Riemann-Hilbert problem, Yang-Baxter equation, transfer matrix, Bethe equations, spectral curve.
- Results: Liouville-Arnold (statement, idea). Isospectrality of Lax flows (proved). KdV Lax pair and soliton (verified). Yang-Baxter for the rational $R$-matrix (proved). One-magnon spectrum.

## Removal test
Without this rung, D-MP loses the whole exactly solvable thread (and D-QA and D-PR lose their link to integrable models): Bethe ansatz, solitons and integrable probability cannot be read.

## Builder notes
Follow Babelon-Bernard-Talon for beats 1 and 2, Drazin-Johnson for beat 3, Deift for beat 4, Baxter and Faddeev's Les Houches lectures for beats 5 and 6. Fix one sign convention for KdV and keep it (the problems use $u_t-6uu_x+u_{xxx}=0$). For beat 7, defer to the destination file's surveys; check at build time the current state of the rigorous Bethe-ansatz results for the six-vertex and random-cluster models.
