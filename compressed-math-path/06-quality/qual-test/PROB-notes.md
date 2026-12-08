# PROB qualifying-exam test: notes

## URLs used (all fetched with WebFetch; each returned a summary, not raw text)
- Notre Dame index: https://sites.nd.edu/bei-hu/courses/ph-d-qualifying-exam-probability/
- Notre Dame 2017, 2018, 2020 (Applied Probability): http://sites.nd.edu/bei-hu/files/2025/02/Q-Prob2017.pdf, Q-Prob2018.pdf, Q-Prob2020.pdf (same folder)
- Utah, January 2020: https://www.math.utah.edu/grad/exam/ProbS2020.pdf
- Michigan State, August 2020: https://stt.natsci.msu.edu/_assets/files/graduate-programs/Prelim%20Prob%20Exam%202020.pdf
- Michigan State, August 2016: https://stt.natsci.msu.edu/sites/_stt/assets/File/PastExams/Prob/Prob_F16.pdf
- UT Austin: https://math.utexas.edu/media/195/download (Jan 2019 Part II), /media/248/download (Aug 2015 Part II), /media/247/download (Aug 2015 Part I)
- Carnegie Mellon sample (undated): https://www.cmu.edu/math/grad/phd/pdfs/probability_basic_exam_sample.pdf
- Fetched but not used: Maryland collection of 33 exams 1999-2009 (https://www.math.umd.edu/old/graduate/quals/Probability/Probability_Exams.pdf), all before 2012, and an undated Harvard sample list (https://www.math.harvard.edu/media/probability.pdf). Curl was blocked by the proxy, so no PDF was read directly.

## Counts
- 30 problems, all from fetched papers (30 fetched, 0 from memory), 5 universities (Notre Dame, Utah, Michigan State, UT Austin, Carnegie Mellon), 10 papers. 29 problems are dated 2015-2020; the CMU sample is undated.
- Sampling rule: problems 1, 3, 5 of each paper; the three UT Austin papers have only three problems, so the first, middle and last were taken (1, 2, 3). Caveat: problem content came through a summarizing tool, so paraphrases are second-hand, and the UT 2015 Part I item 1 was flagged as garbled in the source.
- Verdicts: covered 26, partial 2, not covered 2.
- Strictness caveat: the Notre Dame "Applied Probability" papers (9 problems) are easier than a measure-theoretic qual and are mostly elementary; they inflate the covered count. Excluding them: covered 17 of 21.

## The three most important things the trunk lacks
1. General continuous-semimartingale calculus (not covered: UT 2015 II-1, II-3; partial: UT 2019 II-2). T06.12 integrates only against Brownian motion; local martingales are L1, and there are no general quadratic variation, Levy characterization, or Ito formula with a singular finite-variation process such as the running maximum. Rung S27 (Stochastic analysis) teaches these; the Brownian-only trunk cannot reach the stochastic-analysis half of the UT Austin exam.
2. Continuous-time martingale theory beyond "used, not developed" (partial: UT 2019 II-3). Optional sampling for right-continuous submartingales, Doob-Meyer, Snell envelope and optimal stopping are absent from the trunk; only discrete-time optional stopping is proved. Also in S27.
3. Brownian functionals and renewal-type topics, evidence thin. Running maximum, local time and Skorokhod embedding beyond the exit-time case are missing from the trunk. Renewal theory (renewal equation and theorem) is also untaught; the one sampled problem on it (Utah 2020-5) reduces to the SLLN, but the Maryland index (not sampled) lists several genuine renewal-theorem problems. This third item rests partly on unsampled material.

Everything else sampled (limit theorems, Borel-Cantelli, characteristic functions, Lindeberg-Feller, martingale convergence, Galton-Watson, Markov chains, exit problems for Brownian motion, SDE solving) is covered by T06.02-T06.03, T06.09-T06.12 and T01.11.
