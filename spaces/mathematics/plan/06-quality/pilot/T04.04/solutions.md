# T04.04 Solutions, hints, gate answers and scales

Notation as in the unit: $|h|$ is length, $\|L\|$ operator norm.

## Hints, solutions and lessons

### P1 (discover, explain)
**Hint 1.** For each picture, ask whether magnifying by a factor of ten changes what you see.
**Hint 2.** Compare the error $(1+h)^2-1-2h=h^2$ with $h$; look at the grid image and ask whether its edges are parallel and equal in pairs.
**Hint 3.** For the grid, compute where $1+i$ and a neighbor $1+i+0.01$ go, and the same for $1+i+0.01i$.
**Solution.** The graph of $x^2$ at $1$ becomes indistinguishable from the line of slope $2$ through $(1,1)$ (the gap is $h^2$, which is $10\%$, $1\%$, $0.1\%$ of $h$ at window half-widths $0.1,0.01,0.001$). The graph of $|x|$ at $0$ is unchanged by every magnification; it never looks like a line. The image of the grid under $z\mapsto z^2$ looks like a grid of equal squares, because the edge vectors $0.01$ and $0.01i$ go to $0.01\cdot2z=0.02+0.02i$ and $0.01i\cdot2z=-0.02+0.02i$ (to first order): perpendicular, of equal length $0.02\sqrt2$. So it looks like the linear map with matrix $\begin{pmatrix}2&-2\\2&2\end{pmatrix}$, multiplication by $2+2i$, a rotation by $\pi/4$ and a scaling by $2\sqrt2$.
**Taught.** Smoothness is the existence of a linear map that the microscope shows, and that map need not be a slope.

### P2 (forge, prove)
**Hint 1.** Uniqueness: subtract two expansions, then plug in $h=tv$.
**Hint 2.** Continuity: bound $|Df(a)h|$ by the operator norm; the error is eventually below $|h|$. Chain rule: put $k(h)=f(a+h)-f(a)$ and expand $g(f(a)+k)$.
**Hint 3.** Chain rule: show $|k(h)|\le C|h|$ for small $h$, then control separately $Dg(b)r(h)$ and $s(k(h))$, where $s$ is the error of $g$.
**Solution.** (a) If $L_1,L_2$ work, $M=L_1-L_2$ has $|Mh|/|h|\to0$. For $v\ne0$, $|M(tv)|/|tv|=|Mv|/|v|$ for all $t>0$, and this constant tends to $0$, so $Mv=0$. (b) For $|h|<\delta$ we have $|r(h)|\le|h|$, so $|f(a+h)-f(a)|\le(\|Df(a)\|+1)|h|\to0$. (c) With $b=f(a)$ and $k(h)=Df(a)h+r(h)$, continuity gives $k(h)\to0$, and $|k(h)|\le C|h|$ with $C=\|Df(a)\|+1$ by (b). Write $g(b+k)=g(b)+Dg(b)k+s(k)$ with $|s(k)|\le\eta(k)|k|$, $\eta(k)\to0$ as $k\to0$. Then $g(f(a+h))-g(b)-Dg(b)Df(a)h=Dg(b)r(h)+s(k(h))$. The first term has norm at most $\|Dg(b)\|\,|r(h)|=o(|h|)$; the second at most $\eta(k(h))\,C|h|=o(|h|)$ since $\eta(k(h))\to0$. So the derivative of $g\circ f$ at $a$ is $Dg(b)\circ Df(a)$.
**Taught.** The two-line facts (uniqueness, continuity) are the tools of the chain rule: "a bounded linear map of a small error is small, and a small error of a small increment is small."

### P3 (wield, compute)
**Hint 1.** (a) $DF$ is $\begin{pmatrix}2x&-2y\\2y&2x\end{pmatrix}$ and $DG$ is $\begin{pmatrix}1&1\\v&u\end{pmatrix}$; evaluate $DG$ at $F(1,1)$, not at $(1,1)$. (b) The gradient is a vector of three partials. (c) The tangent plane needs both partials at the point.
**Hint 2.** $F(1,1)=(0,2)$. $G\circ F(x,y)=(x^2-y^2+2xy,\;2xy(x^2-y^2))$.
**Hint 3.** Directional derivative along a unit vector $v$ is $\langle\nabla f,v\rangle$. Steepest direction is $\nabla f/|\nabla f|$.
**Solution.** (a) $F(1,1)=(0,2)$, $DF(1,1)=\begin{pmatrix}2&-2\\2&2\end{pmatrix}$, $DG(0,2)=\begin{pmatrix}1&1\\2&0\end{pmatrix}$. Product: $\begin{pmatrix}1&1\\2&0\end{pmatrix}\begin{pmatrix}2&-2\\2&2\end{pmatrix}=\begin{pmatrix}4&0\\4&-4\end{pmatrix}$. Directly, with $G\circ F=(P,Q)$, $P=x^2-y^2+2xy$, $Q=2x^3y-2xy^3$: $P_x=2x+2y=4$, $P_y=-2y+2x=0$, $Q_x=6x^2y-2y^3=4$, $Q_y=2x^3-6xy^2=-4$. Same matrix. (b) $\nabla f=(2xy,\;x^2+z^3,\;3yz^2)=(4,2,6)$ at $(1,2,1)$. Along $(1,2,2)/3$: $(4+4+12)/3=20/3$. Steepest direction $(4,2,6)/\sqrt{56}=(2,1,3)/\sqrt{14}$, rate $2\sqrt{14}$. (c) $z_x=2x+3y=5$, $z_y=3x=3$; plane $z=4+5(x-1)+3(y-1)$, i.e. $z=5x+3y-4$.
**Taught.** Chain rule, directional derivative and tangent plane are all one linear map evaluated at the right point.

### P4 (forge, prove)
**Hint 1.** (a) Expand $(a+h)^{\mathsf T}A(a+h)$ into four terms; a $1\times1$ matrix equals its transpose. (b) For $2\times2$, expand $\det(I+H)$ in the entries. (c) Verify the given identity by multiplying by $I+H$.
**Hint 2.** (a) The term $h^{\mathsf T}Ah$ has size at most $\|A\||h|^2$. (b) $\det(I+H)=1+\operatorname{tr}H+\det H$ and each entry of $H$ is at most $\|H\|$ in absolute value. (c) For $\|H\|\le\frac12$, $|(I+H)v|\ge|v|-\|H\||v|\ge\frac12|v|$.
**Hint 3.** (c) The bound $|(I+H)v|\ge\frac12|v|$ shows $I+H$ is injective, hence invertible, with $\|(I+H)^{-1}\|\le2$. Then $\|H^2(I+H)^{-1}\|\le2\|H\|^2$.
**Solution.** (a) $q(a+h)=a^{\mathsf T}Aa+a^{\mathsf T}Ah+h^{\mathsf T}Aa+h^{\mathsf T}Ah$. Since $h^{\mathsf T}Aa$ is a number, it equals its transpose $a^{\mathsf T}A^{\mathsf T}h$. So the linear part is $a^{\mathsf T}(A+A^{\mathsf T})h$ and the remainder $h^{\mathsf T}Ah$ has $|h^{\mathsf T}Ah|\le|h|\,\|A\||h|$ by Cauchy-Schwarz, which is $o(|h|)$. (b) With $H=\begin{pmatrix}p&q\\r&s\end{pmatrix}$: $\det(I+H)=(1+p)(1+s)-qr=1+(p+s)+(ps-qr)=1+\operatorname{tr}H+\det H$. Each entry is bounded by $\|H\|$ (the entry is a coordinate of $He_j$), so $|\det H|\le2\|H\|^2=o(\|H\|)$. The derivative of $\det$ at $I$ is the linear map $H\mapsto\operatorname{tr}H$. (c) $(I+H)\big(I-H\big)=I-H^2$, so multiplying by $(I+H)^{-1}$ gives $I-H=(I+H)^{-1}-(I+H)^{-1}H^2$; as $H$ commutes with $(I+H)^{-1}$, this is the stated identity. The norm of the remainder is at most $2\|H\|^2=o(\|H\|)$, so $(I+H)^{-1}=I-H+o(\|H\|)$ and the derivative at $I$ is $H\mapsto-H$.
**Taught.** The derivative on a space of matrices is found by expanding to first order exactly as for numbers; second-order terms are $o$ of the increment.

### P5 (probe, counterexample)
**Hint 1.** A differentiable function is continuous; along which curve does your function fail to be continuous?
**Hint 2.** (a) Compute $f(h,0)$, $f(0,k)$, $f(t,t)$. (b) Compute $g(tv_1,tv_2)/t$ for $v_2\ne0$ and for $v_2=0$. (c) Use density of rationals and irrationals.
**Hint 3.** (c) At $a\ne0$, take a sequence of rationals and a sequence of irrationals converging to $a$, and compare the limits of $m$ along them.
**Solution.** (a) $f(h,0)=0=f(0,k)$, so $\partial_xf(0,0)=\partial_yf(0,0)=0$. But $f(t,t)=\frac12$ for $t\ne0$, so $f$ is not continuous at $0$, hence not differentiable there. (b) For $v=(v_1,v_2)$ with $v_2\ne0$: $g(tv)/t=t\,v_1^3v_2/(t^4v_1^6+v_2^2)\to0$. For $v_2=0$, $g(tv)=0$. So $D_vg(0)=0$ for every $v$. Yet $g(x,x^3)=x^6/(x^6+x^6)=\frac12$ for $x\ne0$ while $g(0,0)=0$; $g$ is not continuous at $0$, so not differentiable. (c) $|m(h)|\le h^2$ gives $m(h)/h\to0$, so $m'(0)=0$. At $a\ne0$, rationals $q_n\to a$ give $m(q_n)=q_n^2\to a^2\ne0$ and irrationals $s_n\to a$ give $m(s_n)=0$; no limit, not continuous, not differentiable.
**Taught.** Existence of partials, even of all directional derivatives, looks only along lines; the derivative must control every approach at once.

### P6 (wield, prove)
**Hint 1.** Apply the mean value theorem to $x\mapsto x^n$ on $[a,b]$, and to $\sqrt x$ on $[100,101]$.
**Hint 2.** The point $c$ lies between the endpoints, and $x^{n-1}$ is increasing for $x>0$; for $\sqrt x$, bound $1/(2\sqrt c)$ using $100<c<101$.
**Hint 3.** For the lower bound in (b) use the upper bound already found: $\sqrt c<\sqrt{101}<10.05$. For (c) use $|f(x)-f(y)|=|f'(c)||x-y|$.
**Solution.** (a) $b^n-a^n=nc^{n-1}(b-a)$ for some $c\in(a,b)$, and $a^{n-1}\le c^{n-1}\le b^{n-1}$. (b) $\sqrt{101}-10=\frac{1}{2\sqrt c}$ with $100<c<101$. Since $\sqrt c>10$, this is $<\frac1{20}=0.05$, so $\sqrt{101}<10.05$. Since $\sqrt c<\sqrt{101}<10.05$, it is $>\frac1{20.1}>0.0497>0.04$, so $\sqrt{101}>10.04$ (in fact $\sqrt{101}=10.0499\ldots$). (c) For $x,y\in[a,b]$ the mean value theorem gives $c$ between them with $|f(x)-f(y)|=|f'(c)||x-y|\le q|x-y|$; so $f$ is a contraction of the complete space $[a,b]$ into itself.
**Taught.** A bound on the derivative becomes a bound on differences, and this is how derivative information feeds the contraction theorem.

### P7 (wield, prove)
**Hint 1.** For any $x<y$ in the interval, the mean value theorem gives a point $c$ between them.
**Hint 2.** (b) $x^3$ has $f'>0$ except at the single point $0$; split at $0$. (c) Find where $f'=0$ and evaluate $f$ at $-2,-1,1,2$.
**Hint 3.** (c) $f$ is strictly monotone on each of $(-\infty,-1]$, $[-1,1]$, $[1,\infty)$, so each piece holds at most one root; the intermediate value theorem gives one in each of $(-2,-1)$, $(-1,1)$, $(1,2)$.
**Solution.** (a) $f(y)-f(x)=f'(c)(y-x)$ with $y-x>0$ is positive if $f'>0$ and zero if $f'=0$. (b) $x^3$ is strictly increasing on $(-\infty,0]$ and on $[0,\infty)$ (derivative positive in the interior, mean value theorem needs only continuity at the endpoint), and hence on $\mathbb{R}$. (c) For $f=x^3-3x+1$, $f'=3(x^2-1)$: positive on $(-\infty,-1)$ and $(1,\infty)$, negative on $(-1,1)$. So $f$ is strictly increasing on $(-\infty,-1]$, strictly decreasing on $[-1,1]$, strictly increasing on $[1,\infty)$. With $f(-2)=-1$, $f(-1)=3$, $f(1)=-1$, $f(2)=3$ the intermediate value theorem gives a root in each of $(-2,-1)$, $(-1,1)$, $(1,2)$, and strict monotonicity gives at most one in each piece. Exactly three.
**Taught.** Turning points separate the line into monotone pieces, and the count of roots is the count of sign changes across them.

### P8 (forge, prove)
**Hint 1.** Write $f(a+h)-f(a)$ as the sum of two one-coordinate changes.
**Hint 2.** On each leg apply the one-variable mean value theorem to the function of the one moving coordinate.
**Hint 3.** The mean value theorem gives $\partial_1f(\xi)h_1+\partial_2f(\zeta)h_2$ with $\xi,\zeta$ within $|h|$ of $a$; subtract the Jacobian terms and use $|h_i|\le|h|$ and continuity of the partials at $a$.
**Solution.** As written in the unit, Section 6: the error is bounded by $\big(|\partial_1f(\xi)-\partial_1f(a)|+|\partial_2f(\zeta)-\partial_2f(a)|\big)|h|$, and the bracket tends to $0$ with $h$. The candidate linear map is the Jacobian row, which is forced since the derivative, if it exists, has that matrix.
**Taught.** Controlling a several-variable error one coordinate at a time reduces it to one-variable mean value theorems.

### P9 (connect, compute)
**Hint 1.** Verify the parametrizations satisfy the equations, then differentiate $x$ and $y$ with respect to $t$.
**Hint 2.** $dy/dx=y'(t)/x'(t)$ where $x'(t)\ne0$. Find all $t$ where the velocity $(x',y')$ vanishes or has $x'=0$.
**Hint 3.** The node's singular point $(0,0)$ is reached at two parameter values.
**Solution.** Cusp: $y^2=t^6=(t^2)^3=x^3$. $x'=2t$, $y'=3t^2$, $dy/dx=3t/2$ for $t\ne0$. At $t=0$ the velocity is $(0,0)$ and $dy/dx$ is undefined by the formula, although the quotient tends to $0$ from both sides: the point comes in along the $x$-axis from the right, stops, and goes back out along the same tangent direction, so the curve has a cusp with a horizontal tangent line. Node: $y^2=t^2(t^2-1)^2=(x+1)x^2$ since $x+1=t^2$. $x'=2t$, $y'=3t^2-1$, $dy/dx=(3t^2-1)/(2t)$ for $t\ne0$. The singular point $(0,0)$ occurs at $t=1$ and $t=-1$, with velocities $(2,2)$ and $(-2,2)$, slopes $1$ and $-1$: two branches with two different tangent lines cross there. At $t=0$ the velocity is $(0,-1)$, vertical tangent at the smooth point $(-1,0)$.
**Taught.** At the cusp the velocity vanishes; at the node it does not vanish but the curve passes twice through the point.

### P10 (wield, compute)
**Hint 1.** (a) Differentiate in $x$ then in $y$, and the other way. (b) Use the definition, with the quotient in $h$.
**Hint 2.** (b) For $y\ne0$, $\partial_xf(0,y)=\lim_{h\to0}f(h,y)/h$; then differentiate the resulting function of $y$ at $0$.
**Hint 3.** (b) $f(h,y)/h=y(h^2-y^2)/(h^2+y^2)\to-y$; and $f(x,k)/k=x(x^2-k^2)/(x^2+k^2)\to x$.
**Solution.** (a) $\partial_x=3x^2y^2+y^4$, $\partial_y=2x^3y+4xy^3$. Hessian $\begin{pmatrix}6xy^2&6x^2y+4y^3\\6x^2y+4y^3&2x^3+12xy^2\end{pmatrix}$; the mixed entries agree. (b) $\partial_xf(0,y)=-y$ for all $y$ (for $y=0$ too), so $\partial_y(\partial_xf)(0,0)=-1$; with the convention of the unit (first $x$, then $y$) this is $\partial_x\partial_yf(0,0)=-1$. Similarly $\partial_yf(x,0)=x$ and $\partial_x(\partial_yf)(0,0)=1$, which is $\partial_y\partial_xf(0,0)=1$. The second partials are not continuous at $0$.
**Taught.** The symmetry of mixed partials needs continuity of the second partials, and fails without it.

## Gate answers

1. $Df(a)$ is the linear map $L$ with $|f(a+h)-f(a)-Lh|/|h|\to0$ as $h\to0$. At $(1,2)$ the matrix is $\begin{pmatrix}y&x\\1&2y\end{pmatrix}=\begin{pmatrix}2&1\\1&4\end{pmatrix}$.
2. If $f$ is differentiable at $a$ and $g$ at $b=f(a)$, $(g\circ f)'(a)=g'(b)f'(a)$. Proof: as in P2(c) with $1\times1$ matrices: $f(a+h)=b+k$, $k=f'(a)h+r(h)$; $g(b+k)=g(b)+g'(b)k+s(k)$, $|s(k)|\le\eta(k)|k|$, $\eta\to0$; the error is $g'(b)r(h)+s(k)$, both $o(|h|)$ because $|k|\le C|h|$.
3. Rolle: the proof is Fermat plus the extreme value theorem, as in Section 5. For $x>y\ge1$ the mean value theorem gives $c\in(y,x)$ with $\sqrt x-\sqrt y=(x-y)/(2\sqrt c)\le(x-y)/2$ since $\sqrt c\ge1$.
4. $f=xy/(x^2+y^2)$, $f(0,0)=0$.
5. Gradient $(2x-3y,-3x)=(-1,-3)$; direction $(-1,-3)/\sqrt{10}$; rate $\sqrt{10}$.

## Scales: differentiation drill

**Generator.** Each item is built from a short list of ingredients: a polynomial (degree 2 to 5), a rational function (numerator and denominator polynomials of degree at most 3), an algebraic function (a square root or a rational power of a polynomial), combined by one product, quotient or composition, and then asked in one of three forms: (i) differentiate a function of one variable, (ii) give the gradient of a scalar function of two or three variables at a stated point, (iii) give the Jacobian matrix of a map $\mathbb{R}^2\to\mathbb{R}^2$ at a stated point, or the derivative of a composite by the chain rule. Constants are small integers so that answers can be given exactly. Answer keys are produced by symbolic differentiation and checked by the difference quotient. No exponential, logarithm or trigonometric functions occur until T04.07. The reader repeats sets of twelve items until one set is done in twenty minutes without error, then stops.

**Ten sample items with answers.**
1. $\dfrac{d}{dx}\,(3x^4-2x^2+7x)$. Answer: $12x^3-4x+7$.
2. $\dfrac{d}{dx}\,\dfrac{x^2+1}{x-3}$. Answer: $\dfrac{x^2-6x-1}{(x-3)^2}$.
3. $\dfrac{d}{dx}\,(x^3-x)(2x^2+5)$. Answer: $10x^4+9x^2-5$.
4. $\dfrac{d}{dx}\,(x^2+1)^5$. Answer: $10x(x^2+1)^4$.
5. $\dfrac{d}{dx}\,\dfrac{x}{\sqrt{1+x^2}}$. Answer: $(1+x^2)^{-3/2}$.
6. $\dfrac{d}{dx}\,x^{2/3}(x+1)$. Answer: $\dfrac{5x+2}{3x^{1/3}}$.
7. $\dfrac{d}{dx}\,\dfrac{x^3+2}{x^2+x+1}$. Answer: $\dfrac{(x-1)(x^3+3x^2+6x+2)}{(x^2+x+1)^2}$.
8. Gradient of $x^2y^3-4xy$ at $(1,2)$. Answer: $(8,8)$.
9. Jacobian of $(x^2y,\;x+y^3)$ at $(2,1)$. Answer: $\begin{pmatrix}4&4\\1&3\end{pmatrix}$.
10. Derivative at $t=1$ of $\sqrt{1+(t^2+1)^2}$, by the chain rule. Answer: $4/\sqrt5$.

All ten answers were checked by symbolic computation. The gate of the scales is twelve such items in twenty minutes without error.
