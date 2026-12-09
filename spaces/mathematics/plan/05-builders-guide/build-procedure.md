# Build procedure: from a unit spec to finished content

For the model that builds a unit (Claude Opus or Sonnet), and for whoever runs it. A unit is
built when the reader reaches it, never in bulk ahead of time, so that what was learned from
earlier units can correct later ones.

## Inputs

| Input | Where | Why |
|---|---|---|
| The unit spec | `04-units/trunk/` or `04-units/rungs/` | what to build |
| The build brief | printed by `python3 tools/brief.py <unit id>` | the spec plus exactly what the reader knows on arrival |
| Conventions | `05-builders-guide/conventions.md` | notation, levels, problem system |
| Style guide | `05-builders-guide/style-guide.md` | the voice |
| Strategy cards | `01-strategy/moves.md`, `cast.md`, `rosetta.md`, `keystones.md` | only the entries the spec names (the brief extracts them) |
| Reader record, if any | kept by the host application | gates passed, times taken, where this reader got stuck before |

The brief is self-contained. A builder needs nothing else and should not go looking.

## Step 1. Expand the spec into a build brief

Run `python3 tools/brief.py T05.08`. It assembles, in one document:
1. the spec;
2. the reader's state: the "Leaves the reader with" ledgers of every prerequisite unit, direct
   and indirect, nearest first;
3. where the unit sits: the unit read just before it, the units that build on it, and the next unit to point to;
4. the move cards for every move the spec mentions anywhere, and the cast sheets, Rosetta rows and keystone rows it names;
5. the instruments it names: purpose, controls, and the presets this unit asks for;
6. the acceptance checklist below.

Conventions (notation, definitions that never need unlearning) are a separate file, read once.

## Step 2. Write a scene plan (about 400 words, not shown to the reader)

One paragraph per beat: what happens, which problem sits where, the word budget, the figure or
instrument preset if any. Budget words by level: a beat at L3 gets the most, an (L1) topic
one or two paragraphs. The tag does not change the length; it changes what the words are spent
on. In a `MOVE` or `TRANSFER` beat, recall the recipe in a sentence, say what plays each role
this time, and spend the rest on what the recipe does not supply. (A test, E2 in
`06-quality/checks.md`, found such explanations no shorter than free-standing ones.)
Check the plan against the spec's Narrative arc:
Hook first, Turn near the middle, Cliffhanger last.

## Step 3. Draft

Write the unit in the voice of the style guide, in this layout:

1. **If you know this already**: the gate questions (answers in the solutions file).
2. **The narrative**, opening on the Hook. Each problem is written out in full from its
   sketch at the place its beat marks, inside the story, and the text that follows uses it.
3. **Scales**: a description of the item generator, ten sample items, and the pass mark.
4. **Ledger**: the terms, results, moves and cast of the unit as the spec's "Leaves the reader
   with" lists them, then one sentence pointing to the next unit (the brief names it).

A separate solutions file holds, for every problem, three hints (a nudge, the key idea, the
first step carried out), a full solution, and one sentence on what the problem taught; then
answers to the gate and the scales.

**When a problem asks for a result the story depends on.** Many `discover` and `forge`
problems ask the reader to find or prove a theorem that later text uses. Pose the problem
first. Directly after it, state the result plainly, and give its proof in the text, opening
with the kernel, so that a reader who did not finish is not stranded and a reader who did can
compare. The exception is a result the spec marks (L2) or (L1): state it and its level, and
leave the proof to the solutions file or to the source named.

**When the spec is silent.** If a step needs a fact that is not in the reader's state and not
in the spec, prove it in a sentence if that is possible; otherwise state it with its level.
Either way record it under Step 7. Never use a term the builder notes forbid.

Produce figures as vector graphics. Write each instrument preset as a named set of values
for the controls listed in the instrument's file (Part 4 of the brief); if a preset needs a
control the instrument does not have, record that under Step 7 and do not invent one.

## Step 4. Self-check against the acceptance checklist

- [ ] Every beat of the spec is present, in order.
- [ ] Every problem of the spec is present at its marked place, and the text after it uses its result where the spec says so.
- [ ] Every term and symbol is defined in this unit or appears in the reader's state.
- [ ] Notation matches the conventions.
- [ ] Every L3 theorem has its kernel (shown to the reader as "In one line: ...") stated before and after its proof; at most 25 words. Where the spec gives no kernel for an L3 result, the builder writes one and records it.
- [ ] No stretch of narrative longer than about 900 words passes without a problem or a question put to the reader.
- [ ] Each move used is named, with its recipe recalled in one sentence.
- [ ] No forbidden word; no bullet list in the narrative.
- [ ] Every statement given without proof is marked with its level.
- [ ] Every problem has been solved by the builder; the solution uses only this unit and the reader's state.
- [ ] Length within 6,000 to 9,000 words of narrative (rungs: 8,000 to 14,000).

## Step 5. Cold-reader test (a fresh model, no memory of the build)

Give a fresh model the reader's state and the unit, with this instruction: *"You know exactly
what is in the state document and nothing more. Read the unit from the start. Stop and log
every place where you would be stuck: a term or symbol not explained, a step you cannot
follow, a claim not justified, a jump in difficulty, a problem you cannot begin. Quote the
sentence. Then attempt every problem using only the unit and the state, and log each one you
cannot do and why."* Use a smaller model than the builder when possible: it is a stricter
reader. Fix every logged item, or record why it is not a defect. Protocol and report format:
`06-quality/readability-test.md`.

## Step 6. Mathematical audit (a second fresh model)

A different model checks every definition, statement, proof and solution for correctness, and
the unit against its spec. It works the problems independently and compares answers.
Any disagreement is resolved by proof, not by vote.

## Step 7. Record

Append to the reader record: which problems were hard, time taken if known, anything the next
unit's builder should know. If the build showed a defect in the spec (a missing prerequisite,
a wrong hour count, a problem that does not work), write it to `06-quality/spec-issues.md`
rather than silently working around it.

## Rungs and frontier units

Rungs are built by the same steps, with one addition: the builder consults the sources named
in the rung spec and checks any statement about the current literature against a live search.
The two frontier units of each destination are built by `frontier-protocol.md`.

## When the reader arrives with prior knowledge

Offer the unit's gate. If passed, skip the unit and add its ledger to the reader's state.
Readers entering at E1, E2 or E3 first read the bridge unit (`04-units/bridges/`), which
teaches the moves, cast and conventions that the skipped Books would have taught.
