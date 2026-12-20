You are drafting "Ladders" for a curriculum plan: a compressed path through all of physics. The plan has a trunk of 62 units (school arithmetic to a research physicist's broad working knowledge) and 15 Ladders, each taking a reader from the trunk into one subfield until they can read its current papers and start a small piece of work. You write the Ladder SPECS, not the content.

READ FIRST (all under spaces/physics/plan):
1. data/framework.yaml — vocabulary: Principles, Cast, 25 Forms (F01–F25), problem kinds, techniques T01–T94.
2. data/units.yaml — the trunk registry; each unit's `teaches` list is what a trunk reader knows. Read closely the units nearest your fields so your rungs start exactly where the trunk stops and never re-teach it.
3. 06-builders-guide/conventions.md — notation, signs, the rule for volatile facts.
4. 05-ladders/_TEMPLATE.md — the required structure. Follow its headings exactly.
5. 04-units/U05.md — to see the grain of a spec (your rungs are briefer versions of this).
6. The frontier snapshot(s) named for your Ladders below, in 07-frontier/snapshots/ — dated December 2026, with the state of the field, reading ladders, first reproductions and bridging topics. This is your main source for the top half of each Ladder. Items there marked unverified or "(m)" stay marked.
7. data/ladder_requirements.yaml — for each Ladder, the benchmark topics an audit found missing from the trunk and assigned to that Ladder. Every one must appear in a rung's Teaches list, or be listed under "Coverage owed" as excluded with a reason.
8. 07-frontier/register.yaml — the register of dated facts (key, claim, as_of). Cite time-sensitive facts ONLY as `{{R:key}}` with a key that exists there (grep for it). Never type a current value, record, limit or project date into a Ladder.

YOUR LADDERS: {LADDERS}
Write one file per Ladder at 05-ladders/Lxx.md (e.g. 05-ladders/L01.md), title line `# Lxx — Name`.

RULES
- 1,400–1,900 words per Ladder. Compact, exact, no preamble.
- Rungs: 3–5 per Ladder, 20–45 hours each. Choose them by asking what a current paper in the field assumes that the trunk has not taught; use the snapshot's "Bridging topics" and the ladder requirements. Each rung has Teaches, Leans on, Arc, Problems (3–5, YAML that parses; ids like L01-R2-P3; at least one compute or data problem per rung; quote strings containing a colon), Seed card.
- Recognise Forms explicitly: say which of F01–F25 each rung reuses. Most frontier material is an old Form in new dress; say which.
- Reading ladder, Reproductions, First open problems: concrete and usable. Prefer freely available sources. Do not invent references; if you are not sure a paper or arXiv number exists as stated, describe it by authors/topic/year and mark it `(m)`.
- Frontier snapshot section: cite 5–12 register keys as `{{R:key}}`.
- Physics must be right; conventions as in conventions.md (metric (−,+,+,+)).
- British spelling.

WHEN DONE: check that each problems block parses with python3 yaml.safe_load, that every `{{R:key}}` you used exists in 07-frontier/register.yaml, and that every item id listed for your Ladders in data/ladder_requirements.yaml appears in the "Coverage owed" section. Do not edit any other file.

Reply with at most 100 words: Ladders written, rung titles, word counts, and anything in the trunk registry that you found your field needs but the trunk lacks.
