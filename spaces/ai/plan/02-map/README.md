# The map of AI

Plan dated 9 December 2026.

`map.csv` is an explicit inventory of what there is to know in AI, with every item traced to where the plan teaches it or marked as left out with the reason. It is the evidence for the coverage claim, and the list to challenge.

## How it was made

The map had to be independent of the plan, or coverage would be circular. So it was built in two separate steps by different helpers who could not see each other's work.

**1. Inventory.** Three models compiled items from the tables of contents of standard textbooks and from the subject-area lists of the main venues, without seeing the plan. Sources by code: AIMA, MML, BV, MACKAY, CLRS, PGM, PEARL, CS2023, AAAI, IJCAI (foundations and classical AI); PRML, BISHOP24, PML1, PML2, ESL, UML, GBC, UDL, D2L, GDL, NEURIPS, ICML, ICLR (statistical and deep learning); SB, SLP3, SZELISKI, HUYEN, FAIRML, course syllabi CS224N, CS231N, CS234, CS336, CS285, ACL and recent surveys (everything else). Each item has a kind (math, concept, method, technique, problem, skill) and a weight:

- **3** — every AI researcher is expected to know it
- **2** — commonly known across subfields
- **1** — specialist

The result is 1,029 items: 216 of weight 3, 450 of weight 2, 363 of weight 1. The raw files are in `evidence/map_raw/`.

**2. Trace.** Three other models were given the inventory and the plan's Must-teach lists and told to be strict: an item counts as taught only if they could point to the Must-teach entry that carries it. They assigned each item one of four statuses: in the trunk (with unit and depth), in an Ascent, a gap, or reasonably excluded (with a reason from a fixed list).

**3. Resolution.** The tracers reported 18 gaps. Each was resolved by adding a Must-teach item to a named unit; none was resolved by relabelling. They are listed in `gaps-found.csv` and below.

## Columns of `map.csv`

`item_id, area, subarea, item, kind, weight, sources` come from the inventory. Then:

- `status` — `trunk`, `ascent` or `excluded`
- `where` — unit ids (main one first) or Ascent ids
- `depth` — for trunk items, the deepest of derive, build, use, meet
- `note` — required for exclusions; for trunk items, anything the tracer found only partly covered

Exclusion reasons begin with one of: `superseded:` (replaced by something the plan teaches and not needed to understand it), `variant:` (a variation of a taught idea that the reader can now pick up from a paragraph; the note names the idea and unit), `specialist:` (weight 1 and narrow), `practice:` (engineering or professional practice outside the finish line), `outside:` (a neighbouring field).

## Coverage

From `scripts/check.py`; the live numbers are in `08-quality/check-report.md`.

| Weight | Items | Trunk at derive, build or use | Trunk at meet | Ascent only | Excluded |
|---|---|---|---|---|---|
| 3 | 216 | 211 (98%) | 5 (2%) | 0 | 0 |
| 2 | 450 | 307 (68%) | 27 (6%) | 36 (8%) | 80 (18%) |
| 1 | 363 | 73 (20%) | 21 (6%) | 100 (28%) | 169 (47%) |
| All | 1,029 | 591 (57%) | 53 (5%) | 136 (13%) | 249 (24%) |

Every weight-3 item is in the trunk, and the check fails if one is ever moved out. Three quarters of weight-2 items are in the trunk and a further 8% are in Ascents. Nearly half of the specialist items are excluded, which is the intended place to save time.

The 249 exclusions by reason: specialist 102, variant 77, outside 25, practice 23, superseded 22.

## The gaps the trace found

| Item | Weight | Added to | Depth |
|---|---|---|---|
| Linear independence, basis and dimension | 3 | U05 | use |
| Rank, image and null space | 3 | U05 | use |
| Mutual information | 3 | U08 | use |
| Lasso and sparsity from an absolute-value penalty | 3 | U09 | use |
| Four approaches to AI | 3 | U13 | meet |
| Turing test | 3 | U13 | meet |
| Importance sampling | 2 | U14 | use |
| D-separation | 3 | U14 | use |
| Kalman filters | 2 | U14 | meet |
| Rational agents and performance measures | 3 | U14 | meet |
| AdaBoost | 3 | U16 | meet |
| Perceptron algorithm | 2 | U20 | meet |
| Version control and experiment management | 2 | U21 | use |
| Task environments and their properties | 3 | U32 | meet |
| State-space models and linear attention | 2 | U38 | meet |
| SHAP and LIME | 2 | U42 | meet |
| Artificial general intelligence and the singularity | 2 | U43 | meet |
| Literature search and survey reading | 3 | U44 | use |

Weights in this table are from `map.csv`. U14 took four additions and its estimate was raised from nine to ten hours. The other additions are at *meet* or are a short part of an existing scene, and their units' hours were left unchanged; that is a small unpriced cost, noted in `08-quality/weaknesses.md`.

Two of the gaps say something about the plan's framing. The rational-agent description of AI and the classification of task environments are the organising scheme of the standard classical textbook; this plan organises by the Five Questions instead and had left the older scheme out altogether. A reader should at least recognise it, so it is now met in U14 and U32.

## Unit removal test

For each unit the check counts the weight-2 and weight-3 items it carries and how many of those no other unit carries. A unit that is the sole carrier of nothing loses no coverage if cut.

- **Flagged: U02** (*A machine with one knob*, 6 hours) carries three items and is the sole carrier of none. **P0** carries no map items at all.
- **Decision: both kept.** They are scaffolding, not coverage. P0 is where the Five Questions are first asked of two contrasting machines. U02 is where a reader who starts from arithmetic first meets an error measured over data and a curve of error against a knob, which U03 turns into a derivative. Readers entering at gate B or later are expected to pass U02's exit check and skip it, so cutting it would save time only for the readers who need it.
- **Lowest coverage per hour** after those: U03 (0.1 unique items per hour), U01, U04 and U06 (0.2), U27 (0.4), U28, U35 and U42 (0.5). The Book I units are low because the map counts items and these units teach a few hard ones. U27, U28, U35 and U42 are the first places to look if the trunk must be shortened.

The full table is in the check report.

## What the map does not show

- **It is only as good as its sources.** Textbooks lag the field. Areas where the sources are thin (agents, interpretability, safety) rest on recent surveys and are less settled than the rest.
- **Weights are one model's judgment** per area, guided by how many sources list an item. They were not cross-checked.
- **"Trunk" hides partial coverage.** 148 trunk rows carry a note saying which part of the item the tracer could not find (for example forward-mode differentiation, consistent heuristics, backward chaining). These are not gaps by the rule used, and a stricter audit would start with them: filter `map.csv` for trunk rows with a non-empty note.
- **Tracing was done by models reading specs,** not by checking built content. It shows the plan intends to teach an item, at a depth; whether a built unit succeeds is what the readability and expert reads are for.
