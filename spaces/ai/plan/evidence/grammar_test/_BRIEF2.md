# Annotation brief, round 2: do the revised Five Questions fit?

A curriculum claims that every AI method can be described by its answers to five questions, and that what a new method contributes can be stated as "which answer Moved" relative to its nearest ancestor. You are testing that claim on a sample that was drawn at random, not chosen to fit. Be a sceptical annotator: the useful result is an honest count of where the scheme strains or fails.

The five questions (read /home/claude/ai-path/06-builders-guide/conventions.md section 1 for the full definitions and an example card):
- Given: the experience or knowledge the method starts from.
- Shape: the form of the answer / the space of possible answers and what it assumes.
- Goal: what counts as good (the score).
- Finder: how a good one is found, before use (training, building) and at use (inference, search, sampling).
- Evidence: what licenses trust on unseen cases (proof, held-out data, ablation, guarantee).

Input: /home/claude/ai-path/evidence/grammar_test/sample2.csv with columns n, set, source, item. 40 rows, all 2025–2026 papers or technical write-ups, given as title, authors, id and a one-line description; judge them from that description and your own knowledge of the area. Do not search the web. If you cannot tell what a paper does from the line given, say so in `fit` (value: unknown) rather than guessing.

For every row produce:
- type: method | benchmark-or-evaluation | analysis-or-theory | system-or-engineering | survey-or-position
- given, shape, goal, finder_before, finder_at_use, evidence: at most 15 words each. For rows that are not methods, describe the method or class of methods the work is about, or write "n/a".
- ancestor: the nearest earlier method this builds on (a few words).
- moved: which answer changed relative to the ancestor, as a subset of the letters G (Given), S (Shape), O (Goal), F (Finder), E (Evidence), C (Cost), most important first, e.g. "S" or "FG". Use C when the same five answers are reached more cheaply. For work that is not a method, follow the rule in conventions.md section 1 ("Work that is not a method"): card the method the work is about and give the answer the work puts in question; for a standard, platform or opinion piece write "nocard" in `fit` and leave the rest empty.
- cost: what the method spends, at most 15 words, only when cost is the point; otherwise empty.
- fit: clean (the five answers and the Moved line capture what matters about this item) | strained (it can be forced in, but something important about the contribution is lost or sits awkwardly across slots) | none (the scheme does not describe this item usefully) | nocard (a standard, platform or opinion piece, which the scheme says gets no card) | unknown
- note: required when fit is strained or none — what is lost.

Write a CSV with header: n,type,given,shape,goal,finder_before,finder_at_use,evidence,cost,ancestor,moved,fit,note — all 40 rows, quoted where needed, to the output path given in your task. Validate it parses with Python's csv module and has 40 data rows. Work through the rows yourself, one by one, in order; do not write a program that generates annotations.

Return to the caller only: the output path, and counts of fit by value.
