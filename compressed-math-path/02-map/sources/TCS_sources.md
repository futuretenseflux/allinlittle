# TCS sources

## Syllabi / course pages actually fetched (letters used for freq)
- G: Georgia Tech ACO PhD exam syllabi (Intro to Graduate Algorithms; Design and Analysis of Algorithms; Graph Theory; Combinatorial Optimization; Linear Inequalities; Probabilistic Methods). https://aco.gatech.edu/node/38
- U: Univ. of Illinois CS Theory and Algorithms qualifying exam (topic summary and reading list only, no detailed list). https://siebelschool.illinois.edu/academics/graduate/phd-program/qualifying-exam/tcs
- M: MIT 6.5210J/18.415J Advanced Algorithms (Fall 2022 schedule, previously 6.854). https://people.csail.mit.edu/karger/6854
- Q: Princeton COS 522 Computational Complexity syllabus (Spring 2020, proof systems, P vs NP, derandomization). https://www.cs.princeton.edu/courses/archive/spring20/cos522/syllabus.html
- P: Princeton COS 521 Advanced Algorithm Design (Fall 2024 schedule). https://www.cs.princeton.edu/courses/archive/fall24/cos521/
- K: UC Berkeley CS 172 Computability and Complexity (catalog description only). https://www2.eecs.berkeley.edu/Courses/CS172
- E: UC Berkeley CS 270 Combinatorial Algorithms (Fall 2025 lecture list). https://people.eecs.berkeley.edu/~satishr/cs270/fa25/
- Y: MIT 18.435J Quantum Computation (Fall 2003 syllabus, topic list). https://ocw.mit.edu/courses/18-435j-quantum-computation-fall-2003/pages/syllabus
- T: MIT 6.441 Information Theory (Spring 2016). https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/syllabus/
- D: Univ. of Maryland CMSC858K Graduate Cryptography (Spring 2007 lecture topics, J. Katz). https://www.cs.umd.edu/~jkatz/gradcrypto/s07/syllabus.html
- S: Stanford algorithms qual page, example topics only (approximation, data structures, primality testing, distributed graph algorithms); used for primality testing alone. https://theory.stanford.edu/main/algoqual.shtml

Coding theory: no coding-theory syllabus was fetched; Princeton COS 521 (lectures on coding theory, Reed-Solomon) and Berkeley CS 270 are the only coverage; other coding items are [from memory] standard-text content (freq reflects only P/E or 0).

## Standard texts named on fetched pages
Kleinberg-Tardos, CLRS, Dasgupta-Papadimitriou-Vazirani, Arora-Barak, Papadimitriou, Sipser, Garey-Johnson, Hopcroft-Ullman (Illinois list). Other standard texts for crypto, information theory, quantum (Katz-Lindell, Cover-Thomas, Nielsen-Chuang, Guruswami-Rudra-Sudan) are recalled [from memory], not fetched.

## How freq was computed
freq = number of the 11 sources above that list or clearly imply the item, judged by me. Many items rely on a single specialty source (T, Y, D), so freq is capped by source coverage: low freq there reflects single-topic courses, not low importance. freq 0 items come from textbook coverage [from memory].

## Notes
- Qualifying exams (Illinois, Stanford, GaTech) are broad and light on detail; course pages (MIT, Princeton) give depth. Berkeley CS172 was available only as a catalog line.
- Cryptography, information theory, coding theory and quantum computing are usually separate courses, not part of a TCS qual; included here per scope.
- Illinois explicitly expects mathematical logic and discrete math at undergraduate-text level.
- Commonly omitted but arguably core: communication complexity, counting/#P, fine-grained complexity, spectral/algebraic methods, circuit lower bound techniques, error-correcting codes beyond Reed-Solomon, lattice crypto.
- Stanford's page names topics only for a student-specific paper list; Wisconsin and CMU TCS quals were not tried.
