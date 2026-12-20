# The readability test

Every built unit must pass this before a reader sees it. It has two parts, run by two fresh model instances that have not seen the spec, the plan or each other's report.

## First read: the cold read

**Reader.** A fresh instance of a smaller model (Sonnet, or Haiku for Books 0 and I). It is given only: (1) the reader's state on arrival, copied from Part B of the unit's pack; (2) the draft text with its figures in place (or, for a figure not yet drawn, a one-sentence description where it will stand), without solutions. The unit's own "Teaches" list is not given.

**Instruction to the reader.**

> You are a careful learner who knows exactly the items in the list headed "What you know" and nothing beyond school arithmetic otherwise. You have real knowledge of physics from your training; set it aside. Read the text once, in order, as that learner. You are not judging style. Stop and report every place where that learner would be stuck. For each, give the paragraph's opening words and one of these codes:
>
> - **U (undefined):** a word, symbol or operation is used that is neither in "What you know" nor explained earlier in this text.
> - **J (jump):** a step in an argument or derivation does not follow from what came before for a reader at this level; say what is missing.
> - **W (why):** something is asserted or introduced with no reason given for wanting it.
> - **P (problem):** a problem cannot be done with what the text has provided up to that point; say what is lacking.
> - **A (ambiguous):** a sentence can be read two ways, or a symbol has changed meaning.
> - **L (long):** more than about a page passes with nothing for the reader to do, see or check.
>
> Mark each finding **blocking** (the learner could not go on, or would go on with a wrong idea) or **minor** (the learner would hesitate and recover).
>
> Then attempt each problem marked as a gate, using only the text, and show your working. Finally answer three questions in a sentence each: What question was this unit answering? What are the three things you would write on a card to remember it? What did the text promise would come later?

**Passing.** No blocking U, J or P finding remains that the builder accepts as valid (the builder may reject a finding only by pointing to the line that answers it). All three gate problems are solved correctly from the text alone. The reader's three closing answers match the spec's Purpose, Seed card and Hand-offs in substance. Minor findings, and W, A and L findings, are fixed at the builder's discretion and counted in the build log.

**Rounds.** Each round uses a fresh reader. A fresh reader always finds something, so the count of findings does not fall to zero; what must fall to zero is the count of blocking ones. Three rounds at most.

## Second read: the expert read

**Reader.** A fresh instance of the strongest available model, given only the draft with solutions.

**Instruction.** List every statement that is wrong, every derivation with an invalid step, every numerical result that does not follow from its inputs, every solution that does not answer its problem, and every place where a simplification crosses into falsehood rather than approximation. Rerun the arithmetic. Say nothing about style.

**Passing.** No error of physics or mathematics remains. The expert read is repeated, by a fresh instance, after every revision: in the pilot, revisions that cured a cold reader's findings introduced new errors.

## What this test can and cannot show

A model pretending not to know physics is an imperfect stand-in for a person who does not. The cold read reliably catches undefined terms, missing steps and unsolvable problems, because those are visible on the page. It cannot tell whether an explanation that is complete on the page will actually land with a human, how long a person will take, or whether they will remember it a month later. Those need human readers, and the plan says so in `weaknesses.md`. The mechanical half of the U check can be automated: the term ledger in the builder's brief lists every term with where it is defined, and a script or a reader can verify each claim against the text.

The record of the first runs of this test, on pilot builds made during planning, is in `08-quality/results/pilot_readability.md`.
