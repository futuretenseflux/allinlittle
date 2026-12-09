# MSC2020 retrieval notes

## What was fetched (WebFetch; shell has no route to msc2020.org, curl got proxy 403)
- https://zbmath.org/classification/ (intro only, no list); https://zbmath.org/classification/?q=cc%3A11 (only 11E, 11F)
- https://msc2020.org/ (confirms 63 two-digit classes; links PDF/TeX/CSV)
- https://msc2020.org/MSC_2020.csv and .tex : returned "[binary data]", unusable
- https://msc2020.org/MSC_2020.pdf : chars 0-200000 of 433779 only, via a summarizer that paraphrases titles and truncates (sections 00-18 and a partial 19-37 sample)
- https://worldoftaxonomy.com/system/msc_2020 : confirms 63 top-level codes (00..97)
- https://cloud.r-project.org/web/classifications/MSC.html : this is MSC2010 (not 2020). Three-character codes and titles for sections 00-58 and codes (no titles) for 60-97, chars 0-268049.

## Important caveat
The fetch tool is a summarizer, not raw text; it refused verbatim reproduction. So official MSC2020 titles were NOT obtained verbatim. Titles in the TSV were written by me, using the fetched (partly paraphrased) text as a check, and may differ in wording from official titles.

## Counts
- Level 2: 63 (all 63 confirmed by msc2020.org and worldoftaxonomy).
- Level 3: 519 rows (expected about 529; roughly 10 classes missing/uncertain, likely in 15, 30, 45, 51, 76, 97 and others).
- source = "fetched" means the code (e.g. 11F) was seen in a fetched list (mostly the MSC2010 CRAN page, which can differ from 2020): 63 level-2 rows and 424 level-3 rows.
- source = "memory": 95 level-3 rows [from memory], mainly classes new or changed in MSC2020 (e.g. 14T, 18M, 18N, 57K, 62R, 37P, 53E, 49R, 49S, 60L, 81P) and sections 40-45, 60-97 where the fetch gave codes only.
- Uncertain from memory: 45 subclasses, 51C/G/P, 30H-L, 76 subclasses, 15 (only 15A, 15B listed), 16H title.
