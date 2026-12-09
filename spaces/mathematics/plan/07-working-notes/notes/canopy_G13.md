# Canopy batch G13: D-ST and D-ML

Written: field rungs R-ST-01 to R-ST-05 (hours 30, 26, 22, 24, 24), R-ML-01 to R-ML-05 (24, 22, 20, 24, 22), and destinations D-ST (228 h) and D-ML (238 h). All pass `tools/validate_canopy.py` with 0 errors; one warning: R-ST-01 has about 1,290 words (target 900), left long because it carries the missing trunk unit.

## (a) Trunk gaps (needed by my rungs, not taught by the trunk skeleton)
- R-ST-01 covers the T06.13/T06.14 gap list: UMPU and invariance, decision theory at L3 with Blyth admissibility, James-Stein and SURE, asymptotic efficiency and one-step estimators, M-estimators, rank tests, GLMs. Not covered there: Bayes testing beyond L2, sequential tests beyond an L2 mention. It is 30 h; if the trunk adds a T06.15 (as B11 proposed), R-ST-01 shrinks to about 14 h.
- R-ST-02 assumes Slutsky, continuous mapping and the delta method from T06.13; R-ST-04 assumes Marchenko-Pastur is only stated (S28 optional); the Wishart/Hotelling material B11 said is taught nowhere is not needed by my rungs.
- R-ML-03 assumes Hahn-Banach and Riesz (T09.01) and Sobolev spaces (T09.07); R-ML-04 assumes Fokker-Planck, which S27 content does not list explicitly (it lists generators and Feynman-Kac); S27 should include the Fokker-Planck equation and time reversal of diffusions (Anderson 1982) or R-ML-04 must teach them in beat 2.
- R-ML-05 assumes Azuma-Hoeffding (T06.10) and the contraction mapping theorem (T04.03): both present.

## (b) Skeleton issues
- D-ST field-rung topics were five items (asymptotic and decision theory; high-dim and computational; nonparametric and minimax with conformal; causal and selective; Bayesian nonparametrics and computation). I changed: decision theory and classical gaps went to R-ST-01 (as asked), asymptotics to R-ST-02, conformal moved out of nonparametrics to R-ST-05 with e-values, causal and selective inference, Bayesian nonparametrics became one beat of R-ST-03, and "computation" (MCMC, variational) is dropped (stated in Honest notes).
- D-ML skeleton lists AI for mathematics as a field-rung topic; I made it an F1 emphasis instead (no learnable body of mathematics at 20 h, changes every few months).
- D-ML lists S27 as "light", but R-ML-04 requires S27 in full (Girsanov); I put S27 on the ladder. S28 and S34 are optional. S34 would help R-ML-02 beat 4 and R-ML-04 beat 6; consider "light" there.
- S29 content ("minimax lower bounds (Le Cam, Fano)") is relied on by R-ST-03 and R-ML-05; Assouad is used in R-ST-03 P3 and should be added to S29 (STA-T-023 is L1 in the map).
- D-ST lists S30 and D-ML lists S30 but S30 requires only T09.13; fine.
- R-ML-01 is flagged destinations [D-ML] only, though D-ST readers may use it as optional.

## (c) Frontier claims not fully verified
- Opened and verified (arXiv API metadata or abstract page): every arXiv id cited in the destination files; FunSearch and AlphaGeometry (PMC pages: volumes, pages, dates); AlphaProof (Google Research page: title, first authors, Nature 2025; the Nature page would not load, DOI taken from the search result URL); arXiv 2505.17360, 2607.20318, 2601.05850, 2410.23614, 2411.11824, 2009.02824, 2402.07487, 2404.07771, 2607.01693, 2402.03220 (abstract pages).
- Journal venues for most arXiv papers are not stated or are from the arXiv journal-ref field only; Hastie et al. (Annals 2022), Candes-Sur (Annals 2020), Chernozhukov et al. (Econometrics Journal 2018), prediction-powered inference (Science 2023) venues are from memory and are not asserted in the files.
- arXiv 2607.20318 (Mao, "The Polynomial-Time Low-Degree Conjecture is False") is a single-author preprint of July 2026; I read only the abstract. Presented as a lead, not a fact.
- Diakonikolas-Kane book (Cambridge, 2023): existence confirmed by the publisher page in search results; contents not opened.
- ICM 2026 speakers in statistics and learning: page could not be read; nothing claimed.
- The arXiv API became rate-limited (429) late in the session; a few ids (2511.02864, 2506.13131) were verified before that.
- Not verified: book editions and chapter pointers in "Builder notes" (Tsybakov, Johnstone, Wainwright chapter numbers, Lattimore-Szepesvari chapters); the RL theory book URL; the existence of Bach's 2024 MIT Press book (from memory); statements of theorems in beats were written from memory and need checking at build time (Pitman ARE values, spiked-eigenvalue limits, the benign-overfitting effective-rank condition, Hardt-Recht-Singer constant, sample complexity of tabular RL).
