#!/usr/bin/env python3
"""Generate the instrument specs (04-units/instruments/*.md).

Each instrument is one reusable interactive tool. Its purpose and controls are fixed here;
its list of presets is collected from the unit specs, so the two can never drift apart.

Usage: python3 tools/instruments.py
"""
import re, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import registry as R

HEAD = {
 "number-lab": ("Number Lab",
  "Experiments with whole numbers: the reader computes, tabulates, and looks for a pattern before any theorem is stated.",
  ["a modulus or prime, and a range", "an operation table (add, multiply, power) with units and zero divisors marked",
   "a sequence view: powers, residues, primes, continued fractions, with cycle lengths shown",
   "a point counter for an equation over $\\mathbb{Z}/p$ or $\\mathbb{F}_q$", "a $p$-adic view: digits of an integer in base $p$ and distances between integers"],
  "Exact integer arithmetic only. Every table can be exported as text so that the reader can state a conjecture about it in words."),
 "plane-mapper": ("Plane Mapper",
  "Applies a map of the plane (or of $\\mathbb{C}$) to a grid, a curve or a region and shows input and output side by side.",
  ["choose the map: a $2\\times2$ matrix, a complex function, a general smooth map", "choose what is mapped: square grid, polar grid, a circle, a region, a single moving point",
   "zoom about a linked point, by any factor, on a mapped grid or on the graph of a function of one variable", "show the derivative at a point as the linear map acting on a small square", "domain coloring for complex functions; a path and its image, with winding number"],
  "Input on the left, output on the right, a dragged point linked between them. No three-dimensional rendering."),
 "stepper": ("Stepper",
  "Iterates a rule one step at a time: the reader watches a process, predicts its fate, and then is asked to prove it.",
  ["the rule: a function to iterate, a recurrence, a transition matrix, a numerical scheme, a machine table", "step, run, reset; change the starting value",
   "views: the list of values, a cobweb diagram, an orbit in the plane, a histogram of visits, a tape", "two runs side by side from nearby starting values"],
  "The state after each step is shown as numbers as well as a picture. Step size and precision are always visible."),
 "epsilon-game": ("Epsilon Game",
  "The definition of a limit as a game against an adversary who names a tolerance; the reader must answer with a stage or a distance that works.",
  ["choose the statement being played: convergence of a sequence, continuity at a point, uniform continuity, uniform convergence", "the adversary sets the tolerance; the reader sets the response",
   "the tool checks the response on the whole relevant range and shows a failing point if there is one", "swap roles: the reader plays the adversary against a false claim"],
  "The quantifier order of the statement is displayed and the game follows it exactly. Winning the game is not a proof; the text says so each time."),
 "flow-field": ("Flow Field",
  "Vector fields and what flows along them: phase portraits, level sets, characteristics.",
  ["enter a planar vector field or a system of two differential equations", "drop a point and watch its trajectory; drop many at once",
   "overlay level curves of a function, nullclines, the linearization at an equilibrium", "a parameter slider for families, to watch a portrait change"],
  "Trajectories are computed by a named method with a visible step size, so that numerical error is part of the lesson."),
 "mode-bench": ("Mode Bench",
  "Takes a function, a vector or a shape apart into independent modes and puts it back together.",
  ["choose the object: a periodic function, a vector, a string or membrane shape, a signal on a graph", "choose the modes: Fourier exponentials, eigenvectors of a matrix, normal modes of a shape",
   "show the coefficients; switch modes on and off; play the partial sum", "evolve in time: each mode decays or oscillates at its own rate"],
  "Coefficients are shown as numbers. The reader can always see the difference between the object and its partial reconstruction."),
 "sampler": ("Sampler",
  "Random experiments run many times, so that the reader sees a law before proving it.",
  ["choose the experiment: coin flips, dice, a random walk, a Markov chain, a random graph, a random matrix, a Monte Carlo estimate", "number of trials and a seed",
   "views: one outcome in detail, a histogram, a running average, a path", "overlay a predicted curve after the reader has guessed its shape"],
  "The seed is shown and can be fixed, so every picture in the text can be reproduced. Sample size is always visible."),
 "symmetry-table": ("Symmetry Table",
  "Groups made visible: elements as motions of a shape or permutations of a set, with tables, cosets and subgroup lattices.",
  ["choose the group: symmetries of a polygon or solid, a permutation group, units modulo $n$, a small matrix group, a Galois group acting on roots", "apply an element; compose two; see the result on the object",
   "color the multiplication table by cosets of a chosen subgroup", "orbits and stabilizers of a chosen point; the lattice of subgroups; the Cayley graph"],
  "Every element has a name and a picture. Composition order follows the convention: $g\\circ f$ is first $f$, then $g$."),
 "surface-workshop": ("Surface Workshop",
  "Surfaces built by gluing, with loops, lifts and curvature drawn on them.",
  ["glue the edges of a polygon by a word and see the surface; triangulate and count $V-E+F$", "draw a loop; deform it; lift it to a covering",
   "three model geometries: sphere, plane, hyperbolic disc, with geodesics and triangles and their angle sums", "carry a vector round a loop by parallel transport and read off the turning"],
  "The same surface can be shown as a polygon with identifications and as a shape in space; a point dragged in one view moves in the other."),
 "curve-plotter": ("Curve Plotter",
  "Algebraic curves over the real numbers and over finite fields.",
  ["enter a polynomial in two variables; plot its real points; list its points over $\\mathbb{F}_p$", "tangent line at a point; singular points; the intersection of two curves with multiplicities",
   "the chord-and-tangent law on a cubic", "the projective view (points at infinity) and the blow-up of a point"],
  "Real pictures are labeled as pictures of the real points only. Counts over finite fields are exact."),
 "matrix-bench": ("Matrix Bench",
  "Matrix algorithms one step at a time, with the numbers visible.",
  ["enter a matrix over $\\mathbb{Q}$, $\\mathbb{R}$ or $\\mathbb{F}_p$", "elimination step by step; $LU$, $QR$, eigen and singular decompositions",
   "perturb an entry and watch the answer move: conditioning", "iterative methods with the residual plotted"],
  "Exact arithmetic over $\\mathbb{Q}$ and $\\mathbb{F}_p$; floating point is switched on deliberately and labeled."),
}


def main():
    reg = R.load_registry(); U = reg["units"]
    pres = {k: [] for k in HEAD}
    pat = re.compile(r"instrument `([a-z-]+)`, preset [\"“]([^\"”]+)[\"”]:? ?(.*)")
    for uid in list(reg["order"]) + sorted(u for u in U if not u.startswith("T")):
        u = U[uid]
        if not u.get("file"): continue
        for line in (ROOT / u["file"]).read_text(encoding="utf-8").splitlines():
            m = pat.search(line)
            if m and m.group(1) in pres:
                pres[m.group(1)].append((uid, m.group(2), m.group(3).strip()))
    out = ROOT / "04-units/instruments"; out.mkdir(parents=True, exist_ok=True)
    for slug, (name, purpose, controls, rule) in HEAD.items():
        L = [f"# Instrument: {name} (`{slug}`)", "", "## Purpose", purpose, "",
             "## What it must do", *[f"- {c}" for c in controls], "", "## Rule", rule, "",
             "## Build notes",
             "One self-contained page. Runs offline. Works with keyboard and touch. Readable in grayscale. "
             "A preset is a named set of parameters; the text of a unit links to a preset, and the reader may "
             "change every parameter afterwards. Each preset opens with a question for the reader to answer "
             "before touching anything.", "",
             f"## Presets ({len(pres[slug])}, collected from the unit specs)", "",
             "| Unit | Preset | What the reader does with it |", "|---|---|---|"]
        for uid, p, d in pres[slug]:
            L.append(f"| {uid} | {p} | {d.replace('|', '/')} |")
        L += ["", "## Removal test",
              f"Used by {len(set(u for u, _, _ in pres[slug]))} units. Without it each of those units needs its own "
              "one-off simulation, which costs more to build and gives the reader a new interface to learn each time."]
        (out / f"{slug}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print({k: len(v) for k, v in pres.items()})


if __name__ == "__main__":
    main()
