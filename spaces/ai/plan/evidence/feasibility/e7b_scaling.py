"""E7b: tiny scaling-law study. Train the E2 tiny GPT at several widths for the
same number of steps, then fit log(val loss) against log(params).

usage: python e7b_scaling.py --steps 2000 --widths 16 32 64 128
"""
import argparse, math, re, subprocess, sys, time, os

ap = argparse.ArgumentParser()
ap.add_argument("--steps", type=int, default=2000)
ap.add_argument("--widths", type=int, nargs="+", default=[16, 32, 64, 128])
ap.add_argument("--layers", type=int, default=2)
args = ap.parse_args()
here = os.path.dirname(os.path.abspath(__file__))

rows, t0 = [], time.time()
for w in args.widths:
    heads = 4 if w >= 32 else 2
    out = subprocess.run([sys.executable, os.path.join(here, "e2_tiny_gpt.py"), "--n_embd", str(w),
                          "--n_head", str(heads), "--n_layer", str(args.layers),
                          "--steps", str(args.steps), "--samples", "0"],
                         capture_output=True, text=True, check=True).stdout
    line = [l for l in out.splitlines() if l.startswith("RESULT")][0]
    params = int(re.search(r"params=(\d+)", line).group(1))
    val = float(re.search(r"val_end=([\d.]+)", line).group(1))
    secs = float(re.search(r"train_time=([\d.]+)", line).group(1))
    rows.append((w, params, val, secs))
    print(f"width {w:4d}  params {params:8d}  val loss {val:.4f}  train time {secs:.1f}s", flush=True)

# least-squares line through (log N, log L)
xs = [math.log(p) for _, p, _, _ in rows]; ys = [math.log(v) for _, _, v, _ in rows]
mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
icpt = my - slope * mx
ss_res = sum((y - (icpt + slope * x)) ** 2 for x, y in zip(xs, ys))
ss_tot = sum((y - my) ** 2 for y in ys)
print(f"log-log fit: log L = {icpt:.3f} + {slope:.4f} log N   R^2 = {1 - ss_res/ss_tot:.4f}")
for (w, p, v, _), x in zip(rows, xs):
    print(f"  width {w}: measured {v:.4f}  fit {math.exp(icpt + slope * x):.4f}")
print(f"total time {time.time()-t0:.1f}s")
