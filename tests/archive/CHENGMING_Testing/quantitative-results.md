> **Round 1 Baseline:** The results in this document were generated using the original tiered simplification prompts before the current prompt refinement. They are retained as baseline testing evidence and should not be overwritten. Results generated using the refined prompts should be recorded separately as Round 2 evidence for comparison.
# Quantitative Testing Results

## 1. Purpose

This document records the quantitative evaluation results for the controlled webpage simplification testing.

Five webpage datasets (A1–E1) were evaluated. Each dataset contains four conditions:

- Original — original webpage baseline
- Level 1 — Strong simplification
- Level 2 — Moderate simplification
- Level 3 — Light simplification

The same evaluation method was applied consistently across all 20 samples.

## 2. Measurement Method

Readable webpage text was extracted from each HTML sample using BeautifulSoup.

Non-readable elements such as scripts, styles, templates, SVG content, and HTML comments were excluded. Meaningful webpage text blocks such as paragraphs, headings, list items, table cells, buttons, labels, and legends were treated as separate content units so that unrelated webpage elements were not incorrectly merged into artificial long sentences.

The following quantitative measures were calculated:

- **FKGL** — Flesch-Kincaid Grade Level
- **ASL** — Average Sentence Length
- **Words** — extracted readable word count
- **Sentences** — extracted sentence count

Lower FKGL and ASL values generally indicate easier-to-process language. These metrics are interpreted as supporting quantitative evidence rather than complete measures of aphasia accessibility.

## 3. Results

| Dataset | Condition | FKGL | ASL | Words | Sentences |
|---|---|---:|---:|---:|---:|
| A1 | Original | 9.00 | 11.75 | 1669 | 142 |
| A1 | Level 1 | 4.41 | 5.48 | 953 | 174 |
| A1 | Level 2 | 7.05 | 9.04 | 1239 | 137 |
| A1 | Level 3 | 8.61 | 12.18 | 1279 | 105 |
| B1 | Original | 7.37 | 10.36 | 3296 | 318 |
| B1 | Level 1 | 4.89 | 4.80 | 1412 | 294 |
| B1 | Level 2 | 6.42 | 8.18 | 1725 | 211 |
| B1 | Level 3 | 6.80 | 9.58 | 2003 | 209 |
| C1 | Original | 14.96 | 22.63 | 20460 | 904 |
| C1 | Level 1 | 7.75 | 6.16 | 4637 | 753 |
| C1 | Level 2 | 9.62 | 10.39 | 6068 | 584 |
| C1 | Level 3 | 12.30 | 16.10 | 14008 | 870 |
| D1 | Original | 9.67 | 5.75 | 506 | 88 |
| D1 | Level 1 | 8.40 | 4.72 | 326 | 69 |
| D1 | Level 2 | 8.63 | 6.80 | 558 | 82 |
| D1 | Level 3 | 10.07 | 5.92 | 432 | 73 |
| E1 | Original | 8.17 | 9.85 | 709 | 72 |
| E1 | Level 1 | 5.48 | 5.42 | 455 | 84 |
| E1 | Level 2 | 7.36 | 7.30 | 635 | 87 |
| E1 | Level 3 | 7.71 | 8.75 | 560 | 64 |

All 20 planned samples were successfully measured.

## 4. Initial Findings

### 4.1 Readability Gradient

A1, B1, C1, and E1 show a clear general readability gradient across the controlled simplification levels.

Level 1 consistently produces the lowest FKGL values in these datasets, followed by Level 2 and Level 3. The Original condition generally has the highest or near-highest reading difficulty.

This provides quantitative evidence that the tiered prompts produce meaningfully different levels of linguistic simplification.

### 4.2 Strong Simplification

Level 1 produced the lowest FKGL value in all five datasets.

This is consistent with the intended behaviour of Level 1 as the strongest simplification condition.

### 4.3 Moderate and Light Simplification

Levels 2 and 3 generally fall between Level 1 and the Original condition.

This supports the intended progression from strong simplification toward lighter simplification and greater preservation of the original wording.

### 4.4 Dataset-Specific Variation

The tier ordering is not perfectly monotonic for every metric and dataset.

For example, D1 Level 3 has a slightly higher FKGL than the Original condition, and some ASL and content-length measurements do not follow a strict tier ordering.

These differences are retained as genuine testing findings rather than manually adjusted. They demonstrate that simplification strength cannot be evaluated using a single readability metric alone.

## 5. Interpretation

The quantitative results provide initial evidence that the controlled tiered prompts can produce distinguishable simplification levels.

However, lower readability scores alone do not demonstrate successful webpage simplification. A successful output must also preserve essential meaning, factual information, links, important functionality, and usable webpage structure.

Therefore, these results must be interpreted together with the semantic-preservation, structural, visual, and expert-evaluation criteria defined in the testing framework.

## 6. Reproducibility

The readability measurements were generated using:

`tests/readability_metrics.py`

The source evidence for each condition is stored under:

`tests/evidence/`

Each dataset contains the Original, Level 1, Level 2, and Level 3 HTML outputs and corresponding rendered screenshots.

## Preliminary Integrated Evaluation

### Purpose

This section combines the current readability, semantic-preservation, and visual-analysis evidence for the 15 simplified outputs.

The integrated evaluation is preliminary because expert qualitative evaluation has not yet been completed.

A simplification output is not considered successful based on readability improvement alone. Critical semantic loss, factual errors, hallucinated information, or loss of important links can cause an output to fail even when its readability score improves.

### Integrated Results

| Dataset | Level | FKGL | Readability Result | Semantic Result | Visual Evidence | Expert Evaluation | Preliminary Overall Result |
|---|---|---:|---|---|---|---|---|
| A1 | L1 | 4.41 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| A1 | L2 | 7.05 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| A1 | L3 | 8.61 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| B1 | L1 | 4.89 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| B1 | L2 | 6.42 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| B1 | L3 | 6.80 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| C1 | L1 | 7.75 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| C1 | L2 | 9.62 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| C1 | L3 | 12.30 | Improved | Fail | Supporting evidence collected | Pending | **Fail** |
| D1 | L1 | 8.40 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| D1 | L2 | 8.63 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| D1 | L3 | 10.07 | Not improved | Pass | Supporting evidence collected | Pending | Requires Review |
| E1 | L1 | 5.48 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| E1 | L2 | 7.36 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |
| E1 | L3 | 7.71 | Improved | Pass with Minor Issues | Supporting evidence collected | Pending | Pass with Minor Issues |

### Key Findings

Across the five datasets, Level 1 produced the lowest FKGL score in every dataset. This provides quantitative evidence that the strongest simplification prompt generally produced the easiest language according to the Flesch-Kincaid Grade Level metric.

A1, B1, C1, and E1 also demonstrated a general readability progression from Level 1 to Level 2 to Level 3, with Level 1 producing the strongest simplification and Level 3 remaining closer to the Original.

D1 did not follow the expected readability ordering completely. Its Level 3 FKGL score was 10.07 compared with 9.67 for the Original. This result is retained as a genuine testing finding rather than being adjusted to fit the expected tier behaviour.

The C1 Level 3 output demonstrates why readability cannot be used as the sole acceptance criterion. Its FKGL decreased from 14.96 in the Original to 12.30, but semantic validation identified critical problems. These included loss of important policy content, an incorrect assessment-related timeframe, and loss of an important policy link. C1 Level 3 therefore fails the preliminary integrated evaluation despite its improved FKGL score.

The pyaesthetics analysis successfully processed all 20 screenshots and provides additional quantitative evidence about visual complexity, symmetry, contrast, saturation, text-to-image ratio, line ratio, and detected image regions. These metrics are interpreted as supporting evidence rather than independent pass/fail criteria.

### Current Interpretation

The current results support the use of a multi-dimensional evaluation framework.

Readability metrics can identify whether language has become easier to process, but they cannot determine whether the transformed webpage remains factually correct, complete, functional, and appropriate for people with aphasia.

Semantic preservation therefore acts as a critical acceptance requirement. A critical semantic failure cannot be compensated for by a lower FKGL score or lower visual-complexity score.

Visual metrics provide additional evidence about how the webpage presentation changes, but there is no assumption that a universally higher or lower value for every visual metric represents better aphasia accessibility.

Expert qualitative evaluation remains pending. The preliminary results should therefore be updated after expert review before final conclusions are made about the suitability of the three simplification levels.