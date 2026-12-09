"""Checks the worked answers to the U06 exit check."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bench.autodiff import Value
import buggy_engine
w = Value(1.0); L = (3 * w ** 2 + 1) ** 3; L.backward(); print("Q1 slope:", w.grad)
w, b = Value(2.0), Value(1.0); L = (w * 3.0 + b - 4.0) ** 2; L.backward()
print("Q2 L:", L.data, " dL/dw:", w.grad, " dL/db:", b.grad)
w = buggy_engine.Value(5.0); s = w + w; s.backward(); print("Q3 w+w at 5, stored:", w.grad, "(added: 2)")
