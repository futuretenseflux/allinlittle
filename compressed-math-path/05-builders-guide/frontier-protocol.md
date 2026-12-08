# Frontier protocol: building the last two units of a ladder

Every destination ends with two units that cannot be specified in advance, because the research
frontier moves. They are built at the time the reader arrives, by this protocol, starting from
the frontier seed in the destination file. The seed is dated; treat it as a lead, not a fact.

## F1 Frontier map (about 20 reader-hours)

**Goal.** The reader can say what the field is working on now, why, and with which tools; can
place a new paper on the map from its abstract; and has chosen a thread to follow.

**Builder procedure.**
1. *Refresh.* Search the live literature: the field's arXiv listing for the last 24 months;
   recent survey articles and ICM, Bourbaki-seminar and Current Developments talks; prize
   citations; problem lists. Check every item in the seed still stands (results get corrected,
   conjectures get proved).
2. *Select.* Choose six to ten threads. For each: the question, the state of the art, the two
   or three papers that define it, the technique that made progress possible, what is open.
3. *Verify.* Open every paper you cite. Record title, authors, year, identifier. If you could
   not open it, do not cite it. Check for retractions and corrections.
4. *Write.* A narrative of the field's last fifteen years in the trunk's voice, organized by
   question and not by paper. Tie every technique to a rung, trunk unit or move the reader owns,
   and say plainly when a technique is beyond the ladder.
5. *Problems.* Eight to twelve: reconstruct the statement of a recent theorem from its abstract
   and say what each hypothesis is for; find the simplest case of an open problem and settle it
   or see why it resists; trace a technique back to its trunk unit; compare two abstracts and
   say what the second adds.
6. *Date it.* State the date of the search prominently. The unit expires after about a year.

## F2 Apprenticeship (40 reader-hours or more)

**Goal.** The reader has read one research paper line by line, reproduced part of it, and
carried out a small investigation of their own. This is the passage from learning to doing.

**Builder procedure.**
1. *Choose the paper with the reader* from the destination file's candidates, refreshed.
   Criteria: important, short, self-contained, and with a key lemma the reader can reprove.
2. *Scaffold the reading.* Produce a reading guide: the paper's claim in one paragraph; a
   dependency list mapping every prerequisite to a rung or trunk unit, and filling any gap;
   a glossary; checkpoint questions section by section; the kernel of each proof.
3. *Reproduce.* The reader rewrites the proof of the key result in their own words, works the
   smallest nontrivial example by hand or computer, and finds where each hypothesis is used.
4. *Vary.* The reader weakens a hypothesis, changes the setting, or strengthens the conclusion,
   and finds out what happens. The builder supplies three to five such starter questions,
   chosen so that honest progress is possible, and says which are known, which are probably
   known, and which may be open. Never present a question as open without having searched.
5. *Write up.* The reader writes a short note in the style of a paper. The builder reviews it
   as a referee would: correctness first, then clarity, then novelty, stated honestly.
6. *Point outward.* Research is done among people. The unit ends with how to find a seminar,
   a mentor and collaborators in this field, and how to check novelty before claiming it.

## Limits, stated plainly

- A language model building F1 can miss recent work and can misdescribe papers. The protocol
  reduces this by forcing every citation to be opened; it does not remove it. Readers should
  confirm anything they intend to build on.
- F2 can bring a reader to the point of asking and attacking a research question. Whether the
  answer is new and worth publishing is a judgment for the field, not for the builder.
