---
id: U00                      # P0 or U01..U44
title: Short title
book: I                      # 0, I..VII
hours: 8                     # median total for a reader at the stated prerequisites: reading + exercises
core: durable                # durable = no dated claims | mixed = durable body with frontier slots | frontier = mostly dated
prereqs: [U00]               # direct prerequisites only
keys_taught: []              # Keys taught in depth here (IDs from conventions.md)
keys_recognised: []          # Keys that reappear here as recognitions
worlds: []                   # Maze, Page, Digits, Scatter
sum: false                   # true if the Sum scene appears
maths_introduced: []         # mathematics first met here, in plain words
introduces: []               # terms and symbols first defined here (the ledger)
bench_adds: []               # modules or functions added to bench/
seeds_planted: []            # slugs
seeds_harvested: []          # slugs
frontier_cards: []           # card ids this unit draws on; empty for durable units
exercises:
  - id: U00-E1
    title: Short title
    atoms: [R4]              # from conventions.md section 6
    techniques: []           # the methods or concepts it gives hands-on experience of
    reuses: []               # earlier bench parts it builds on
    minutes: 60
    compute: cpu-laptop      # cpu-laptop | colab-free
---

## Promise
One sentence: what the reader can do after this unit that they could not do before.

## Reader on entry
What the reader already knows and has built, in plain words, complete enough that a builder who has seen no other spec can write for them. End with one line: what they do not yet know that this unit will need to supply.

## Story
The narrative arc as numbered beats (five to ten). Beat 1 is the opening question, which must arise from something the reader already has. Each later beat states what happens and what the reader comes to see. The last beat hands off to the next unit.

## Must teach
Numbered list. Each item: the content, then its depth in bold (**derive**, **build**, **use**, **meet**). Anything not on this list is not in the unit.

## Recognitions
For each Key in `keys_recognised`: where the reader met it, and the scene in which they recognise it here.

## Exercises
One short paragraph per exercise in the front matter: the task, the prediction the reader writes first, what to observe, and the done-when test. For anything scaled down, say what the full-size version is and what lesson survives.

## Pictures and instruments
Diagrams, interactive simulations and runnable artefacts, each with what it must let the reader see. Include the fixed picture of every Key taught here.

## Cards
The method cards this unit adds to the Atlas: one line each for Given, Shape, Goal, Finder, Evidence, Moved.

## Traps
Misconceptions the builder must head off, each in one line.

## Exit check
Three to five questions or tasks. A reader who can do them cold may skip the unit.

## Unlocks and removal test
What later units need from this one, and exactly what would be lost if it were cut or merged into a neighbour.

## Frontier slots
For `mixed` and `frontier` units only: which statements must be filled from frontier cards at build time, and from which card. Durable units write "None".
