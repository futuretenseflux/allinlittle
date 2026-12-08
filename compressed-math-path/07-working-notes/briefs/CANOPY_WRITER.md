# Instructions for canopy writers (shared rungs and destinations)

The canopy takes a reader from qualifying-exam breadth (the end of the trunk) to the research
frontier of one field. You are writing specs and destination files, not content.

## Read first
1. `07-working-notes/briefs/HELPER_BRIEF.md`
2. `05-builders-guide/conventions.md`
3. `05-builders-guide/rung-and-destination-templates.md`
4. `05-builders-guide/frontier-protocol.md`
5. `01-strategy/moves.md` and `01-strategy/cast.md`
6. `03-path/canopy-skeleton.md` in full
7. `03-path/trunk-skeleton.md`: read only the Books your field builds on (each Book starts at a
   line `# Book N.`), so you know exactly what a reader leaving the trunk does and does not know.
8. One trunk spec as a model of density and form: `04-units/trunk/T01.07-clock-arithmetic.md`.

## Work economically
Usage is limited. Read the files above in one or two shell commands (for example one `cat` of
several files), not one call per file. Do not re-read files. Write each output file in a single
call. For destinations, keep web research to about 20 calls per destination: prefer arXiv
abstract pages and recent survey or prize-citation pages, and stop when you have six to ten
verified landmarks.

## If you are writing SHARED RUNGS
- One file per rung at `04-units/rungs/<id>-<slug>.md` (for example `S05-cohomology-of-schemes.md`).
- Follow the rung template. 500 to 900 words. The skeleton fixes title, hours, prerequisites,
  users and content; expand it faithfully.
- `sources` must be real, standard references, correctly cited. Cite only books and papers you
  are sure exist; if unsure, verify by web search.
- Problems: 5 to 8, concrete and correct, in the trunk line form.
- Run `python3 tools/validate_canopy.py <ids>` and fix every error.

## If you are writing DESTINATIONS
For each assigned destination:
1. **Research the frontier.** Use WebSearch and WebFetch. Start from
   `07-working-notes/briefs/frontier_leads.md` (unverified leads from memory) and from recent surveys, ICM 2022 and
   2026 proceedings and programs, Bourbaki seminars, Current Developments in Mathematics, prize
   citations and the arXiv listing. Verify each landmark you cite by opening a source (arXiv
   abstract page, journal page or publisher page). Record the identifier. Pay special attention
   to 2023 to 2026. Mark anything you could not verify `[unverified]`, or leave it out.
2. **Design the field rungs.** Three to five rungs `R-XX-01` ... special to this destination,
   which together with the shared rungs in the skeleton's table carry a reader from the trunk to
   the point where the F1 and F2 frontier units can start. Begin from the skeleton's
   "field-rung topics"; change them if your research shows the field's on-ramp is different, and
   say why in the destination file's Honest notes. Do not duplicate shared-rung content.
3. **Write the rung specs** at `04-units/rungs/<id>-<slug>.md` by the rung template
   (`kind: field`), 500 to 900 words each.
4. **Write the destination file** at `04-units/destinations/<id>-<slug>.md` by the destination
   template, 900 to 1,500 words. The `ladder` list must be in a workable reading order, contain
   only ids that exist (shared rungs from the skeleton, your field rungs, then `F1`, `F2`),
   and respect every rung's `requires`.
5. Run `python3 tools/validate_canopy.py <ids>` on your rungs and destinations and fix every error.

## Standards
- Mathematics and attributions must be right. A wrong attribution in a frontier seed is worse
  than a missing one.
- Plain words. A mathematician from another field should understand every sentence of Scope.
- Be honest about what a 200 to 300 hour ladder cannot reach.

## Report
Write `07-working-notes/notes/canopy_<batch>.md`: (a) trunk gaps: anything your rungs need that the trunk
skeleton does not teach; (b) anything in the canopy skeleton you think is wrong; (c) frontier
claims you could not verify. Then return a summary of at most 120 words.
