# T07.03 Loops, lifts and coverings

> **Gate.** If you can answer all five, you may skip this unit.
> 1. Give the kernel of the proof that $\pi_1(S^1)\cong\mathbb{Z}$.
> 2. Is $z\mapsto z^3-3z$ a covering map $\mathbb{C}\to\mathbb{C}$? Why not?
> 3. How many connected 2-sheeted covers has the torus?
> 4. Prove there is no retraction of the disc onto its boundary.
> 5. What is the deck group of a regular cover with subgroup $H$?

Take a paper map of a country and lay it flat on a table inside that country. Now pick it up, crumple it any way you like, without tearing, and drop the crumpled ball back on the table, still inside the country's borders. There is a point of the map that lies exactly above the place on the ground that it represents. Always. However you crumple.

[FIGURE: F1. Left: an outline of a country (a blob with no lakes, shaded light gray) with a flat rectangular map of the same country lying inside it. Right: the same outline with the map crumpled into an irregular folded shape, still inside the outline; one point marked with a small black dot on the map and a small circle on the ground directly beneath it, labeled "this point lies over itself". Grayscale.]

Why should that be? The map defines a continuous function from the country to itself: send each place to the place on the ground beneath its picture. The claim is that every such function has a fixed point. There is no formula for the crumpling, nothing to compute; something about the shape of the country forces the fixed point. If the country were a ring around a lake, the claim would fail: rotate the map a little about the lake and no point stays put.

So the theorem is about holes. You have met a detector of holes before. In T07.02 the winding number $n(\gamma,a)$ counted how many times a closed curve $\gamma$ goes around $a$, an integer unchanged when $\gamma$ is deformed in $\mathbb{C}\setminus\{a\}$. But it was built from the integral $\frac1{2\pi i}\oint_\gamma\frac{dz}{z-a}$ and lived in the plane. A crumpled map is not holomorphic, and holes can sit in any space. This chapter makes the winding number into topology: a group, attached to any reasonable space, that detects its holes. We compute it for the circle by one idea, lifting, and from that computation prove the fixed point theorem, the fundamental theorem of algebra and a theorem about antipodal points. Then lifting grows into a theory of covering spaces, which turns out to be Galois theory in another language.

## Loops become a group

We need a setting. Throughout this chapter a *space* is a subset $X$ of some $\mathbb{R}^n$, with the distance it inherits, and maps are continuous. Every argument we give works unchanged for the more general spaces of T07.07; you will not have to relearn anything.

A *path* in $X$ is a continuous map $\gamma\colon[0,1]\to X$; it runs from $\gamma(0)$ to $\gamma(1)$. A *loop at $x_0$* is a path with $\gamma(0)=\gamma(1)=x_0$. In T07.02 you deformed paths in a domain of $\mathbb{C}$; we keep the same idea and fix the endpoints. Two paths $\gamma,\delta$ from $x_0$ to $x_1$ are *path homotopic*, written $\gamma\simeq\delta$, if there is a continuous $H\colon[0,1]\times[0,1]\to X$ with $H(t,0)=\gamma(t)$, $H(t,1)=\delta(t)$, $H(0,s)=x_0$ and $H(1,s)=x_1$ for all $s,t$. Think of $s$ as time: at each moment $H(\cdot,s)$ is a path from $x_0$ to $x_1$, and the paths move continuously from $\gamma$ to $\delta$ with their ends pinned. Path homotopy is an equivalence relation: run $H$ backwards in $s$ for symmetry, and for transitivity run one homotopy in the time interval $[0,\tfrac12]$ and the next in $[\tfrac12,1]$. The class of $\gamma$ is written $[\gamma]$.

Paths can be joined. If $\gamma$ ends where $\delta$ begins, the *concatenation* $\gamma\cdot\delta$ runs $\gamma$ at double speed and then $\delta$ at double speed: $(\gamma\cdot\delta)(t)=\gamma(2t)$ for $t\le\tfrac12$ and $\delta(2t-1)$ for $t\ge\tfrac12$. Note the order: $\gamma\cdot\delta$ means first $\gamma$, then $\delta$. The *reverse* $\gamma^-$ is $\gamma^-(t)=\gamma(1-t)$, and $c_{x_0}$ denotes the constant path at $x_0$. Concatenating homotopies side by side shows that $[\gamma]\cdot[\delta]=[\gamma\cdot\delta]$ is well defined on classes.

We are about to use the move TRANSLATE: carry the problem into an easier world by a dictionary that respects structure, solve it there, carry the answer back, remembering that the dictionary may lose information. Coordinates did this for geometry in T02.02. Here the dictionary sends a space with a chosen point to a group.

**Theorem (the group laws).** The set $\pi_1(X,x_0)$ of classes of loops at $x_0$, with the product $[\gamma][\delta]=[\gamma\cdot\delta]$, is a group with identity $[c_{x_0}]$ and inverses $[\gamma]^{-1}=[\gamma^-]$. It is the *fundamental group* of $X$ at $x_0$.

*Kernel: each law compares two reparametrizations of one path, joined by a straight-line homotopy in the parameter.*

The tool is one observation. Let $\varphi,\psi\colon[0,1]\to[0,1]$ be continuous with $\varphi(0)=\psi(0)$ and $\varphi(1)=\psi(1)$, and let $\gamma$ be any path. Then $\gamma\circ\varphi\simeq\gamma\circ\psi$ by $H(t,s)=\gamma\big((1-s)\varphi(t)+s\psi(t)\big)$. The point $(1-s)\varphi(t)+s\psi(t)$ stays in $[0,1]$ because the interval is convex, and the endpoints stay pinned because $\varphi$ and $\psi$ agree at $0$ and at $1$. All the deforming happens in the parameter interval, never in $X$.

Now each law. For associativity, $(\gamma\cdot\delta)\cdot\varepsilon$ and $\gamma\cdot(\delta\cdot\varepsilon)$ trace the same route at different speeds: both are $\rho\circ\varphi$ and $\rho\circ\psi$ for the single path $\rho$ that runs $\gamma$, $\delta$, $\varepsilon$ in the thirds of $[0,1]$, with $\varphi,\psi$ piecewise linear maps fixing $0$ and $1$. For the identity, $\gamma\cdot c_{x_1}=\gamma\circ\varphi$ with $\varphi(t)=\min(2t,1)$, and $\gamma=\gamma\circ\mathrm{id}$; similarly on the left. For inverses, $\gamma\cdot\gamma^-=\gamma\circ\psi$ with $\psi(t)=1-|1-2t|$, which goes from $0$ up to $1$ and back to $0$, while $c_{x_0}=\gamma\circ0$; both reparametrizations send $0$ and $1$ to $0$. So the kernel did the work: each law compares two reparametrizations of one path, joined by a straight-line homotopy in the parameter.

Three facts make $\pi_1$ a working dictionary. First, the base point matters little. If $\alpha$ is a path from $x_0$ to $x_1$, the map $[\gamma]\mapsto[\alpha^-\cdot\gamma\cdot\alpha]$ sends loops at $x_0$ to loops at $x_1$, respects products (the $\alpha\cdot\alpha^-$ in the middle cancels by the inverse law), and has inverse $[\delta]\mapsto[\alpha\cdot\delta\cdot\alpha^-]$. So in a path-connected space all the fundamental groups are isomorphic, though the isomorphism depends on the class of $\alpha$. Second, maps act. A map $f\colon X\to Y$ with $f(x_0)=y_0$ induces $f_*\colon\pi_1(X,x_0)\to\pi_1(Y,y_0)$, $f_*[\gamma]=[f\circ\gamma]$; it is well defined because $f\circ H$ is a homotopy whenever $H$ is, and it is a homomorphism because $f\circ(\gamma\cdot\delta)=(f\circ\gamma)\cdot(f\circ\delta)$. Third, the dictionary respects composition: $(g\circ f)_*=g_*\circ f_*$ and $(\mathrm{id}_X)_*=\mathrm{id}$. This is what TRANSLATE requires. It means a homeomorphism induces an isomorphism, so the fundamental group is an invariant: spaces with different groups cannot be homeomorphic.

A path-connected space with $\pi_1(X,x_0)$ the group with one element is *simply connected*; this agrees with the meaning you met for domains in T07.02. Every convex set $C$ is simply connected, since the straight-line homotopy $H(t,s)=(1-s)\gamma(t)+sx_0$ stays in $C$ and shrinks any loop at $x_0$ to $c_{x_0}$. In particular discs, balls and $\mathbb{R}^n$ are. Products behave as you would hope: a loop in $X\times Y$ is a pair of loops, one in each factor, and a homotopy is a pair of homotopies, so $\pi_1(X\times Y,(x_0,y_0))\cong\pi_1(X,x_0)\times\pi_1(Y,y_0)$ through the two projections.

So far we have a dictionary but have looked nothing up. For all we know, every fundamental group has one element. To compute one that does not, we need a new kind of map.

## Spaces that unwind other spaces

Picture a spiral staircase above a circle drawn on the floor. Each point of the staircase lies above one point of the circle; walking once around the circle corresponds to climbing one full turn. This is the map $p\colon\mathbb{R}\to S^1$, $p(t)=e^{2\pi it}$, where $S^1$ is the unit circle in $\mathbb{C}$. You know the circle as angles, as unit complex numbers and as $\mathbb{R}/\mathbb{Z}$; $p$ is the identification of $\mathbb{R}/\mathbb{Z}$ with $S^1$. It is also a restriction of the exponential, our second character, whose lack of a continuous inverse on the circle was a lesson of T07.01.

[FIGURE: F2. A helix drawn in perspective above a horizontal circle. The helix is the image of t -> (cos 2pi t, sin 2pi t, t) for t in [-1, 2]; integer points t = 0, 1, 2 marked with dots and labeled 0, 1, 2; vertical dashed lines from these dots down to the single point 1 on the circle. A short open arc U of the circle is drawn thick; above it, three thick disjoint pieces of the helix, labeled "sheets over U". Grayscale.]

What is special about $p$? Take a point $z$ of the circle and a small open arc $U$ around it, anything short of the whole circle. Its preimage $p^{-1}(U)$ is a stack of disjoint open intervals, one over each turn of the staircase, and $p$ maps each interval onto $U$ homeomorphically. Locally the staircase is a pile of copies of the circle. Globally it is not: the copies join up.

**Definition.** A *covering map* is a continuous surjection $p\colon\tilde X\to X$ such that every point of $X$ has an open neighborhood $U$ that is *evenly covered*: $p^{-1}(U)$ is a union of disjoint open subsets of $\tilde X$, called the *sheets* over $U$, each of which $p$ maps homeomorphically onto $U$. We call $\tilde X$ a *cover* of $X$.

The cast supplies examples at once. The power map $z\mapsto z^n$ on $\mathbb{C}\setminus\{0\}$ is a covering: over a plane slit along a ray there are $n$ continuous branches of the $n$-th root, found from a branch of the logarithm as in T07.02, and their images are $n$ disjoint open sectors. The exponential $\exp\colon\mathbb{C}\to\mathbb{C}\setminus\{0\}$ is a covering: over the same slit plane the branches of $\log$ differ by multiples of $2\pi i$, and their images are infinitely many disjoint horizontal strips. The torus, our third character, met in T04.09 as a level set and as $\mathbb{R}^2/\mathbb{Z}^2$, is $T^2=S^1\times S^1\subseteq\mathbb{C}^2$, and $\mathbb{R}^2\to T^2$, $(x,y)\mapsto(e^{2\pi ix},e^{2\pi iy})$, is a covering because a product of evenly covered sets is evenly covered. You will write these proofs out in a moment.

Two more examples show the range. The *real projective plane* $\mathbb{RP}^2$ is the set of lines through the origin in $\mathbb{R}^3$. To make it a subset of some $\mathbb{R}^n$, record each line by the matrix $xx^{\mathsf T}$ of orthogonal projection onto it, where $x$ is a unit vector on the line; the vectors $x$ and $-x$ give the same matrix and no others do. The map $S^2\to\mathbb{RP}^2$, $x\mapsto xx^{\mathsf T}$, into the space of $3\times3$ matrices is a two-sheeted covering: a small cap around $x$ and the opposite cap around $-x$ are the two sheets.

The last example is a family. Our fourth character, the figure-eight, entered in T05.03 as the picture of the free group $F_2$. Let $X_8\subseteq\mathbb{C}$ be the union of the circles $|z-1|=1$ and $|z+1|=1$, which touch at $0$; call $a$ the loop that runs once counterclockwise around the right circle from $0$ and $b$ the loop around the left one. Now draw a graph in space with vertices $1,\dots,n$ and directed edges labeled $a$ and $b$, so that every vertex has exactly one outgoing and one incoming edge of each label. Map each vertex to $0$, each $a$-edge once around the right circle and each $b$-edge once around the left. Over a point of either open circle, a short arc is evenly covered by $n$ short pieces of edges; over $0$, a small cross-shaped neighborhood is evenly covered by $n$ small crosses, one around each vertex, because each vertex has one edge of each label arriving and one leaving. So every such labeled graph is an $n$-sheeted cover of the figure-eight. The labels are data you can read: following the $a$-edge out of each vertex defines a permutation of $\{1,\dots,n\}$, and so does $b$. We write $i\cdot a$ for the vertex reached from $i$ along its $a$-edge, putting the permutation on the right, so that a word is read the way paths are walked: $i\cdot(ab)=(i\cdot a)\cdot b$ means first $a$, then $b$.

[FIGURE: F3. Three labeled graphs, each above a small figure-eight drawn at the bottom of its panel with the right loop labeled a (solid arrows) and the left loop labeled b (dashed arrows). Panel (i): vertices 1, 2, 3 in a triangle; solid a-edges 1->2->3->1; dashed b-edges 2<->3 as two opposite arcs, and a dashed loop at 1. Panel (ii): vertices 1, 2, 3; solid a-edges 1->2->3->1 and dashed b-edges 1->2->3->1 drawn as a parallel triangle. Panel (iii): two vertices 1, 2; solid a-edges 1->2 and 2->1; dashed loops at each vertex. Grayscale; a and b distinguished by solid and dashed lines.]

Many of these examples have one shape in common: a group acting on the cover, whose orbits are exactly the fibers. The integers act on $\mathbb{R}$ by translation, and the orbits are the fibers of $p$; the $n$-th roots of unity act on $\mathbb{C}\setminus\{0\}$ by multiplication; $2\pi i\mathbb{Z}$ acts on $\mathbb{C}$; $\mathbb{Z}^2$ on $\mathbb{R}^2$; $\{\pm1\}$ on $S^2$. The following statement (L2) captures the pattern. Suppose a group $G$ acts on $\tilde X$ by homeomorphisms *freely and properly discontinuously*, meaning each point has an open neighborhood $V$ whose translates $gV$, $g\in G$, are pairwise disjoint; and suppose $q\colon\tilde X\to X$ is a continuous, open surjection whose fibers are exactly the $G$-orbits. Then $q$ is a covering. The idea: $U=q(V)$ is open, $q^{-1}(U)$ is the disjoint union of the $gV$, and $q$ restricted to one $gV$ is a continuous open injection onto $U$, hence a homeomorphism. In T07.07 the orbit set itself becomes a space and the map $q$ comes for free.

Not every map that looks like a covering is one. The first test is counting. Over an evenly covered $U$, every point has exactly as many preimages as there are sheets. So the function $x\mapsto|p^{-1}(x)|$, whose value may be an infinite cardinal, is constant near each point. The set where it takes a given value is therefore open, and so is its complement; on a connected base it is constant. That constant is the *number of sheets*. Now $z\mapsto z^2$ on all of $\mathbb{C}$ fails: $0$ has one preimage and every other point has two. It is what is called a *branched cover*, a name we record and do not define; the covering breaks at the single point $0$. And $p\colon\mathbb{R}\to S^1$ restricted to the interval $(0,\tfrac32)$ fails too, although it is still a surjective local homeomorphism: points $e^{2\pi it}$ with $0<t<\tfrac12$ have two preimages, $t$ and $t+1$, while $1$ has only the preimage $t=1$. Local homeomorphism is not enough; the sheets must be complete over all of $U$.

**Before reading on, try this.**

> **Problem T07.03-P3.** (a) Prove that $z\mapsto z^n$ on $\mathbb{C}\setminus\{0\}$ ($n\ge1$), $\exp\colon\mathbb{C}\to\mathbb{C}\setminus\{0\}$, and $\mathbb{R}^2\to T^2$, $(x,y)\mapsto(e^{2\pi ix},e^{2\pi iy})$, are covering maps, by exhibiting an evenly covered neighborhood of each point and its sheets. (b) Prove that $z\mapsto z^2$ on $\mathbb{C}$ is not a covering map of $\mathbb{C}$. (c) Prove that $t\mapsto e^{2\pi it}$ on the open interval $(0,2)$ is a surjective local homeomorphism onto $S^1$ but not a covering map.

In (c) you found a point of the circle over which part of a sheet is missing, and the count of preimages jumped. A covering has no missing pieces of sheets anywhere, and the theory of lifting rests on that completeness.

## Lifting

A loop drawn on the floor can be followed up the staircase: start above its starting point and stay directly above the moving point. When the loop closes, you may not be back where you started. How far have you climbed? Before any theory, look.

**Before reading on, try this.**

> **Problem T07.03-P1.** Open the instrument below. Draw several loops in $\mathbb{C}\setminus\{0\}$ starting and ending at $z_0=1$: one around the origin once counterclockwise, one twice, one clockwise, one that does not go around the origin, and one that wanders but crosses the negative real axis several times. For each, the instrument draws the *lift* through $\exp$: a path $w(t)$ in $\mathbb{C}$ with $e^{w(t)}=\gamma(t)$, starting at $w(0)=0$. Record $w(1)-w(0)$, and compare it with the winding number $n(\gamma,0)$ of T07.02. Then drag a loop around without letting it touch $0$ and watch $w(1)$. Conjecture what $w(1)-w(0)$ measures, and why it cannot change while you deform the loop.

[INSTRUMENT: surface-workshop | lifts through exp and z^n | base space C\{0} with the origin marked as a puncture; cover selectable between exp: C -> C\{0} (default) and z -> z^n with n in {2,3,4}; base point z0 = 1; lift starts at w0 = 0 for exp, at w0 = 1 for z^n; loops drawn freehand or as polygons, draggable vertices, the puncture cannot be crossed; side panel shows the lift in the cover plane with horizontal lines Im w = 2 pi k drawn faintly, and a live readout of w(1) - w(0) and of (1/2 pi i)(w(1) - w(0)); toggle to show the branch cut along the negative real axis and the sheet index | "Before you draw: if a loop goes twice around 0, where do you think its lift will end?"]

You will have found that $w(1)-w(0)$ is always $2\pi i$ times the winding number, and that it does not change as you drag the loop. Why a multiple of $2\pi i$? Because $e^{w(1)}=\gamma(1)=1=e^{w(0)}$. Why constant? Because deformation is continuous and the possible endpoints form a discrete set. That is the move DEFORM, named in T07.02: change the problem continuously and watch what cannot change. To make this a proof we need lifts to exist and be unique, and deformations to lift too.

**Definition.** Let $p\colon\tilde X\to X$ be a covering and $f\colon Y\to X$ a map. A *lift* of $f$ is a map $\tilde f\colon Y\to\tilde X$ with $p\circ\tilde f=f$.

Uniqueness comes first, because it is short and everything leans on it. *If $Y$ is connected and two lifts $\tilde f,\tilde g$ of $f$ agree at one point, they agree everywhere.* Consider the set $A$ of points where they agree. If $y\in A$, take an evenly covered $U$ around $f(y)$ and the sheet $V$ containing $\tilde f(y)=\tilde g(y)$; by continuity both lifts map a neighborhood of $y$ into $V$, and since $p$ is injective on $V$ and $p\circ\tilde f=p\circ\tilde g$, they agree on that neighborhood. If $y\notin A$, then $\tilde f(y)$ and $\tilde g(y)$ lie over the same point in different sheets, which are disjoint open sets, and by continuity the lifts disagree near $y$. So $A$ and its complement are both open; $A$ is nonempty; $Y$ is connected; $A=Y$.

Existence needs a way to cut a path into pieces small enough that each lies in one evenly covered set. Compactness supplies it.

**Lebesgue number lemma.** Let $K$ be a compact metric space and $\mathcal U$ an open cover of $K$. There is $\delta>0$, a *Lebesgue number*, such that every subset of $K$ of diameter less than $\delta$ lies inside one member of $\mathcal U$.

*Kernel: if no $\delta$ works, take bad balls of radius $1/n$; their centers accumulate at a point whose open set swallows the late balls.*

Suppose no $\delta$ works. Then for each $n$ there is a set of diameter less than $1/n$, and hence a ball $B(x_n,1/n)$, contained in no member of $\mathcal U$. By sequential compactness a subsequence of $(x_n)$ converges to some $x\in K$. Choose $U\in\mathcal U$ containing $x$ and $\varepsilon>0$ with $B(x,\varepsilon)\subseteq U$. For $n$ in the subsequence with $1/n<\varepsilon/2$ and $d(x_n,x)<\varepsilon/2$, the ball $B(x_n,1/n)$ lies inside $B(x,\varepsilon)\subseteq U$, a contradiction. The kernel again: bad balls shrink toward a point, and the open set around that point swallows them.

**Theorem (path lifting and homotopy lifting).** Let $p\colon\tilde X\to X$ be a covering and $\tilde x_0$ a point over $x_0$. Every path $\gamma$ in $X$ starting at $x_0$ has a unique lift $\tilde\gamma$ starting at $\tilde x_0$. Every map $F\colon[0,1]\times[0,1]\to X$ with $F(0,0)=x_0$ has a unique lift $\tilde F$ with $\tilde F(0,0)=\tilde x_0$. Consequently, if $\gamma\simeq\delta$ are path homotopic, their lifts from $\tilde x_0$ end at the same point.

*Kernel: a Lebesgue number cuts the path, or square, into pieces inside evenly covered sets; lift piece by piece; lifts agreeing at one point agree on connected sets.*

The preimages $F^{-1}(U)$, for $U$ evenly covered, form an open cover of the compact square. Take a Lebesgue number $\delta$ and divide the square into a grid of $N^2$ small closed squares $Q_{ij}$ of diameter less than $\delta$, so that each $F(Q_{ij})$ lies in some evenly covered $U_{ij}$. Lift the small squares one at a time, row by row from the bottom, left to right within a row. When we reach $Q_{ij}$, the part of it already lifted is the union of its left and bottom edges (only the corner $(0,0)$ for the very first square, where we use $\tilde x_0$). That part, call it $L$, is connected, so its lifted image is a connected subset of $p^{-1}(U_{ij})$ and lies in a single sheet $V$. Define $\tilde F=(p|_V)^{-1}\circ F$ on $Q_{ij}$. On $L$ this agrees with the lift already made, because both are lifts of $F|_L$ into $V$ and $p$ is injective on $V$. After $N^2$ steps $\tilde F$ is defined on the square, continuous on each of finitely many closed pieces and consistent on overlaps, hence continuous: the preimage of a closed set is a finite union of closed sets. Uniqueness is the lemma above, since the square is connected. Path lifting is the same argument on the interval, with the pieces cut by the Lebesgue number of $\gamma^{-1}(U)$.

For the consequence, let $H$ be a path homotopy from $\gamma$ to $\delta$ and $\tilde H$ its lift from $\tilde x_0$. The left edge of $H$ is constant, and lifts of constant paths are constant (a constant is a lift, and lifts are unique), so $\tilde H(0,s)=\tilde x_0$. Hence the bottom and top edges of $\tilde H$ are the lifts $\tilde\gamma$ and $\tilde\delta$ from $\tilde x_0$. The right edge lifts the constant path at $x_1$, so it is constant: $\tilde\gamma(1)=\tilde H(1,0)=\tilde H(1,1)=\tilde\delta(1)$.

[FIGURE: F4. Left: the unit square [0,1]x[0,1] divided into a 5x5 grid; squares in the bottom row and the first two squares of the second row shaded dark (already lifted); the next square outlined thickly, with its left and bottom edges drawn heavy and labeled L. Right: the image of the square in X, with one evenly covered set U drawn as a disc containing the image of the outlined square, and above it in the cover three disjoint discs (sheets), one of them shaded to show where the lift of L landed. Arrow labeled p. Grayscale.]

This is the turn of the chapter. Everything else is lifting, applied.

## The circle has a hole

We can now prove what Problem P1 showed. For the covering $p\colon\mathbb{R}\to S^1$, $p(t)=e^{2\pi it}$, and a loop $\gamma$ at $1$, let $\tilde\gamma$ be its lift starting at $0$. The endpoint $\tilde\gamma(1)$ lies in $p^{-1}(1)=\mathbb{Z}$. Define the *degree* of the loop, $\deg\gamma=\tilde\gamma(1)$: the number of full turns the loop makes, counted with sign.

**Theorem.** The degree defines an isomorphism $\deg\colon\pi_1(S^1,1)\to\mathbb{Z}$.

*Kernel: lift to $\mathbb{R}$; the endpoint is an integer, fixed under homotopy lifting, additive under concatenation.*

Before reading the proof, build it yourself. You have every ingredient.

**Before reading on, try this.**

> **Problem T07.03-P2.** (a) Prove the Lebesgue number lemma for a compact interval directly, and use it, or uniform continuity, to find $N$ such that a loop $\gamma$ in $S^1$ moves less than distance $2$ on each interval $[\tfrac kN,\tfrac{k+1}N]$. (b) Using that each set $S^1\setminus\{-z\}$ is evenly covered by $p$, construct the lift of $\gamma$ explicitly, piece by piece, and prove it unique. (c) Prove homotopy lifting for $p$ by the same method on a square. (d) Prove that $\deg$ is well defined on $\pi_1(S^1,1)$, is a homomorphism, is surjective, and is injective.

Here is the proof you should have. Well defined: path homotopic loops have lifts with the same endpoint, by homotopy lifting. Homomorphism: if $\tilde\gamma$ and $\tilde\delta$ are the lifts of $\gamma$ and $\delta$ from $0$, then the translate $\tilde\delta+\tilde\gamma(1)$ is again a lift of $\delta$, because $p(t+m)=p(t)$ for integers $m$, and it starts where $\tilde\gamma$ ends; so $\tilde\gamma\cdot(\tilde\delta+\tilde\gamma(1))$ is the lift of $\gamma\cdot\delta$ from $0$, ending at $\tilde\gamma(1)+\tilde\delta(1)$. Surjective: the loop $t\mapsto e^{2\pi int}$ lifts to $t\mapsto nt$, of degree $n$. Injective: if $\tilde\gamma(1)=0$, then $\tilde\gamma$ is a loop in the convex set $\mathbb{R}$, so the straight-line homotopy $\tilde H(t,s)=(1-s)\tilde\gamma(t)$ shrinks it to the constant, and $p\circ\tilde H$ shrinks $\gamma$ to the constant loop at $1$. Lift to $\mathbb{R}$; the endpoint is an integer, fixed under homotopy lifting, additive under concatenation.

So $\pi_1(S^1)\cong\mathbb{Z}$. The same argument with $\exp\colon\mathbb{C}\to\mathbb{C}\setminus\{0\}$ in place of $p$ gives $\pi_1(\mathbb{C}\setminus\{0\},1)\cong\mathbb{Z}$, the integer being $\frac1{2\pi i}(w(1)-w(0))$ for the lift $w$ of P1. Now we can say exactly how this integer meets the winding number of T07.02. If $\gamma$ is a closed path avoiding $a$, write $\gamma(t)-a=e^{w(t)}$ with $w$ a lift through $\exp$. Near each $t$, $w$ is a branch of $\log$ composed with $\gamma-a$, so for piecewise $C^1$ paths $w'(t)=\gamma'(t)/(\gamma(t)-a)$, and integrating gives $\oint_\gamma\frac{dz}{z-a}=w(1)-w(0)$. On the other hand $\operatorname{Im}w(t)/2\pi$ is a lift of the loop $(\gamma-a)/|\gamma-a|$ through $p$. Therefore the winding number $n(\gamma,a)$ is the degree of the loop $(\gamma-a)/|\gamma-a|$: what T07.02 obtained from an integral is a topological invariant, defined for loops that are merely continuous.

We will need degrees of maps as well as of loops. For a map $f\colon S^1\to S^1$, choose any lift $h\colon[0,1]\to\mathbb{R}$ of $t\mapsto f(e^{2\pi it})$ and set $\deg f=h(1)-h(0)$. Two lifts differ by a constant integer, so this is well defined. Two maps $f_0,f_1\colon X\to Y$ are *homotopic* if there is a continuous $H\colon X\times[0,1]\to Y$ with $H(\cdot,0)=f_0$ and $H(\cdot,1)=f_1$; no point is pinned now. A map is *null-homotopic* if it is homotopic to a constant. Lifting a homotopy of circle maps gives a lift $h_s$ for each $s$, continuous in $s$, and $h_s(1)-h_s(0)$ is then a continuous integer-valued function of $s$: DEFORM once more, so homotopic circle maps have equal degrees.

**Before reading on, try this.**

> **Problem T07.03-P4.** (a) For integers $m,n\ge0$, compute the degree of $f_{m,n}\colon S^1\to S^1$, $f_{m,n}(z)=z^m\bar z^n$. (b) Show that $f_{m,n}$ is null-homotopic if and only if $m=n$. More generally, show that two maps $S^1\to S^1$ are homotopic if and only if they have the same degree. (c) Show that every map $S^1\to S^1$ that extends to a continuous map $\overline{\mathbb D}\to S^1$ on the closed unit disc has degree $0$.

On the circle $\bar z=z^{-1}$, so $f_{m,n}(z)=z^{m-n}$ and the degree is $m-n$. Degree separates maps completely: it is unchanged by deformation and determines the map up to deformation. We will use part (c) repeatedly, so hold onto its proof: if $F$ extends $f$ to the disc, then $f_s(z)=F(sz)$ deforms the constant $F(0)$ into $f$, so $\deg f=0$.

Two more groups follow quickly. The torus is $S^1\times S^1$, so $\pi_1(T^2)\cong\mathbb{Z}\times\mathbb{Z}=\mathbb{Z}^2$ by the product rule, generated by the loops around the two circles; these commute, which you can see on the flat square picture of the torus as the two ways around the boundary of the square. For the spheres $S^n$ with $n\ge2$ the answer is the group with one element, and the reason is that a loop can be made to miss a point. Given a loop $\gamma$ in $S^n$, choose $N$ so large that $|\gamma(s)-\gamma(t)|<1$ whenever $|s-t|\le1/N$, and let $\sigma$ be the polygon in $\mathbb{R}^{n+1}$ through the points $\gamma(k/N)$. Then $|\sigma(t)-\gamma(t)|<1$, so the segment from $\gamma(t)$ to $\sigma(t)$ avoids $0$, and pushing it radially onto the sphere, $H(t,s)=\frac{(1-s)\gamma(t)+s\sigma(t)}{|(1-s)\gamma(t)+s\sigma(t)|}$, deforms $\gamma$ into a loop made of finitely many arcs of great circles. Finitely many great circles lie in finitely many planes through $0$, which cannot cover $\mathbb{R}^{n+1}$ when $n+1\ge3$, so some point $q$ of the sphere is missed. The punctured sphere $S^n\setminus\{q\}$ is homeomorphic to $\mathbb{R}^n$ by stereographic projection from $q$, as in T07.01 for $n=2$, and $\mathbb{R}^n$ is convex. So the loop shrinks. For $n=1$ the argument breaks exactly where it should: finitely many arcs can fill the whole circle.

## No retraction, and a fixed point

Back to the crumpled map. Let $\overline{\mathbb D}$ be the closed unit disc in $\mathbb{R}^2$ and $S^1$ its boundary circle. A *retraction* of $\overline{\mathbb D}$ onto $S^1$ is a map $r\colon\overline{\mathbb D}\to S^1$ with $r(z)=z$ for every $z\in S^1$: a way of collapsing the drumskin onto its rim without tearing it and without moving the rim.

**Theorem (no retraction).** There is no retraction of $\overline{\mathbb D}$ onto $S^1$.

*Kernel: a retraction would factor $\mathrm{id}_{\mathbb{Z}}$ as $\pi_1(S^1)\to\pi_1(\overline{\mathbb D})=0\to\pi_1(S^1)$.*

Let $i\colon S^1\to\overline{\mathbb D}$ be the inclusion and suppose $r$ is a retraction, so $r\circ i=\mathrm{id}_{S^1}$. Apply TRANSLATE: by functoriality $r_*\circ i_*=\mathrm{id}$ on $\pi_1(S^1,1)\cong\mathbb{Z}$. But $i_*$ lands in $\pi_1(\overline{\mathbb D},1)$, which has one element because the disc is convex. A homomorphism $\mathbb{Z}\to\mathbb{Z}$ that factors through the group with one element is zero, not the identity. So no retraction exists: it would factor the identity of $\mathbb{Z}$ through $0$. (Problem P4(c) says the same thing in other words: $r|_{S^1}=\mathrm{id}$ has degree $1$, yet it extends to the disc.)

**Theorem (Brouwer's fixed point theorem for the disc).** Every continuous $f\colon\overline{\mathbb D}\to\overline{\mathbb D}$ has a fixed point.

*Kernel: a fixed-point-free map would yield a retraction, pushing each point away from its image to the rim.*

Suppose $f(x)\ne x$ for all $x$. Send $x$ to the point $r(x)$ where the ray from $f(x)$ through $x$ leaves the disc. In formulas, with $u=x-f(x)\ne0$, $r(x)=x+\tau u$ where $\tau\ge0$ solves $|x+\tau u|^2=1$:
$$\tau(x)=\frac{-\langle x,u\rangle+\sqrt{\langle x,u\rangle^2+|u|^2(1-|x|^2)}}{|u|^2},$$
which is continuous in $x$. If $|x|=1$ then $\langle x,u\rangle=1-\langle x,f(x)\rangle\ge0$, so $\tau(x)=0$ and $r(x)=x$. Thus $r$ is a retraction, which cannot exist. A fixed-point-free map would yield a retraction, pushing each point away from its image to the rim.

[FIGURE: F5. The closed unit disc with two interior points x and f(x) marked; a ray drawn from f(x) through x, continued to the boundary circle, where its exit point is marked r(x). A second pair x', f(x') with x' on the boundary circle, showing r(x') = x'. Grayscale.]

This is the first proof of the keystone we call Brouwer. It sees the disc only through the fundamental groups of the disc and its rim, which is why it stops at dimension two; the theorem returns in every dimension in T07.10, by homology, and in T08.01, by smooth degree. If $h\colon K\to\overline{\mathbb D}$ is a homeomorphism and $g\colon K\to K$ is continuous, then $h\circ g\circ h^{-1}$ has a fixed point $y$ and $h^{-1}(y)$ is fixed by $g$. So Brouwer holds for every space homeomorphic to the disc, the country of the opening included, provided its outline is a disc's. A closed triangle $\Delta$ in a plane is one: put the origin at an interior point and write $\Delta=\{x:\ell_k(x)\le1,\ k=1,2,3\}$ for three linear functionals; then $\mu(x)=\max_k\ell_k(x)$ is continuous and positive away from $0$, and $x\mapsto\mu(x)x/|x|$ (with $0\mapsto0$) is a homeomorphism of $\Delta$ onto $\overline{\mathbb D}$, with inverse $y\mapsto|y|y/\mu(y)$.

**Before reading on, try this.**

> **Problem T07.03-P5.** Let $A$ be a $3\times3$ matrix with all entries positive. Let $\Delta=\{x\in\mathbb{R}^3:x_i\ge0,\ x_1+x_2+x_3=1\}$. Show that $f(v)=Av/\sum_i(Av)_i$ defines a continuous map $\Delta\to\Delta$, and use Brouwer's theorem to show that $A$ has an eigenvector with all entries positive, with a positive eigenvalue.

A fixed point $v=f(v)$ satisfies $Av=\big(\sum_i(Av)_i\big)v$, with positive entries because $Av$ has them. A theorem about crumpled maps has done linear algebra; in T06.11 this becomes the Perron-Frobenius theorem.

**Before reading on, try this.**

> **Problem T07.03-P10.** Give a continuous map without fixed points from each of these spaces to itself: the open unit disc $\mathbb D$; the closed annulus $\{1\le|z|\le2\}$; the sphere $S^2$; the circle $S^1$. For each, say which part of the proof of Brouwer's theorem fails.

The open disc escapes because it is not compact: $z\mapsto(z+1)/2$ slides every point toward the missing boundary point $1$, and in the proof the ray from $f(x)$ through $x$ never meets a rim that belongs to the space. The annulus and the circle escape by rotation, and the proof fails at its last step: the annulus does retract onto its outer circle (push each point radially outward), because its fundamental group is $\mathbb{Z}$ and not trivial, so no contradiction arrives; the circle is its own rim. The sphere is the instructive case: $x\mapsto-x$ has no fixed point, yet $S^2$ has trivial fundamental group. So "simply connected" is not what Brouwer needs; the proof used the disc and the failure of its rim to retract. An invariant that detects the hollow inside a sphere is the business of T07.10.

## Two theorems from one computation

The fundamental theorem of algebra says that every complex polynomial of degree $n\ge1$ has a root. You have proved it twice: in T04.03 by compactness, finding where $|p|$ is smallest and showing a nonzero value cannot be smallest; in T07.02 by Liouville, since $1/p$ would be bounded and entire. Before both, in T02.05, you saw a picture: on a huge circle $p(z)$ winds $n$ times around $0$, as $z^n$ does; as the circle shrinks to a point, the image loop shrinks to $p(0)$ and winds zero times; somewhere between, it must cross the origin. The picture lacked a theorem saying that winding cannot change without crossing. Now we have one.

**Theorem (fundamental theorem of algebra).** A polynomial $p(z)=z^n+a_{n-1}z^{n-1}+\dots+a_0$ with complex coefficients and $n\ge1$ has a zero in $\mathbb{C}$.

*Kernel: on a huge circle $p$ has degree $n$, as $z^n$ does; if $p$ had no zero, shrinking the circle would deform this loop to a constant.*

This is DEFORM again, and the comparison with T07.02 is instructive. There the thing deformed was a path of integration and the invariant an integral; here it is a loop of directions $p(z)/|p(z)|$ and the invariant a degree. The new proof uses no complex differentiability. It sees only degree: it works for any continuous map that behaves like $z^n$ near infinity, and says nothing about how many zeros there are.

The second theorem concerns antipodal points. Is there always a pair of opposite points $x,-x$ on the earth with equal temperature and equal pressure? Yes.

**Theorem (Borsuk-Ulam for $S^2$).** For every continuous $g\colon S^2\to\mathbb{R}^2$ there is $x\in S^2$ with $g(x)=g(-x)$.

*Kernel: an odd map $S^1\to S^1$ has odd degree, but the equator bounds a hemisphere, forcing degree zero.*

A map $f$ between spheres is *odd* if $f(-x)=-f(x)$ for all $x$. The proof has two steps. First, an odd map $f\colon S^1\to S^1$ has odd degree. Lift $t\mapsto f(e^{2\pi it})$ to $h\colon[0,1]\to\mathbb{R}$. Since $e^{2\pi i(t+1/2)}=-e^{2\pi it}$, oddness says $e^{2\pi ih(t+1/2)}=-e^{2\pi ih(t)}$ for $t\in[0,\tfrac12]$, so $h(t+\tfrac12)-h(t)-\tfrac12$ is an integer, continuous in $t$, hence a constant $q$. Then $\deg f=h(1)-h(0)=\big(h(1)-h(\tfrac12)\big)+\big(h(\tfrac12)-h(0)\big)=2(q+\tfrac12)=2q+1$, which is odd. Second, suppose $g(x)\ne g(-x)$ for all $x$. Then
$$f(x)=\frac{g(x)-g(-x)}{|g(x)-g(-x)|}$$
is a continuous odd map $S^2\to S^1$. Restricted to the equator, a copy of $S^1$, it is odd and has odd degree. But the equator is the rim of the upper hemisphere, which is homeomorphic to the closed disc by vertical projection, and $f$ is defined on the whole hemisphere; by Problem P4(c), its degree on the equator is $0$. Zero is not odd. An odd map of the circle has odd degree, but the equator bounds a hemisphere, forcing degree zero.

Now it is your turn to grow the first proof in full and to use the second.

**Before reading on, try this.**

> **Problem T07.03-P6.** (a) In T02.05 you saw the winding picture of the fundamental theorem of algebra. Turn it into a proof from the kernel above. For $r\ge0$ consider $\gamma_r(t)=p(re^{2\pi it})/|p(re^{2\pi it})|$, assuming $p$ has no zero. Show that $r\mapsto\gamma_r$ is a homotopy of circle maps, find its degree at $r=0$, and show that for $R>1+|a_0|+\dots+|a_{n-1}|$ the maps $z\mapsto p(z)$ and $z\mapsto z^n$ on $|z|=R$ are joined by the homotopy $z^n+s(a_{n-1}z^{n-1}+\dots+a_0)$, $s\in[0,1]$, through maps without zeros. Conclude. (b) Write out the proof of Borsuk-Ulam for $S^2$, checking each continuity claim. (c) Deduce that $S^2$ is homeomorphic to no subset of $\mathbb{R}^2$.

In (c), a homeomorphism onto a subset of the plane would be an injective map $g\colon S^2\to\mathbb{R}^2$, and Borsuk-Ulam gives $x\ne-x$ with $g(x)=g(-x)$. The fundamental group alone could not have told you this: $S^2$ and the plane are both simply connected.

One application is worth recording (L2). Given two bounded regions $A$ and $B$ in the plane, one straight line cuts each into two pieces of equal area: the *ham sandwich theorem* in the plane. The idea: to a unit vector $u=(u_1,u_2,u_3)\in S^2$ attach the half-plane $\{(x,y):u_1x+u_2y+u_3>0\}$ and let $g(u)$ be the pair of areas of $A$ and $B$ lying in it. The opposite vector $-u$ gives the opposite half-plane, so $g(u)=g(-u)$ means that the line $u_1x+u_2y+u_3=0$ halves both areas. At the poles $u=(0,0,\pm1)$ the half-plane is everything or nothing, and $g(u)\ne g(-u)$ there, so the line found is a genuine line. The continuity of $g$ is a fact about integrals that we take on trust here.

## Symmetries of a cover

The staircase has symmetries: the shift $t\mapsto t+1$ moves every point to another point over the same place on the floor. This calls for the move SYMMETRIZE: find the group that acts, and use its orbits, stabilizers and invariants, as you did for Sylow theory in T05.02.

**Definition.** A *deck transformation* of a covering $p\colon\tilde X\to X$ is a homeomorphism $\varphi\colon\tilde X\to\tilde X$ with $p\circ\varphi=p$. They form a group under composition, the *deck group* $\operatorname{Deck}(\tilde X/X)$.

A deck transformation is a lift of $p$ itself, so when $\tilde X$ is connected it is determined by where it sends one point. For $\mathbb{R}\to S^1$, if $\varphi$ is a deck transformation then $\varphi(t)-t$ is an integer for each $t$, continuous in $t$, hence constant: $\operatorname{Deck}\cong\mathbb{Z}$. For a labeled graph over the figure-eight, a deck transformation permutes the vertices and must carry the $a$-edge out of $i$ onto the $a$-edge out of its image, so it is a permutation $\sigma$ of the vertices with $\sigma(i\cdot a)=\sigma(i)\cdot a$ and $\sigma(i\cdot b)=\sigma(i)\cdot b$; conversely any such permutation extends edge by edge to a deck transformation.

To relate deck groups to fundamental groups, look at how loops move points of a fiber. Fix a covering $p\colon(\tilde X,\tilde x_0)\to(X,x_0)$, meaning $p(\tilde x_0)=x_0$; we write $F=p^{-1}(x_0)$ for the fiber. For $\tilde x\in F$ and a loop $\gamma$ at $x_0$, let $\tilde x\cdot[\gamma]$ be the endpoint of the lift of $\gamma$ starting at $\tilde x$. Homotopy lifting makes this depend only on $[\gamma]$, and the lift of $\gamma\cdot\delta$ is the lift of $\gamma$ followed by the lift of $\delta$ from where the first ended, so $\tilde x\cdot([\gamma][\delta])=(\tilde x\cdot[\gamma])\cdot[\delta]$. This is an action of $\pi_1(X,x_0)$ on $F$, written on the right because paths are walked left to right; for a figure-eight cover it is the action of words in $a$ and $b$ on vertices that you read off the labels. It gets its name in the last section. Write
$$H=p_*\pi_1(\tilde X,\tilde x_0)\le\pi_1(X,x_0)$$
for the image of the cover's fundamental group. A loop $\gamma$ at $x_0$ lies in $H$ exactly when it is homotopic to the image of a loop upstairs, and by homotopy lifting that happens exactly when its lift from $\tilde x_0$ is closed. So $H$ is the stabilizer of $\tilde x_0$ for this action. If $\tilde X$ is path-connected, the action is transitive: a path upstairs from $\tilde x_0$ to $\tilde x$ projects to a loop $\gamma$ with $\tilde x_0\cdot[\gamma]=\tilde x$. Orbit-stabilizer, which you know from T05.02, now yields the first counting theorem.

**Theorem (sheets equal index).** For a path-connected cover, the number of sheets equals the index $[\pi_1(X,x_0):H]$.

*Kernel: loops act transitively on the fiber by lifting, and the stabilizer of the base point is $H$; orbit-stabilizer counts.*

The fiber is a single orbit, and orbit-stabilizer matches it with the right cosets $H[\gamma]$, via $H[\gamma]\mapsto\tilde x_0\cdot[\gamma]$. Loops act transitively on the fiber by lifting, and the stabilizer of the base point is $H$; orbit-stabilizer counts.

Two further facts come from the same picture. First, $p_*$ is injective: if $p\circ\tilde\gamma$ is null-homotopic, the null-homotopy lifts to a homotopy from $\tilde\gamma$ to a constant. So $H\cong\pi_1(\tilde X,\tilde x_0)$, and the cover's group sits inside the base's. Second, moving the base point within the fiber conjugates $H$. If $\tilde x_1=\tilde x_0\cdot g$, choose a path $\tilde\alpha$ upstairs from $\tilde x_0$ to $\tilde x_1$ with $[p\circ\tilde\alpha]=g$; then a loop $\tilde\delta$ at $\tilde x_1$ gives the loop $\tilde\alpha\cdot\tilde\delta\cdot\tilde\alpha^-$ at $\tilde x_0$, and therefore $p_*\pi_1(\tilde X,\tilde x_1)=g^{-1}Hg$.

The central result of the theory tells us when a map into $X$ can be lifted. Call $Y$ *locally path-connected* if every neighborhood of each point contains a path-connected neighborhood of that point; every open subset of $\mathbb{R}^n$, every graph and every sphere is.

**Theorem (lifting criterion).** Let $p\colon(\tilde X,\tilde x_0)\to(X,x_0)$ be a covering and $f\colon(Y,y_0)\to(X,x_0)$ a map with $Y$ path-connected and locally path-connected. Then $f$ has a lift $\tilde f$ with $\tilde f(y_0)=\tilde x_0$ if and only if $f_*\pi_1(Y,y_0)\subseteq p_*\pi_1(\tilde X,\tilde x_0)$, and the lift is then unique.

*Kernel: lift $f$ along paths from $y_0$; the subgroup condition makes the endpoint independent of the path.*

How would you find a proof? A lift, if one exists, is forced: for any path $\sigma$ in $Y$ from $y_0$ to $y$, the path $\tilde f\circ\sigma$ lifts $f\circ\sigma$ from $\tilde x_0$, so $\tilde f(y)$ must be the endpoint of that lift. Necessity is one line: if $f=p\circ\tilde f$ then $f_*=p_*\circ\tilde f_*$ lands in $H$. For sufficiency, define $\tilde f(y)$ as the endpoint of the lift of $f\circ\sigma$ from $\tilde x_0$, and check two things.

The definition does not depend on $\sigma$. Let $\sigma'$ be another path from $y_0$ to $y$. The loop $\sigma\cdot\sigma'^-$ at $y_0$ maps to $f\circ(\sigma\cdot\sigma'^-)$, whose class lies in $H$ by hypothesis, so its lift from $\tilde x_0$ is closed. That lift consists of the lift of $f\circ\sigma$, ending at some point $z$, followed by the lift of $f\circ\sigma'^-$ from $z$, which returns to $\tilde x_0$. Running the second half backwards gives the lift of $f\circ\sigma'$ from $\tilde x_0$, and it ends at $z$. This is where the hypothesis enters, and the only place.

The map $\tilde f$ is continuous. Given $y$, take an evenly covered $U$ around $f(y)$, the sheet $V$ over $U$ containing $\tilde f(y)$, and a path-connected neighborhood $W$ of $y$ with $f(W)\subseteq U$, which exists because $Y$ is locally path-connected. For $y'\in W$ reach $y'$ by a path to $y$ followed by a path inside $W$; the second piece lifts into $V$ as $(p|_V)^{-1}\circ f$. So $\tilde f=(p|_V)^{-1}\circ f$ on $W$, which is continuous. Uniqueness is uniqueness of lifts. To restate the kernel: lift $f$ along paths from $y_0$; the subgroup condition makes the endpoint independent of the path. The continuity step is the only place local path-connectedness was used, and there are spaces (L1: comb-like and oscillating subsets of the plane) on which the criterion fails without it; this is why such hypotheses appear in every statement below.

Apply the criterion to $p$ itself. A deck transformation sending $\tilde x_0$ to $\tilde x_1$ is a lift of $p\colon(\tilde X,\tilde x_0)\to(X,x_0)$ to $(\tilde X,\tilde x_1)$, and its inverse is a lift the other way. Both exist exactly when $p_*\pi_1(\tilde X,\tilde x_0)=p_*\pi_1(\tilde X,\tilde x_1)$, that is, when $H=g^{-1}Hg$ for the $g$ with $\tilde x_1=\tilde x_0\cdot g$. In other words, when $g$ lies in the normalizer $N(H)$. The same argument with two different covers $\tilde X_1,\tilde X_2$ of $X$ shows: *two path-connected, locally path-connected covers are isomorphic, by a homeomorphism commuting with the projections, if and only if their subgroups are conjugate*; with base points, if and only if their subgroups are equal.

**Theorem.** For a path-connected, locally path-connected cover with subgroup $H$, $\operatorname{Deck}(\tilde X/X)\cong N(H)/H$.

*Kernel: a deck map is determined by the image of $\tilde x_0$, which may be $\tilde x_0\cdot g$ exactly for $g\in N(H)$; $g$ acts trivially exactly for $g\in H$.*

For $g\in N(H)$ let $\varphi_g$ be the deck transformation with $\varphi_g(\tilde x_0)=\tilde x_0\cdot g$. Deck transformations carry lifts to lifts, so they commute with the action: $\varphi(\tilde x\cdot[\gamma])=\varphi(\tilde x)\cdot[\gamma]$. Hence $\varphi_g\varphi_h(\tilde x_0)=\varphi_g(\tilde x_0\cdot h)=\tilde x_0\cdot gh$, so $\varphi_g\circ\varphi_h=\varphi_{gh}$ and $g\mapsto\varphi_g$ is a homomorphism from $N(H)$ onto the deck group. Its kernel is the set of $g$ with $\tilde x_0\cdot g=\tilde x_0$, namely $H$. Restating the kernel: a deck map is determined by the image of $\tilde x_0$, which can be $\tilde x_0\cdot g$ exactly for $g\in N(H)$, and $g$ acts trivially exactly for $g\in H$.

A connected cover is *regular* if its deck group acts transitively on each fiber. By the theorem, that happens exactly when $N(H)$ is the whole group, that is, when $H$ is normal, and then $\operatorname{Deck}(\tilde X/X)\cong\pi_1(X,x_0)/H$. In a regular cover every point of the fiber looks like every other; in a nonregular one, some sheets are distinguishable from others.

At the far end sits the largest cover of all. A *universal cover* is a simply connected cover $\tilde X\to X$. Its subgroup is $H=\{e\}$, so it is regular with $\operatorname{Deck}(\tilde X/X)\cong\pi_1(X,x_0)$, and by the lifting criterion it lies above every other connected cover of $X$. The cast has three: $\mathbb{R}\to S^1$, $\mathbb{R}^2\to T^2$ and $\exp\colon\mathbb{C}\to\mathbb{C}\setminus\{0\}$, with deck groups $\mathbb{Z}$, $\mathbb{Z}^2$ and $\mathbb{Z}$, matching the fundamental groups we computed. The fourth is the infinite tree in which every vertex has four edges, one in and one out of each label, which covers the figure-eight; its deck group is the free group $F_2$, and so $\pi_1(X_8)\cong F_2$, freely generated by the loops $a$ and $b$ (L1 here; the proof that the tree is simply connected and the full computation come later in this Book). When does a universal cover exist? (L2) It exists when $X$ is path-connected, locally path-connected and *semilocally simply connected*: every point has a neighborhood $U$ such that every loop in $U$ is null-homotopic in $X$. The idea of the construction is to take as points of $\tilde X$ the path classes $[\sigma]$ of paths from $x_0$, with $p[\sigma]=\sigma(1)$; a path upstairs is then a path downstairs remembered along the way. The full proof is in T07.08.

**Before reading on, try this.**

> **Problem T07.03-P7.** (a) Compute the deck groups of $z\mapsto z^n$ on $\mathbb{C}\setminus\{0\}$, of $\exp\colon\mathbb{C}\to\mathbb{C}\setminus\{0\}$, and of $\mathbb{R}^2\to T^2$. Which are regular? (b) Consider the two 3-sheeted covers of the figure-eight with vertices $\{1,2,3\}$ whose edges are given by (i) $a=(1\,2\,3)$, $b=(2\,3)$ and (ii) $a=b=(1\,2\,3)$, panels (i) and (ii) of Figure F3. Using that deck transformations are the permutations of the vertices commuting with the action of $a$ and of $b$, show that (i) has trivial deck group and is not regular, and that (ii) has deck group $\mathbb{Z}/3$ and is regular.

[INSTRUMENT: surface-workshop | covers of the figure-eight | base: figure-eight with loops a (solid) and b (dashed) at vertex 0; workspace for a labeled graph with n vertices, n from 1 to 8; the user adds directed a- and b-edges, and the instrument refuses an edge that would give a vertex two outgoing or two incoming edges of one label; once every vertex has one edge of each label in and out, it displays the permutations of a and b (in cycle notation, acting on the right), the number of sheets, the orbits (connected components), the stabilizer of a chosen base vertex as a list of short words, and on request the permutations commuting with a and b, highlighted as candidate deck transformations; a "lift word" tool animates the lift of a word such as abA (A = a reversed) from a chosen vertex; presets loadable: P7(i), P7(ii), Cayley graph of S3 for P9 | "Before you look for symmetries of cover (i): vertex 1 has a b-loop and vertices 2 and 3 do not. What does that tell you about where a deck transformation can send vertex 1?"]

In (ii) the rotation of the three vertices carries any vertex to any other, so the cover is regular. In (i) vertex $1$ alone carries a $b$-loop, so a deck transformation fixes $1$ and, fixing a point of a connected cover, is the identity. Same number of sheets, opposite symmetry: one cover is perfectly symmetric, the other has a distinguished sheet. You have seen this contrast before, between two cubic fields.

## Galois theory over again

You have seen this proof before, with different nouns. In T05.08 an extension had a symmetry group, intermediate fields matched subgroups with inclusions reversed, normal subgroups matched Galois extensions, and quotients were Galois groups. Here a cover has a symmetry group, and normal subgroups match regular covers with quotients as deck groups. When two theories share a skeleton, use the move TRANSFER: line up the two sides term by term, carry definitions, theorems and proofs across, and mark exactly where the dictionary breaks, because the breaks are where the new mathematics is. You first met it when polynomials behaved like integers in T01.09. This dictionary is the Rosetta stone R5. Here is its left column; fill in the right column yourself, on paper, from what you have read.

[FIGURE: F6. The R5 table as a two-column grid with nine rows, left column "Galois theory of fields", right column "Covering spaces". In the first state of the figure the right column is a stack of empty gray boxes; a button or a fold labeled "reveal after you have predicted" uncovers it. The revealed right column is as in the table below. Grayscale.]

| Galois theory of fields | Covering spaces |
|---|---|
| base field $k$ | ? |
| separable closure $k^{\mathrm{sep}}$ | ? |
| absolute Galois group $\operatorname{Gal}(k^{\mathrm{sep}}/k)$ | ? |
| intermediate field $k\subseteq K\subseteq k^{\mathrm{sep}}$ | ? |
| the subgroup fixing $K$ | ? |
| degree $[K:k]$ | ? |
| conjugate fields $K$, $\sigma(K)$ | ? |
| Galois extension | ? |
| $\operatorname{Aut}(K/k)\cong N(H)/H$ | ? |

Two entries on the left are new. The *separable closure* $k^{\mathrm{sep}}$ is the field of elements of an algebraic closure of $k$ that are roots of separable polynomials over $k$; over $\mathbb{Q}$ it is the algebraic closure. Its automorphism group over $k$ is the *absolute Galois group*, an infinite group having the Galois group of every finite Galois extension of $k$ as a quotient. The last row says that the automorphisms of a not necessarily normal extension $K$ form $N(H)/H$, where $H$ is the subgroup fixing $K$ (L2 here: an automorphism of $K$ extends to an element $\sigma$ of the big group, and $\sigma$ maps $K$ to itself exactly when $\sigma$ normalizes $H$). You checked the smallest case in T05.08: $\mathbb{Q}(\sqrt[3]2)$ has only the identity automorphism.

Stop here and predict.

Here is the right column.

| Galois theory of fields | Covering spaces |
|---|---|
| base field $k$ | base space $X$ |
| separable closure $k^{\mathrm{sep}}$ | universal cover $\tilde X$ |
| absolute Galois group $\operatorname{Gal}(k^{\mathrm{sep}}/k)$ | fundamental group $\pi_1(X,x_0)$, acting as $\operatorname{Deck}(\tilde X/X)$ |
| intermediate field $K$ | intermediate cover $\tilde X\to Y\to X$ |
| the subgroup fixing $K$ | $p_*\pi_1(Y,y_0)$ |
| degree $[K:k]$ | number of sheets $=$ index |
| conjugate fields | conjugate subgroups, the same cover with another base point |
| Galois extension | regular cover |
| $\operatorname{Aut}(K/k)\cong N(H)/H$ | $\operatorname{Deck}(Y/X)\cong N(H)/H$ |

Most of the right column is already proved. Carried across, the fundamental theorem of Galois theory becomes the following.

**Classification of coverings.** Let $X$ be path-connected, locally path-connected and semilocally simply connected, with base point $x_0$. Based path-connected covers $(Y,y_0)\to(X,x_0)$, up to isomorphism preserving base points, correspond one to one with subgroups of $\pi_1(X,x_0)$, by $Y\mapsto p_*\pi_1(Y,y_0)$. Forgetting base points, covers up to isomorphism correspond to conjugacy classes of subgroups. Larger subgroups give covers with fewer sheets.

Half of this is the lifting criterion: covers with equal subgroups are isomorphic, by a based isomorphism, and conjugate subgroups belong to the same cover with different base points. That is the injective half, and you have it in full. The other half asks, for each subgroup $H$, for a cover realizing it. Given the universal cover, here is one. Identify $\pi_1(X,x_0)$ with the deck group of $\tilde X$ by $g\mapsto\varphi_g$, as in the previous section, and let $H$ act. The action is free and properly discontinuous: over a path-connected evenly covered $U$, a deck transformation other than the identity moves each sheet to a different sheet, so the translates of one sheet are disjoint. The orbit set $Y=\tilde X/H$ maps to $X$, and by the statement on quotients in the second section it is a cover once $Y$ is a space; making the orbit set into a space is the one step we take on trust until T07.07. In every example of this chapter the orbit set can be drawn as a subset of some $\mathbb{R}^n$, as the torus and $\mathbb{RP}^2$ were, and then the statement on quotients applies as it stands. A loop $\gamma$ at $x_0$ lifts to a closed loop in $Y$ exactly when its lift to $\tilde X$ from $\tilde x_0$ ends in the $H$-orbit of $\tilde x_0$, that is, at $\varphi_h(\tilde x_0)$ with $h\in H$; and since that endpoint is $\varphi_{[\gamma]}(\tilde x_0)$, this happens exactly when $[\gamma]\in H$. So the subgroup of $Y$ is $H$.

There is a second way to say all this (L1). A cover is determined by its fiber with the action of $\pi_1(X,x_0)$: connected covers correspond to transitive actions, which are the coset sets $H\backslash\pi_1(X,x_0)$. For the figure-eight a cover is a set with two permutations, which is exactly an action of the free group $F_2$. On the Galois side, finite separable extensions correspond to finite sets with an action of the absolute Galois group, the roots of a polynomial being the basic example. Both theories are about a group and its actions on sets.

Now the breaks, where the dictionary fails and the new mathematics is.

The first break is the direction of arrows. A cover maps down to its base, $Y\to X$, but a field contains its base field, $k\subseteq K$. To reconcile them, apply DUALIZE: study a thing through the functions on it, and expect arrows to reverse. You named it for the dual space in T03.03 and met it in T05.08, where inclusions of fields became reversed inclusions of groups. Here functions on the base pull back to functions on the cover. Take the cover $w\mapsto w^n=z$ of $\mathbb{C}\setminus\{0\}$. A rational function of $z$ becomes a rational function of $w$ by substituting $z=w^n$, so the field $\mathbb{C}(z)$ of rational functions of $z$ sits inside $\mathbb{C}(w)$ as the subfield $\mathbb{C}(w^n)$. The extension has degree $n$, matching the $n$ sheets. Its Galois group consists of the substitutions $w\mapsto\zeta w$ with $\zeta=e^{2\pi ik/n}$, and these are exactly the deck transformations of the cover: both groups are $\mathbb{Z}/n$. The map of spaces goes down; the map of function fields goes up. In Book 10 this one example grows into the dictionary between function fields and Riemann surfaces.

The second break is base points. A fundamental group needs a chosen point and changing it conjugates subgroups; the matching choice on the field side is a chosen embedding of $K$ into $k^{\mathrm{sep}}$, and the three fields $\mathbb{Q}(\sqrt[3]2)$, $\mathbb{Q}(\omega\sqrt[3]2)$, $\mathbb{Q}(\omega^2\sqrt[3]2)$ are one abstract field embedded three ways. The third break is that topology needs hypotheses fields never ask for: every field has a separable closure, while a space has a universal cover only if it is locally path-connected and semilocally simply connected. In exchange, paths, which have no counterpart among fields, make the topological side computable: we found $\pi_1(S^1)$ by lifting one path, and no such direct computation of an absolute Galois group exists. Finally, the absolute Galois group carries a topology of its own, while $\pi_1$ is a plain group; for finite covers and finite extensions the difference disappears (L1).

**Before reading on, try this.**

> **Problem T07.03-P8.** (a) Classify the path-connected covers of $S^1$ up to isomorphism, and give a model of each. (b) Classify the path-connected covers of $T^2$ up to isomorphism, in terms of subgroups $\Lambda\le\mathbb{Z}^2$ and quotients $\mathbb{R}^2/\Lambda$. (c) List the three path-connected 2-sheeted covers of $T^2$, giving a basis of each lattice $\Lambda$. (d) Show that the subgroups of index $n$ in $\mathbb{Z}^2$ are exactly the groups with basis $(d,0),(b,m)$ with $dm=n$ and $0\le b<d$, so that there are $\sigma(n)=\sum_{d\mid n}d$ of them, and list the four 3-sheeted covers of $T^2$.

The classification is a calculator. Since $\pi_1(T^2)=\mathbb{Z}^2$ is abelian, conjugacy is equality, so path-connected covers of the torus are subgroups of $\mathbb{Z}^2$, and the 2-sheeted ones are the three index-2 lattices, spanned by $(2,0),(0,1)$, by $(1,0),(0,2)$, and by $(2,0),(1,1)$. As spaces all three are tori; as covers they differ, because they unwrap different loops. How many 3-sheeted covers the torus has, laborious by hand, becomes the count of index-3 sublattices: four.

**Before reading on, try this.**

> **Problem T07.03-P9.** The *Cayley graph* of $S_3$ with respect to $a=(1\,2\,3)$ and $b=(2\,3)$ has the six elements of $S_3$ as vertices and an $a$-edge from $g$ to $ga$ and a $b$-edge from $g$ to $gb$, where permutations act on the right and $ga$ means first $g$, then $a$. (a) Show that it is a 6-sheeted path-connected cover of the figure-eight, that it is regular, and that its deck group is $S_3$, acting by $g\mapsto hg$. (b) For each subgroup $K\le S_3$, the quotient graph with vertices the cosets $Kg$ is an intermediate cover. List these intermediate covers with their numbers of sheets, say which are regular, and identify the one for $K=\{e,(2\,3)\}$ with cover (i) of Problem P7. (c) Label the roots of $x^3-2$ as $\alpha_1=\sqrt[3]2$, $\alpha_2=\omega\sqrt[3]2$, $\alpha_3=\omega^2\sqrt[3]2$, so that $\operatorname{Gal}(\mathbb{Q}(\sqrt[3]2,\omega)/\mathbb{Q})=S_3$ acts on $\{1,2,3\}$. Match each intermediate cover with an intermediate field of $\mathbb{Q}(\sqrt[3]2,\omega)/\mathbb{Q}$, showing that cover (i) of P7 matches $\mathbb{Q}(\sqrt[3]2)$ and the 2-sheeted cover matches $\mathbb{Q}(\omega)$.

[FIGURE: F7. The Cayley graph of S3: six vertices placed on two concentric triangles, outer triangle e, a, a^2 (with a = (1 2 3), products read left to right) and inner triangle with b beside e, ba^2 beside a, ba beside a^2; solid directed a-edges e->a->a^2->e and b->ba->ba^2->b, which run in opposite senses on the two triangles; dashed b-edges joining e with b, a with ba^2 (since ab = ba^2), and a^2 with ba, drawn as double arcs (b has order 2). Grayscale.]

Your answers make one table. The whole cover, with $K=\{e\}$, matches the whole field $\mathbb{Q}(\sqrt[3]2,\omega)$; the base, $K=S_3$, matches $\mathbb{Q}$. The three subgroups of order two give three 3-sheeted covers, each isomorphic to cover (i) with a different vertex as base point, and these match the three conjugate cubic fields $\mathbb{Q}(\alpha_i)$; none is regular, just as none of the cubic fields is Galois, and each has trivial deck group, just as each cubic field has trivial automorphism group. The subgroup $A_3$ gives the 2-sheeted regular cover with deck group $\mathbb{Z}/2$, and the Galois extension $\mathbb{Q}(\omega)$ with group $\mathbb{Z}/2$. The Galois correspondence of Book 5 and the covering correspondence of this chapter have become a single table.

## Monodromy and the Riemann surfaces of roots and logarithms

The action of loops on a fiber that we used in the last two sections deserves its name. For a covering $p\colon\tilde X\to X$, the right action of $\pi_1(X,x_0)$ on the fiber $p^{-1}(x_0)$ by lifting loops is the *monodromy action*, from the Greek for "running around once". We proved its two basic properties on the way: for a path-connected cover it is transitive, and the stabilizer of $\tilde x_0$ is $p_*\pi_1(\tilde X,\tilde x_0)$.

The word comes from complex analysis. In T07.01 you could not define $\sqrt z$ continuously on $\mathbb{C}\setminus\{0\}$: following $\sqrt z$ once around the origin turns $1$ into $-1$. Covering spaces make this failure into an object. Let
$$S=\{(z,w)\in\mathbb{C}^2:w^2=z,\ z\ne0\},$$
with $p(z,w)=z$. The map $(z,w)\mapsto w$ identifies $S$ with $\mathbb{C}\setminus\{0\}$ and $p$ with $w\mapsto w^2$, which you proved to be a 2-sheeted covering in P3. On $S$ the function $(z,w)\mapsto w$ is a single-valued square root of $z$: the square root was never multivalued, it was defined on the wrong space. The loop $z=e^{2\pi it}$ lifts from $(1,1)$ to $(e^{2\pi it},e^{\pi it})$ and ends at $(1,-1)$; the monodromy of the generator of $\pi_1(\mathbb{C}\setminus\{0\})$ is multiplication by $-1$ on the fiber $\{\pm1\}$. The deck group is $\{w\mapsto\pm w\}$.

Riemann drew it this way. Cut $\mathbb{C}\setminus\{0\}$ along the negative real axis. Over the slit plane the cover falls apart into two sheets, one for each branch of $\sqrt z$, and crossing the cut on one sheet, the continuation of $\sqrt z$ arrives on the other. So $S$ is two slit planes, the upper edge of the cut on each glued to the lower edge on the other.

[FIGURE: F8. Two stacked horizontal slit planes, the cut along the negative real axis drawn as a heavy line on each. A loop around the origin drawn starting on the upper sheet, passing down through the cut onto the lower sheet, going around, and passing up through the cut back to the upper sheet. Labels "sheet of +sqrt z" and "sheet of -sqrt z". Next to it, a parking-garage spiral for log z: infinitely many slit planes stacked, each joined to the next along the cut, labeled "Im w in (-pi, pi)", "Im w in (pi, 3 pi)". Grayscale.]

The logarithm goes all the way. Let $L=\{(z,w)\in\mathbb{C}^2:e^w=z\}$ with $p(z,w)=z$. The map $(z,w)\mapsto w$ identifies $L$ with $\mathbb{C}$ and $p$ with $\exp$, so $L$ is the universal cover of $\mathbb{C}\setminus\{0\}$ and $\log$ is single-valued on it. It has infinitely many sheets, one over the slit plane for each branch of $\log$, each glued to the next along the cut, like the levels of a parking garage. Its monodromy sends $w$ to $w+2\pi i$, and its deck group is $\mathbb{Z}$, which is $\pi_1(\mathbb{C}\setminus\{0\})$, as a universal cover's must be.

A word on the point we removed (L2). If we put $(0,0)$ back into $S$, we get $\{w^2=z\}$, which the projection $(z,w)\mapsto w$ still identifies with $\mathbb{C}$; but now $p$ is $w\mapsto w^2$ on all of $\mathbb{C}$, which you proved in P3 is not a covering. Points of the base over which the covering property fails, but where a point can be filled in so that the map looks like $w\mapsto w^k$ nearby, are *branch points*, and the filled-in map is a branched cover. The origin is a branch point of $\sqrt z$. For $\log z$ nothing can be filled in over $0$: infinitely many sheets spiral into it. Branch points are where the covering picture stops, and they are also exactly the points a branch cut must start from.

**Before reading on, try this.**

> **Problem T07.03-P11.** Let $R=\{(z,w)\in\mathbb{C}^2:w^2=z(z-1),\ z\ne0,1\}$ with $p(z,w)=z$. (a) Show that $p\colon R\to\mathbb{C}\setminus\{0,1\}$ is a 2-sheeted covering. (b) Compute the monodromy of a small loop around $0$, of a small loop around $1$, and of a large circle around both. (Use the instrument preset "lifts through exp and z^n" with the base changed to $\mathbb{C}\setminus\{0,1\}$ to check your answer.) (c) Show that the monodromy of a loop $\gamma$ is multiplication by $(-1)^{n(\gamma,0)+n(\gamma,1)}$. (d) Conclude, with the lifting criterion, that $\sqrt{z(z-1)}$ has a single-valued holomorphic branch on $\mathbb{C}\setminus[0,1]$.

The answer is worth seeing whole. Around $0$ alone or $1$ alone, the square root changes sign; around both it comes back, because $z(z-1)$ winds twice around the origin and $\sqrt{\ }$ halves the winding. On $\mathbb{C}\setminus[0,1]$ every loop winds equally around $0$ and $1$, since the segment $[0,1]$ is connected and misses the loop and the winding number is constant on such sets, so every loop has trivial monodromy and lies in $p_*\pi_1(R)$. The lifting criterion then lifts the inclusion $\mathbb{C}\setminus[0,1]\to\mathbb{C}\setminus\{0,1\}$ to a map into $R$, and its $w$-coordinate is the branch. Monodromy chose the branch cut: not the two rays that the separate square roots of $z$ and $z-1$ would want, but the single segment between the branch points. Contour integrals of such functions, which you will meet in the next unit, are computed around exactly such cuts.

The chapter that began with a crumpled map ends with functions that live on surfaces. Each of $\sqrt z$ and $\log z$ could be defined only on part of the plane, and each became single-valued on a cover: $\sqrt z$ on the two-sheeted one, $\log z$ on the universal one. In both cases we built the cover first, from an equation. Could we go the other way: start from any holomorphic function near one point, continue it along every path, and let the continuation build the cover on which it lives? Do two homotopic paths give the same value? And when does the result come back single-valued, so that no cover is needed at all?

## Ledger

**Terms.** path homotopy; fundamental group; induced homomorphism; simply connected; degree of a circle map; homotopic maps; covering map; evenly covered; sheet; lift; deck transformation; regular cover; universal cover; monodromy action; retraction; odd map; locally path-connected; semilocally simply connected; branched cover and branch point (named).

**Notation.** $\pi_1(X,x_0)$; $\gamma\cdot\delta$; $\gamma^-$; $c_{x_0}$; $f_*$; $p\colon\tilde X\to X$; $\tilde\gamma$; $\tilde x\cdot[\gamma]$ (monodromy, on the right); $\operatorname{Deck}(\tilde X/X)$; $N(H)$; $\deg$; $X_8$.

**Results with kernels.**
1. Group laws: each law compares two reparametrizations of one path, joined by a straight-line homotopy in the parameter.
2. Lebesgue number lemma: bad balls of radius $1/n$ accumulate at a point whose open set swallows the late balls.
3. Path and homotopy lifting: cut by a Lebesgue number, lift piece by piece; lifts agreeing at one point agree on connected sets.
4. $\pi_1(S^1)\cong\mathbb{Z}$: lift to $\mathbb{R}$; the endpoint is an integer, fixed under homotopy lifting, additive under concatenation.
5. No retraction, Brouwer for the disc: a retraction would factor the identity of $\mathbb{Z}$ through $0$.
6. Fundamental theorem of algebra: degree $n$ on large circles, $0$ on small ones; a zero-free $p$ would deform one into the other.
7. Borsuk-Ulam for $S^2$: odd maps of the circle have odd degree, but the equator bounds a hemisphere.
8. Lifting criterion: the subgroup condition makes the lift along paths independent of the path.
9. Sheets equal index; $\operatorname{Deck}\cong N(H)/H$; regular covers have $\operatorname{Deck}\cong\pi_1/H$.
10. Classification of coverings as the Galois correspondence (statement; injective half proved; existence L2, proof in T07.08).

**Moves.** TRANSLATE (spaces to groups); DEFORM (degree, FTA); SYMMETRIZE (deck groups); TRANSFER along R5 (coverings as Galois theory); DUALIZE (functions on the base sit inside functions on the cover).

**Next.** The next unit takes monodromy and branch cuts into contour integrals.
