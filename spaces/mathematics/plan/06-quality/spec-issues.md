# Spec issues log

Builders write here when a spec could not be followed as written (build procedure, Step 7).
The plan's owner fixes the spec, or the guide, and marks the entry. The first entries come
from the three pilot builds; they are the evidence behind the December 2026 revision of the
build procedure, the brief generator and the conventions.

Status: **fixed** = repaired in the plan; **rule** = settled by a new general rule in the
builder's guide; **open** = left for the spec's next revision.

| Unit | Issue found by the pilot builder | Status |
|---|---|---|
| T01.07, T04.04 | The spec does not say whether a theorem that is also a problem is proved in the text afterwards. | rule: build procedure Step 3, "When a problem asks for a result the story depends on" |
| T01.07, T04.04 | Where the gate and the scales stand in the built unit was not fixed; gate-first seemed to clash with "open on the Hook". | rule: conventions section 7 and build procedure Step 3 (layout) |
| T01.07, T04.04 | "Twenty sample items" in the procedure against ten asked of the pilots. | fixed: ten |
| T01.07 | The brief did not name the next unit, so the ledger's last sentence had nowhere to point. | fixed: brief Part 3 |
| T01.07, T04.04 | The brief did not contain the instrument's controls, so preset parameters were invented. | fixed: brief Part 4 prints the instrument file and this unit's presets |
| T04.04 | The brief had no card for moves the reader already holds (COMPACTIFY, FIX), so their recipes were improvised. | fixed: brief Part 4 lists every move held, with its recipe |
| T04.04 | P10 had the two mixed partial derivatives of the standard counterexample the wrong way round, and the conventions fixed no order. | fixed: spec P10 uses bracketed forms; conventions section 3 |
| T04.04 | P1 asked the Plane Mapper to zoom on a graph, which it could not do. | fixed: capability and preset added |
| T04.04 | Vector length written as one bar in the spec and two bars in the conventions. | fixed: conventions section 3 |
| T01.07 | Problem tags name moves (DOUBLE-COUNT, EXTREMIZE) missing from the spec's move lists. | fixed: script adds every tagged move to `moves_used` (4 specs) |
| T01.07 | Problem tags NTH-T-002 and ALG-T-015 are not in the unit's `covers`. | not a defect: a tag may point at a technique taught earlier; the validator now checks that it is taught somewhere |
| T01.07 | Several L3 results had no kernel in the spec; the builder wrote them. | rule: acceptance checklist; open for the spec |
| T01.07 | "The number of solutions multiplies" needs the prime-power caveat (four square roots of 1 modulo 8). | open |
| T01.07 | Euler's function is needed (P4) before the beat that derives its formula. | open: builder defined it early, derived the formula later |
| T04.04 | P2 (prove uniqueness, continuity, chain rule) sits after the text already needs uniqueness; P7(a) repeats what beat 5 derives; beat 2 has no problem of its own. | open: problem placement to be revised in the spec |
| T04.04 | Parametric differentiation in beat 3 needs "positive derivative implies monotone" from beat 5. | open |
| T04.04 | "Inverse function in one variable" needs continuity of the inverse, which is not in the reader's state. | open |
| T04.04 | The spec's kernel for Rolle's theorem does not fit in 25 words as given. | open |
