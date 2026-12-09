# Shared conventions

Everything a builder must hold fixed so that 125 trunk units and the ladders, built separately,
read as one book. Short on purpose. If a spec and this file disagree, this file wins.

## 1. Levels

| Level | Name | The reader can |
|---|---|---|
| L3 | Reconstruct | prove or derive it from its kernel, and solve qualifying-exam problems that use it |
| L2 | Use | apply it in standard problems, and say what the proof idea is |
| L1 | Recognize | state it, say why it matters, and notice when it is relevant |

Trunk content is L3 unless a spec marks a topic (L2) or (L1). Builders spend words in
proportion: an L1 topic gets a paragraph or two and no proof; an L2 topic gets a statement, an
example, the idea of the proof and at least one problem; an L3 topic gets the full treatment.

## 2. Identifiers

| Thing | Form | Example |
|---|---|---|
| Trunk unit | `Tbb.nn` (book, number) | `T05.08` |
| Shared rung (ladder unit used by several fields) | `Snn` | `S04` |
| Field rung (ladder unit of one destination) | `R-XX-nn` | `R-AG-03` |
| Destination (a research field) | `D-XX` | `D-AG` |
| Problem | unit id + `-Pn` | `T05.08-P3` |
| Map item | `AREA-K-nnn`, K in C (concept), T (technique), P (problem type) | `ALG-T-012` |
| Move | upper case | `GLUE` |
| Cast member, keystone, instrument | lower-case slug | `torus`, `basel`, `plane-mapper` |
| Rosetta stone | `Rn` | `R5` |

## 3. Notation in force

Introduce every symbol in words before using it. Use only these forms.

- **Numbers.** $\mathbb{N}=\{0,1,2,\dots\}$, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$; integers modulo $n$ are $\mathbb{Z}/n$ (never $\mathbb{Z}_n$); $\mathbb{F}_q$ finite field; $\mathbb{Q}_p$, $\mathbb{Z}_p$ $p$-adic numbers and integers. $a\mid b$; $\gcd(a,b)$ (never $(a,b)$ for a gcd); $a\equiv b \pmod n$.
- **Sets and maps.** $A\subseteq B$ (never $\subset$); $A\setminus B$; $|A|$ number of elements; $f\colon X\to Y$, $x\mapsto f(x)$; $g\circ f$ means first $f$ then $g$; $f^{-1}(B)$ preimage; $\mathbf 1_A$ indicator function.
- **Linear algebra.** A field is $F$ in Books 3 and 4; from T05.06 the ground field is $k$ and extension fields are $K$, $L$ (the switch is announced there). Vectors are plain letters $v,w$ (no arrows or bold). Matrices are capitals, entries $a_{ij}$; transpose $A^{\mathsf T}$; adjoint $A^*$; $\langle v,w\rangle$ is linear in the first slot and conjugate-linear in the second; $\|v\|$; $\ker$, $\operatorname{im}$, $\dim$, $\operatorname{rank}$, $\det$, $\operatorname{tr}$; dual space $V^*$.
- **Analysis.** $Df(a)$ is the derivative as a linear map; $f'(a)$ in one variable; $\partial_i f$; $\nabla f$. Iterated partial derivatives compose like operators: $\partial_x\partial_y f$ means $\partial_x(\partial_y f)$, differentiate in $y$ first; when the order matters a problem writes the bracketed form. The Euclidean length of a vector in $\mathbb{R}^n$ is $|v|$; $\|\cdot\|$ is kept for norms on general spaces and for operator norms. $\int_a^b f(x)\,dx$; $\int_X f\,d\mu$; Lebesgue measure is $\lambda$. In probability the characteristic function of $X$ is $\varphi_X(t)=\mathbb{E}\,e^{itX}$ (no $2\pi$), the one place where the Fourier convention differs; T06.09 says so. $O$, $o$, $\sim$ (ratio tends to 1). $\|f\|_p$; $\|f\|_\infty$ is the (essential) supremum. $C(K)$, $C^k$, $C_c^\infty$, $L^p$, $\ell^p$, $W^{k,p}$, $H^k$.
- **Fourier.** The circle is $\mathbb{R}/\mathbb{Z}$; characters $e_n(x)=e^{2\pi i n x}$; $\hat f(n)=\int_0^1 f(x)e^{-2\pi i n x}\,dx$; on $\mathbb{R}^n$, $\hat f(\xi)=\int f(x)e^{-2\pi i x\cdot\xi}\,dx$. With this choice Plancherel has no constants.
- **Probability.** $(\Omega,\mathcal F,\mathbb P)$; $\mathbb E[X]$; $\operatorname{Var}(X)$; "almost surely" abbreviated a.s. only after it has been defined.
- **Groups.** Multiplicative, identity $e$; abelian groups additive with $0$. $H\le G$; $N\trianglelefteq G$; $G/N$; $|G|$; $[G:H]$; $\langle S\rangle$; $S_n$, $A_n$; $D_n$ is the dihedral group of order $2n$; cyclic groups are $\mathbb{Z}/n$. Action $g\cdot x$; orbit $G\cdot x$; stabilizer $G_x$. $GL_n$, $SL_n$, $O(n)$, $SO(n)$, $U(n)$, $SU(n)$.
- **Rings and modules.** Rings are commutative with $1$ unless the text says otherwise; homomorphisms send $1$ to $1$. Ideals $(a,b)$, $\mathfrak a$, prime $\mathfrak p$, maximal $\mathfrak m$; units $R^\times$; $\operatorname{Frac}(R)$; $S^{-1}R$; $R_{\mathfrak p}$. $\operatorname{Hom}_R(M,N)$; $M\otimes_R N$.
- **Topology and geometry.** "Compact" does not include Hausdorff. Closure $\overline A$, interior $A^\circ$, boundary $\partial A$. A manifold is smooth, Hausdorff and second countable unless stated. $T_pM$; $\pi_1(X,x_0)$; $H_n(X)$ and $H^n(X)$ have integer coefficients unless shown. $S^n$, $T^n$, $\mathbb{RP}^n$, $\mathbb{CP}^n$; unit disc $\mathbb D$; upper half-plane $\mathbb H$; Riemann sphere $\hat{\mathbb C}$. A domain is an open connected set.
- **Number theory and geometry.** $\left(\frac ap\right)$ Legendre symbol; $\mathcal O_K$ ring of integers; $v_p$ valuation; $|\cdot|_p$; $\mathbb A^n$, $\mathbb P^n$ affine and projective space; $\operatorname{Spec} R$.
- **Logic.** $\models$ (is true in), $\vdash$ (is provable from).
- **Language.** American spelling. Theorems are called by name ("the tower law"), not by number; cross-references give the name and the unit.

## 4. Definitions that never need unlearning

The first definition a reader meets is the one that survives to research level. Builders must
use these forms from the first appearance, and must not introduce the crossed-out school form
even as a stepping stone.

| Notion | Form used from the start | School form avoided |
|---|---|---|
| number | anything obeying the laws of arithmetic | "a count" |
| multiplication | scaling; area of an array | "repeated addition" |
| fraction | the number solving $bx=a$; a class of pairs | "part of a pie" as definition |
| equals sign | both sides name the same object | "the answer is" |
| function | any rule assigning one output to each input; a map of sets | "a formula" |
| polynomial | a formal expression; its function is a separate thing | "a kind of function" |
| vector | an element of a vector space: something you can add and scale | "an arrow" or "a list" |
| matrix | a linear map written in coordinates | "a table of numbers" |
| determinant | the factor by which a map scales signed volume | "a cofactor formula" |
| angle | arc length on the unit circle | "degrees" as primitive |
| sine, cosine | coordinates of a point on the unit circle | "opposite over hypotenuse" |
| complex number | a point of the plane; multiplying rotates and scales | "an imaginary quantity" |
| limit | a game against a tolerance, in a metric space | "gets closer and closer" |
| continuity | preimages of open sets are open (with the tolerance and sequence forms proved equivalent) | "no jumps" |
| derivative | the best linear approximation | "slope of the tangent" as definition |
| integral | a positive linear functional, extended by density from simple functions | "area under the curve", "antiderivative" |
| probability | a measure of total mass one | "favorable over total" |
| random variable | a function on the space of outcomes | "a number that varies" |
| group | a collection of symmetries closed under composing and undoing | "a set with a table" |
| sameness | isomorphism: a structure-preserving bijection | literal equality |
| dimension | the size of a basis | "the number of coordinates" |
| tangent vector | the velocity of a curve; a derivation | "an arrow sticking out" |
| tensor | the universal home of a bilinear map | "an array that transforms" |
| space | a set of points together with the functions allowed on it | "a place" |

## 5. Moves, cast, Rosetta stones, keystones

Defined in `01-strategy/`. Rules of use:

- Name a move in small capitals at each use after its introduction. Recall its recipe in one
  sentence. Spend the words on what is new.
- Reach for the cast first when an example is needed.
- For a `[TRANSFER:Rn]` beat, show the dictionary and let the reader predict before revealing.
- For a keystone, recall earlier proofs briefly and say what the new proof sees.
- Give every L3 theorem its kernel: one sentence, at most 25 words.

**A move is met before it is used.** `requires` in a spec lists mathematical prerequisites.
If a unit uses a move whose first unit is not among them, the registry adds that first unit as
an implied prerequisite (nine such edges at present; `python3 tools/path.py` routes include
them). A reader on a single-field route therefore never meets a move without its card.

## 6. Instruments

Eleven reusable interactive tools. A unit spec names an instrument and a preset; it never
invents a new tool. Specs are in `04-units/instruments/`.

| Slug | What it does |
|---|---|
| `number-lab` | integer, modular and $p$-adic experiments: tables, residues, primes, point counts |
| `plane-mapper` | applies a map of the plane or of $\mathbb{C}$ to a grid or region |
| `stepper` | iterates a rule: sequences, Newton, orbits, Markov chains, Euler's method, machines |
| `epsilon-game` | the adversarial game for limits, continuity and uniform convergence |
| `flow-field` | vector fields, phase portraits, level sets, characteristics |
| `mode-bench` | decomposes into modes and resynthesizes: Fourier sums, eigenvectors, vibrating shapes |
| `sampler` | random experiments: histograms, laws of large numbers, random walks, random graphs |
| `symmetry-table` | groups: tables, actions on shapes and sets, cosets, subgroup lattices, Galois actions |
| `surface-workshop` | gluing polygons, loops and lifts, triangulations, curvature and parallel transport |
| `curve-plotter` | algebraic curves over $\mathbb{R}$ and $\mathbb{F}_p$: tangents, group law, intersections, blow-up |
| `matrix-bench` | elimination step by step, eigen and singular decompositions, conditioning, iteration |

Use a diagram or an instrument only where it does work that words cannot. Every figure must be
referred to in the text and must be readable in grayscale.

## 7. Problems

Problems are part of the story, placed at the moment the reader needs them, never gathered at
the end. There are four kinds of practice.

1. **Problems** (hand-picked in the spec, about 8 to 12 per trunk unit). Each has a *role*, a
   *kind* and *tags*:
   - role: `discover` (before the theory, to create the need for it), `forge` (the reader proves
     a piece of the theory that the text then uses), `wield` (apply it), `connect` (return of an
     earlier idea or keystone; regrow a proof from its kernel), `probe` (find where a theorem
     stops being true).
   - kind: `compute`, `prove`, `construct`, `counterexample`, `classify`, `estimate`,
     `algorithm`, `model`, `conjecture`, `critique` (find the error in an argument), `explain`.
   - tags: map-item ids of kind T or P that the problem exercises, and move names.
   Every problem states why it is there. A problem that exercises nothing new and carries no
   part of the story is cut.
2. **Scales** (generated by the builder, not listed one by one). Short drills for skills that
   must be automatic: algebraic manipulation, differentiation, row reduction, residues. A spec
   names the skill and the gate ("ten in fifteen minutes without error"). The reader repeats
   until through the gate, then stops.
3. **Gate** (3 to 5 questions at the head of each unit). A reader who answers them all may skip
   the unit. Gates are the entry points. In the built unit the gate stands before the Hook under the
   heading "If you know this already"; the scales stand after the last scene and before the
   ledger. Answers to gate, scales and problems go in the unit's solutions file, never in the
   narrative.
4. **Gauntlets** (after each Book, optional). Fresh exam-style problems generated from the
   map's problem types, for readers who want examination fitness. See `04-units/gauntlets.md`.

Every problem gets, in the built content: a hint ladder (three hints, each revealing more), a
full solution, and a sentence saying what the problem taught.

## 8. What the reader knows at each point

Each spec ends with **Leaves the reader with**: the terms, notation and results (with kernels)
that the unit adds. The reader's knowledge on arriving at a unit is the union of these lists
over all earlier units in path order. `tools/brief.py <unit>` prints it for the unit's
prerequisites. A builder may assume exactly this and nothing else. Each spec also says in words,
under **Reader arrives knowing**, the handful of things that matter most.

## 9. Planned hours

`hours` in a spec is planned reader time: careful reading, all problems, scales to the gate.
The figures are planning estimates with wide error (see `06-quality/weaknesses.md`). Builders
record actual reader times when available so the estimates can be corrected.
