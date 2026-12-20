# Lxx — Field name

| | |
|---|---|
| **Starts from** | trunk units the Ladder assumes, by id and title |
| **Hours** | total, with a split between rungs and the reading ladder |
| **Snapshot** | the file in `07-frontier/snapshots/` it draws on, and its date |
| **Leads to** | the arXiv categories and kinds of paper the reader can follow at the top |

A Ladder takes a reader who has finished the trunk (or the listed units of it) into one subfield until they can read this month's papers and begin a small piece of work of their own. It has two halves. The **rungs** are durable: bridging units, specified like trunk units but more briefly, that teach what the field's papers assume and the trunk does not. The **top** is dated: a reading ladder, reproductions and open problems that will be refreshed by the frontier update procedure. Target length for the whole file: 1,400–1,900 words.

## Where this goes
Two or three sentences: what the field is trying to find out now, and what the reader will be able to do at the top.

## Rungs
Three to five rungs. Each rung is a compact unit spec with exactly these parts.

### Lxx-R1 — Title (hours)
- **Teaches:** the contract, as a semicolon-separated list.
- **Leans on:** trunk units and Forms it recognises (ids), in one line.
- **Arc:** three to five beats in one short paragraph; estimate → model → machinery, as in the trunk.
- **Problems:**
```yaml
- id: Lxx-R1-P1
  kind: derive          # same kinds and technique ids as the trunk; at least one compute or data problem per rung
  task: One or two sentences.
  techniques: [T75]
  why: What only this problem gives.
```
- **Seed card:** at most five lines.

## Reading ladder
Four steps, each a short list with one line per item saying what to take from it: (1) orientation: one or two reviews or lecture-note sets to read first; (2) landmark papers, read in three passes as U62 teaches; (3) recent reviews that mark the present edge; (4) where new work appears (arXiv listings, conferences, collaborations) and how to scan it weekly. Mark any item not verified by search with `(m)`.

## Reproductions
Three to five published results the reader rebuilds on a laptop: the figure or number, the public data or code, the rough effort, and what doing it teaches.

## First open problems
Three to five directions sized for a newcomer, each with how one would start. These are kinds of problem, not promises of novelty.

## Frontier snapshot
One paragraph per live question, as of the snapshot date. Every time-sensitive fact is cited as `{{R:key}}` from `07-frontier/register.yaml`; no raw current values are typed here.

## Durable and volatile
Two short lists: what in this Ladder should still be right in ten years (the rungs, named), and what will need refreshing (with the register keys or sections concerned).

## Coverage owed
The benchmark items assigned to this Ladder in `data/ladder_requirements.yaml`, each as `id → rung` or `id → excluded: reason`.
