# NUMER (numerical analysis) qualifying-problem test

Method: web-fetched past papers; problems 1, 3, 5 per paper. Where a paper has two parts (Temple, Iowa), 5 was counted as Part I Q5 (Iowa) or Part II Q1 (Temple, the fifth in sequence) as the fetch tool reported; numbering is flagged in problem_no. Fetches via WebFetch only (curl blocked by the proxy). Twenty problems taken in fetch order from 7 papers; Temple Fall 2024 problem 5 and Temple Fall 2022 (fetched) were left over and not used.

URLs used:
- https://www.uvm.edu/d10-files/documents/2026-11/2025-august-numerical-exam.pdf
- https://www.uvm.edu/d10-files/documents/2026-11/2026-january-numerical-exam.pdf
- https://ww3.math.ucla.edu/wp-content/uploads/2025/04/Numerical-Analysis-QUAL_Spring_2025.pdf
- https://math.uiowa.edu/sites/math.uiowa.edu/files/2026-04/Spring-2026_0.pdf
- https://math.uiowa.edu/sites/math.uiowa.edu/files/2026-04/Spring-2025_2.pdf
- https://cst.temple.edu/sites/cst/files/media/document/NumericalFall2025.pdf
- https://cst.temple.edu/sites/cst/files/NumericalFall2024.pdf
Not usable: UMD numerical exams (all before 2012).

Counts: 20 fetched, 0 from memory (4 universities).
Verdicts: covered 15, partial 4, not covered 1.

Three most important gaps:
1. Reverse-mode automatic differentiation (cost of gradients of compositions): absent from the trunk and from every rung.
2. Shooting for boundary-value problems, and BVP methods generally, taught only at L2 (T09.12 beat 6); two of twenty problems used it.
3. Structure of time integrators beyond order and one-step stability: adjoint/symmetric methods and absolute-stability regions of multistep methods (leapfrog).
