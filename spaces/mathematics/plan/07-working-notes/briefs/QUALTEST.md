# Held-out test: real qualifying-examination problems against the trunk

The plan's map was compiled from examination SYLLABI. This test uses actual past examination
PROBLEMS, which the plan's designers did not consult, to check the finish line: could a reader
of the trunk attempt them? Follow the two steps in order. Do not read any unit spec before
Step 1 is finished and saved: the sample must not be influenced by what the plan covers.

Work economically: few shell commands; do not re-read files.

## Step 1. Sample (web only)
For each of your areas, find past PhD qualifying or preliminary examinations that departments
publish, from at least three universities, dated 2012 or later where possible. Use WebSearch
and WebFetch (many are PDFs; try the HTML index pages and direct PDF links). Record every URL.
Sampling rule, fixed in advance: from each examination paper take the problems numbered
1, 3 and 5 (if the numbering differs, take the first, the middle and the last). Collect 30
problems per area, from as many different papers as needed. Do not pick problems for any
other reason.
For each problem record, in your own words and without copying the text: a paraphrase of at
most 25 words, and the concepts and techniques a solution needs.
If you cannot fetch enough real papers, say so plainly, record how many problems are from
fetched papers, and fill the rest with problems you recall from such examinations, each marked
[from memory]. Do not invent sources.
Save Step 1 now: `06-quality/qual-test/<AREA>-sample.tsv` with header
source, year, paper, problem_no, paraphrase, needs, origin   (origin = fetched or memory).

## Step 2. Judge (now read the plan)
Run `python3 tools/ledger.py compendia` once, then read the Book compendia relevant to your
area in `04-units/compendia/` (the task tells you which Books). For each sampled problem decide:
- `covered`: every concept and technique in "needs" is taught in the trunk at L2 or L3, and
  the main technique at L3. Name the unit(s).
- `partial`: most of it is taught, but one needed ingredient is taught only at L1, or only
  stated, or not at all. Name what is missing.
- `not covered`: the central idea is not taught in the trunk. Name it, and say whether a
  ladder rung teaches it (grep the rung titles: grep -h -E "^(id|title):" 04-units/rungs/*.md).
Be strict. "Covered" means a reader who did the units' problems would know how to start and
has every tool; it does not mean they would certainly finish in examination time.

## Output
`06-quality/qual-test/<AREA>.tsv` with header:
source, year, paper, problem_no, paraphrase, needs, origin, verdict, units, missing
and `06-quality/qual-test/<AREA>-notes.md`: the URLs used; how many problems were fetched and
how many from memory; counts by verdict; the three most important things the trunk lacks.
Return a summary of at most 80 words: fetched/memory counts and verdict counts per area.
