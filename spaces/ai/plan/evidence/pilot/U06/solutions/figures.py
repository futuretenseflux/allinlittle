"""Static pictures for U06: gears, slope column (K-FOLD), operation counts."""
import os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch
from bench.autodiff import Value, backward_order
OUT = os.path.join(HERE, "figures")

# 1. Two gears: w -> u -> L at w = 1
fig, ax = plt.subplots(figsize=(7, 3))
for cx, r, lab in [(1.5, 0.9, "w → u\nrate 3"), (4.0, 1.3, "u → L\nrate 8")]:
    ax.add_patch(Circle((cx, 1.5), r, fill=False, lw=2))
    ax.text(cx, 1.5, lab, ha="center", va="center", fontsize=12)
ax.text(6.4, 1.5, "turn w by a little:\nL turns 3 × 8 = 24\ntimes as much", va="center", fontsize=11)
ax.set_xlim(0, 9); ax.set_ylim(0, 3); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("u = 3w + 1, L = u², at w = 1")
fig.savefig(os.path.join(OUT, "gears.png"), dpi=120, bbox_inches="tight"); plt.close(fig)

# 2. Slope column for L = (w*x + b - y)**2 at w=1.5, b=0.5, x=2, y=4
w, b, x, y = Value(1.5), Value(0.5), Value(2.0), Value(4.0)
m = w * x; a = m + b; r = a - y; L = r ** 2; L.backward()
rows = [("L = r²", L), ("r = a − y", r), ("a = m + b", a), ("m = w·x", m), ("w", w), ("b", b)]
fig, ax = plt.subplots(figsize=(6, 4))
for i, (lab, v) in enumerate(rows):
    yy = len(rows) - i
    ax.add_patch(FancyBboxPatch((0, yy - 0.4), 2.4, 0.8, boxstyle="round,pad=0.02", fill=False))
    ax.text(1.2, yy, f"{lab}\nvalue {v.data:g}", ha="center", va="center", fontsize=10)
    ax.add_patch(FancyBboxPatch((3.2, yy - 0.4), 1.6, 0.8, boxstyle="round,pad=0.02", fc="#eeeeee"))
    ax.text(4.0, yy, f"slope {v.grad:g}", ha="center", va="center", fontsize=10)
    if i > 0:
        ax.annotate("", xy=(4.0, yy + 0.4), xytext=(4.0, yy + 0.6), arrowprops=dict(arrowstyle="->"))
ax.text(4.0, len(rows) + 0.75, "backward:\neach slope filled from\nthe node it feeds", ha="center", fontsize=9)
ax.set_xlim(-0.2, 5.2); ax.set_ylim(0.3, len(rows) + 1.4); ax.axis("off")
fig.savefig(os.path.join(OUT, "slope_column.png"), dpi=120, bbox_inches="tight"); plt.close(fig)

# 3. Operation counts against knobs, counted from the engine's own graph
ds = [1, 2, 3, 5, 10, 20, 30, 50, 100, 200, 300, 500, 1000]
fb, nu = [], []
for d in ds:
    ws = [Value(0.1) for j in range(d)]
    s = ws[0] * 0.5
    for j in range(1, d):
        s = s + ws[j] * 0.5
    Lv = (s - 1.0) ** 2
    order = backward_order(Lv)
    fwd = sum(1 for n in order if n.parents)
    arrows = sum(len(n.parents) for n in order)
    sq = sum(1 for n in order if len(n.parents) == 1)
    fb.append(fwd + 2 * arrows + sq)
    nu.append((d + 1) * fwd)
fig, ax = plt.subplots(figsize=(6, 4))
ax.loglog(ds, nu, "o-", label="numerical slopes: (knobs + 1) runs")
ax.loglog(ds, fb, "s-", label="one forward + one backward pass")
ax.set_xlabel("number of knobs"); ax.set_ylabel("arithmetic operations per step")
ax.legend(); ax.grid(True, which="both", alpha=0.3)
fig.savefig(os.path.join(OUT, "op_counts.png"), dpi=120, bbox_inches="tight"); plt.close(fig)
print("figures written; at 1000 knobs: numerical", nu[-1], "forward+backward", fb[-1])
