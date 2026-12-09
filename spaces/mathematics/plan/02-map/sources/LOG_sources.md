# LOG sources

## Syllabi actually fetched (freq letters used for computing freq)
- B: UC Berkeley Logic and Methodology of Science, Preliminary Exam Part I (foundations) + oral qualifying exam. https://logic.berkeley.edu/requirements.html
- I: Univ. of Illinois Urbana-Champaign, Math 570 Mathematical Logic syllabus. https://math.illinois.edu/resources/syllabus-math-570
- N: Univ. of Notre Dame, Logic I and II basic courses (model theory, set theory, computability). https://math.nd.edu/graduate/basic-courses/logic-i-and-ii/
- C: Carnegie Mellon Math PhD basic exam syllabi (logic section: model theory, set theory). https://www.cmu.edu/math/grad/phd/pdfs/basic-exam-syllabi.pdf
- R: Rutgers Math oral qualifying syllabus, Primary Topic Logic (student syllabus rlg131). https://ow3.math.rutgers.edu/grad/phd_requirements/oral/rlg131.pdf

Not reachable: Wisconsin logic quals (web.math.wisc.edu blocked by bot protection, access denied). UCLA, Cornell, Maryland not tried.

## Standard texts (named on fetched syllabi; contents otherwise recalled [from memory])
Enderton (Mathematical Introduction to Logic; Elements of Set Theory), Jech (Set Theory), Soare (R.E. Sets and Degrees), Kaye (Models of PA), Chang-Keisler, Hodges, Marker (named by Berkeley). Proof theory, type theory, forcing and reverse mathematics items come from standard texts (Troelstra-Schwichtenberg, Girard, Kunen) [from memory], not from the fetched syllabi.

## How freq was computed
freq = number of the 5 syllabi above that list the item or clearly imply it, judged by me from the topic lists. freq 0 means no fetched syllabus mentions it: item is included from textbook coverage [from memory] (this applies to most proof theory, type theory, forcing, and some computability items).

## Notes
- Berkeley is Part I (FO logic, incompleteness) with set theory and recursion as background texts; Notre Dame and CMU go deepest on model theory (stability, Morley); Illinois is the lightest (one course).
- Computability and incompleteness appear in Berkeley, Illinois, Notre Dame; stability theory only at CMU and Rutgers; descriptive set theory at CMU and Rutgers.
- Forcing is absent from every fetched syllabus (Berkeley recommends Jech through ch. 13, which is pre-forcing). Constructibility appears at Notre Dame and CMU.
- Proof theory (cut elimination, normalization), type theory, Curry-Howard, intuitionistic and modal logic appear in none: freq 0, kept as L1/L2 because first-year logic courses often include them.
- Arguably core but commonly omitted: forcing basics (independence of CH), Ehrenfeucht-Fraisse games and Fraisse limits outside Rutgers, ordinal analysis, reverse mathematics.
