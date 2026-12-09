# How to write a page of a book

Each space (mathematics, later physics, AI) has its own book, written from its own plan. Paths below are given for mathematics; for another space, read `spaces/<space>/` instead. The plan for every chapter is a spec in `spaces/mathematics/plan/04-units/trunk/`. This file says how a spec becomes pages. `spaces/mathematics/content/T01.01/01-eggs.md` is the model page: read it before writing anything.

## What the reader asked for

A book that feels like a novel: lucid, continuous, alive. And **very dense**: the whole of mathematics has to fit, so no sentence may be spent on saying what will be said, what was said, or that something is interesting. Dense does not mean terse. Every step is shown; every idea is met first as a concrete thing; but each sentence carries something new. Aim for 350 to 550 words of narrative on a page and 8 to 11 pages in a chapter (3,500 to 4,500 words). This overrides the longer lengths in the plan's own guide.

## The page

- A page is one scene: one question raised, worked, and left changed. Give it a short concrete title (*The closed bag*, not *Introduction to variables*).
- **End a page on a problem whenever you can, and open the next page by using its result.** Turning the page is the moment the reader is meant to have tried. Never put the answer to a problem on the same page as the problem, outside its `:::solution`.
- The reader who failed a problem must not be stranded: the next page states the result and proves it in passing.
- The last page of a chapter ends on the spec's cliffhanger, then the `:::ledger`.

## The voice

1. One line of thought. Each paragraph follows from the last. No bullet lists in narrative.
2. Question before answer; concrete before general; words before symbols. Use only terms the reader has met (spec: "Reader arrives knowing").
3. Present tense, "you" and "we". American spelling. Short sentences for the facts that matter, longer ones for the reasoning. Sentences carry people, objects and actions: pebbles, trays, a bag that is closed.
4. Show how a proof could be found, including the attempt that fails, when the failure teaches. Announce each important proof with its idea in one sentence (`:::line`, opening "In one line:"), at most 25 words. Not after every proof.
5. Say when something is assumed or put off, and to which chapter (name it by title, never by code such as T01.08, L2, "beat", "kernel", "spec").
6. Moves are named in small capitals: `{sc: double-count}`. The first time, with a `:::move` card.
7. **Never write:** clearly, obviously, trivially, simply, just, easy to see, of course, "let's", "imagine" as an opener, "welcome", "dive in", "journey", "powerful", "beautiful", "fascinating", exclamation marks, em dashes, rhetorical "It's not X, it's Y" contrasts, strings of three for rhythm, a quotable moral at the end of each paragraph, "Notice that" / "Note that" as a tic, sentences that praise the mathematics. A paragraph may end on a plain fact.
8. Humor is allowed when dry and brief. History only when it explains why an idea was needed, and only if you are certain it is true.
9. Multiplication is an array or a scaling, never "repeated addition". A fraction is the solution of an equation, never a slice of pie. The equals sign says two names name one thing. Other fixed forms: `spaces/mathematics/plan/05-builders-guide/conventions.md` sections 3 and 4.

## Syntax (markdown plus `:::` blocks, closed by a line `:::`; blocks nest)

File: `spaces/<space>/content/<unit>/NN-slug.md`, with front matter `title:`. Order is by file name. Page 1 shows the chapter's title by itself and gets a drop initial, so its first paragraph must open on a plain word, not math.

    $inline$   $$display$$   \red{..} \blue{..} \gold{..} inside math
    {red: words}  {blue: words}  {gold: words}   words colored to match a part of a figure
    {term: new word}     the place where a term is defined (italic)
    {sc: double-count}   small capitals
    :circle: :square: :triangle:   red circle, blue square, gold triangle: blanks that stand for any whole number (Chapter 1's substitute for letters)
    ---                  a fleuron: a change of scene within a page (rare)

    :::try P3 answer="12" ask="How many cows?"      a problem. answer= is optional, only when there is one short checkable answer
    **Before you turn the page.** Statement...       (numbers, or an expression such as (x+3)(x+4); alternatives split by " | "; "3; 5" for a pair in any order)
    :::hint
    a nudge
    :::
    :::hint
    the key idea
    :::
    :::hint
    the first step, carried out
    :::
    :::solution
    complete, and using only what the reader knows
    :::
    :::taught
    one sentence
    :::
    :::

    :::line  ... :::                      In one line: the idea of a proof
    :::law "the swap law" ... :::         centered display of a law
    :::theorem "Name" ... :::   :::proof ... :::
    :::move "double-count" ... :::        the card: italic slogan, then when to reach for it. Two or three sentences
    :::aside ... :::                      margin note. Put it BEFORE the paragraph it belongs to. At most one a page, only if it carries mathematics
    :::gate ... :::answers ... ::: :::    first page of a chapter only, at the top
    :::ledger ... :::                     last page: ### headings and short paragraphs
    :::python / :::lean                   a fenced code block inside. Editable and runs. Lean is real Lean 4 (add `import Mathlib` as first line to use `ring`, `norm_num`, `omega` is always there)
    :::widget NAME key=value ... :::      interactive; the body is the caption
    :::figure  with a ```fig block, then the caption

Vary the lead-in of problems (**Before you turn the page.** / **Try it now.** / **Find the crime.** / ...), always in bold at the start of the statement; it is set in small capitals.

## Figures

A ` ```fig ` block is JavaScript run at build time, returning `svg(width, height, ...parts)`. Helpers are in `engine/src/draw.mjs` (dots, grid, rect, line, path, poly, circle, text, brace, cubes, g). Keep width at most 560 and leave little empty margin: the viewBox is the figure's size. Colors follow Byrne's 1847 Euclid: flat `red`, `blue`, `gold`, `ink`, `ghost` (outline), strokes `s-ink` etc. **Color means something**: a red part of the figure is the red phrase in the text. Never decorate. Text on a filled shape takes `{cls:'on'}` on red or blue, plain ink on gold. Captions: one sentence or none.

## Widgets

`spaces/<space>/widgets/NAME.js` (or `engine/widgets/NAME.js` if every space can use it) exports `default (stage, props, kit)`. See `spaces/mathematics/widgets/array.js` for the pattern and `engine/src/kit.js` for the tools. House style: an SVG `board` redrawn by one `paint()` function from a few state variables; **controls live in a sentence** built with `say(...)`, with draggable numbers `scrub({...})` and pressable `word(...)`s. No buttons with boxes, no sliders, no panels, no hard-coded colors (use the classes above), no libraries. Must work by touch and keyboard, and in night mode. Ask the reader to predict something before they play. Use a widget only where dragging shows what a still figure cannot.

Scales: `:::widget drill set=T01.02`, with generators in `spaces/mathematics/widgets/drills/T01.02.js` (default export: an array of functions returning `{ q: 'TeX', a: 'answer' }`, plus `show` if the answer needs nicer printing).

## Checking

    node build.mjs                                        must print no ERROR for your files
    ONLY=wide,phone node check.mjs <dir> T01.02-03.html   screenshots and errors; look at every page that has a figure or widget
