---
id: S15
title: 'Automorphic forms and representations'
kind: shared
hours: 26
requires: [T10.11, S13, S09]
destinations: [D-NTA, D-NTB, D-RT]
moves_used: [TRANSLATE, SPLIT, SYMMETRIZE, DUALIZE, LOCALIZE, COMPLETE]
cast: [zeta, cubics, padics, matrices-2x2, gaussian-bell, hyperbolic-plane]
sources: ['Bump, Automorphic Forms and Representations, Cambridge Studies in Advanced Mathematics 55, 1997, ch. 1-4', 'Tate, Fourier analysis in number fields and Hecke''s zeta-functions, in Cassels and Fröhlich (eds.), Algebraic Number Theory, Academic Press, 1967, ch. XV', 'Gelbart, Automorphic Forms on Adele Groups, Annals of Mathematics Studies 83, Princeton University Press, 1975', 'Diamond and Shurman, A First Course in Modular Forms, GTM 228, Springer, 2005, ch. 5-9', 'Gelbart, An elementary introduction to the Langlands program, Bulletin of the AMS 10 (1984), 177-219', 'Goldfeld and Hundley, Automorphic Representations and L-Functions for the General Linear Group, vol. I, Cambridge Studies in Advanced Mathematics 129, 2011']
---
# S15 Automorphic forms and representations

## Purpose
T10.11 left the reader with classical modular forms, Hecke operators and $L$-functions, and the
modularity theorem as a statement. This rung moves the same objects to the adeles, where number
theory and representation theory share one language, and states the Langlands program precisely
enough to read its papers. Afterwards the reader can pass between classical forms and adelic
automorphic representations, compute local factors, read Tate's thesis as the $GL_1$ case of a
general theory, and say which cases of functoriality and reciprocity are known.

## Reader arrives knowing
- Modular forms, Hecke operators, eigenforms, $L(f,s)$ and its functional equation (L2), congruence subgroups, the modularity theorem (L1) (T10.11).
- Galois cohomology, ideles, local and global class field theory (S13).
- Semisimple Lie algebras, compact groups, Peter-Weyl, highest weights (S09).
- Fourier analysis on $\mathbb R$ and Poisson summation (T06.07); $p$-adic numbers (T10.02); Haar measure (T08.04).

## Narrative arc
- Hook: Riemann's functional equation for $\zeta$, Hecke's for $L(f,s)$, and Dirichlet's for $L(s,\chi)$ were three separate theta-function tricks. Is there one proof?
- Turn: on the adeles every place is treated alike; Poisson summation on $\mathbb A/\mathbb Q$ gives all $GL_1$ functional equations at once, and modular forms become vectors in representations of $GL_2(\mathbb A)$ that factor over the places.
- Payoff: the local-global structure of automorphic representations, local factors, and the Langlands correspondence as the conjectural dictionary with Galois representations, of which class field theory is the $GL_1$ case.

## Beats
1. [MOVE:COMPLETE] Adeles in earnest: $\mathbb A_\mathbb Q$ as a restricted product; $\mathbb Q$ discrete and cocompact in $\mathbb A$; self-duality of $\mathbb A$ and of $\mathbb Q_p$; $\mathbb A^\times=\mathbb Q^\times\cdot(\mathbb R_{>0}\times\hat{\mathbb Z}^\times)$; Hecke characters, and Dirichlet characters among them; strong approximation for $SL_2$ (L2).
2. [MOVE:DUALIZE] Tate's thesis: local zeta integrals $Z(f,\chi,s)$, local functional equations, global Poisson summation, meromorphic continuation and functional equation of Hecke $L$-functions (L3 over $\mathbb Q$; kernel: Poisson summation on $\mathbb A/\mathbb Q$ plus multiplicative integration over the idele class group).
3. [MOVE:TRANSLATE] Modular forms as functions on $GL_2(\mathbb Q)\backslash GL_2(\mathbb A)$: the dictionary via strong approximation; cusp forms, the cuspidal spectrum and its discreteness (L2); the space $L^2_{\mathrm{cusp}}$ as a representation.
4. [MOVE:LOCALIZE] Automorphic representations of $GL_2$; the tensor product theorem $\pi=\bigotimes'_v\pi_v$ (stated); representations of $GL_2(\mathbb Q_p)$: principal series, Steinberg, supercuspidal (L1-L2); unramified representations and their Satake parameters; $GL_2(\mathbb R)$ and the role of weight.
5. [MOVE:SYMMETRIZE] Hecke algebras: the spherical Hecke algebra of $GL_2(\mathbb Q_p)$ and the Satake isomorphism (L2); classical $T_p$ recovered; newforms and strong multiplicity one (stated).
6. [MOVE:SPLIT] $L$-functions: local factors from Satake parameters, the standard $L(\pi,s)$ and its functional equation (Jacquet-Langlands, stated; Hecke's proof recalled); Rankin-Selberg convolution as an idea (L1-L2); the Ramanujan conjecture as a statement about local components.
7. [NEW] Galois representations attached to newforms (Eichler-Shimura for weight 2, Deligne for higher weight, stated): $\operatorname{tr}\rho_f(\operatorname{Frob}_p)=a_p$; the modularity theorem as a match of local data.
8. [NEW] The Langlands program: $L$-groups; reciprocity and functoriality conjectures; known cases ($GL_1$ is class field theory; local Langlands for $GL_n$ by Harris-Taylor and Henniart; base change and automorphic induction; symmetric powers for holomorphic $GL_2$ forms by Newton-Thorne); the trace formula as an idea (L1).

## Problems
**P1** [forge · prove · tags: COMPLETE] @beat-1 — Prove $\mathbb A_\mathbb Q^\times=\mathbb Q^\times\times\mathbb R_{>0}\times\hat{\mathbb Z}^\times$ (internal direct product). Deduce that finite-order Hecke characters of $\mathbb Q$ correspond to primitive Dirichlet characters. *Why:* the reader builds the bridge from idele characters to classical ones.
**P2** [wield · compute · tags: DUALIZE] @beat-2 — With $d^\times x$ giving $\mathbb Z_p^\times$ volume one, compute $Z(\mathbf 1_{\mathbb Z_p},|\cdot|^s)=(1-p^{-s})^{-1}$; with $f(x)=e^{-\pi x^2}$ compute the archimedean integral $\pi^{-s/2}\Gamma(s/2)$. *Why:* the local factors of $\zeta$, including the gamma factor, come from one integral.
**P3** [forge · prove · tags: TRANSLATE] @beat-3 — Using strong approximation for $SL_2$ and $\det(GL_2(\hat{\mathbb Z}))=\hat{\mathbb Z}^\times$, show $GL_2(\mathbb A)=GL_2(\mathbb Q)\,GL_2^+(\mathbb R)\,GL_2(\hat{\mathbb Z})$, and attach to $f\in S_k(SL_2(\mathbb Z))$ a function on $GL_2(\mathbb Q)\backslash GL_2(\mathbb A)$. *Why:* the reader makes the classical-to-adelic dictionary themselves.
**P4** [wield · compute · tags: SPLIT] @beat-5 — For $\Delta$ and $p=2$, $\tau(2)=-24$: find the normalized Satake parameters $\alpha,\beta$ with $\alpha+\beta=\tau(2)/2^{11/2}$, $\alpha\beta=1$, and check $|\alpha|=|\beta|=1$. Repeat for $p=3$ ($\tau(3)=252$). *Why:* Ramanujan's conjecture as a statement about local components, checked by hand.
**P5** [connect · compute · tags: LOCALIZE] @beat-7 — For $E\colon y^2=x^3-x$ (conductor 32) compare $a_p=p+1-|E(\mathbb F_p)|$ for small odd $p$ with the coefficients of $\eta(4z)^2\eta(8z)^2$. *Why:* modularity checked numerically on a cast curve; links S14's point counts to this rung.
**P6** [probe · explain · tags: LOCALIZE] @beat-4 — Show that the principal series of $GL_2(\mathbb Q_p)$ induced from $|\cdot|^{1/2}\otimes|\cdot|^{-1/2}$ is reducible, with the trivial and Steinberg representations as constituents. *Why:* finds where principal series fail to be irreducible, and meets Steinberg.
**P7** [connect · explain · tags: TRANSLATE] @beat-8 — State the Langlands correspondence for $GL_1$ over a number field and explain why it is global class field theory (S13). What extra datum appears for $GL_n$, $n\ge2$? *Why:* the reader places the program on the map they already own.

## Leaves the reader with
- Terms: adele ring; restricted product; Hecke character; local zeta integral; Tate's thesis; automorphic form and representation; cuspidal; restricted tensor product; principal series, Steinberg and supercuspidal representations (L1-L2); unramified representation; Satake parameter; spherical Hecke algebra; standard $L$-function; local factor; $L$-group; reciprocity and functoriality; trace formula (L1).
- Notation: $\mathbb A$, $\mathbb A^\times$, $\hat{\mathbb Z}$, $Z(f,\chi,s)$, $\pi=\bigotimes'\pi_v$, $\operatorname{Ind}(\chi_1,\chi_2)$, $\mathrm{St}$, $L(\pi,s)$, ${}^LG$, $\rho_f$.
- Results: idele decomposition over $\mathbb Q$; Tate's functional equation (Poisson on $\mathbb A/\mathbb Q$); adelic lift of modular forms (strong approximation); tensor product theorem, Satake isomorphism, strong multiplicity one, Jacquet-Langlands functional equation, Eichler-Shimura-Deligne (statements); Langlands conjectures and their known cases (statements).

## Removal test
D-NTA loses the automorphic side of the Langlands program and cannot read modularity or Shimura-variety papers; D-NTB loses the representation-theoretic language of modern $L$-function analysis (moments, subconvexity, Kuznetsov); D-RT loses the arithmetic motivation and the representations of $p$-adic groups.

## Builder notes
Bump ch. 3 for Tate's thesis and ch. 3-4 for $GL_2$; Tate's own chapter for the original
argument; Diamond-Shurman for the classical side and Eichler-Shimura; Gelbart (1984) for the
overview. Check at build time the current status of known functoriality cases (Newton-Thorne on
symmetric powers is from 2021; later results may extend it). Pitfall: normalization of Satake
parameters (unitary versus arithmetic) must be fixed and stated.
