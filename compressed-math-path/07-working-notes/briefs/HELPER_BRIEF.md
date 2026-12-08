# Project brief for helper agents

## What we are making
A PLAN (not the content) for a compressed, novel-like path through all of mathematics:

- **Trunk**: from school arithmetic to the broad working knowledge of a research mathematician
  across all core fields (roughly: able to pass PhD qualifying exams in them). About 125 units.
- **Ladders**: from the trunk into research-frontier depth in any chosen field.
- Other models (Claude Opus / Sonnet) will later BUILD the content unit by unit from our specs.
  So every unit spec must be self-contained and exact.

Project root: `/home/claude/compressed-math-path/`

## Competency levels (used everywhere)
- **L3 Reconstruct**: can prove or derive it, and solve qualifying-exam problems that use it.
- **L2 Use**: can apply it in standard problems and knows the proof idea.
- **L1 Recognize**: can state it, say why it matters, and recognize when it is relevant.

## Rules for every helper
1. Write your results to the files named in your task. Return to the orchestrator ONLY a short
   summary (120 words or fewer): what you wrote, counts, and anything surprising or blocked.
2. Be exact and honest. If you could not reach a source, say so in your output file. Never invent
   a URL, citation, statistic or quotation. Anything written from memory rather than from a
   source you actually fetched must be marked `[from memory]`.
3. Do not reproduce copyrighted exam problems or textbook passages. Describe them
   (topic, technique needed) in your own words instead.
4. Plain UTF-8 text. Mathematics in light LaTeX (`$...$`) or plain words.
   TSV files: tab-separated, one header row, no tabs or newlines inside a field.
5. Stay inside the project root. Do not modify files you were not asked to modify.
6. Do not spawn further agents. Do the work yourself.
7. Prefer sufficiency over volume: say everything necessary and nothing more.
