# NUM sources (numerical analysis and scientific computing)

## Syllabi actually fetched (topic lists; fetched via WebFetch, 2026-12)
1. CU Boulder Applied Math, Numerical Analysis Preliminary Exam Syllabus: https://colorado.edu/amath/academics/exam-archives/numerical-analysis-exam-archive/numerical-analysis-preliminary-exam-syllabus
2. University of Vermont, PhD Qualifying Exam Syllabi, Numerical Analysis (Math 3337/5337/6337 topics): https://www.uvm.edu/d10-files/documents/2025-06/PhD_Qualifying_Exam_Syllabi_Numerical_Analysis.pdf
3. Duke Mathematics, Qualifying Examination in Scientific Computing: https://sites.math.duke.edu/graduate/qual/qualscicomp.html
4. New Mexico Tech, PhD Preliminary Examination in Numerical Analysis: https://www.nmt.edu/academics/math/docs/NAPrelimSyllabus.pdf
5. University of Florida, numerical exams syllabus (MAD 6406/6407): https://math.ufl.edu/wp-content/uploads/sites/124/2025/06/numerical-exams-syllabus.pdf
6. UIUC Computer Science, Scientific Computing / Numerical Analysis PhD Qualifying Exam: https://siebelschool.illinois.edu/academics/graduate/phd-program/qualifying-exam/sci-comp
7. Georgia Tech, Comprehensive Exam in Numerical Analysis: https://math.gatech.edu/node/140
8. University of South Carolina, Computational Math qualifying syllabus: https://www.biomedical.sc.edu/study/colleges_schools/artsandsciences/mathematics/my_mathematics/grads/examplequalifyingexams/syllabus_computational_math.pdf
9. University of Houston, Numerical Analysis preliminary syllabus (Quarteroni-Sacco-Saleri chapters): https://www.uh.edu/nsm/_docs/math/preliminary_syllabi/syllabus--numerical-analysis.pdf
10. Wayne State, qualifying exam syllabi (Numerical Methods part, also used in APM): https://clas.wayne.edu/math/exams/qualifying_exams_syllabi.pdf
11. UC Berkeley Math, qualifying syllabus (numerical PDE items: finite differences, conservation laws, FEM): https://math.berkeley.edu/~jkuan/QualSyllabus.pdf
12. NJIT Applied Math oral exam syllabus (Math 614/712 numerics section): https://math.njit.edu/students/graduate/qual_oralexam_am.php

Not usable: UCSD Math 270 qual PDF (exam problems only, no syllabus); Tufts page lists only core-area names; Stanford ICME and NYU Courant pages found by search but no topic-level syllabus was retrieved. Courant, Stanford, Michigan, Maryland AMSC, Texas, Caltech were NOT obtained.

## Standard texts (not fetched; identity known from the syllabi above or [from memory])
Trefethen-Bau Numerical Linear Algebra; Demmel Applied NLA; Golub-Van Loan; Quarteroni-Sacco-Saleri Numerical Mathematics (cited by UH syllabus); Burden-Faires / Atkinson / Suli-Mayers (interpolation, quadrature, ODE) [from memory]; LeVeque (FD, cited by Berkeley syllabus); Strikwerda, Trefethen Spectral Methods in MATLAB, Brenner-Scott / Braess (FEM) [from memory].

## Notes on freq and method
freq = my judged count (0-12) of the 12 syllabi above that list the item or clearly imply it; counted from the topic lists, approximate. Items with freq 0 (marked [from memory]) are not in any fetched syllabus and come from standard texts as recalled; tables of contents were NOT fetched.

## Note (differences and omissions)
- Syllabi split into linear-algebra-heavy (UF, Illinois, Duke, SC) versus ODE/PDE-heavy (UVM, Berkeley, NJIT, Georgia Tech); Colorado and Illinois are the most complete.
- FEM appears in only about 5 of 12 syllabi; spectral methods in only about 1-2 (Duke Fourier, Wayne none), so the spectral and FEM item levels are partly my judgment of what a general exam may touch.
- Commonly omitted but arguably core: Sobolev-space and Lax-Milgram background for FEM, backward error analysis of Gaussian elimination, Peano kernel, Lebesgue constants, conservation-law schemes, pseudospectra.
- Floating-point detail is often reduced to a bullet; many syllabi stress stability and conditioning under one heading.
- Multigrid, sparse direct methods, randomized linear algebra are rarely examined (L1 at most).
