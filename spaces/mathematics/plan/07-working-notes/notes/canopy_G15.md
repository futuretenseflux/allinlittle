# Canopy batch G15: D-CS and D-IT

Files: rungs R-CS-01..05, R-IT-01..05; destinations D-CS, D-IT. All validate with 0 errors, 0 warnings.

## (a) Trunk gaps
- Algebraic-geometry codes (R-IT-02 beat 2) need Riemann-Roch for curves; trunk T10.09 teaches curves but I did not make it a prerequisite. Riemann-Roch is stated only. Builder may add T10.09 if wanted.
- Semidefinite programming appears only at L1 in T09.13; R-CS-01 (Goemans-Williamson), R-CS-04 (Tsirelson) and R-IT-01 (Lovasz theta) each teach the needed piece inline. A short SDP primer in S30 would help.
- Fourier analysis on F_2^n (BLR test, low-degree learning, Huang's lemma) is used in R-CS-01, -02, -05 and R-IT-03; T05.10 covers characters of finite abelian groups, but nothing teaches Boolean-function analysis (noise stability, hypercontractivity). R-CS-05 and R-IT-03 each introduce what they use; a builder may want one shared place.
- Density operators and partial trace are used by R-CS-04 and R-IT-04, with T11.07 giving only pure states. R-IT-04 beat 1 teaches them, but R-CS-04 comes earlier in the D-CS ladder and uses them in beats 4-5; R-CS-04 builder should include a short recap (or D-CS readers should take R-IT-04 beat 1 first).
- Conditional-expectation and martingale convergence (T06.10) is assumed for polar codes: fine.

## (b) Skeleton comments
- D-CS lists S32 and S30 as light. I made S30 and S29 required (R-CS-01 needs both) and S32 optional.
- D-IT lists S33 and S30 as light. S33 is required by R-IT-02 and R-IT-05 (expanders); S30 is optional.
- S29 requires T06.14 and T06.10 only, but R-IT-01 also uses T06.09; harmless since T11.08 already requires T06.09.
- Destinations for new rungs go beyond the skeleton table where useful (D-CO, D-ST, D-OA, D-MP): R-IT-03, R-IT-04, R-CS-04 are meant to be used by those too; the skeleton does not list them.

## (c) Unverified or lightly verified claims
- Verified by opening arXiv/ECCC/ePrint/journal abstract pages: MIP*=RE, almost-linear max flow, Huang, Regev factoring, JLS (ePrint), Liu-Pass, KMS (Annals page), Williams 2502.17779, Duan et al 2504.17033, Alman et al 2404.16349v2 (omega<2.371177; later versions may differ), Chen-Hirahara-Ren, Cook-Mertz (ECCC TR23-174), QMA/QCMA (2511.09551), Arikan, Abbe-Sandon (+ EPFL page for 2025 IEEE ITS paper award), Kudekar-Mondelli-Sasoglu-Urbanke 1505.05831, Hastings, GGMT (abstract only: does not mention entropy), DELLM, Panteleev-Kalachev, Leverrier-Zemor, Brakensiek-Gopi-Makam, Alrabiah et al, Samorodnitsky, Komoto-Kasai, Vasic et al, de Wolf notes, Kunisky-Wein-Bandeira.
- STOC 2025 best papers from the SIGACT page; STOC 2026 best papers (monotonicity testing; QMA vs QCMA) only from a Columbia news page. I did not open the monotonicity testing paper nor Bafna-Minzer-Vyas-Yun (title only).
- From memory, not opened: all textbook and classical citations (Cover-Thomas, Csiszar-Korner, Richardson-Urbanke, Polyanskiy-Poor-Verdu, Lovasz 1979, Ben-Sasson-Wigderson, Williams 2014 ACC, Sipser-Spielman, Bravyi-Terhal, Breuckmann-Eberhardt, Calderbank-Shor, Radhakrishnan, Tao 2010, Yu 1997, Aaronson-Arkhipov, Regev 2009, Peikert 2016, etc.). Wigderson's book page and Essential Coding Theory and Polyanskiy-Wu were opened.
- Open-problem lists in both destinations (P vs NP, omega=2, UGC, BPP=P, log-rank, quantum PCP, etc.) are standard but not individually sourced.
- Mathematical statements in rung beats (e.g. TVZ for square q>=49, GS radius 1-sqrt(R), GW constant, dispersion form) are from memory and should be checked against sources at build time.
