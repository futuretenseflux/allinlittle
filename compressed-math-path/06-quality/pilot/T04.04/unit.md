# T04.04 The derivative as best linear approximation

**Gate.** If you can answer all five questions, you may skip this chapter. Answers are at the end of the book's solutions.

1. Define $Df(a)$ for $f\colon\mathbb{R}^n\to\mathbb{R}^m$, and compute it for $f(x,y)=(xy,\;x+y^2)$ at $(1,2)$.
2. State and prove the chain rule in one variable from the definition.
3. Prove Rolle's theorem, and use the mean value theorem to show $|\sqrt{x}-\sqrt{y}|\le|x-y|/2$ for $x,y\ge1$.
4. Give a function of two variables with both partial derivatives at $0$ that is not differentiable at $0$.
5. In which direction does $f(x,y)=x^2-3xy$ increase fastest at $(1,1)$, and at what rate?

## 1. Under the microscope

Take the parabola $y=x^2$ and stand at the point $(1,1)$. Move to the right by a small amount $h$. The height changes from $1$ to $(1+h)^2=1+2h+h^2$, a change of $2h+h^2$. For $h=0.1$ the change is $0.21$, and the line that rises $2$ for each unit of run would have promised $0.2$. For $h=0.01$ the change is $0.0201$ against a promise of $0.02$. For $h=0.001$ it is $0.002001$ against $0.002$. The gap between the curve and the line is $h^2$, and compared with the step $h$ itself it shrinks like $h$: ten percent of the step, then one percent, then a tenth of a percent. Zoom far enough and the parabola cannot be told from its line.

Now stand at the origin on the graph of $|x|$. Step right by $h>0$ and the height rises by $h$. Step left by $h$ and the height also rises by $h$. No line fits both sides. Zoom as far as you like; the corner stays a corner, because $|x|$ is its own zoom: scaling both axes by ten gives back the same picture.

A third picture. Think of the plane as the complex numbers, and let $z\mapsto z^2$ act on it. Lay a grid of squares of side $0.01$ around the point $1+i$ and send every grid point to its square. The image is not a grid of squares, but it is very nearly a grid of parallelograms, and the parallelograms look very nearly like squares, turned and enlarged. The map is curved at large scale and straight under the microscope, and what it becomes under the microscope is a rotation combined with a scaling.

**Before reading on, try this (P1).** Open the Plane Mapper at the preset below. Zoom on the graph of $x^2$ at $1$ and on the graph of $|x|$ at $0$ through three successive magnifications. Then apply $z\mapsto z^2$ to a grid of side $0.01$ centered at $1+i$. Which of the pictures look linear, and which linear map does the last one look like? Write down what you see before going on; we will use it in a few paragraphs.

[FIGURE: Diagram "the microscope". Panel A: graph of $y=x^2$ on $[0.8,1.2]$ with the tangent line at $(1,1)$ in a lighter gray dashed stroke; an inset magnifies a window $[0.99,1.01]$ where the two are indistinguishable. Panel B: graph of $|x|$ on $[-1,1]$ with an inset at $[-0.1,0.1]$ showing the identical corner. Panel C: a $5\times5$ grid of side $0.01$ around $1+i$ and its image under $z\mapsto z^2$ drawn as slightly bent lines, with the parallelogram grid of the linear map overlaid dashed. Grayscale; solid for the curve or image, dashed for the line or linear image. Caption: "Three microscopes".]

[INSTRUMENT: plane-mapper | zoom on a map | maps: curve overlay $y=x^2$ with window center $(1,1)$ and half-width in $\{1,0.1,0.01\}$; curve overlay $y=|x|$ with window center $(0,0)$ and the same half-widths; map $z\mapsto z^2$, grid side $0.01$, center $1+i$, grid $6\times 6$, toggle "overlay Jacobian image" off then on | Which of these pictures stop changing as you zoom, and which linear map does the grid image look like?]

You will have found that $x^2$ at $1$ flattens to a line, that $|x|$ at $0$ never flattens, and that the grid of $z^2$ near $1+i$ becomes a grid of squares turned by $45$ degrees and about $2.8$ times larger. We now have to say what "looks like a linear map" means, precisely enough to prove things about it.

### The definition

The slogan "smooth means straight under the microscope" has one weakness: what is straight? In the plane a straight thing is a line, but the third picture shows a grid turned and stretched, which is not a line but a linear map. Linear maps are exactly the objects of Book 3, and they exist in every dimension. So we let a linear map be the thing the microscope shows.

Fix an open set $U\subseteq\mathbb{R}^n$, a map $f\colon U\to\mathbb{R}^m$, and a point $a\in U$. For a vector $h\in\mathbb{R}^n$ we write $|h|$ for its Euclidean length, the square root of $\langle h,h\rangle$. (The same bars denote the length of vectors in $\mathbb{R}^m$; for a linear map $L$ we write $\|L\|$ for its operator norm, the smallest number with $|Lh|\le\|L\|\,|h|$ for all $h$.) A function $r$ of the vector $h$ is written $o(|h|)$ if $|r(h)|/|h|\to0$ as $h\to0$: it is small even when compared with the small step $h$. This is the usual "small $o$" of the conventions, applied to the step length.

**Definition.** The map $f$ is *differentiable at $a$* if there is a linear map $L\colon\mathbb{R}^n\to\mathbb{R}^m$ with
$$
f(a+h)=f(a)+Lh+r(h),\qquad r(h)=o(|h|),
$$
that is, $|f(a+h)-f(a)-Lh|/|h|\to0$ as $h\to0$. The linear map $L$ is then called the *derivative of $f$ at $a$* and written $Df(a)$.

Read it as the microscope read in words. The point $a$ goes to $f(a)$. A small displacement $h$ from $a$ goes, to first order, to the displacement $Df(a)h$ from $f(a)$. The error is smaller than the step by a factor that tends to zero. The first picture of the chapter is the case $n=m=1$ at $a=1$ for $f(x)=x^2$: here $L$ is multiplication by $2$, and $r(h)=h^2$, which is $o(|h|)$ because $h^2/|h|=|h|\to0$. The diagram below shows the general case.

[FIGURE: Diagram "the error as a gap". Left: a small disc around a point $a$ in the plane. Right: its image under a nonlinear $f$, a slightly curved ellipse-like region (solid outline), and the image of the same disc under the affine map $h\mapsto f(a)+Df(a)h$, an exact ellipse (dashed outline), both centered at $f(a)$. The gap between the two outlines is shaded and labeled "error $r(h)$, smaller than $|h|$". A small arrow marks one point $h$ on the disc and its two images, with the separation labeled $r(h)$. Grayscale.]

The two outlines coincide to first order and part company only at second order; the gap between them is the error. Refine the disc and the gap shrinks faster than the disc does.

Two questions must be answered before the definition deserves the name "the derivative". Can two different linear maps both qualify? And does differentiability say anything about continuity? Each is a short proof from a kernel.

**Theorem (uniqueness of the derivative).** *Kernel: a linear map that is $o(|h|)$ is zero, since scaling a fixed vector toward $0$ leaves the ratio unchanged.* If $L_1$ and $L_2$ both satisfy the definition at $a$, then $L_1=L_2$.

*Proof.* Put $M=L_1-L_2$. Subtracting the two expansions gives $Mh=r_2(h)-r_1(h)$, so $|Mh|/|h|\to0$ as $h\to0$. Fix a vector $v\ne0$ and let $h=tv$ with $t\to0$ through positive values. By linearity $M(tv)=tMv$, and so $|M(tv)|/|tv|=|Mv|/|v|$ for every $t>0$. A quantity that does not depend on $t$ and tends to zero is zero; hence $Mv=0$. This holds for every $v$, so $M=0$. $\square$

The kernel again: a linear map that is $o(|h|)$ is zero, since scaling a fixed vector toward $0$ leaves the ratio unchanged. Notice what the proof used: that $Mh$ is exactly proportional to the scale of $h$. Linearity is not decoration. It is what makes the derivative recoverable from the behavior of $f$ alone.

**Theorem (differentiable implies continuous).** *Kernel: the linear part is at most the operator norm times $|h|$ and the error is below $|h|$, so both tend to zero.* If $f$ is differentiable at $a$ then $f$ is continuous at $a$.

*Proof.* Choose $\delta>0$ so that $|r(h)|\le|h|$ for $|h|<\delta$. For such $h$,
$$
|f(a+h)-f(a)|\le|Df(a)h|+|r(h)|\le(\|Df(a)\|+1)\,|h|,
$$
which tends to $0$ as $h\to0$. $\square$

The kernel again: the linear part is at most the operator norm times $|h|$ and the error is below $|h|$, so both tend to zero. The converse is false and the unit's fourth section is about how false. For now note that the inequality we proved a moment ago, $|f(a+h)-f(a)|\le C|h|$ near $a$, is stronger than continuity. It will be used again.

### Slopes arrive as a consequence

Take $n=m=1$. A linear map $\mathbb{R}\to\mathbb{R}$ is multiplication by a number $c$, since $L(h)=L(1)h$. So $f$ is differentiable at $a$ when some $c$ satisfies $|f(a+h)-f(a)-ch|/|h|\to0$. Divide by $h$ inside the absolute value, which is allowed because $|h|=|h|$: the condition says $\big(f(a+h)-f(a)\big)/h-c\to0$. Thus
$$
Df(a)h=f'(a)\,h,\qquad f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}.
$$
The number $f'(a)$ is what school calls the slope of the tangent and the instantaneous rate of change. It is now a consequence of the definition and no longer the definition. In one variable only we write $f'(a)$ for the number and $Df(a)$ for the linear map "multiply by $f'(a)$"; in every other dimension there is no number, only the map. We keep the map as the primary object because the number does not survive the move to $n>1$.

The two other pictures can now be checked. For $|x|$ at $0$, the quotient $(|h|-0)/h$ is $1$ for $h>0$ and $-1$ for $h<0$: no limit, so no derivative. For the grid of $z^2$ we need dimension two, which will come in the section on coordinates; the answer will be that $Df(a)$ is the matrix $\begin{pmatrix}2&-2\\2&2\end{pmatrix}$ at $a=(1,1)$, a rotation by $45$ degrees with a scaling by $2\sqrt2$.

### First examples

An affine map $f(x)=Bx+c$, with $B$ a matrix and $c$ a vector, satisfies $f(a+h)=f(a)+Bh$ exactly, so the error is zero and $Df(a)=B$ at every $a$. A linear map is its own derivative everywhere. A constant map has derivative $0$.

For $f(x)=x^n$ on $\mathbb{R}$, the binomial theorem gives
$$
(a+h)^n=a^n+na^{n-1}h+\sum_{k=2}^{n}\binom nk a^{n-k}h^k.
$$
For $|h|\le1$ the sum is bounded in absolute value by $|h|^2\sum_{k\ge2}\binom nk|a|^{n-k}$, which is a constant times $h^2$ and is therefore $o(|h|)$. So $(x^n)'=nx^{n-1}$, and the linear part at $a$ is multiplication by $na^{n-1}$.

A less obvious example is a quadratic form, a function of the form $q(x)=x^{\mathsf T}Ax$ on $\mathbb{R}^n$, where $A$ is an $n\times n$ matrix and $x^{\mathsf T}$ is the row vector. Expand $q(a+h)$ and see what survives to first order. We leave this to you, because the expansion is all there is to it.

**Before reading on, try this (P4).** (a) Show that $q(x)=x^{\mathsf T}Ax$ has $Dq(x)h=x^{\mathsf T}(A+A^{\mathsf T})h$. (b) Matrices form a vector space, and the length of a matrix $H$ may be measured by its operator norm $\|H\|$. Show that $\det(I+H)=1+\operatorname{tr}H+o(\|H\|)$ for $2\times2$ matrices $H$, so that the derivative of $\det$ at the identity $I$ is the trace. (c) Show that the derivative of $X\mapsto X^{-1}$ at $I$ is $H\mapsto-H$, using the identity $(I+H)^{-1}-I+H=H^2(I+H)^{-1}$ for small $H$. Part (b) says that near the identity the volume factor of a map is $1$ plus the trace of its deviation from the identity. Part (c) says the inverse of a small perturbation of the identity is the identity minus the perturbation, to first order. Both will be used in T04.09 and T08.04.

Once you have done (a), you will see that the derivative of $x\mapsto|x|^2=x^{\mathsf T}x$ is $h\mapsto2x^{\mathsf T}h$, which is the $n$-dimensional version of "the derivative of $x^2$ is $2x$". Keep this, because it will serve for the gradient.

### The move

Everything we have done is an instance of one move, and it deserves its name now.

> **LINEARIZE.** *Slogan:* replace the thing by its best linear approximation, solve the linear problem, then carry the answer back. *Recipe:* find the linear object (derivative, tangent space, Lie algebra); do linear algebra; transfer back with an inverse-function, implicit-function, Newton or Hensel argument, controlling the error. *Tell:* "near this point it looks almost like a straight line, or a matrix." *First met:* here.

Today we find the linear object, which is the derivative, and learn its calculus. The transfer back, where the work is done and the error must be controlled, waits for T04.05 and T04.09. The move will return in Newton's method, stability of equilibria, tangent spaces of manifolds, Lie algebras and Zariski tangent spaces; each time the linear object is $Df(a)$ in some guise.

## 2. The derivative in coordinates

A linear map between $\mathbb{R}^n$ and $\mathbb{R}^m$ is a matrix. What is the matrix of $Df(a)$? Write $f=(f_1,\dots,f_m)$ for the components of $f$ and $e_1,\dots,e_n$ for the standard basis of $\mathbb{R}^n$. The $j$-th column of the matrix of $Df(a)$ is $Df(a)e_j$. Put $h=te_j$ in the definition and divide by $t$; since $Df(a)(te_j)=t\,Df(a)e_j$, the error term divided by $t$ tends to zero and
$$
Df(a)e_j=\lim_{t\to0}\frac{f(a+te_j)-f(a)}{t}.
$$
The right-hand side is the vector of ordinary one-variable derivatives of the components $f_i$ along the $j$-th axis, the other coordinates held fixed. We write it $\partial_jf(a)$ and call $\partial_jf_i(a)$ the *partial derivative* of $f_i$ with respect to the $j$-th coordinate. The matrix of partial derivatives
$$
Jf(a)=\big(\partial_jf_i(a)\big)_{i,j}
$$
is the *Jacobian matrix* of $f$ at $a$; it has $m$ rows and $n$ columns. We have proved that if $f$ is differentiable at $a$ then all partial derivatives exist at $a$ and the matrix of $Df(a)$ is the Jacobian matrix. Nothing was said in the other direction, and Section 4 will show that nothing could be: partials can exist while the derivative does not.

For $f(x,y)=(xy,\;x+y^2)$, the Jacobian matrix is $\begin{pmatrix}y&x\\1&2y\end{pmatrix}$, and at $(1,2)$ it is $\begin{pmatrix}2&1\\1&4\end{pmatrix}$. That answers the first question of the gate.

**Directional derivatives.** Take any direction, a vector $v\in\mathbb{R}^n$. The *directional derivative* of $f$ at $a$ along $v$ is
$$
D_vf(a)=\lim_{t\to0}\frac{f(a+tv)-f(a)}{t}.
$$
The partial derivatives are the directional derivatives along the basis vectors. If $f$ is differentiable at $a$, the same computation as above, with $h=tv$ in place of $h=te_j$, shows that $D_vf(a)$ exists and equals $Df(a)v$. The derivative contains every directional derivative, linearly in the direction. Linearity in $v$ is a strong statement: the rate of change along $v+w$ is the sum of the rates along $v$ and $w$. The first example of Section 4 shows that two partial derivatives alone do not give this: there $D_{(1,1)}f$ does not exist at all.

**The gradient.** Now let $m=1$, so $f$ is real-valued. Then $Df(a)$ is a linear map $\mathbb{R}^n\to\mathbb{R}$, a row of numbers. The inner product converts such a linear map into a vector: every linear map $\mathbb{R}^n\to\mathbb{R}$ has the form $h\mapsto\langle w,h\rangle$ for exactly one vector $w$ (take $w=\sum_jL(e_j)e_j$, the vector of values on the standard basis). The vector representing $Df(a)$ is the *gradient* $\nabla f(a)$:
$$
Df(a)h=\langle\nabla f(a),h\rangle,\qquad \nabla f(a)=\big(\partial_1f(a),\dots,\partial_nf(a)\big).
$$
Here is where the inner product enters the story, and it enters on purpose: the derivative is the linear map, and the gradient is that map seen through the inner product. A different inner product would give a different gradient and the same derivative. We keep that in mind because, in T08.06, there will be spaces where the derivative exists and no inner product has yet been chosen.

Which direction increases $f$ fastest? Take a unit vector $v$ and the rate $D_vf(a)=\langle\nabla f(a),v\rangle$. By the Cauchy-Schwarz inequality this is at most $|\nabla f(a)|\,|v|=|\nabla f(a)|$, with equality exactly when $v$ is the positive multiple of $\nabla f(a)$ (when $\nabla f(a)\ne0$). So the gradient points in the direction of steepest increase, and its length is the rate of that increase. In the opposite direction the rate is the most negative possible; along any direction perpendicular to the gradient the rate is zero.

For two variables there are two pictures. A *level curve* of $f$ is the set $\{f=c\}$. Along a curve $t\mapsto\gamma(t)$ inside a level curve, $f(\gamma(t))$ is constant; the chain rule of the next section will show that $\langle\nabla f,\gamma'\rangle=0$, so the gradient is perpendicular to the level curve. The *graph* of $f$ is the surface $z=f(x,y)$ in $\mathbb{R}^3$. Its *tangent plane* at $(a,b,f(a,b))$ is the graph of the affine approximation, the plane
$$
z=f(a,b)+\partial_xf(a,b)\,(x-a)+\partial_yf(a,b)\,(y-b).
$$
This is "the best affine approximation to $f$" drawn in space: it is exactly the image of the linear map $Df(a,b)$, translated to the point of the graph. The tangent plane is a derived picture and no longer defines anything.

The fifth question of the gate asks for the steepest direction of $x^2-3xy$ at $(1,1)$. The gradient is $(2x-3y,\,-3x)=(-1,-3)$. The direction is $(-1,-3)/\sqrt{10}$ and the rate is $\sqrt{10}$.

## 3. Rules

Differentiation would be of no use if each new function required a return to the definition. We need rules that build derivatives of complicated maps from simple ones, and the definition suggests them all.

*Linearity.* If $f$ and $g$ are differentiable at $a$ and $c$ is a number, then $f+g$ and $cf$ are differentiable at $a$ with $D(f+g)(a)=Df(a)+Dg(a)$ and $D(cf)(a)=c\,Df(a)$. Add the two expansions; the errors add and a constant multiple of $o(|h|)$ is $o(|h|)$.

*Product rule.* If $f,g\colon U\to\mathbb{R}$ are real-valued and differentiable at $a$, then $fg$ is differentiable at $a$ with $D(fg)(a)=g(a)Df(a)+f(a)Dg(a)$. Write $f(a+h)g(a+h)-f(a)g(a)=f(a)\big(g(a+h)-g(a)\big)+\big(f(a+h)-f(a)\big)g(a+h)$. The first term is $f(a)Dg(a)h+o(|h|)$. In the second, $f(a+h)-f(a)=Df(a)h+o(|h|)$ and $g(a+h)=g(a)+o(1)$ by continuity, which gives $g(a)Df(a)h+o(|h|)$, because $|Df(a)h|\,|g(a+h)-g(a)|\le\|Df(a)\|\,|h|\,o(1)$.

*Quotient rule.* It follows from the product rule and the derivative of $t\mapsto1/t$, which is $-1/t^2$ for $t\ne0$ by direct computation: $\big(\tfrac1{t+h}-\tfrac1t\big)/h=-1/\big(t(t+h)\big)$. Together with the chain rule below this gives $D(1/g)=-Dg/g^2$ and then $D(f/g)=(g\,Df-f\,Dg)/g^2$ where $g(a)\ne0$.

All of these are routine, and your fluency with them is trained in the scales at the end of the chapter. The rule that is not routine is the one that composes.

### The chain rule

Let $f\colon U\to\mathbb{R}^m$ and $g\colon V\to\mathbb{R}^p$ with $f(U)\subseteq V$ and both domains open. If $f$ is differentiable at $a$ and $g$ is differentiable at $f(a)$, what is the derivative of $g\circ f$ at $a$ (the composite $g\circ f$ means first $f$, then $g$)? Think of the microscope. Under magnification near $a$, $f$ looks like the linear map $Df(a)$ taking $h$ to $k=Df(a)h$. Under magnification near $f(a)$, $g$ looks like $Dg(f(a))$ taking $k$ to $Dg(f(a))k$. The composite should look like the composite of the two linear maps, and composition of linear maps is matrix multiplication (T02.07). The conjecture is
$$
D(g\circ f)(a)=Dg(f(a))\circ Df(a).
$$
In coordinates it is the product of Jacobians: $J(g\circ f)(a)=Jg(f(a))\,Jf(a)$. That the derivative of a composite is the composite of the derivatives is not a computation to memorize; it is the fact that "looks like a linear map" is respected by composition. It is why the definition in terms of linear maps is the right one, and it forces the chain rule. In one variable the product of $1\times1$ matrices is the old formula $(g\circ f)'(a)=g'(f(a))f'(a)$.

**Before reading on, try this (P2).** From the $o(|h|)$ definition alone, prove: (a) that the derivative is unique; (b) that differentiability at $a$ implies continuity at $a$; (c) the chain rule, as stated above. You have seen (a) and (b) above; do them again without looking, since they are the two-line warm-up. For (c), write $f(a+h)=f(a)+k$ with $k=Df(a)h+r(h)$ and ask how big $k$ is compared with $h$.

If you attempted (c) you will have found the structure of the proof. The error of the composite has two sources: the error in the first approximation, pushed through the second map; and the error in the second approximation, evaluated at a small increment. The first is a small vector pushed by a bounded linear map; the second is a small error at a small increment. The kernel is
*a bounded linear map of a small error is small, and a small error of a small increment is small.*

**Theorem (the chain rule).** *Kernel: a bounded linear map of a small error is small; a small error of a small increment is small.* With $f$ differentiable at $a$ and $g$ at $b=f(a)$, the composite $g\circ f$ is differentiable at $a$ with $D(g\circ f)(a)=Dg(b)\circ Df(a)$.

*Proof.* Write $f(a+h)=b+k(h)$ where $k(h)=Df(a)h+r(h)$ and $r(h)=o(|h|)$. Since $f$ is continuous at $a$, $k(h)\to0$ as $h\to0$, and $b+k(h)$ lies in the open set $V$ for small $h$. Write $g(b+k)=g(b)+Dg(b)k+s(k)$, and define $\eta(k)=|s(k)|/|k|$ for $k\ne0$ and $\eta(0)=0$. Then $\eta(k)\to0$ as $k\to0$ and $|s(k)|\le\eta(k)|k|$ for all small $k$. Now
$$
g(f(a+h))-g(b)=Dg(b)Df(a)h+\underbrace{Dg(b)r(h)}_{(1)}+\underbrace{s(k(h))}_{(2)}.
$$
Term (1) has size at most $\|Dg(b)\|\,|r(h)|$, which is $o(|h|)$. For term (2), the proof of continuity above gives $|k(h)|\le C|h|$ for $|h|$ small, with $C=\|Df(a)\|+1$. So $|s(k(h))|\le\eta(k(h))\,C|h|$, and $\eta(k(h))\to0$ as $h\to0$ because $k(h)\to0$. Hence term (2) is also $o(|h|)$. The linear part is $Dg(b)\circ Df(a)$ and the rest is $o(|h|)$; by definition and uniqueness this is the derivative. $\square$

The kernel again: a bounded linear map of a small error is small; a small error of a small increment is small. We needed three earlier facts: the operator norm bounds a linear map (T03.07), differentiable implies the bound $|k|\le C|h|$ (this chapter), and the definition of the derivative at the inner point. That is the whole proof; the apparent difficulty of the chain rule in school comes from the fact that dividing by $h$ divides by zero when $k(h)=0$, which the function $\eta$ avoids.

Here is a first use: the claim made earlier that the gradient is perpendicular to level curves. If $\gamma\colon\mathbb{R}\to U$ is a differentiable curve with $f(\gamma(t))=c$, differentiate both sides at $t$ with the chain rule: $0=Df(\gamma(t))\gamma'(t)=\langle\nabla f(\gamma(t)),\gamma'(t)\rangle$.

**Before reading on, try this (P3).** (a) Let $F(x,y)=(x^2-y^2,\,2xy)$ and $G(u,v)=(u+v,\,uv)$. Compute $D(G\circ F)(1,1)$ twice: once by the chain rule, once by composing the two maps first and differentiating the result. (b) For $f(x,y,z)=x^2y+yz^3$ find the directional derivative at $(1,2,1)$ along the unit vector $(1,2,2)/3$, and the direction of steepest increase. (c) Find the tangent plane to $z=x^2+3xy$ at the point $(1,1,4)$. The point is fluency, and the answer to (a) must agree both ways; if it does not, the error is in one of your two computations and finding it is the exercise.

### Inverse functions and parametric curves

A first application of the chain rule carries the derivative across an inverse. Let $f$ be a function of one variable, differentiable at $a$ with $f'(a)\ne0$, and suppose $f$ has an inverse $g$ defined on an interval around $b=f(a)$ which is continuous at $b$. If $g$ were known to be differentiable, the chain rule applied to $g(f(x))=x$ would give $g'(b)f'(a)=1$. We do not know it, so we prove it directly.

**Theorem (derivative of an inverse, one variable).** *Kernel: invert the difference quotient; continuity of the inverse makes the two increments tend to zero together.* Under the assumptions above, $g'(b)=1/f'(a)$.

*Proof.* For $k\ne0$ small, put $h=g(b+k)-a$. Then $h\ne0$ because $g$ is injective, $f(a+h)=b+k$, and $h\to0$ as $k\to0$ by continuity of $g$ at $b$. So
$$
\frac{g(b+k)-g(b)}{k}=\frac{h}{f(a+h)-f(a)}=\Big(\frac{f(a+h)-f(a)}{h}\Big)^{-1}\to\frac1{f'(a)}. \qquad\square
$$
The kernel again: invert the difference quotient; continuity of the inverse makes the two increments tend to zero together. The assumption that the inverse is continuous is automatic for continuous strictly monotone $f$ on an interval, because a monotone function whose image is an interval has no jumps (L2, by the intermediate value theorem).

*Powers with rational exponents.* On $(0,\infty)$, the function $x\mapsto x^q$ is continuous, strictly increasing and has derivative $qx^{q-1}\ne0$. Its inverse is $y\mapsto y^{1/q}$, so by the theorem, at $y=x^q$,
$$
\big(y^{1/q}\big)'=\frac1{qx^{q-1}}=\frac1q\,y^{\frac1q-1}.
$$
Then $y^{p/q}=(y^{1/q})^p$, and by the chain rule applied to $t\mapsto t^p$ after $y\mapsto y^{1/q}$, $(y^{p/q})'=p\,y^{(p-1)/q}\cdot\frac1q\,y^{\frac1q-1}=\frac pq\,y^{\frac pq-1}$. The power rule holds for rational exponents. We still cannot differentiate $x^{\sqrt2}$; that needs exponentials and waits for T04.07.

*Parametric curves.* A curve is often given by a pair $x=x(t)$, $y=y(t)$ and not as $y$ against $x$. If $x$ and $y$ are differentiable and $x'(t_0)\ne0$, then $dy/dx=y'(t)/x'(t)$ at $t_0$. The reason: if $x'$ is also continuous (as for polynomials), then $x'>0$ or $x'<0$ in a neighborhood of $t_0$, so $x$ is strictly monotone there (we prove this from the sign of the derivative in the next section), and $t$ is a continuous function of $x$ with $t'(x)=1/x'(t)$ by the inverse theorem. Then $y=y(t(x))$ and the chain rule gives $y'(t)/x'(t)$.

**Before reading on, try this (P9).** We met two cubics in T02.02: the cusp $y^2=x^3$ and the node $y^2=x^2(x+1)$. Parametrize the cusp by $(t^2,t^3)$ and the node by $(t^2-1,\,t(t^2-1))$, and check that these satisfy the equations. Compute $dy/dx$ where the parametrization allows it, and explain what happens to the velocity vector $(x'(t),y'(t))$ at the singular point of each curve. The two cubics will return in T10.08 and what you find here is the first part of the story.

### Implicit differentiation (L2)

Sometimes a curve is given by an equation $F(x,y)=0$ and no formula for $y$. If we assume that near a point the curve is the graph of a differentiable function $y=y(x)$, then $F(x,y(x))=0$ for all $x$ near the point and the chain rule applied to both sides gives $\partial_xF+\partial_yF\,y'=0$, so $y'=-\partial_xF/\partial_yF$ where $\partial_yF\ne0$. For the circle $x^2+y^2=1$ this gives $y'=-x/y$ at every point with $y\ne0$, as the radius being perpendicular to the tangent requires. This is a computation, and an honest one, but the assumption "the curve is locally a differentiable graph" has not been justified; T04.09 will show when it is true. At this stage use it as a method and keep the assumption in view.

## 4. Where differentiability fails

The cast has two characters who meet here. The first is `delta-and-bump`, which debuts in this chapter in its simplest forms: the absolute value $|x|$ and the step function $\mathbf 1_{[0,\infty)}$. The second, `monsters`, whom you met in T04.03 as the indicator $\mathbf 1_{\mathbb Q}$ of the rationals, the powers $x^n$ on $[0,1]$ and their relatives, each killing one false belief. Here they kill a new one: that a function is differentiable unless something visibly breaks.

The function $|x|$ is continuous at $0$ and is not differentiable there, as we saw: the one-sided quotients are $+1$ and $-1$. Away from $0$ it is differentiable with derivative $\pm1$, since near $a>0$ it agrees with $x$ and near $a<0$ with $-x$. The step function $s(x)=1$ for $x\ge0$ and $0$ for $x<0$ is not continuous at $0$, so by the theorem of Section 1 it is not differentiable there. Its derivative is $0$ everywhere else. The step is also the first appearance of a question that will return as the Dirac delta, the object that wants to be the derivative of the step. It is not a function, and it waits for a later book.

The function $x|x|$ looks as if it should be rough at $0$ and is not. At $0$ the quotient is $h|h|/h=|h|\to0$, so it is differentiable with derivative $0$. For $x>0$ it is $x^2$ with derivative $2x$, and for $x<0$ it is $-x^2$ with derivative $-2x$; so its derivative is $2|x|$. That function has a corner. So $x|x|$ is differentiable everywhere and its derivative is not differentiable at $0$. Differentiability can be lost one derivative later. This is a direct example of the classes $C^k$ of Section 7.

Now the monster. The function $m(x)=x^2\mathbf 1_{\mathbb Q}(x)$ equals $x^2$ at rational points and $0$ at irrational ones. At $0$ we have $|m(h)|\le h^2$, so $|m(h)|/|h|\le|h|\to0$, and $m$ is differentiable at $0$ with $Dm(0)=0$. At any other point $a$, take rational and irrational points arbitrarily near $a$: $m$ is near $a^2\ne0$ along the former and equal to $0$ along the latter, so $m$ is not even continuous at $a$, and by the theorem of Section 1 not differentiable. So $m$ is differentiable at exactly one point. A picture of a derivative as the slope of a drawn curve could never have suggested that such a function exists.

### Two variables

In one variable the failure is a corner, a jump, a wild oscillation. In two variables there is a new way to fail, and it is the one that makes the coordinate picture of the derivative dangerous. We have shown that if $f$ is differentiable then all partial derivatives exist and the matrix of $Df$ is made of them. Now we ask for the converse: if all partials exist at a point, is $f$ differentiable there?

**Before reading on, try this (P5).** (a) Let $f(x,y)=xy/(x^2+y^2)$ with $f(0,0)=0$. Show that both partial derivatives exist at the origin but $f$ is not differentiable there. (b) Let $g(x,y)=x^3y/(x^6+y^2)$ with $g(0,0)=0$. Show that every directional derivative of $g$ at the origin exists and equals $0$, and nevertheless $g(x,x^3)=\tfrac12$ for $x\ne0$. (c) Show that $x^2\mathbf 1_{\mathbb Q}(x)$ is differentiable only at $0$. Part (c) is the argument given above; do it from scratch. For (a) and (b), ask what a differentiable function must do along a curve through the point.

You will have found that the answer to the converse is no, in the strongest possible form. For $f$ in (a), $f(h,0)=0$ and $f(0,k)=0$, so both partials at the origin are $0$. But $f(t,t)=\frac12$ for all $t\ne0$: along the diagonal the function is the constant $\frac12$, while $f(0,0)=0$. A function that is not continuous at the origin is not differentiable there, by the theorem of Section 1. So existence of both partials leaves open continuity itself.

The function $g$ is worse. Along a line $t\mapsto(tv_1,tv_2)$ with $v_2\ne0$, $g(tv)/t=t\,v_1^3v_2/(t^4v_1^6+v_2^2)\to0$, and with $v_2=0$ the function is zero throughout. So every directional derivative is $0$ and the "differential" would be the zero map in every direction, and yet along the cubic $y=x^3$ the function is $\frac12$ and never approaches $g(0,0)=0$. Straight-line rays are blind to a curve that approaches the origin tangentially to the $x$-axis. Partial derivatives and even all directional derivatives look only at straight lines through the point; the derivative demands control in all approaches at once, with a single linear map. Partial derivatives do not make a derivative.

The lesson is a warning for what follows: to prove that a function is differentiable, checking its partial derivatives is not enough without a further hypothesis. Section 6 supplies the hypothesis.

## 5. The mean value theorem

All the results so far are local. The derivative at a point says what happens near a point. We now show how to use it for global conclusions: knowing the sign or size of $f'$ on a whole interval, what can be said about $f$ on that interval?

The first step is old and well known. At a maximum, a smooth function is flat.

**Theorem (Fermat).** If $f\colon(a,b)\to\mathbb{R}$ is differentiable at an interior point $c$ and has a local maximum or local minimum at $c$, then $f'(c)=0$.

*Proof.* Suppose $c$ is a local maximum. For small $h>0$, $\big(f(c+h)-f(c)\big)/h\le0$, and for small $h<0$ the same quotient is $\ge0$. The limit $f'(c)$ exists, so it is both $\le0$ and $\ge0$. The case of a minimum is the same with signs reversed. $\square$

A point where $Df(c)=0$ is called a *critical point*; Fermat says that interior extrema of differentiable functions are critical points. Fermat is a proof in four lines and it is the proof that the derivative is a necessary-condition detector. From Fermat we extract a global theorem with the help of compactness.

**Theorem (Rolle).** *Kernel: a continuous function on a closed interval attains an extreme; an interior one has zero derivative, and so does a constant.* If $f\colon[a,b]\to\mathbb{R}$ is continuous, differentiable on $(a,b)$, and $f(a)=f(b)$, then $f'(c)=0$ for some $c\in(a,b)$.

*Proof.* This is COMPACTIFY at work: put the problem on a compact set, where an extreme is attained. By the extreme value theorem (T04.03) $f$ attains a maximum $M$ and a minimum $m$ on $[a,b]$. If both are attained at endpoints, $M=m=f(a)=f(b)$ and $f$ is constant, so $f'(c)=0$ for any $c$. Otherwise one of them is attained at an interior point $c$, and Fermat gives $f'(c)=0$. $\square$

The kernel again: a continuous function on a closed interval attains an extreme; an interior one has zero derivative, and so does a constant. Rolle is not a statement about slopes. It is a statement that a differentiable function that leaves a value and returns to it must turn around somewhere in between.

How could this be generalized? Rolle's hypothesis $f(a)=f(b)$ is special. For a general $f$, the chord from $(a,f(a))$ to $(b,f(b))$ is not horizontal, but subtracting the chord makes it horizontal.

**Theorem (mean value theorem).** *Kernel: subtract the chord; the difference takes equal values at the endpoints, so Rolle applies.* If $f$ is continuous on $[a,b]$ and differentiable on $(a,b)$, there is $c\in(a,b)$ with $f(b)-f(a)=f'(c)(b-a)$.

*Proof.* Let $\varphi(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)$. It is continuous on $[a,b]$, differentiable on $(a,b)$, and $\varphi(a)=\varphi(b)=0$. Rolle gives $c$ with $\varphi'(c)=0$, which says $f'(c)=\frac{f(b)-f(a)}{b-a}$. $\square$

The kernel again: subtract the chord; the difference takes equal values at the endpoints, so Rolle applies. The statement has a version for two functions. If $f,g$ are continuous on $[a,b]$ and differentiable inside, then there is $c$ with $f'(c)\big(g(b)-g(a)\big)=g'(c)\big(f(b)-f(a)\big)$. The proof applies Rolle to $\varphi(x)=f(x)\big(g(b)-g(a)\big)-g(x)\big(f(b)-f(a)\big)$, which has $\varphi(a)=\varphi(b)=f(a)g(b)-g(a)f(b)$. This is Cauchy's mean value theorem; its kernel is again to subtract the chord, now in the plane of the curve $(g(x),f(x))$.

The mean value theorem does something that no pointwise statement does: it ties the average change over an interval to the instantaneous change at one point inside it. Here are the consequences, each a one-line proof; P7 asks you to write them out.

If $f'=0$ on an interval, then $f(y)-f(x)=f'(c)(y-x)=0$ for any $x<y$ in it, so $f$ is constant. If $f'>0$ on an interval, then $f(y)-f(x)=f'(c)(y-x)>0$, so $f$ is strictly increasing, and similarly for $\ge0$, $<0$. If $|f'|\le M$ on an interval, then $|f(y)-f(x)|\le M|y-x|$: $f$ is *Lipschitz* with constant $M$, a bound that is uniform across the interval, much stronger than continuity.

**Before reading on, try this (P6).** (a) Prove that $na^{n-1}(b-a)\le b^n-a^n\le nb^{n-1}(b-a)$ for $0<a<b$ and $n\ge1$. (b) Use the mean value theorem for $\sqrt x$ to deduce $10.04<\sqrt{101}<10.05$. (c) Prove that if $f\colon[a,b]\to[a,b]$ is differentiable with $|f'|\le q<1$, then $f$ is a contraction. Part (c) is the bridge to the contraction theorem of T04.03: here is where FIX gets a criterion that can be checked by differentiating.

**Before reading on, try this (P7).** (a) Prove that if $f'>0$ on an interval then $f$ is strictly increasing, and that $f'=0$ on an interval gives $f$ constant. (b) Show that $x^3$ is strictly increasing although $f'(0)=0$. (c) Prove that $x^3-3x+1$ has exactly three real roots. The pair "monotonicity from the derivative" and "count the roots by sign changes between turning points" is the standard combination in examinations.

### Several variables

Is there a mean value theorem for $f\colon U\to\mathbb{R}^m$? The equation $f(b)-f(a)=Df(c)(b-a)$ fails for vector-valued maps: if $f(t)=(t^2,t^3)$ on $[-1,1]$, then $f(1)-f(-1)=(0,2)$, while $Df(c)\cdot2=(4c,6c^2)$ equals $(0,2)$ for no $c$: the first coordinate forces $c=0$ and the second then fails. The curve is the cusp of T02.02, and the failure is that a vector cannot be hit by one velocity at one instant. What does survive is an inequality.

**Theorem (mean value inequality).** *Kernel: project onto the unit vector along $f(b)-f(a)$; apply the one-variable mean value theorem to the projection along the segment.* Let $U$ be open, $f\colon U\to\mathbb{R}^m$ differentiable, and suppose the segment $[a,b]=\{a+t(b-a):0\le t\le1\}$ lies in $U$. Then $|f(b)-f(a)|\le\sup_{x\in[a,b]}\|Df(x)\|\;|b-a|$.

*Proof.* If $f(b)=f(a)$ there is nothing to prove. Otherwise let $u=\big(f(b)-f(a)\big)/|f(b)-f(a)|$ and define the real function $g(t)=\langle f(a+t(b-a)),u\rangle$ on $[0,1]$. It is a composite of the segment, $f$, and the linear map $\langle\cdot,u\rangle$, so it is differentiable with $g'(t)=\langle Df(a+t(b-a))(b-a),u\rangle$ by the chain rule. Now $g(1)-g(0)=\langle f(b)-f(a),u\rangle=|f(b)-f(a)|$. The one-variable mean value theorem gives $\tau\in(0,1)$ with
$$
|f(b)-f(a)|=g'(\tau)=\langle Df(c)(b-a),u\rangle\le|Df(c)(b-a)|\le\|Df(c)\|\,|b-a|,
$$
where $c=a+\tau(b-a)$, by the Cauchy-Schwarz inequality and the definition of the operator norm. $\square$

The kernel again: project onto the unit vector along $f(b)-f(a)$; apply the one-variable mean value theorem to the projection along the segment. The trick is to turn the vector problem into a scalar one by projecting on the only direction where the vector difference is large. If $\|Df\|\le M$ on a convex open set, $f$ is $M$-Lipschitz there: this is the several-variable form of the contraction criterion of P6(c).

## 6. Continuous partials suffice

Section 4 ended with a warning, and this section gives the best possible hope. The Jacobian is an easy object to compute. When is it the derivative?

The MOVE here is APPROXIMATE: get the hard thing as a limit of easy things, with the error under control. The hard thing is a two-dimensional error $f(a+h)-f(a)-Jf(a)h$. The easy things are one-variable differences, each controlled by the one-variable mean value theorem. The delta from the last time APPROXIMATE appeared, in the Archimedean polygons and then in limits, is that the approximants now live in several variables and the error must be controlled uniformly in the direction of $h$; we meet this by going from $a$ to $a+h$ one coordinate at a time.

**Before reading on, try this (P8).** Prove that a function $f$ on an open subset of $\mathbb{R}^2$ whose partial derivatives exist and are continuous is differentiable. Write $a=(a_1,a_2)$, $h=(h_1,h_2)$, and split $f(a+h)-f(a)$ into the change from $(a_1,a_2)$ to $(a_1,a_2+h_2)$ plus the change from there to $(a_1+h_1,a_2+h_2)$. What does the mean value theorem say about each?

**Theorem (continuous partials imply differentiable).** *Kernel: walk from $a$ to $a+h$ one coordinate at a time; the mean value theorem on each leg and continuity of partials give $o(|h|)$.* Let $U\subseteq\mathbb{R}^n$ be open and $f\colon U\to\mathbb{R}$ have all partial derivatives existing and continuous in $U$. Then $f$ is differentiable at every point of $U$, with $Df(a)$ the Jacobian row.

*Proof for $n=2$ (the general case is the same with $n$ legs).* Fix $a$ and let $h=(h_1,h_2)$ be small enough that the ball of radius $|h|$ around $a$ lies in $U$. Then
$$
f(a+h)-f(a)=\big[f(a_1+h_1,a_2+h_2)-f(a_1,a_2+h_2)\big]+\big[f(a_1,a_2+h_2)-f(a_1,a_2)\big].
$$
Each bracket changes one coordinate. Apply the one-variable mean value theorem to $x\mapsto f(x,a_2+h_2)$ on the interval from $a_1$ to $a_1+h_1$, and to $y\mapsto f(a_1,y)$ from $a_2$ to $a_2+h_2$: there are points $\xi=(a_1+\theta_1h_1,\,a_2+h_2)$ and $\zeta=(a_1,\,a_2+\theta_2h_2)$, with $\theta_1,\theta_2\in(0,1)$, such that
$$
f(a+h)-f(a)=\partial_1f(\xi)\,h_1+\partial_2f(\zeta)\,h_2.
$$
Subtract $\partial_1f(a)h_1+\partial_2f(a)h_2$ and use $|h_1|,|h_2|\le|h|$:
$$
\big|f(a+h)-f(a)-\partial_1f(a)h_1-\partial_2f(a)h_2\big|\le\big(|\partial_1f(\xi)-\partial_1f(a)|+|\partial_2f(\zeta)-\partial_2f(a)|\big)\,|h|.
$$
As $h\to0$ both $\xi$ and $\zeta$ tend to $a$, and continuity of the partials makes the bracket tend to $0$. So the error is $o(|h|)$ and the Jacobian row is the derivative. $\square$

The kernel again: walk from $a$ to $a+h$ one coordinate at a time; the mean value theorem on each leg and continuity of partials give $o(|h|)$. The step where the mean value theorem produces the points $\xi$ and $\zeta$ is the delta. We do not know where on the leg they are; we know only that they are within $|h|$ of $a$, and that is all the continuity of partials requires. In the same way the continuous condition fails for $f=xy/(x^2+y^2)$: the partials exist everywhere, and have no limit at the origin.

A map is of class $C^1$ on $U$ if all its partial derivatives exist and are continuous on $U$; the theorem says $C^1$ maps are differentiable at every point, and $Df$ itself then depends continuously on the point. The Jacobian becomes a practical test: to check that a map is differentiable at every point of an open set, compute its partials and observe that they are continuous (rational, polynomial and algebraic expressions are continuous where defined). This turns the definition, which is hard to verify, into a computation, and it is the test used in every later unit. The converse is false, but an example needs an oscillating function and waits for T04.07.

## 7. Higher derivatives (L2)

If $f\colon U\to\mathbb{R}^m$ is differentiable at every point of $U$, the map $x\mapsto Df(x)$ goes from $U$ to the space of linear maps $\mathbb{R}^n\to\mathbb{R}^m$, which is a vector space with the operator norm, and we can ask whether it is differentiable. Its derivative at $a$ takes a vector $k$ to a linear map $D^2f(a)k$, which then acts on a second vector $h$. So the second derivative is a function $(k,h)\mapsto D^2f(a)(k)(h)$, linear in each of $k$ and $h$: a bilinear map $\mathbb{R}^n\times\mathbb{R}^n\to\mathbb{R}^m$. In coordinates, for real-valued $f$, a bilinear map is a matrix, the *Hessian matrix* $\big(\partial_i\partial_jf(a)\big)_{i,j}$ of second partial derivatives. Here $\partial_i\partial_jf$ stands for first differentiating in the $i$-th variable and then the $j$-th, reading left to right. A function is of class $C^k$ on $U$, written $C^k(U)$, if all partial derivatives up to order $k$ exist and are continuous.

The matrix looks like it could depend on the order in which the partials are taken. For all functions we meet it does not.

**Theorem (symmetry of mixed partials, L2).** If $f$ is $C^2$ on an open set, then $\partial_i\partial_jf=\partial_j\partial_if$ at every point.

*Idea of the proof.* In two variables, look at the second difference $\Delta=f(a+h,b+k)-f(a+h,b)-f(a,b+k)+f(a,b)$. Group it by rows: $\Delta=\varphi(a+h)-\varphi(a)$ with $\varphi(x)=f(x,b+k)-f(x,b)$; the mean value theorem gives $\Delta=h\,\varphi'(\xi)=h\big(\partial_xf(\xi,b+k)-\partial_xf(\xi,b)\big)$ and then again $=hk\,\partial_y\partial_xf(\xi,\eta)$. Group by columns instead and get $hk\,\partial_x\partial_yf(\xi',\eta')$. Divide by $hk$, let both go to $0$, and use continuity of the second partials at $(a,b)$ to conclude that the two orders agree.

The condition of continuity cannot be dropped, as the following problem shows.

**Before reading on, try this (P10).** (a) Compute the Hessian matrix of $x^3y^2+xy^4$ and check that the mixed partials agree. (b) For $f(x,y)=xy(x^2-y^2)/(x^2+y^2)$ with $f(0,0)=0$, show that $\partial_x\partial_yf(0,0)=-1$ and $\partial_y\partial_xf(0,0)=1$. Use the convention of this section: $\partial_x\partial_yf$ means differentiate first in $x$, then in $y$. For (b) the partial $\partial_xf$ on the $y$-axis is needed first: compute $\partial_xf(0,y)$ for $y\ne0$ and then differentiate in $y$.

The counterexample shows what the hypothesis protects. The second partials of $f$ exist at the origin but are not continuous there, and the two orders produce different numbers. Two derivatives, each in a different direction, no longer commute. Second derivatives and their use for deciding maximum and minimum belong to T04.05; here we keep only the definition and the symmetry.

## 8. The microscope again

The move LINEARIZE reappears. Its recipe was: find the linear object, do linear algebra, transfer back. In the first picture of this chapter we applied it to a graph. Now we apply it to a map of the plane, and the linear object is no longer a slope but a matrix.

Take $f(z)=z^2$ on $\mathbb{C}=\mathbb{R}^2$, so with $z=x+iy$, $f(x,y)=(x^2-y^2,\,2xy)$. This is the map $F$ of problem P3. Its Jacobian is
$$
Jf(x,y)=\begin{pmatrix}2x&-2y\\2y&2x\end{pmatrix}.
$$
At $1+i$ it is $\begin{pmatrix}2&-2\\2&2\end{pmatrix}=2\sqrt2\begin{pmatrix}\cos\frac\pi4&-\sin\frac\pi4\\\sin\frac\pi4&\cos\frac\pi4\end{pmatrix}$. A rotation by $\frac\pi4$ combined with a scaling by $2\sqrt2$: that is, multiplication by the complex number $2z=2+2i$. This is what you saw in P1. The linear map attached to $z\mapsto z^2$ at $z$ is "multiply by $2z$", a rotation-scaling at every point, and this is a fact about the complex plane that is the starting point of T07.01: the complex derivative is the Jacobian that happens to be a rotation-scaling.

The determinant of the Jacobian is $4x^2+4y^2=|2z|^2$, here $8$: the local factor by which areas are multiplied. A square of side $0.01$ around $1+i$ has area $10^{-4}$ and goes to a region of area about $8\times10^{-4}$. (The exact area is $0.00080000667$; the difference from $8\times10^{-4}$ is of second order.) The absolute value of the Jacobian determinant is the local area factor, and the volume factor of T03.04 turns into a rate; T04.10 will turn this into the change-of-variables formula for integrals.

Where the Jacobian is invertible the map looks invertible, and the linear algebra of Book 3 says that it is: near a point where $\det Jf\ne0$ a $C^1$ map should have a $C^1$ inverse with derivative the inverse matrix. That is the inverse function theorem, to be proved in T04.09 by a LINEARIZE-and-transfer-back argument, with a contraction (the FIX of T04.03) doing the transfer. Where the determinant is zero, as at $z=0$ for $z^2$, the linear approximation collapses: $Jf(0)=0$ and the map does something no linear map does, sending $z$ and $-z$ to the same point. At the origin the map folds the plane onto itself with a two-to-one wrap.

[INSTRUMENT: plane-mapper | zoom on a map | maps: A: $(x,y)\mapsto(x^2-y^2,\,2xy)$; B: $(x,y)\mapsto(x^2-y^2,\,2xy+x)$; centers to try for B: $(1,1)$, $(0.5,0)$, $(0,0)$, $(0,-0.5)$, $(0.25,-0.25)$; grid sides $0.2$, $0.05$, $0.01$; toggle "overlay image under Jacobian at the center", readout "determinant of Jacobian at center" | For each center, at which grid side does the overlay stop being distinguishable from the true image? At which centers does it never?]

If you want the second map of the instrument should compute: the map $(x,y)\mapsto(x^2-y^2,2xy+x)$ has Jacobian $\begin{pmatrix}2x&-2y\\2y+1&2x\end{pmatrix}$ and determinant $4x^2+4y^2+2y$. At $(1,1)$ this is $10$. The determinant vanishes on the circle $x^2+(y+\frac14)^2=\frac1{16}$, which passes through the origin, and the grid is crushed toward a line wherever the center lies on it. The picture shows folds along a curve, where a plane map of this kind is singular. Predict first where the folds appear, then play.

## The ledger

*Terms and notation introduced.* Differentiable; derivative $Df(a)$ as the linear map with $f(a+h)=f(a)+Df(a)h+o(|h|)$; $f'(a)$ in one variable; Jacobian matrix $Jf(a)$; partial derivative $\partial_jf$; directional derivative $D_vf$; gradient $\nabla f$; level curve; tangent plane; Lipschitz bound; $C^1$, $C^k(U)$; Hessian matrix; $|h|$ for the length of a vector, $\|L\|$ for the operator norm.

*L3 theorems and kernels.* Uniqueness: a linear map that is $o(|h|)$ is zero. Differentiable implies continuous: linear part $\le\|Df\||h|$, error below $|h|$. Chain rule: a bounded linear map of a small error is small; a small error of a small increment is small. Derivative of an inverse: invert the difference quotient. Rolle: a continuous function on a closed interval attains an extreme. Mean value theorem and Cauchy's version: subtract the chord. Mean value inequality: project onto the unit vector along $f(b)-f(a)$. Continuous partials imply differentiable: walk one coordinate at a time. At level L2: symmetry of mixed partials (second difference, two orders); implicit differentiation (assuming a differentiable graph).

*Moves.* LINEARIZE met and named (find the linear object; later, transfer back). APPROXIMATE used (control the error one coordinate at a time). COMPACTIFY used in Rolle; FIX appears in the contraction criterion.

*Next.* At an interior maximum or minimum the derivative vanishes; but at a critical point, what decides between a maximum, a minimum and a saddle, and how good is the linear approximation, quantitatively? Both questions are answered by looking one order further, in T04.05.
