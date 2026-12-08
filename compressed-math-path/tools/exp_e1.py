#!/usr/bin/env python3
"""Experiment E1: can independent raters reproduce the classification of concepts into
NEW / MOVE / TRANSFER, and agree on which move? Reads the three rating files and prints
agreement statistics. Run from the project root:  python3 tools/exp_e1.py [dir]
"""
import collections, itertools, pathlib, sys

def load(p):
    rows = [l.split("\t") for l in pathlib.Path(p).read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    return {r[0]: {"type": r[1].strip().upper(), "main": r[2].strip(), "second": r[3].strip() if len(r) > 3 else "-",
                   "conf": r[4].strip() if len(r) > 4 else ""} for r in rows}

def cohen_kappa(a, b):
    n = len(a); cats = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b)) / n
    pa = collections.Counter(a); pb = collections.Counter(b)
    pe = sum(pa[c] * pb[c] for c in cats) / n ** 2
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")

def fleiss_kappa(table):
    """table: list of dicts category->count per item, each summing to the number of raters."""
    n = sum(table[0].values()); N = len(table)
    cats = sorted({c for t in table for c in t})
    pj = {c: sum(t.get(c, 0) for t in table) / (N * n) for c in cats}
    Pi = [(sum(v * v for v in t.values()) - n) / (n * (n - 1)) for t in table]
    Pbar = sum(Pi) / N; Pe = sum(p * p for p in pj.values())
    return (Pbar - Pe) / (1 - Pe)

def main():
    d = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "06-quality/experiments")
    names = ["opus", "sonnet", "haiku"]
    R = {n: load(d / f"e1-tags-{n}.tsv") for n in names}
    ids = [i for i in R["opus"] if all(i in R[n] for n in names)]
    out = [f"items rated by all three raters: {len(ids)}", ""]
    out.append("Distribution of types by rater:")
    for n in names:
        c = collections.Counter(R[n][i]["type"] for i in ids)
        out.append(f"  {n:<7} " + "  ".join(f"{k} {c[k]} ({100*c[k]/len(ids):.0f}%)" for k in ["NEW", "MOVE", "TRANSFER"]))
    out.append("")
    out.append("Pairwise agreement on type (three categories):")
    for a, b in itertools.combinations(names, 2):
        po, k = cohen_kappa([R[a][i]["type"] for i in ids], [R[b][i]["type"] for i in ids])
        out.append(f"  {a}-{b}: raw agreement {po:.3f}, Cohen kappa {k:.3f}")
    fk = fleiss_kappa([collections.Counter(R[n][i]["type"] for n in names) for i in ids])
    out.append(f"  all three: Fleiss kappa {fk:.3f}")
    un = sum(1 for i in ids if len({R[n][i]['type'] for n in names}) == 1)
    out.append(f"  unanimous on type: {un} of {len(ids)} ({100*un/len(ids):.0f}%)")
    out.append("")
    out.append("NEW versus not-NEW (two categories):")
    for a, b in itertools.combinations(names, 2):
        f = lambda t: "NEW" if t == "NEW" else "DERIVED"
        po, k = cohen_kappa([f(R[a][i]["type"]) for i in ids], [f(R[b][i]["type"]) for i in ids])
        out.append(f"  {a}-{b}: raw agreement {po:.3f}, Cohen kappa {k:.3f}")
    out.append("")
    out.append("Agreement on WHICH move, among items both raters call MOVE:")
    for a, b in itertools.combinations(names, 2):
        both = [i for i in ids if R[a][i]["type"] == "MOVE" and R[b][i]["type"] == "MOVE"]
        same = sum(R[a][i]["main"] == R[b][i]["main"] for i in both)
        loose = sum(bool({R[a][i]["main"], R[a][i]["second"]} & {R[b][i]["main"], R[b][i]["second"]} - {"-"}) for i in both)
        po, k = cohen_kappa([R[a][i]["main"] for i in both], [R[b][i]["main"] for i in both])
        out.append(f"  {a}-{b}: both MOVE on {len(both)} items; same main move {same} ({100*same/len(both):.0f}%), "
                   f"kappa {k:.3f}; main or second move in common {loose} ({100*loose/len(both):.0f}%)")
    allm = [i for i in ids if all(R[n][i]["type"] == "MOVE" for n in names)]
    same3 = sum(len({R[n][i]["main"] for n in names}) == 1 for i in allm)
    out.append(f"  all three call it MOVE: {len(allm)} items; all three name the same main move: {same3} ({100*same3/max(1,len(allm)):.0f}%)")
    out.append("")
    mv = collections.Counter(R[n][i]["main"] for n in names for i in ids if R[n][i]["type"] == "MOVE")
    out.append("Moves named (all raters pooled): " + ", ".join(f"{m} {c}" for m, c in mv.most_common()))
    used = {m for m in mv}
    out.append(f"distinct moves used: {len(used)}")
    print("\n".join(out))

if __name__ == "__main__":
    main()
