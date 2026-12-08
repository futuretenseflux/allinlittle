# Working notes

How the plan was made. Nothing here is needed to build or check the plan; it is kept so that
the work can be audited.

- `briefs/`: the written instructions given to helper models (unit writers, rung writers,
  coverage auditors, reviewers, the held-out examination test, the experiments). Paths inside
  the briefs refer to the working folder as it was at the time.
- `notes/`: what each helper reported back: decisions taken, things it could not verify,
  defects it found in the skeleton. `trunk_B*.md` are the trunk writers, `canopy_*.md` the
  rung and destination writers, `fix*.md` the repair passes, `*-notes.md` the coverage audits.
- `frontier_leads.md`: first leads for the frontier seeds, later checked by the destination
  writers.

Models used: Opus for unit specs and reviews, Sonnet for research, audits and experiments,
Haiku as third rater, cold reader and reconstructor.
