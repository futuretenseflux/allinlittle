# Fix-up batch B

All six specs validate with 0 errors and 0 warnings; all are under 1,900 words (T06.14 at the limit,
T07.12 1,891, T08.04 1,894, T08.01 1,878, T08.06 1,867, T07.08 about 1,820). `hours:` untouched.

## T06.14 Statistics II
- Beat 6: Tukey (studentized range, all pairs) and Scheffé (F law, all contrasts, post hoc) at L1, with when to use each against Bonferroni.
- Beat 9: diagnostics at L1: leverage $h_{ii}\in[0,1]$, $\sum h_{ii}=p$; studentized residuals; Cook's distance; residual plots.
- P7 extended: pick Bonferroni, Tukey or Scheffé for three situations. P10 extended: prove the leverages lie in $[0,1]$ and sum to $p$.
- Leaves-with terms updated. Tightened Purpose, Hook, Stakes, Payoff, diagrams, Removal test, Builder notes to fit.
- Not claimed: STA-C-126 (Scheffé, Tukey) and STA-C-136 (diagnostics) are L2 in the map; taught at L1 as instructed.

## T07.08 The fundamental group, computed
- Beat 7: $\pi_1$ of a topological group is abelian (Eckmann-Hilton), L3, kernel: pointwise product gives $(\alpha*c)(c*\beta)=\alpha*\beta$ and $(c*\alpha)(\beta*c)=\beta*\alpha$, both homotopic to $\alpha\beta$.
- P8 extended: prove it; deduce that the Klein bottle and $S^1\vee S^1$ are not topological groups (nonabelian $\pi_1$).
- Leaves-with: term "topological group", result with kernel.
- No id: the map has no separate item. Nearest is TOP-C-028 (topological groups, L2), already claimed.

## T07.12 Cohomology and duality
- New beat 10 (L2): Hurewicz (absolute, with the relative version stated; degree 1 is abelianization), Whitehead (weak equivalence implies homotopy equivalence; homology version for simply connected CW complexes), proof ideas, standard uses.
- Beat 9: $[X,S^1]\cong H^1(X;\mathbb Z)$ for CW $X$ raised to L2 with a proof idea (lifting criterion; cell-by-cell construction). The general $K(G,n)$ statement stays L1.
- Problems: old P2 (Leibniz rule) and P3 (torus cup products) merged into P2; P4 to P12 renumbered P3 to P11. P3 (was P4) gains $[X,S^1]=H^1$, $[X,T^2]=H^1(X)^2$, maps $\mathbb{RP}^2\to T^2$ and $[T^2,S^1]=\mathbb Z^2$. New P12: $\pi_n(S^n)$ and $\pi_2(S^2\vee S^2)$ by Hurewicz; a simply connected closed 3-manifold is $\simeq S^3$ (duality, Hurewicz, Whitehead).
- Arrives-knowing gains T07.08 (lifting criterion, higher homotopy groups). Purpose, Removal test and Builder notes updated and trimmed.
- Newly claimed: TOP-C-125 (Hurewicz, L2), TOP-C-126 (Whitehead, L2), TOP-T-030 (L2), TOP-P-024 (L2). Not claimed: GEO-C-125 (Whitehead's convex neighborhoods, which is a different theorem, in T08.06); TOP-C-043 (degree-1 Hurewicz, L3) and TOP-C-127 (Postnikov towers) belong elsewhere.
- Note: cellular approximation is taught in no trunk unit; the Hurewicz proof idea uses a CW model without it.

## T08.01 Manifolds
- New beat 10 (L2): oriented intersection numbers. Perturb to transversality, sign convention, homotopy invariance, $I(f,\{y\})=\deg f$, graded symmetry, self-intersection (zero in odd dimension), mod 2 version, Lefschetz number as $I(\operatorname{graph}f,\Delta)$ (L1). Removed "mod 2 intersection numbers (L1)" from beat 9, since beat 10 now covers them.
- New P12: lines on $T^2$ meet with $I=\pm(ad-bc)$, self-intersection 0; $I(\Delta,\Delta)=2$ in $S^2\times S^2$ by perturbing to a near-identity map fixing only the poles (checked: source and sink each count $+1$, matching $(a+b)^2=2$ in cohomology).
- Newly claimed: GEO-C-066, GEO-T-019 (both L2).

## T08.04 Lie groups and Lie algebras
- Beat 6: added that a free proper action of a Lie group makes $M/G$ a manifold (L2), with the example $S^1$ on $S^{2n+1}$ giving $\mathbb{CP}^n$, which is not a discrete group (missing before; only $G/H$ was stated).
- Beat 7: fundamental vector fields $X^\#$ (L2); anti-homomorphism for left actions; for left translation they are the right-invariant fields.
- Beat 8: Maurer-Cartan form $\theta=g^{-1}dg$ and $d\theta+\frac12[\theta\wedge\theta]=0$ (L2), structure constants, proof idea.
- New P12: SO(3) fundamental fields with the bracket sign checked by hand ($[L_x,L_y]=-L_z$); Maurer-Cartan for the affine group (checked: $d\theta=-\theta\wedge\theta$, giving $[e_1,e_2]=e_2$).
- Arrives-knowing gains forms (T08.03); beat 8 already used forms. Purpose, Removal test and Builder notes trimmed.
- Newly claimed: GEO-C-085, GEO-C-102 (both L2).

## T08.06 Riemannian metrics and geodesics
- The reviewer was right. Calculation: in the frame $e_1=\partial_\theta$, $e_2=\partial_\varphi/\sin\theta$ (positive for the outward normal), transport around the eastward latitude gives $a'=b\cos\theta_0$, $b'=-a\cos\theta_0$. The rotation is $-2\pi\cos\theta_0\equiv+2\pi(1-\cos\theta_0)$, which is plus the northern cap's area. A numerical check (project-and-normalize transport in $\mathbb R^3$, $\theta_0=1$) gives 2.888364 against 2.888366.
- Beat 4 corrected and the convention stated (outward normal, counterclockwise angles seen from outside, region on the loop's left). P5 now states the signed answer and asks for the reversed loop.
- Checked for agreement: T08.07 already says "equals the cap's area"; the cone diagram (rotation by the deficit angle) and the Cliffhanger are consistent.
- No ids changed.
