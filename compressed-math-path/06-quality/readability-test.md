# The readability test

A test for built content: can a reader who knows exactly the stated prerequisites, and nothing
more, get through the unit? It is run on every unit as Step 5 of the build procedure. It was
run on three pilot units for this plan; results are in `pilot/` and summarized in `checks.md`.

## Why a model can stand in for a reader, and where it cannot

A language model already knows the mathematics, so it cannot tell us whether a human would
*learn* from the text. What it can do reliably is play a strict clerk: check each sentence
against a list of what the reader is allowed to know, and flag whatever is used before it is
given. Undefined terms, skipped steps, unjustified claims and unsolvable problems are the
commonest defects of mathematical exposition, and a clerk finds them. The test therefore
measures *self-containedness*, which is necessary for readability and not sufficient.
Human pilot readers are the only test of the rest (see `weaknesses.md`).

## Protocol

**Inputs.** (1) The built unit. (2) The reader's state on arrival: Part 2 of
`python3 tools/brief.py <unit>`. Nothing else: not the spec, not the strategy files.

**Reader model.** A fresh instance with no memory of the build. Prefer a smaller model than the
builder (a stricter reader).

**Instruction to the reader model.**

> You are a careful reader. You know exactly what is in the STATE document and nothing more:
> if a term, symbol, fact or technique is not in STATE and has not yet been explained in the
> UNIT, you do not know it. Read the UNIT from the first line to the last, in order.
>
> 1. Log every place where such a reader would be stuck. Kinds: U (term or symbol used before
>    it is explained), S (step in an argument that does not follow from what precedes),
>    C (claim stated without justification and not marked as stated without proof),
>    J (jump in difficulty with no preparation), A (ambiguous or self-contradictory statement),
>    N (notation that departs from STATE). For each: quote up to 25 words, give the kind, say
>    in one sentence what is missing.
> 2. Attempt every problem using only UNIT and STATE. For each: solved, or not solved and why
>    (needs something not given; statement unclear; too large a leap).
> 3. Check each proof once more as a mathematician and log any step that is false (kind F).
> 4. Report: counts by kind; stuck points per 1,000 words; problems solved out of total; the
>    three most serious defects; and the single passage that was clearest, with a reason.
>
> Do not be polite. A unit with no stuck points is rare; if you find none, read again.

**Scope.** The gate at the head of a unit is excluded from the count: it is written for a
reader who already knows the unit, and uses its terms on purpose. The STATE given to the reader
must be the full brief, not the compact one, or facts from distant prerequisites will be
logged as unknown.

**Pass mark.** No F. No U or N. At most two stuck points per 1,000 words in total. Every
problem solved, or its failure explained by a deliberate "discover" role (a problem meant to be
out of reach until the next scene).

**After the test.** The builder fixes every logged item or records why it is not a defect, and
the test is run again by another fresh reader. A unit ships when it passes.

## Report format

```
unit: T05.08   builder: <model>   reader: <model>   words: 7,412
stuck points: U 2, S 3, C 1, J 0, A 1, N 0, F 0   (0.94 per 1,000 words)
problems: 11 of 12 solved; P1 not solved (discover role: expected)
most serious: ...
clearest passage: ...
log:
  [S] "...quoted words..."  -- what is missing
```

## Two companion checks

- **Spec sufficiency.** Before reading the unit, a third fresh model is given only the build
  brief and asked: *what would you have to guess or invent in order to build this unit?*
  Each item it lists is a defect of the spec, not of the unit, and goes to
  `06-quality/spec-issues.md`.
- **Mathematical audit.** Step 6 of the build procedure: an independent model checks every
  statement and reworks every problem.
