# Tagging task (experiment E1)

You are one of three independent raters. Do not look for or read other raters' output files.

## Background
A curriculum through mathematics is built on 24 named "moves" (recurring constructions and proof
patterns) and 14 "Rosetta stones" (dictionaries between analogous theories). The claim under
test: most of what examinations require is not a new idea each time, but a known move applied
to objects the learner already has, or a known theory read through a dictionary. Your ratings
test whether that classification can be made reproducibly.

## Read (in one or two shell commands; do not re-read)
- `01-strategy/moves.md` (the 24 moves)
- `01-strategy/rosetta.md` (the 14 stones)
- `03-path/trunk-skeleton.md` (the order in which the path teaches everything)
- `06-quality/experiments/e1-tagging-sample.tsv` (238 concept items sampled from qualifying-exam syllabi)

## For each item, judge the single main idea a learner must absorb to know it
(for a definition or construction: the construction; for a theorem: the key idea of its proof).
Place the item at the point of the path where the skeleton teaches it. Then answer:

- `MOVE`: that main idea is one of the 24 moves applied to things the learner already has at
  that point. Name the move. If two moves share the work, name the main one, and the second in
  the next column.
- `TRANSFER`: the item is the image of an earlier item under one of the 14 Rosetta stones.
  Name the stone (R1 ... R14).
- `NEW`: neither. It needs an idea that no move or stone supplies. (The first-ever instance of
  a move, where the path introduces that move, is also `NEW`.)

Be honest and strict. Do not stretch a move to fit. If you hesitate between MOVE and NEW, ask:
would a learner who knows the move's recipe and the earlier material be able to *predict* this
item? If yes, MOVE; if no, NEW.

## Output
Write a TSV file at the path given in your task, header: `id	type	main	second	confidence`
- `type` is MOVE, TRANSFER or NEW
- `main` is a move name (upper case, exactly as in moves.md), or a stone id, or `-` for NEW
- `second` is a move name or `-`
- `confidence` is 3 (sure), 2 (fairly sure) or 1 (a guess)
One row per item, in the order of the sample file. Check that you have exactly 238 rows.

Return a summary of at most 60 words: the counts of each type, and the three items you found
hardest to classify.
