# DE (differential equations) qualifying-problem test

Method: web-fetched past papers; per paper the problems numbered 1, 3, 5 (or first/middle/last when numbering differs; deviations noted in the problem_no column). Paraphrases come from the fetch tool's summaries; exact numbering deviations are possible. curl was blocked by the proxy, so all fetches went through WebFetch.

URLs used:
- https://www.uvm.edu/d10-files/documents/2025-06/Differential_Equations_Qualifying_Exam_Aug_2024.pdf
- https://www.uvm.edu/d10-files/documents/2025-06/Differential_Equations_Qualifying_Exam_Jan_2017.pdf
- https://math.unm.edu/sites/default/files/images/odepde2024-08.pdf
- https://www.math.utah.edu/grad/exam/DEF2019.pdf
- https://www2.math.utah.edu/grad/exam/DEF2018.pdf
- https://www.nmt.edu/academics/math/docs/DE-S-18.pdf
- https://nmt.edu/academics/math/docs/DE-24.pdf
- https://ww3.math.ucla.edu/wp-content/uploads/2022/09/ADE_Exam_Spring_2022.pdf
- https://www.depts.ttu.edu/math/graduate/resources/prelims/PDE/PDE-2022-May-Rem.pdf
- https://www.depts.ttu.edu/math/graduate/resources/prelims/ODE_PDE/ODE_PDE_2018Spring.pdf
Fetched but not used: UMD ODE exams (all before 2012), Toledo S18 (URL returned a directory page), Harvard and UCR sample pages (not exam papers with numbered 1/3/5).

Counts: 30 problems from 10 papers at 7 universities; 30 fetched, 0 from memory.
Verdicts: covered 23, partial 6, not covered 1.
Judging convention: a beat with no L1/L2 tag in the compendia is read as taught at L3.

Three most important gaps:
1. Fully nonlinear first-order PDE (Charpit) and Hamilton-Jacobi / viscosity theory: Book 9 gives them one paragraph; a first-order nonlinear PDE problem and a Hamilton-Jacobi contraction problem both fail. Only the control rung R-OC-03 touches Hamilton-Jacobi.
2. Qualitative-ODE tools beyond the autonomous textbook case: Lyapunov functions for non-autonomous damping, centers via reversibility, Peano existence (L2 only). Several Utah/UCLA problems hinge on these.
3. Solving initial-boundary problems with inhomogeneous or time-dependent boundary data (lifting), and similarity solutions of nonlinear diffusion (porous medium), taught only at L2 or for the heat equation only.
