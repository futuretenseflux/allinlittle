# Brief for coverage tracers

A plan called "A compressed path through all of AI" claims to cover the field. You are auditing that claim. You have an inventory of what there is to know, compiled independently from textbooks and venue subject areas, and the plan's unit specs. For every inventory item, find where the plan teaches it, or say that it does not. Be strict: the useful output is an honest list of gaps.

Read:
1. /home/claude/ai-path/03-path.md — the trunk (45 units) and the list of 16 Ascents.
2. /home/claude/ai-path/data/must_teach.md — for every trunk unit, its Must-teach list with depths (derive, build, use, meet) and its exercises; and for every Ascent, its scope and bridge units. This is the evidence you trace against. If you need more detail on a unit, open its spec in /home/claude/ai-path/04-units/ or the Ascent file in /home/claude/ai-path/05-ascents/.
3. Your inventory file (named in your task): columns item_id, area, subarea, item, kind, weight (3 = every AI researcher knows it; 2 = commonly known; 1 = specialist), sources.

For every row decide one status:
- trunk — the item is in a trunk unit's Must-teach list, or is plainly a necessary part of something that is (for example "matrix multiplication" is part of "matrix–matrix products"). `where` = the unit id; if it is taught in one unit and deepened in another, list up to three separated by semicolons, the main one first. `depth` = the deepest depth at which it is taught (derive, build, use or meet). A general thematic connection is not enough: if you cannot point to the Must-teach item, it is not trunk.
- ascent — not in the trunk at any depth, but inside the scope, bridge units or ladder of an Ascent. `where` = the Ascent id(s). `depth` empty.
- gap — weight 2 or 3, not in the trunk, and in your judgment a reader who lacked it would fall short of "the broad working knowledge of a typical AI researcher". Also use gap for a weight-3 item that is only in an Ascent. `where` = the unit where it would most naturally be added. `note` = one line on why it matters.
- excluded — not in the trunk, not in an Ascent, and reasonably left out. `note` is required and starts with one of: "superseded:" (replaced by something the plan teaches, and not needed to understand its successor), "variant:" (a variation of a taught idea the reader could now pick up from a paragraph; name the taught idea and unit), "specialist:" (weight 1, matters only inside a narrow subfield), "practice:" (engineering or professional practice outside the plan's finish line), "outside:" (belongs to a neighbouring field). A weight-3 item may never be excluded; use gap.

Output CSV with header: item_id,status,where,depth,note — one row per inventory row, same order, to the output path given in your task. Validate with Python's csv module that the row count matches the inventory and every status is one of the four. Decide each row yourself; do not write a program that assigns statuses by keyword.

Return to the caller only: the output path, counts by status, and the list of gap items (id and name).
