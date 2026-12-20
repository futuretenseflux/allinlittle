# Shared conventions

Every builder and every spec follows these. They exist so that 62 units and 15 Ladders built at different times by different models read as one book. Where a convention is a judgment call that the owner might reverse, it is marked **[choice]**; reversing one means editing this file and rebuilding only the units listed beside it.

## 1. Units and constants

| Stretch of the path | System | Notes |
|---|---|---|
| U01–U45, U52–U53, U57–U58 | SI | Constants written out: `c`, `ħ`, `k_B`, `ε₀`, `μ₀`, `G`, `e`. |
| U19 | SI, plus a one-page SI↔Gaussian dictionary | Exams and older papers use Gaussian units; the reader must be able to translate, not to work in both. |
| U28 onward, where convenient | Atomic-scale shorthand | `eV`, `Å`, `a₀`, `α ≈ 1/137`, `ħc ≈ 197 eV·nm`, `k_B·300 K ≈ 1/40 eV`. |
| U46–U51, U61 | Natural units `ħ = c = 1`, Heaviside–Lorentz charges (`α = e²/4π`) | U46 teaches the conversion once. Final numerical answers are restored to SI or eV units. |
| U54–U56, U59–U60 | `c = 1` in derivations, `G` kept explicit | Final formulae restore `c`. |

- `e > 0` is the elementary charge; the electron carries `−e`.
- `k_B` is never set to 1 before U46. `β ≡ 1/(k_B T)`.
- Numbers are given to the precision the argument needs, normally two significant figures. Current best values of measured constants that still move are never typed into a unit; they are cited from the frontier register (section 8).

## 2. Signs and normalisations

- **Metric signature `(−, +, +, +)` throughout [choice; affects U15, U19, U46–U51, U54–U61].** A timelike interval has `ds² < 0`; `p² = −m²`; the free-particle action is `S = −m∫dτ`. This matches most general-relativity texts and Srednicki's and Weinberg's field-theory texts, and keeps spatial components free of sign flips. Much of the particle-physics literature uses `(+, −, −, −)`; Ladder L05 contains a one-hour conversion drill.
- Spacetime indices are Greek (`μ, ν = 0…3`), spatial indices Latin (`i, j = 1…3`). Summation over a repeated upper–lower pair from U15 on; over repeated Latin indices from U09 on.
- Plane waves are `exp[i(k·x − ωt)]`; time dependence of a phasor is `e^{−iωt}`. (Engineers' `e^{+jωt}` is mentioned once, in U18.)
- Fourier transform: `f(x) = ∫ dk/(2π) f̃(k) e^{ikx}`, `f̃(k) = ∫ dx f(x) e^{−ikx}`. The `2π` always travels with `dk` (and with `dω`, `d³k`).
- First law: `dE = đQ + đW`, with `W` the work done **on** the system; for a gas `đW = −P dV`.
- Quantum mechanics: `[x, p] = iħ`; spin operators `S = (ħ/2)σ`; time evolution `e^{−iHt/ħ}`.
- Electromagnetism: `F_{μν} = ∂_μ A_ν − ∂_ν A_μ`, `A^μ = (φ/c, A)`; covariant derivative `D_μ = ∂_μ − i q A_μ` in natural units for a particle of charge `q`.
- General relativity: Riemann tensor `R^ρ_{σμν} = ∂_μ Γ^ρ_{νσ} − …` (Carroll's conventions); Einstein's equation `G_{μν} + Λ g_{μν} = 8πG T_{μν}`.
- Dirac matrices: `{γ^μ, γ^ν} = −2 η^{μν}` (Srednicki's convention for this metric, so that `(γ⁰)² = +1`); stated once in U47.

## 3. Symbols

One symbol, one meaning, wherever possible. Clashes that cannot be avoided are resolved as below and the builder must not improvise others.

| Quantity | Symbol | Quantity | Symbol |
|---|---|---|---|
| position, velocity, momentum | **r**, **v**, **p** | electric, magnetic field | **E**, **B** |
| energy (total, and internal energy in thermal physics) | `E` | scalar, vector potential | `φ`, **A** |
| kinetic, potential energy | `T`, `V` | charge, current densities | `ρ`, **J** |
| Lagrangian, Hamiltonian, action | `L`, `H`, `S` | Lagrangian density | `ℒ` |
| generalised coordinate, momentum | `q_i`, `p_i` | quantum state, wavefunction | `|ψ⟩`, `ψ(x)` |
| angular momentum (orbital, spin, total) | **L**, **S**, **J** | scalar quantum field | `ϕ` (the curly phi; `φ` stays the electric potential) |
| angular frequency, wavevector | `ω`, **k** | density matrix | `ρ̂` (hatted, to keep it from charge density) |
| temperature | `T` (context separates it from kinetic energy; where both occur, kinetic energy becomes `K`) | entropy | `S` (where action also occurs, action becomes `𝒮`) |
| multiplicity, partition function | `Ω`, `Z` | Helmholtz, Gibbs, enthalpy, grand potential | `F`, `G`, `H`, `Φ_G` |
| chemical potential | `μ` | number density | `n` |
| cross-section, differential | `σ`, `dσ/dΩ` | scattering amplitude | `f(θ)`; invariant amplitude `ℳ` |
| scale factor, Hubble rate | `a(t)`, `H(t)` | redshift | `z` |

Before vectors are introduced (U01, U02) one-dimensional position, velocity and acceleration are italic `x`, `v`, `a`. Generic functions in rules of calculus are written `u`, `w` (never `f`, `g` in a unit where `g` is the acceleration of free fall). Vectors are bold upright; unit vectors carry hats; operators carry hats only where an operator and its eigenvalue appear in the same line. Averages are `⟨x⟩`. "≈" means numerically close, "∼" means equal up to a factor of order one, "∝" means proportional.

## 4. The fixed vocabulary

The plan's own terms are defined in `data/framework.yaml` and are used with capitals and without variation:

- the seven **Principles** (Action, Symmetry, Superposition, Counting, Scale, Locality, Approximation);
- the 25 **Forms** (F01–F25), always called by the names in the framework file;
- the seven members of the **Cast** (the Spring, the Orbit, the String, the Spin, the Box of gas, the Walker, the Beam). They are physical systems. They are never personified, given dialogue or given feelings;
- the **Sun question**;
- a unit's **seed card**, **Rosetta lines**, **gate**.

A Form is named in the reader's text only from the unit that forges it onward. Before that (in a unit that *seeds* it) the builder shows the pattern without naming it. When a Form is recognised, the text says so in one sentence that states the dictionary: which quantity here plays the role of which quantity there.

## 5. Problems

- Every problem in a spec has an id `Uxx-Pn`, a kind and technique tags from the framework file. Builders keep ids stable so that later units can refer back.
- Problems sit inside the narrative at the beat the spec names: the text arrives at a question, the reader is asked to answer it before reading on, and the text then continues from the answer. No end-of-chapter problem lists.
- In the reader's text a problem appears as a paragraph beginning "**Before reading on.**", numbered within the unit ("Problem 3"); the spec id (`U05-P3`) goes in an HTML comment beside it and in the solutions file. Technique tags are for the plan's bookkeeping and never appear in the reader's text.
- The text must not work out, before a problem, the very thing the problem asks for. A problem asks for a variant, the next case or the missing step; the worked example before it uses a different system or different numbers. This applies with most force to gate problems.
- Between problems, no more than about 600 words pass without something for the reader to do: a one-line check ("what does this give when the mass is doubled?") whose answer the next sentence supplies is enough.
- Each problem is followed by a hidden-until-asked worked solution with the reasoning, not only the result. `estimate` problems accept any answer within a factor of three unless stated.
- The three `gate` problems are the unit's exit check. A reader who can do all three without looking back may move on; a reader entering the path at a later unit uses the gates of earlier units as a self-test.
- `compute` problems use Python 3 with only `numpy`, `scipy` and `matplotlib`, run in under a minute on a laptop, and fix their random seeds. `data` problems name a public data set and include a fallback copy of the few numbers needed in case the source moves.
- `experiment` problems use only household objects and a phone. Each states the expected size of the effect and its main source of error.

## 6. Mathematics

Mathematics is taught inside the unit that first needs it, at the moment it is needed, motivated by the physical question in front of the reader. `data/units.yaml` lists under `teaches` exactly which mathematical ideas each unit introduces. A builder may use without explanation anything in the `teaches` lists of the unit's ancestors; anything else must be either taught in this unit (if listed) or avoided. Proofs are given when they are short and explain why; otherwise the result is stated, made plausible and checked on an example.

## 7. Diagrams, simulations, code

- Diagrams are SVG, drawn to be read in greyscale, with every symbol in the figure defined in its caption.
- Interactive simulations are single self-contained HTML files (no network needed) with at most three controls, each tied to a quantity named in the text. Every simulation comes with a sentence that says what to try and what to notice.
- Code listings are complete and runnable as shown, under sixty lines, commented at the level of the reader's current knowledge. Variable names follow section 3.

## 8. Volatile facts

A fact that could change within ten years (a measured limit, a record, a project date, the status of a claim) is never typed into a unit's text. The spec cites it as `{{R:key}}`, where `key` is an entry in `07-frontier/register.yaml`. At build time the builder substitutes the claim and its date from the register ("as of March 2026, …"). When the register changes, only units citing a changed key are rebuilt. Each unit is marked `durable`, `mixed` or `volatile` in `data/units.yaml`.

## 9. What the reader knows

The reader of unit *n* is assumed to know the `teaches` lists of every ancestor of *n* (its prerequisites, their prerequisites, and so on), and nothing else. The builder receives this list in the build brief (`scripts/make_brief.py`). A term outside it must be defined where it first appears. Ledger items are coarse ("reading and making graphs" does not list "slope"): a builder may assume the ordinary content of a listed item, gives a one-clause reminder at first use, and notes the assumption in the build log. Cross-references to earlier units are by title and one recalled fact ("the bandwidth theorem of *Waves and Fourier*: a short pulse needs many frequencies"), never by number alone.
