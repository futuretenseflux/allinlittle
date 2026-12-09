"""Build-log side check: would a one-sided numeric_slope pass E3 to six decimals?"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.argv = ["x"]
import e3_engine as E
from bench.autodiff import Value

for h in [1e-4, 1e-6, 1e-7, 1e-8]:
    fails = 0; worst = 0.0
    for idx in range(20):
        f, n, _ = E.tests[idx]; k = E.knob_sets[idx]
        ws = [Value(v) for v in k]; f(ws).backward()
        for i in range(n):
            up = list(k); up[i] += h
            num = (f(up) - f(k)) / h
            err = abs(ws[i].grad - num) / max(1.0, abs(num))
            worst = max(worst, err)
            if err > 1e-6:
                fails += 1
    print(f"one-sided h={h:g}: slopes failing 1e-6 = {fails}, worst relative error {worst:.1e}")
