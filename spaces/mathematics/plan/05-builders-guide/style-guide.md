# Style guide: how the built content should read

The brief is that it should read like a classic novel: continuous, alive, and fully
understandable to someone meeting each idea for the first time. Not notes, not an index of
keywords, not revision for an examination. This page turns that into rules a builder can follow
and a reviewer can check, then shows the voice in a sample.

## The form

- **Books, chapters, scenes.** The twelve Books are the parts of the novel, each driven by one
  question. A unit is a chapter of 6,000 to 9,000 words. A beat in the spec is a scene.
- **Characters.** The cast (`01-strategy/cast.md`) are the characters. When one returns, say in
  a phrase what the reader already knows of it, then show what is new.
- **Plot.** Each chapter opens on the spec's Hook, turns on its Turn, and ends on its
  Cliffhanger. The reader should always know what question they are in the middle of.

## The twelve rules

1. **One line of thought.** Each paragraph follows from the one before. No bullet points in the
   narrative. The only lists are the short ledger at the end of the unit and steps of an algorithm.
2. **Question before answer.** A definition appears only after the reader has felt the need for
   it. A theorem appears only after the reader could have guessed it.
3. **Concrete first, and never false.** Begin with one familiar case. Then give the definition
   in the lasting form (`conventions.md`, section 4). Do not teach a simplified version that
   will later be withdrawn.
4. **Words before symbols.** Introduce every symbol in a sentence before using it. Use only the
   notation in `conventions.md`, section 3. A formula is part of a sentence and is punctuated.
5. **The reader works inside the story.** Place each problem at the point the spec marks, as an
   invitation ("Before reading on, ..."). Continue as though the reader has tried: use what
   they found. Never gather problems at the end.
6. **Proofs grow from kernels.** State the kernel as a plan. Carry out the steps. Restate the
   kernel. Narrate how the proof could have been found, including an attempt that fails when
   that teaches something. "Kernel" is the plan's word, not the reader's: in the text call it *the idea in one line* and
   set it off as a sentence beginning "In one line:". Never print the label "Kernel:"; from
   Book 3 on, the kernel of a linear map owns that word. Vary how the one-line idea is
   restated after a proof so that it does not read as a refrain.
7. **Forbidden words.** Clearly, obviously, trivially, "it is easy to see", "the reader will
   recall" for something not taught, "simply", "just". If a step is easy, show it; it costs
   one line.
8. **Moves by name.** Write the move in small capitals, recall its recipe in one sentence, and
   spend the words on what is new. At a move's second appearance, compare the two cases.
9. **History and anecdote must carry mathematics.** A person or a date gets a sentence when it
   explains why an idea was needed. Decorative stories reduce learning
   (`evidence/learning-science.md`, section 7) and are cut.
10. **Say what is true about difficulty.** Mark what is being assumed, what is deferred and to
    which unit, and where most readers struggle. Mark (L2) and (L1) passages as such, so the
    reader knows what not to labor over.
11. **Plain, varied prose.** Short sentences for the facts that matter. No exclamation marks,
    no hype, no rhetorical flourishes. Address the reader as "you"; use "we" for work done
    together. Present tense. American spelling.
12. **Figures and instruments earn their place.** Use one only where it shows what words
    cannot. Refer to it in the text, and ask the reader to predict before they look or play.

## End matter of every unit

A ledger of at most one page: the terms and notation introduced; each L3 theorem with its
kernel; the moves met or used; one sentence pointing to the next unit. Then, separately:
hints (three per problem, each revealing more), full solutions, and one sentence per problem
on what it taught.

## Sample passage

The opening of T01.07, *Clock arithmetic*. About 520 words. Note what it does: a scene before
any definition; a problem placed inside the story and then used; a move recalled by name with
its earlier instance; no symbol unexplained; nothing called obvious.

> It is nine o'clock. A parcel will arrive in a hundred hours. At what time of day should you
> be at the door?
>
> You could count forward a hundred hours on your fingers, but nobody does. You notice instead
> that every twelve hours the clock comes back to where it was, so twelve hours might as well
> be none. A hundred hours is eight full turns of the clock and four hours more; the eight
> turns change nothing; nine and four make thirteen, which the clock calls one. Be at the door
> at one o'clock.
>
> Look at what you did. You were asked about the number 109 and you answered a question about
> the number 1. You threw away almost everything about the number, kept only what was left
> after removing twelves, and the answer was still right. This chapter is about that act of
> throwing away. It turns out to be one of the most productive things one can do with a whole
> number, and by the end of the chapter it will be guarding secrets.
>
> Here is a second question of the same kind, with nothing to do with clocks. What is the last
> digit of $7^{2026}$? The number itself has more than seventeen hundred digits. No one will
> ever write it down for you. And yet its last digit can be found on the back of an envelope.
>
> **Before reading on, try this.** Write down the last digits of $7^1, 7^2, 7^3$ and so on up
> to $7^8$. You do not need the powers themselves, only their last digits. (How do you get the
> last digit of $7^3$ from the last digit of $7^2$? Decide, and then ask yourself why you are
> allowed to.) What do you see, and what is the last digit of $7^{2026}$?
>
> You will have found 7, 9, 3, 1, and then 7, 9, 3, 1 again. The pattern has length four;
> 2026 leaves remainder 2 when divided by 4; so the last digit is the second in the pattern,
> which is 9.
>
> But the question in the brackets matters more than the answer. To find the last digit of
> $7^3$ you multiplied 9 by 7, not 49 by 7. You replaced 49 by its last digit before
> multiplying, and trusted that the last digit of the product would not notice. That trust
> needs a reason. The clock needed the same reason: we replaced 100 by 4 before adding. In
> both cases we did arithmetic with remainders in place of numbers, and assumed the remainders
> would not betray us.
>
> We have met this situation before. In the chapter on fractions, $\tfrac12$ and $\tfrac36$
> were declared to be the same number, and then we had to check that adding them gave the same
> answer whichever name we used. That was the move we called GLUE: declare some things equal,
> then check that every operation respects the declaration. We are about to GLUE again. This
> time the things declared equal are whole numbers that differ by a multiple of twelve, or of
> ten, or of any number we choose, and the check will take three lines.
>
> First the declaration needs a name.

## How a reviewer checks style

Take any 500 consecutive words of a built unit and ask: is there a question in play? Is every
symbol and term either defined earlier in the unit or listed in the reader's state? Is any
forbidden word present? Could a paragraph be deleted without loss? Is there a bullet list where
prose should be? A unit fails review if two of these fail in the sample.
