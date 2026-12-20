# All in Little

One web-app book per field. Each field is a *space*; the engine that builds them is shared.

```
engine/                 build, serve and check scripts; the reader, styles and widgets every space shares
spaces/
  mathematics/          All Mathematics in Little
    outline.json        title, books, chapters
    cover.fig           the cover drawing
    content/<unit>/     the pages, NN-slug.md
    widgets/            interactive pieces and drills of this space
    plan/               the plan the chapters are written from
  ai/                   All Artificial Intelligence in Little
  rl/                   All Reinforcement Learning in Little
  physics/              All Physics in Little
AUTHORING.md            how to write a page (voice, syntax)
```

`npm start` builds and serves everything at http://localhost:4321 and rebuilds on change. `npm run build` writes `dist/` (the shelf at `/`, each book at `/<space>/`). `npm run check` needs the server running.

## Adding a space

1. Make `spaces/<name>/` with `outline.json` (copy the mathematics one: `series`, `space`, `title`, `subtitle`, `books`), a `plan/`, and an empty `content/`.
2. Optionally add `cover.fig` (JavaScript returning `svg(...)`, see `engine/src/draw.mjs`) and `widgets/`.
3. `npm run build`: the shelf picks it up. Chapters are written on request, as in `AUTHORING.md`.

## Spaces and where their plans stand

| Space | Plan | Pages written |
|---|---|---|
| `mathematics` | `spaces/mathematics/plan/README.md` | 3 of 127 chapters |
| `ai` | `spaces/ai/plan/README.md` (45-unit trunk in eight books, 16 Ascents, 37 dated frontier cards) | 3 of 45 chapters (P0, U02, U03: demo, 6 pages each) |
| `rl` | [Reinforcement Learning](spaces/rl/plan/README.md) (24 units in six books, 65 projects, six research routes) | 1 of 24 chapters ([R01](spaces/rl/content/R01/)) |
| `physics` | [Physics](spaces/physics/plan/README.md) (62-unit trunk in ten books, 15 Ladders into subfields, 191 dated frontier entries) | 1 of 62 chapters ([U01](spaces/physics/content/U01/)) |

The AI plan's page conventions (the Five Questions, the Keys, the Bench) are in `spaces/ai/plan/06-builders-guide/`; its voice is in `voice-and-sample.md` there. `AUTHORING.md` covers the shared page syntax.

The physics plan's unit specs are in `spaces/physics/plan/04-units/`; its conventions, voice and build procedure are in `spaces/physics/plan/06-builders-guide/`, and its plan checks run with `python3 spaces/physics/plan/scripts/validate.py`. Where its guide and `AUTHORING.md` differ on page format, length or spelling, `AUTHORING.md` governs.
