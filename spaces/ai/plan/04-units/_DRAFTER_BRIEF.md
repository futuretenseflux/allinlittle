# Brief for spec drafters

You are drafting unit specs for a plan called "A compressed path through all of AI". Other models will later turn each spec into a full chapter with notebooks, seeing only that spec and the shared conventions. Your spec must therefore be self-contained and exact.

Read, in this order, before writing anything:
1. /home/claude/ai-path/06-builders-guide/conventions.md — the Five Questions, the 17 Keys, the Cast (four worlds and the Sum), the Bench, depth levels, exercise atoms, notation. Use these names and IDs exactly.
2. /home/claude/ai-path/03-path.md — the whole path. Find your units' entries: they fix each unit's hours, prerequisites, Keys, worlds, content with depths, and seeds. Read the entries of neighbouring units too, so that your "Reader on entry" is accurate and you don't teach what a neighbour teaches.
3. /home/claude/ai-path/04-units/_TEMPLATE.md — the required structure.
4. /home/claude/ai-path/04-units/U03.md and /home/claude/ai-path/04-units/U24.md — two finished specs. Match their level of detail, their plainness and their length (roughly 1,100–1,600 words each).

Rules:
- The entry in 03-path.md is a decision, not a suggestion. Keep its hours, prerequisites, Keys, worlds, seeds and content. You may add precision and may reorder within the unit. If you believe an item is wrong or impossible at that point of the path, keep it and add a line under a final heading "## Drafter's notes" saying why.
- Front matter must be valid YAML with exactly the template's fields. Lists inline in square brackets. Strings containing a colon, a hash, or starting with a special character must be quoted.
- `keys_taught` are the bold Keys in the entry; `keys_recognised` the italic ones. "(named)" and "(in depth)" Keys both go in `keys_taught`. `sum: true` when the entry mentions the Sum. `core` is `durable` for Books 0–VI and `mixed` for Book VII.
- `seeds_planted` are the slugs after → in the entry; `seeds_harvested` those after ←. The Story and Recognitions must show where each is planted or paid off.
- Three to five exercises per unit, no more. Choose the smallest set that gives hands-on experience of every item at depth **build** and practises the unit's kinds of reasoning. Every exercise: starts with a written prediction where one makes sense (atom R4), has a done-when test the reader can check alone, runs on the Cast's worlds, reuses the Bench, and is `cpu-laptop` (under ten minutes on one CPU core) unless there is no way to keep the lesson, in which case `colab-free` (under an hour on a free cloud GPU) with a sentence saying why. Exercise minutes should sum to roughly half the unit's hours.
- "Reader on entry" must be written from the path file: state concretely what they have built and what they know, and end with what they lack.
- Story beats: five to eleven. Beat 1 is a question that arises from something the reader already has. No beat may use a term that is neither listed under "Reader on entry" nor introduced in an earlier beat.
- Every method taught at any depth gets a card in the Five Questions form with a Moved line.
- Durable units contain no dated claims: no model names, no "current best", no benchmark numbers.
- Write in plain, direct sentences. No marketing words, no "delve", no rhetorical questions outside Story beat 1, no em-dash pile-ups. British spelling.

Write each spec to /home/claude/ai-path/04-units/<ID>.md. After writing, re-open each file and check: YAML parses (run: python3 -c "import yaml,sys; [yaml.safe_load(open(f).read().split('---')[1]) for f in sys.argv[1:]]" <files>; install pyyaml with `pip install --break-system-packages pyyaml` if missing), every `build`-depth item is exercised, every seed is placed.

Return to the caller only: the list of files written, and at most 80 words on any item you flagged under "Drafter's notes".

## Addendum for Book VII (units U37–U44, `core: mixed`)

These units have a durable body and frontier slots. Additional reading: the dated research files under /home/claude/ai-path/evidence/research/ named in your task.

- The durable body follows all the rules above, including no dated claims.
- Under "## Frontier slots", list each place where the built chapter must draw on dated material: a one-line description of the slot, the card id it is filled from, and what kind of content goes there (state of play, a named example, a number, a current open problem). Use only these card ids: fc-llm-architecture, fc-post-training, fc-reasoning, fc-llm-efficiency, fc-llm-eval, fc-agents, fc-tools-protocols, fc-coding-agents, fc-multi-agent, fc-agent-eval-security, fc-image-generation, fc-video-world-models, fc-vlm, fc-speech, fc-robotics, fc-deep-rl, fc-model-based-rl, fc-offline-imitation, fc-rl-for-llms, fc-multi-agent-rl, fc-interp, fc-alignment, fc-robustness-security, fc-trustworthy-governance, fc-eval-methodology, fc-dl-theory, fc-probabilistic, fc-causality, fc-graph-geometric, fc-tabular-timeseries-recsys, fc-continual-meta, fc-ai-science, fc-automated-math, fc-neurosymbolic, fc-classical-ai-today, fc-systems-compute, fc-alt-paradigms. `frontier_cards` in the front matter lists every card used.
- Do not write dated facts into the spec itself. Say what the slot needs; the card supplies it at build time. You may use the research files to choose which slots are worth having and to make exercises realistic (for example, which class of small open-weight model can drive an exercise), but refer to "a small open-weight model named in card fc-llm-efficiency", not to a model by name.
- Exercises must still be `cpu-laptop` or `colab-free`. Where an exercise needs a language model, specify it so it works with a small open-weight model run locally or on a free cloud GPU, and say what minimum capability it needs.
- On contested topics (safety, governance, the "bitter lesson", interpretability disputes) the spec instructs the builder to state positions neutrally with their evidence.
