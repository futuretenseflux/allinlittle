# Reserve problems

Problems removed from the path by the removal test (`tools/prune_problems.py`): each applied techniques that at least three other problems already exercise, and nothing in its unit depended on it. They are the stock for the optional gauntlets (`gauntlets.md`). Numbers are the original ones.

## T01.04

**P6** [wield · compute · tags: COMPUTE, SCH-P-048] @beat-6 — Find integers $x,y$ with $1071x+462y=21$ by back-substitution. With weights of 1071 g and 462 g on a two-pan balance (weights may go on either side), which amounts can be weighed? Find $\operatorname{lcm}(1071,462)$. *Why:* Bezout as a procedure, and the solvability rule for $ax+by=c$.
**P9** [wield · compute · tags: CMB-T-001, DOUBLE-COUNT] @beat-7 — How many zeros end the decimal form of $1\cdot2\cdot3\cdots100$? Prove the general rule: the exponent of a prime $p$ in $1\cdot2\cdots n$ is $\lfloor n/p\rfloor+\lfloor n/p^2\rfloor+\cdots$, by counting pairs ($k$, power of $p$ dividing $k$) in two ways. *Why:* factorization, floors and DOUBLE-COUNT together.

## T01.11

**P2** [wield · compute · tags: SCH-T-065, SCH-T-067] @beat-5 — With 23 people, compute the probability of a shared birthday (about 0.507) and the expected number of pairs sharing one ($253/365$). Why can the expectation exceed $1/2$ while the probability of at least one pair is so close to it? *Why:* the gap between a probability and an expectation.

## T02.06

**P9** [wield · classify · tags: SCH-P-048] @beat-9 — Which of these are groups, and which are "the same": rotations of a square; $(\mathbb{Z}/5)^\times$; $\mathbb{Z}/4$ under addition; the symmetries of a non-square rectangle; $(\mathbb{Z}/8)^\times$; $\{1,2,3,4,5\}$ under multiplication modulo 6? *Why:* the axioms used to sort examples; $(\mathbb{Z}/5)^\times$ is cyclic like $\mathbb{Z}/4$, while $(\mathbb{Z}/8)^\times$ matches the rectangle.

## T03.01

**P4** [wield · compute · tags: SCH-T-001, SCH-P-033] @beat-3 — Solve $x+2y+3z=1$, $2x+4y+z=3$ over $\mathbb{Q}$, over $\mathbb{F}_7$ and over $\mathbb{F}_5$. Over $\mathbb{Q}$ and $\mathbb{F}_7$ the solutions form a line (with 7 points over $\mathbb{F}_7$); over $\mathbb{F}_5$ there are none. *Why:* the field is part of the problem: modulo 5 the pivot $1-6$ vanishes.
**P6** [wield · compute · tags: SCH-T-060] @beat-5 — Invert $A=\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix}$ over $\mathbb{Q}$ by Gauss-Jordan (the inverse has denominator 3). Show that the same matrix is not invertible over $\mathbb{F}_3$, and find a nonzero $x\in\mathbb{F}_3^3$ with $Ax=0$. *Why:* the inverse algorithm, and a first hint that one number (the determinant, T03.04) governs invertibility modulo $p$.

## T03.02

**P9** [wield · compute · tags: SCH-T-060] @beat-8 — Let $D$ be formal differentiation on $\mathbb{R}[x]_{\le3}$. Write its matrix in the basis $1,x,x^2,x^3$ and in the basis $1,(x-1),(x-1)^2,(x-1)^3$; find $P$ with the second equal to $P^{-1}AP$. Show that $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ is not similar to $I$. *Why:* change of basis done once by hand; similarity as an invariant notion.

## T03.03

**P5** [wield · compute · tags: SCH-T-060] @beat-5 — Find the dual basis of $(1,1,0),(0,1,1),(1,0,1)$ in $\mathbb{Q}^3$ (by inverting a matrix). Show these vectors are not a basis of $\mathbb{F}_2^3$. *Why:* dual bases are computed by inversion; the field matters again.

## T03.05

**P8** [wield · compute · tags: ALG-T-033] @beat-8 — Find the characteristic and minimal polynomials of $\begin{pmatrix}2&1&0\\0&2&0\\0&0&2\end{pmatrix}$ and of the companion matrix of $x^3-2x^2-x+2$. *Why:* the two polynomials can differ (first matrix: $(x-2)^2$ against $(x-2)^3$) and coincide for every companion matrix.

## T04.02

**P7** [wield · compute · tags: SCH-T-035, SCH-P-021] @beat-6 — Decide convergence, absolute or conditional, of $\sum n^5/2^n$, $\sum (n/(2n+1))^n$, $\sum 1/(n^2-n+1)$, $\sum(-1)^n/\sqrt n$ and $\sum (\sqrt{n+1}-\sqrt n)$. *Why:* choosing the right test; the last series telescopes and diverges although its terms tend to $0$.

## T04.03

**P5** [wield · classify · tags: ANA-P-005] @beat-3 — Decide which are compact, and which complete: $\{1/n:n\ge1\}\cup\{0\}$; $\mathbb{Q}\cap[0,1]$; the unit circle in $\mathbb{C}$; $\{(x,y):x^2+y^4\le1\}$; $\mathbb{N}$ with the discrete metric; the set of $x\in[0,1]$ whose decimal expansion uses only the digits 4 and 7. *Why:* deciding compactness and completeness of concrete sets is a standard examination task.

## T04.04

**P3** [wield · compute · tags: SCH-T-053] @beat-3 — For $F(x,y)=(x^2-y^2,2xy)$ and $G(u,v)=(u+v,uv)$ compute $D(G\circ F)(1,1)$ twice: by the chain rule and directly. For $f(x,y,z)=x^2y+yz^3$ find the directional derivative at $(1,2,1)$ along $(1,2,2)/3$ and the direction of steepest increase. Find the tangent plane to $z=x^2+3xy$ at $(1,1,4)$. *Why:* fluency with Jacobians, gradients and tangent planes.

## T04.05

**P9** [wield · prove · tags: NUM-T-012, NUM-P-010] @beat-7 — For $g(x)=x-c(x^2-3)$ find for which $c$ the iteration converges locally to $\sqrt3$, the rate as a function of $c$, and the value of $c$ that gives quadratic convergence. Prove the general statement: if $g'(x^*)=0\ne g''(x^*)$ the order is 2 with constant $g''(x^*)/2$. *Why:* orders of convergence computed from derivatives at the fixed point.

## T04.06

**P11** [wield · estimate · tags: NUM-P-015, BOUND] @beat-8 — Prove the trapezoid error formula by integrating by parts twice against $\tfrac12(x-a)(b-x)$. For $\int_1^2dx/x=L(2)$, find how many panels the composite trapezoid and Simpson rules need for error below $10^{-6}$ (409 and 20), run both, and check that halving $h$ divides the errors by about 4 and 16. *Why:* a proved error bound becomes a cost, checked by experiment.

## T04.07

**P9** [wield · estimate · tags: SCH-T-036] @beat-6 — Prove $\sum\binom{1/2}{n}x^n=\sqrt{1+x}$ for $|x|<1$ via the equation $(1+x)f'=f/2$, then compute $\sqrt{1.1}$ to six decimals with a rigorous error bound. *Why:* the binomial series and a remainder estimate used for a number.

## T04.09

**P4** [wield · compute · tags: ANA-P-006, SCH-T-053] @beat-2 — For polar coordinates $P(r,\theta)=(r\cos\theta,r\sin\theta)$, show a local inverse exists at every point with $r>0$ and compute $D(P^{-1})$ at $(1,1)$ without writing $P^{-1}$. Why is $P$ not injective on $(0,\infty)\times\mathbb{R}$? *Why:* derivative of an inverse read off from the derivative of the map.

## T04.11

**P7** [wield · compute · tags: SCH-T-057] @beat-6 — Use the divergence theorem to find the flux of $(x^3,y^3,z^3)$ out of the unit sphere (answer $12\pi/5$), and Stokes's theorem to find the circulation of $(-y^3,x^3,-z^3)$ around the curve where $x^2+y^2=1$ meets $x+y+z=1$, oriented counterclockwise from above (answer $3\pi/2$). *Why:* choosing the easier side of the one theorem.

## T05.01

**P4** [wield · compute · tags: ALG-P-003, CHARACTERIZE] @beat-6 — Identify each quotient using the first isomorphism theorem: $GL_2(\mathbb{R})/SL_2(\mathbb{R})$; $\mathbb{R}/\mathbb{Z}$ (via $t\mapsto e^{2\pi it}$); $D_4/\langle r^2\rangle$; $S_4/V_4$, where $V_4=\{e,(12)(34),(13)(24),(14)(23)\}$ (use the action of $S_4$ on the three ways to split $\{1,2,3,4\}$ into pairs). *Why:* "find the map whose kernel is $N$" becomes the standard way to recognize a quotient.

## T05.03

**P5** [wield · prove · tags: ALG-P-006] @beat-4 — In a $p$-group show that proper subgroups are smaller than their normalizers, so maximal subgroups are normal of index $p$. Prove that a finite group is nilpotent exactly when it is the direct product of its Sylow subgroups. *Why:* the nilpotent half of the standard $p$-group question.

## T05.05

**P6** [wield · compute · tags: ALG-T-012, COMPUTE] @beat-4 — Compute $\gcd(85,\,11+7i)$ in $\mathbb{Z}[i]$ by Euclid's algorithm (answer: an associate of $-9+2i$) and use it to factor $85$ and $11+7i$ into Gaussian primes. *Why:* the algorithm, not only the existence.

## T05.08

**P4** [wield · compute · tags: ALG-P-016, ALG-T-023] @beat-5 — Show $[\mathbb{Q}(\sqrt2,\sqrt3,\sqrt5):\mathbb{Q}]=8$ with group $(\mathbb{Z}/2)^3$; count its intermediate fields (16), list the seven quadratic ones, and show $\sqrt2+\sqrt3+\sqrt5$ generates (its orbit has 8 elements). *Why:* composita and the subgroup-lattice method.

## T05.09

**P10** [wield · compute · tags: ALG-T-020] @beat-9 — Let $K=\mathbb{C}(t,u)$ with $u^2=t^3-t$. Show $\{t\}$ and $\{u\}$ are both transcendence bases, with $[K:\mathbb{C}(t)]=2$ and $[K:\mathbb{C}(u)]=3$. *Why:* transcendence degree on the cast's cubic $y^2=x^3-x$, preparing T10.09.

## T07.01

**P6** [wield · compute · tags: CPX-T-029] @beat-5 — Compute $\operatorname{Log}(-1)$, all values of $i^i$ (they are $e^{-\pi/2-2\pi k}$), the principal value of $(1+i)^i$, and show $\operatorname{Log}((-1)(-1))\ne\operatorname{Log}(-1)+\operatorname{Log}(-1)$. Find the set of $z$ on which $\operatorname{Log}(z^2)=2\operatorname{Log}z$ (answer: $-\pi/2<\operatorname{Arg}z\le\pi/2$, $z\ne0$). *Why:* branch bookkeeping becomes automatic before contour integrals need it in T07.04.

## T07.03

**P4** [wield · compute · tags: TOP-T-012, TOP-P-006] @beat-4 — Compute the degree of $z\mapsto z^m\bar z^n$ on $S^1$ (answer $m-n$); show it is null-homotopic iff $m=n$; show every map $S^1\to S^1$ that extends to the disc has degree $0$. *Why:* degree as the invariant that separates maps.
**P8** [wield · classify · tags: TOP-T-014, TOP-P-009] @beat-8 — Classify the connected covers of $S^1$ and of $T^2$ up to isomorphism; list the three connected 2-sheeted covers of $T^2$ as quotients $\mathbb{R}^2/\Lambda$ and count the 3-sheeted ones (four: index-$n$ subgroups of $\mathbb{Z}^2$ number $\sigma(n)$). *Why:* the classification used as a calculator.

## T07.09

**P6** [wield · prove · tags: TOP-P-012] @beat-5 — Compute the singular homology of a point from the definition, and show $H_0(X)$ is free on the path components of $X$. *Why:* the only singular computations possible by hand.

## T08.02

**P8** [wield · prove · tags: GEO-P-014, TOP-P-026] @beat-7 — Show $S^{2m-1}$ has a nowhere-zero field and $S^{2m}$ has none. Deduce: every smooth $f\colon S^{2m}\to S^{2m}$ has a point with $f(x)=\pm x$; and $TS^{2}$ is not trivial. *Why:* the standard exam form of the hairy ball theorem.

## T08.04

**P4** [wield · compute · tags: GEO-P-015, GEO-T-021] @beat-3 — For the Heisenberg group of unipotent upper-triangular $3\times3$ matrices find $\mathfrak g$, its bracket ($[X,Y]=Z$), show $\exp$ is a diffeomorphism, and verify $e^Xe^Y=e^{X+Y+\frac12[X,Y]}$ exactly. *Why:* a group where Baker-Campbell-Hausdorff stops at second order.

## T08.05

**P9** [wield · prove · tags: GEO-P-016, SYMMETRIZE] @beat-6 — Using the spectral theorem show every element of $U(n)$ is conjugate into the diagonal torus $T$, that two diagonal matrices are conjugate in $U(n)$ iff they differ by a permutation, and that $N(T)/T\cong S_n$. Do the same for $SO(3)$ ($W=\mathbb{Z}/2$). *Why:* the compact-group face of the Weyl group.

## T08.08

**P8** [wield · compute · tags: GEO-T-010] @beat-7 — Compute the Laplace-Beltrami operator of the unit sphere in $(\theta,\varphi)$ and check that $\cos\theta$ has eigenvalue $-2$; compute it for $\mathbb{H}$ as $y^2(\partial_x^2+\partial_y^2)$. *Why:* the Hodge star in coordinates; spherical harmonics of T08.04 return.

## T10.11

**P10** [wield · prove · tags: NTH-P-028] @beat-8 — Granting $\dim M_2(\Gamma_0(4))=2$ and the two Eisenstein series spanning it (given with their $q$-expansions), prove Jacobi's formula $r_4(n)=8\sum_{d|n,4\nmid d}d$ by matching coefficients of $q^0$ and $q^1$; deduce Lagrange's four-square theorem a second time. *Why:* the method of exact counting by finite-dimensionality, on the classic case.

## T11.05

**P10** [wield · compute · tags: CMB-P-028] @beat-9 — Verify Pick's theorem on the triangle $(0,0),(5,0),(0,3)$ (area $15/2$, 9 boundary and 4 interior points) and find its Ehrhart polynomial $\tfrac{15}2t^2+\tfrac92t+1$; prove the crossing lemma. *Why:* counting points and crossings by geometry and sampling.
