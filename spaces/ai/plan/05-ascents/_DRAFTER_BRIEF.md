# Brief for Ascent drafters

You are drafting "Ascents" for a plan called "A compressed path through all of AI". The plan has a trunk of 45 units that gives broad knowledge, and Ascents that take a reader from the trunk into one subfield, up to reading its current papers, reproducing results at small scale and starting their own work. Other models will later build each Ascent's content from your file.

Read, in this order:
1. /home/claude/ai-path/06-builders-guide/conventions.md — the Five Questions, Keys, Cast, Bench, depth levels, exercise atoms, notation. Use these names and IDs exactly.
2. /home/claude/ai-path/03-path.md — the trunk. You must know exactly what each trunk unit already teaches and at what depth, so that bridge units teach only what is missing. The section "From trunk to depth" defines the Ascent protocol.
3. /home/claude/ai-path/05-ascents/_TEMPLATE.md — the required structure.
4. The research files named in your task, under /home/claude/ai-path/evidence/research/. These are dated (9 Dec 2026) and sourced. Take ladders, open problems, reproductions, watch lists and tripwires from them.

Rules:
- Front matter must be valid YAML with exactly the template's fields. `frontier_cards` uses the card ids given in your task.
- Papers, authors, years, ids and URLs come from the research files only. Do not add a paper from memory unless it is a well-known foundational paper from before 2024 that you are certain of; never invent an id or URL. Carry over any [unverified] marks.
- Do not copy benchmark numbers into the Ascent; they live in the frontier cards. Refer to the card.
- Bridge units hold durable ideas only. Check each item against 03-path.md: if the trunk already teaches it at derive/build/use depth, it does not belong in a bridge unit; refer to the trunk unit.
- Every exercise and reproduction is `cpu-laptop` (under ten minutes on one CPU core) or `colab-free` (under an hour on a free cloud GPU), and uses the Cast's worlds where it can.
- For each ladder rung, the "what Moved" line must be stated in Five Questions terms (Given, Shape, Goal, Finder, Evidence).
- First projects must be small and real. Prefer questions answerable with small models or public data over ones that need a lab's compute.
- Plain, direct sentences. British spelling. No marketing words. Each Ascent file about 1,300–1,900 words.

Write each to /home/claude/ai-path/05-ascents/<ID>-<short-slug>.md (for example A05-reinforcement-learning.md). After writing, check the YAML parses: python3 -c "import yaml,sys; [yaml.safe_load(open(f).read().split('---')[1]) for f in sys.argv[1:]]" <files>

Return to the caller only: the files written, and at most 60 words on anything thin or uncertain.
