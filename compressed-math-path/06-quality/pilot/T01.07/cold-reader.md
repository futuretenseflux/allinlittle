unit: T01.07   builder: not stated in the inputs   reader: claude-haiku-5-5   words: 8,390 (wc -w)
stuck points: U 3, S 2, C 3, J 1, A 6, N 0, F 0   (1.79 per 1,000 words)
problems: 10 of 11 solved; P11 not solved (no discover role; needs the Number Lab)
pass mark: not met (U present; P11 unsolved)
most serious:
  1. P11 cannot be done from the text. It asks the reader to tabulate primes below 100 "Using the Number Lab", which the reader cannot open. The text states the outcome only as "You will have found that...", so there is nothing to check a tabulation against.
  2. Line 221 states "2 is a square modulo an odd prime exactly when p is 1 or 7 modulo 8" as the pattern the table shows. It is unproved and, unlike the two-squares conjecture at line 227, it is not marked as conjectural.
  3. The proof of the linear-congruence theorem uses "gcd(a',n')=1" (line 85) without a reason. Dividing a and n by their gcd leaves coprime numbers is not in STATE and is not shown.
clearest passage: lines 9 to 11 (the parcel at nine o'clock). It uses only division with remainder, which STATE covers, names every quantity before it is used, and sets up the idea of throwing numbers away with a case the reader can check in one line.

problem log (unit problems P1 to P11; gate questions not counted):
  P1 solved (last digit of 7^2026 is 9; squares end in 0,1,4,5,6,9).
  P2 solved (well-definedness by expansion; prime case by Euclid's lemma).
  P3 solved (inverse of 17 is 6; x = 30; 6x = 4 mod 10 has solutions 4 and 9).
  P4 solved (cancellation gives injective, so bijective; product taken two ways).
  P5 solved (self-inverse classes are 1 and -1; pairing gives -1). See J entry below.
  P6 solved (2^14 = 4 mod 15; 341 passes; 561 checked by Fermat per prime and CRT).
  P7 solved (injectivity by Bezout; 23 is the unique residue below 105).
  P8 solved (eight solutions 1, 29, 34, 41, 64, 71, 76, 104; each checked by squaring).
  P9 solved (3^1000 mod 101 = 1 with 14 multiplications; RSA with n=3233, d=2753, 65 round-trips; the value 2790 for 65^17 mod 3233 was confirmed by CRT).
  P10 solved (squares mod 4 exclude 4k+3; descent for x^2+y^2=3z^2).
  P11 NOT SOLVED (needs the Number Lab; see most serious item 1).

log:
  [A] "[FIGURE: Figure 1, "The number line wound around a circle". Left panel: the integer number line from -13 to 13" -- a bracketed build note stands where the figure belongs. The reader is given no picture, yet line 35 relies on it ("Figure 1 shows the picture to keep").
  [C] "Figure 2 shows the path visiting every cell exactly once." -- the claim that every pair of remainders occurs rests on a figure the reader does not have. No argument in the text shows that the path covers all 15 cells.
  [C] "In 15 steps the path visits 15 cells, never twice before the end, and there are only 15 cells." -- no reason is given why the path cannot revisit a cell before step 15. The missing step is that a return needs both remainders to return, so the step count must be a multiple of 15.
  [A] "Before you open it: for n = 7, how many cells in each row show the class 1?" -- the prompt sends the reader to an instrument that the text does not supply, and no answer is given in the text.
  [A] "Before you open it: for n = 7, predict the cycle length of 2, then of 3." -- same defect: the prediction depends on an instrument the reader cannot run.
  [A] "Before you open it: which two columns do you expect to agree?" -- same defect (Number Lab, line 217).
  [U] "Wilson's theorem is (L2) in this chapter: you should be able to state it" -- the labels L1, L2 and L3 (used at lines 67, 81, 113, 119, 177, 199 and elsewhere) are never defined. The reader cannot tell what L2 demands or what L1 allows.
  [U] "*Kernel: read Bezout's $ax+ny=1$ modulo $n$.*" -- "kernel" is used as a section label throughout ("The kernel again"). It is never defined and reads as the kernel of a map, which is not in STATE.
  [U] "Later the coordinates will be eigen-directions of a linear map, or the characters of a symmetry." -- eigen-directions and characters are used with no explanation. Nothing in the argument depends on them, but they are not in STATE.
  [S] "Now $\gcd(a',n')=1$, so $a'$ is a unit modulo $n'$ by the unit theorem" -- the proof of the linear-congruence theorem needs gcd(a/g, n/g) = 1. Neither STATE nor the unit shows why dividing by the gcd leaves coprime numbers.
  [S] "(if $p\mid a$ then $p\mid b$ and $p^2\mid p$)" -- the parenthesis compresses two steps: p | a forces p | b (p divides b^2 = p - a^2, then Euclid's lemma), and then p^2 divides p, which is impossible. Neither step is written out.
  [C] "2 is a square modulo an odd prime exactly when $p$ is 1 or 7 modulo 8." -- stated as the pattern the table shows. No proof is given, and it is not marked as conjectural, unlike the two-squares claim at line 227.
  [J] "First find which classes are their own inverse." (P5) -- the Wilson proof needs x^2 = 1 implies x = +-1 modulo p. That is proved only in section 6, after P5. The reader must rebuild it from the zero-divisor fact of section 2. Low severity.
  [A] "We have proved the converse, and one third of the road to the conjecture" -- the text has proved that a sum of two squares forces -1 to be a square, and that -1 being a square forces p = 1 mod 4. "The converse" could mean either, and "one third" is not explained.
  [A] "$$\Phi\colon \mathbb{Z}/mn\to \mathbb{Z}/m\times\mathbb{Z}/n$$" -- written without brackets, Z/mn beside Z/m times Z/n reads as the same kind of object. The reader must infer that Z/mn means Z/(mn). Low severity.

checks against solutions.md (read after all problems were attempted):
  Gate answers 1 to 5: consistent with my own reasoning.
  P1 to P11 answers: consistent. P6 values 3^560 = 375 and 11^560 = 154 (mod 561) check out modulo 3, 11 and 17.
  Scales samples 1 to 10: each answer checked by hand, all correct.
  No disagreement between the text and solutions.md was found.
