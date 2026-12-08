#!/usr/bin/env python3
"""American spelling pass over the plan's Markdown files. Usage: python3 tools/spelling.py [--apply]"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SIMPLE = {"colour": "color", "favour": "favor", "behaviour": "behavior", "neighbour": "neighbor", "honour": "honor",
          "labour": "labor", "rigour": "rigor", "labelled": "labeled", "labelling": "labeling", "modelling": "modeling",
          "modelled": "modeled", "travelling": "traveling", "cancelled": "canceled", "cancelling": "canceling",
          "centre": "center", "centred": "centered", "centres": "centers", "grey": "gray", "defence": "defense",
          "judgement": "judgment", "practise": "practice", "catalogue": "catalog", "analogue": "analog",
          "fibre": "fiber", "fibres": "fibers", "fibred": "fibered", "metre": "meter", "metres": "meters",
          "artefact": "artifact", "artefacts": "artifacts", "sceptical": "skeptical", "towards": "toward",
          "learnt": "learned", "focussed": "focused", "speciality": "specialty", "equalling": "equaling"}
PREFIX = {"colour": "color", "neighbour": "neighbor", "behaviour": "behavior", "favour": "favor",
          "honour": "honor", "rigour": "rigor", "fibred": "fibered", "centred": "centered", "centreless": "centerless",
          "fibrewise": "fiberwise", "fibres": "fibers", "centres": "centers"}
STEMS = ["optimis", "generalis", "recognis", "organis", "characteris", "summaris", "normalis", "minimis", "maximis",
         "realis", "factoris", "parametris", "diagonalis", "linearis", "localis", "symmetris", "randomis", "formalis",
         "visualis", "specialis", "emphasis", "memoris", "categoris", "discretis", "regularis", "stabilis",
         "standardis", "utilis", "analys", "paralys", "trivialis", "compactifis", "metris", "uniformis", "polaris",
         "initialis", "idealis", "rationalis", "homogenis", "quantis", "crystallis", "prioritis", "finalis", "penalis"]
SUFF = r"(e|ed|es|ing|ation|ations|er|ers|able)"
def fix(text):
    n = 0
    def cap(m, new):
        w = m.group(0)
        return new.capitalize() if w[0].isupper() else new
    for a, b in PREFIX.items():
        text, k = re.subn(rf"(?<![\\A-Za-z]){a}(?=[a-z]*)", lambda m, b=b: cap(m, b), text, flags=re.I); n += k
    for a, b in SIMPLE.items():
        text, k = re.subn(rf"(?<![\\A-Za-z]){a}(?![\w])", lambda m, b=b: cap(m, b), text, flags=re.I); n += k
        if a.endswith("our"):
            text, k = re.subn(rf"(?<![\\A-Za-z]){a}(s|ed|ing|hood|hoods|al|able|ably|ite|ites|less)(?![\w])",
                              lambda m, b=b: cap(m, b + m.group(1)), text, flags=re.I); n += k
    for st in STEMS:
        z = st[:-1] + "z"
        suff = SUFF.replace("|es|", "|") if st == "analys" else SUFF
        text, k = re.subn(rf"(?<![\\A-Za-z]){st}{suff}(?![\w])", lambda m, z=z: cap(m, z + m.group(1)), text, flags=re.I); n += k
    return text, n
def main():
    apply = "--apply" in sys.argv; total = 0; files = 0
    for f in sorted(list(ROOT.rglob("*.md")) + [ROOT / "tools/instruments.py"]):
        if "_work" in f.parts: continue
        t = f.read_text(encoding="utf-8"); new, n = fix(t)
        if n:
            total += n; files += 1
            if apply: f.write_text(new, encoding="utf-8")
    print(f"{total} replacements in {files} files" + ("" if apply else " (dry run)"))
if __name__ == "__main__":
    main()
