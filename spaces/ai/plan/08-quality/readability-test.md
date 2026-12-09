# The readability test

Every built unit must pass this before a reader sees it. It tests one claim: that a reader at the unit's stated prerequisite level, and no higher, can follow the unit from start to finish.

## Why a model can stand in for a novice, and where it can't

A language model already knows the subject, so it cannot be surprised the way a newcomer is. What it can do reliably is **audit against a list**: given the complete list of what the reader has been taught, it can read a chapter sentence by sentence and report every place where the text relies on something outside the list or takes a step it does not justify. That is the test. It catches undefined terms, skipped steps, forward references and unstated assumptions. It does not measure whether a real person finds the chapter clear or how long they take; only reader logs can do that.

## Protocol

**Reader model.** A fresh context of Claude Haiku or Sonnet. It is given nothing of the plan except what is listed below.

**Inputs.**
1. The unit's narrative and first exercise, as the reader will see them.
2. The ledger slice for the unit: every term and symbol the reader has been taught, with the unit that taught it.
3. A one-paragraph description of the reader ("Reader on entry" from the spec).

**Instruction to the reader model.**

> You are checking a chapter on behalf of a reader who knows exactly the terms in the attached list and nothing more of this subject. Read the chapter in order. Do not use any knowledge of your own to fill gaps.
>
> Record a **stuck point** every time:
> (a) a technical term, symbol or notation is used that is not in the list and has not been defined earlier in the chapter;
> (b) a step in an argument, derivation or piece of code does not follow from what the list and the chapter so far provide;
> (c) the chapter refers to something the reader has not seen ("as we will see", "recall that" with no source in the list);
> (d) a number, output or claim appears with no indication of where it came from;
> (e) a sentence can be read two ways and the difference matters.
>
> For each stuck point give: the sentence, the category (a–e), and what the reader would need in order to get past it.
>
> Then, using only the chapter, answer the five comprehension questions and attempt the first exercise. Show your working. If you cannot answer from the chapter alone, say so and say what was missing.

**Comprehension questions.** Written by the builder from the Must-teach list, one for each of five different items, each answerable only by someone who followed the argument (not by recall of a definition).

## Passing

| Measure | Pass |
|---|---|
| Stuck points of category (a) | none |
| Stuck points of categories (b)–(e) | none after revision; each one found must be fixed or shown to be a false alarm |
| Comprehension questions | at least four of five answered correctly from the chapter alone |
| First exercise | completed from the chapter alone |

A chapter that fails is revised and re-read by a **new** fresh context, so that the reader model has no memory of the earlier draft.

## Second reader

The expert read in the builder's guide is the complement: a fresh model with full knowledge, given the spec, hunting for errors of fact, mathematics and code. The two readers fail a chapter for opposite reasons, and a chapter needs both.

## Pilot

The protocol was run once at plan date on a chapter built from a spec by the procedure in the builder's guide. The built chapter, the reader's report and what was changed as a result are in `evidence/pilot/`, and summarised in `checks.md`.
