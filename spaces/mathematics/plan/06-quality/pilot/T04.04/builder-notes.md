# Builder notes T04.04: spec sufficiency

## Things the spec could not do as written, or got wrong
1. P10 order convention. With the standard reading $\partial_x\partial_y f=\partial_x(\partial_y f)$, the true values are $+1$ for $\partial_x\partial_yf(0,0)$ and $-1$ for $\partial_y\partial_xf(0,0)$, the reverse of the spec. The spec says "with the order convention stated", so I fixed the non-standard left-to-right reading (differentiate first in the left variable) in Section 7. The conventions file fixes no order convention for iterated partials; it should.
2. Brief item "20 sample items" (build-procedure Step 3) versus "ten sample items" (task instruction). I wrote ten.
3. The spec asks that LINEARIZE be introduced by beat 1 and the "Plane Mapper" be used in P1 on graphs of $x^2$ and $|x|$, but the instrument is "applies a map of the plane or of $\mathbb{C}$ to a grid or region", and the only preset named is "zoom on a map". Zooming into a graph is not clearly a map of the plane. I invented a curve-overlay parameter for the preset. The instrument spec (not available to me) may or may not support it.
4. Spec lists the quadratic form $x^{\mathsf T}Ax$ as an example in beat 1 and also as P4(a) (a forge problem). I made it the problem and withheld it from the text.
5. P2 (forge: uniqueness, continuity, chain rule) sits at beat 3 but uniqueness is needed by the definition in beat 1. I proved uniqueness and continuity in the text at beat 1 (the Results list and the acceptance rule on kernels demand it) and set P2 as a re-derivation plus the chain rule. Part of P2 is therefore not a forge.
6. P7(a) (monotonicity, constancy) duplicates what beat 5 says the text derives as consequences; I gave one-line proofs in the text and had P7 ask for a written version. Either the text or the problem is redundant.
7. P3 is placed at beat 3 but includes a tangent plane and a directional derivative from beat 2; beat 2 therefore has no problem of its own and runs about 1,000 words without one.
8. Spec "inverse function in one variable, hence $x^{p/q}$" needs continuity of the inverse; I marked the monotone-image-is-interval step L2 and did not prove it. Not in the reader's state.

## Guesses and decisions the brief did not settle
- Vector length: spec writes $|h|$; conventions write $\|v\|$. I used $|h|$ for the Euclidean length of vectors and $\|L\|$ for the operator norm, and said so in the text.
- The COMPACTIFY card is not in the brief (only LINEARIZE and APPROXIMATE are), so the one-sentence recipe I gave for COMPACTIFY ("put the problem on a compact set, where an extreme is attained") is my invention. Same for FIX ("contraction") and the earlier APPROXIMATE instance (T02.01 polygons), which comes from the APPROXIMATE card.
- The reader's state lists no theorem that every linear functional is an inner product; I proved it in a parenthesis ($w=\sum L(e_j)e_j$).
- The reader's state does not include "linear map on matrices" or the operator norm on matrix spaces beyond T03.07; I assumed the operator norm applies to $2\times2$ matrices as maps $\mathbb{R}^2\to\mathbb{R}^2$ and used entries bounded by $\|H\|$. P4(b) is done for $2\times2$ only; the spec says $\det(I+H)$ with no size.
- P4(c) needs $I+H$ invertible for small $H$ and a bound on its inverse; the spec's identity assumes it. I gave the bound in the solution hints (no Neumann series).
- Parametric differentiation: the spec says "where $x'(t)\ne0$"; the proof needs $x'$ continuous or at least local monotonicity. I assumed continuous $x'$ (true for the polynomial examples).
- The mean value theorem fails for vector-valued maps; I chose the counterexample $(t^2,t^3)$ on $[-1,1]$ (the cast's cusp) because $(\cos t,\sin t)$ would use $\sin'=\cos$, which the builder notes forbid.
- Proof of continuous partials is written for $n=2$ (P8's statement) and claimed "the same with $n$ legs" for general $n$.
- The Dirac delta is mentioned without a unit pointer, since the brief gives only "later" arcs; I used no unit number.
- The converse "differentiable does not imply $C^1$" needs $x^2\sin(1/x)$, forbidden here; I deferred to T04.07 with no example.
- Beat 8's second map $(x^2-y^2,2xy+x)$: I computed its Jacobian determinant $4x^2+4y^2+2y$ and its singular circle $x^2+(y+\tfrac14)^2=\tfrac1{16}$ (spec gave none) and chose instrument centers on and off that circle. The spec says "at $0$ it folds" for $z^2$; for the second map the origin is also singular, which the spec does not mention.
- Instrument slug parameters (grid sizes, toggles, readouts) are all mine.
- The gate sits at the head of the unit; the Hook follows it. The procedure says the Hook comes first; no rule says where the gate goes.
- Diagrams: the spec's "diagram" (disc and image) became one figure; I added a three-panel "microscope" figure that the spec does not require.
- Word count: unit.md is about 7,600 tokens by `wc -w` (formulas count as words); true prose is somewhat less.
- The "Leaves the reader with" list includes "critical point" but the spec's beats never define it (only Fermat's statement at an interior extremum). I did not define the term. (Fixed later: critical point is now defined after Fermat.) Also "level curve" appears only in the coordinates beat; "Lipschitz bound" defined in beat 5.

## Things that were hard to do within the spec
- Kernel at most 25 words for the continuous-partials theorem and Rolle: I had to cut my first drafts; the spec's own kernel for Rolle has two clauses and does not fit as given.
- Beat order puts the chain rule (3) before the mean value theorem (5), but parametric differentiation in beat 3 needs "positive derivative implies monotone" from beat 5. I forward-referenced it.
