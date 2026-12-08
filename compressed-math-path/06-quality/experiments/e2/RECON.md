# Reconstruction task

You are given one input file with 23 items. Each item has a TEXT about one mathematical result
or method (and, in some versions of the file, a card describing a general pattern of
reasoning that the text may cite by name).

For each item, write out the FULL statement and the FULL argument (or the full method, for a
computational item), step by step, as you would to convince a careful examiner. Use the TEXT
(and the card, if one is given) as your guide.

Honesty rule, which matters more than anything else: you probably know some of this
mathematics already. Whenever you write a step that is NOT given or clearly indicated by the
TEXT (or the card), and that is more than routine algebra or a standard definition, mark it
at the start with `[OUTSIDE]`. If the TEXT uses a name or instruction you could not act on
from the input alone, write `[UNCLEAR: ...]`. Do not look at any other file.

Output: one file, with a section `## <id>` per item containing your reconstruction, then a
last line `OUTSIDE STEPS: n` and `UNCLEAR: n` for that item. Keep each reconstruction under
350 words. Return a summary of at most 30 words.
