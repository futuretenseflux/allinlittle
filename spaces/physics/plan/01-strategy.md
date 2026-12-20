# The compression strategy

Plan dated 20 December 2026.

## The claim

A physics education is long mainly because the same few ideas are taught many times under different names, by courses that do not know about each other, with the mathematics taught separately from the physics that needs it. Remove the repetition and what is left is much smaller than the curriculum suggests. This plan removes it in a way that can be checked.

The method has one sentence: **teach each recurring structure once, in its cleanest setting, and thereafter meet it only as recognition.** Everything else in this document is machinery for doing that honestly: deciding what the recurring structures are, proving each one really recurs, ordering the path so that each is forged before it is needed, and making sure a builder who sees one unit can keep faith with the other sixty-one.

## What is being optimised, and the trade-offs

**Objective.** Fewest study hours for a reader to reach the finish line: the broad working knowledge of a research physicist (taken operationally as: every item of an independently compiled inventory of qualifying-exam and general graduate topics is taught, and real qualifying-exam problems are solvable with what the path teaches), plus a route into any one subfield up to its current papers.

**Constraints.** (1) Start from school arithmetic. (2) Every unit must be readable cold by someone who knows only what its ancestors taught. (3) Every technique must be practised, in at least two different settings. (4) Durable content and dated content must be separable.

**Trade-offs made, so they can be challenged.**

| Chosen | Given up | Why |
|---|---|---|
| Breadth with working depth | Drill to examination speed | A minimal problem set exercises every technique but does not make it fast. Speed is bought separately, on request, from the "fluency reserve" (builder's guide). |
| One notation throughout | Agreement with every subfield's literature | A single metric signature and sign convention removes a constant small tax; each Ladder pays the conversion once. |
| Order by dependency and reuse | Historical order, and the order of standard courses | Statistical mechanics before thermodynamics, relativity before magnetism, two-state systems before wave mechanics: each makes the later topic a consequence instead of a new subject. A reader moving between this path and a university course will find the order unfamiliar. |
| Estimates before derivations | The shortest route for a reader who already knows the answer | The estimate is what a working physicist retains; it also means a reader who runs out of attention mid-unit still leaves with something true. |
| Explanation and plausibility | Mathematical rigour | Proofs appear when short and illuminating. Existence, convergence and domain questions are flagged, not settled. |
| Household experiments, simulation and open data | Laboratory craft | Stated in the brief. What cannot be learned without apparatus is named in `08-quality/weaknesses.md`. |
| Sixty-two units of 6–22 hours | Finer or coarser grain | Small enough to build and test one at a time, large enough to carry a story. |

## The inventions

### 1. Forms: forge once, recognise everywhere

A **Form** is a mathematical structure with a physical reading that recurs across physics: the oscillator, eigenmodes, Fourier duality, the Boltzmann weight, the two-state system, the perturbation series, the order parameter, and so on. There are 25 (`data/framework.yaml`). Each is **forged** in exactly one unit, where it is taught completely on the simplest system that shows it. Before that it may be **seeded**: shown without being named, so that the forging is a recognition of something already met twice. After that it is only ever **used**: the text states a one-line dictionary (what here plays the role of what there) and moves on. Each unit spec carries these dictionary entries as its *Rosetta lines*.

*Why it works.* Much of the length of a physics course is re-derivation: the dielectric function is the driven oscillator; the hydrogen atom is the Kepler problem; a crystal's X-ray pattern, a nucleus's form factor and the Born approximation are one Fourier transform; the Higgs mechanism is the Meissner effect. Standard courses rarely say so because each is written inside one subject. Said out loud, the second meeting costs a paragraph instead of a chapter.

*How much it buys, measured.* Two independent annotators were given the 25 Forms and a random sample of 160 topics from an inventory of physics compiled without sight of this plan. They agreed that a Form carries 71% of the topics at least in part, that 22% are essentially a Form applied to a new system, and that 22% are not carried by any Form (basic mathematics, numerical methods, instruments, protocols, facts of nature). So Forms shorten about three-quarters of physics and replace about a quarter of it. The first draft of this document claimed more; the test corrected it.

*The rule that keeps it honest.* A Form must be recognised in at least three later units spread over at least two other Books, or it is not a Form and is demoted to ordinary content. `scripts/validate.py` enforces this. Results are in section "Evidence" below.

### 2. A Cast of seven systems

Seven concrete physical systems (the Spring, the Orbit, the String, the Spin, the Box of gas, the Walker, the Beam) are carried through the whole path. Forms are abstract; the Cast is what the reader actually pictures. The Spring of Book 0 becomes the LC circuit, the atom in a lattice, the mode of the electromagnetic field and the Josephson junction; the Orbit becomes Rutherford's alpha particle, the hydrogen atom and a photon skimming a black hole.

*Why it works.* It gives each "model" pass a familiar system to be solved on, so that new physics arrives with only one new thing in it. It also supplies the continuity that makes a long text readable (see `06-builders-guide/voice-and-sample.md`). The Cast are systems, never personified.

### 3. Seven Principles as generators

Action, Symmetry, Superposition, Counting, Scale, Locality, Approximation. Each unit names the one or two it leans on. They are the answer to "where would I start if I had forgotten this?": mechanics, optics, field theory and general relativity regenerate from Action; conservation laws, selection rules, and the form of the forces from Symmetry; thermal physics from Counting; orders of magnitude, effective theories and the renormalisation group from Scale.

### 4. Three passes: estimate, model, machinery

Every main idea is told three times at rising resolution: first a dimensional or scaling estimate good to a factor of a few; then one clean case solved completely, on a member of the Cast; then the general method. The first pass is not a warm-up. It is the form in which working physicists actually hold most of physics, and it is the layer most likely to survive forgetting.

### 5. Seed cards: a budget for memory

Each unit ends with a card of at most seven lines, the things to remember from which the rest of the unit can be rebuilt, and a named result to regenerate on a blank page. The cards make a measurable claim: the trunk is *this many lines to remember, plus derivation*. The total is reported by the validator. A separate audit asks, unit by unit, which "must contain" results cannot be rebuilt from the card; those are the plan's irreducible facts.

### 6. Merges: eleven things taught once that are usually taught twice or more

1. **Mathematics inside physics.** No separate methods course. Each mathematical idea is introduced by the unit that first needs it, because of a physical question (complex analysis arrives with causality in U20; differential geometry with gravity in U54; group theory in four instalments where symmetry demands it).
2. **Statistical mechanics before thermodynamics** (U24 before U25). Entropy is counted, temperature derived, and the laws of thermodynamics become theorems.
3. **Relativity before magnetism** (U15 before U18). The magnetic field is derived from Coulomb's law and Lorentz invariance; Maxwell's equations then arrive in covariant form at once.
4. **Two-state systems before wave mechanics** (U29 before U30). The whole formalism of quantum mechanics is built in a two-dimensional space, where the linear algebra of U07 does the work; wavefunctions are then the same thing in a continuous basis.
5. **Second quantisation once** (U42), for solids and then (U46) for relativistic fields: "a field is a set of oscillators" is said one time.
6. **Renormalisation once** (U40, on the Ising model); U49 repeats the calculation for a quantum field and says so.
7. **Symmetry breaking once** (U40), then superconductors (U43), then the Higgs mechanism (U51) as the same computation.
8. **Scattering once**: diffraction (U08, U21), Rutherford (U06, U11), the Born approximation (U37), crystallography (U41), form factors (U52) and Feynman amplitudes (U48) are one Form.
9. **Radiation once** (U22): gravitational waves (U56) are the quadrupole version.
10. **The sum over paths and the sum over states** (U31): the path integral and the partition function are introduced as each other's continuation, so that statistical field theory and quantum field theory share a language.
11. **Rays, WKB and the classical limit** as one stationary-phase argument (seeded in U12 and U21, forged in U31).

### 7. The problem set as a covering design

Problems are chosen to cover a fixed list of 94 techniques and kinds of reasoning (`data/framework.yaml`), not to cover topics. Each problem declares the techniques it exercises and a one-line reason for existing. Rules, enforced mechanically: every technique is practised in at least two different units (once to learn, once to transfer); every unit has an estimate and a blank-page regeneration; three problems per unit form its exit gate. A problem all of whose techniques are amply practised elsewhere is flagged as a candidate for removal. Problems sit inside the narrative at a named beat.

### 8. One question asked nine times

*Why does the Sun shine, for how long, and what becomes of it?* is asked in every Book. Coal fails in Book 0, contraction buys millions of years, relativity says how much mass must go, tunnelling makes fusion possible, the weak interaction makes it slow, neutrinos confirm it, degeneracy pressure decides the corpse. The question gives the reader a fixed point from which to feel their own progress, and makes each Book show that the previous Book's answer was incomplete.

### 9. A plan that is data, so its claims can be run

The order, prerequisites, hours, Forms and the list of what every unit teaches live in one file (`data/units.yaml`). From it, scripts generate the header of every spec, compute what the reader knows on arrival at any unit, assemble the self-contained pack a builder receives, and check the plan's own rules. "Optimal" is replaced by assertions a script can fail: order respects prerequisites; each Form is forged once, seeded before, used after, and recurs; every benchmark item is located or excluded with a reason; every technique is practised twice; every cited frontier fact exists in the register.

### 10. A register for facts that expire

No unit contains a current measured value, record, limit or project date. It contains a key. The claim, its date and its source live in `07-frontier/register.yaml`. Refreshing the frontier means refreshing register entries and rebuilding only the units that cite a changed key (`07-frontier/update_procedure.md`).

### 11. Ladders with a durable bottom and a dated top

Each of 15 Ladders takes one subfield from the trunk to the present. The lower rungs are bridging units that should last a decade. The top is a reading ladder, a set of published results to reproduce on a laptop, and a short list of open problems sized for a newcomer; it is dated and will be replaced. Reproduction is the hinge: a reader who has rebuilt a figure from a recent paper has crossed from studying to working.

### 12. Gates, entry points and a fluency reserve

Three problems per unit are its gate. Gates double as placement tests: seven entry points are defined by which gates a reader can already pass. Because units are built as the reader arrives, a builder can add variants of a failed gate problem or extra practice on request without changing what the unit promises to later units.

## Evidence

Each test, its numbers and what it changed are in `08-quality/checks.md`. In one line each:

| Claim | Test | Result |
|---|---|---|
| The Forms recur | Mechanical rule: each forged once, recognised in at least three later units in two other Books, only by descendants of its forge | All 25 pass; 179 recognitions, 7.2 per Form |
| The Forms carry physics | Two independent annotators, 160 random benchmark topics | 71% carried at least partly, 22% essentially a Form, 22% not carried; agreement κ = 0.80 |
| Nothing a physicist needs is missing | Independent inventory of 964 topics traced to the plan | First pass found 167 gaps (48 serious); after repair all 441 exam topics and all 308 "every physicist" topics are in the trunk, 118 specialist topics in Ladders |
| Exam problems are within reach | 72 real qualifying-exam problems checked against the ledger | 63 ready, 9 partial, 0 out of reach; the missing tools were added |
| Every technique is practised and transferred | Mechanical rule: each of 96 techniques in at least two units | Passes; 477 problems after 39 were cut by the removal test |
| A unit can be read from its ancestors alone | Writers' reports, a mechanical Form-ancestry check, and an audit of all 62 packs | About twenty structural faults and four blocking cases found and repaired; 337 minor cases handled in the specs |
| A unit regenerates from its seed card | Audit of 591 required items | 63% rebuildable from the card; the rest must be remembered or looked up |
| The specs are right | Expert physics review of all 62 | 25 errors or misleading claims in 22 units, all corrected |
| A unit can be built from its pack and read cold | Two half-units built, read by fresh models, revised, read again | Both still fail after two rounds; defects found and roughly halved; the pipeline, the specs and the test itself were corrected from what the pilot exposed |
| The path is shorter than the usual one | Arithmetic on planned hours | 1,084 hours for the trunk and 650 for the four exam subjects, against very roughly 4,500–6,000 hours of coursework in a physics degree and first graduate year. An estimate; untested |

What none of this establishes is in `08-quality/weaknesses.md`. The short version: every reader so far has been a model.
