# Tests and Evaluation

Use this folder for automated tests, technical validation, usability testing materials, and evaluation evidence.

Testing in DECO3801 / DECO7381 is not limited to automated software testing. It may also include usability testing, user evaluation, expert review, technical validation, and prototype demonstrations.

## Structure

```text
tests/
├── backend/
├── frontend/
├── integration/
├── evidence/
├── metrics-framework.md
├── testing-protocol.md
├── tiered-prompts.md
├── quantitative-results.md
├── readability_metrics.py
├── semantic-validation-results.md
├── visual-metrics-results.md
└── visual_metrics.py
```

## Simplification Testing Framework

The webpage simplification evaluation uses a multi-dimensional testing framework combining readability, semantic preservation, visual analysis, structural integrity, and expert qualitative evaluation.

The main testing resources are:

- [`testing-protocol.md`](testing-protocol.md) — defines the testing scope, dataset design, evaluation procedure, acceptance criteria, result recording, and expert-evaluation integration.
- [`metrics-framework.md`](metrics-framework.md) — defines the readability, semantic-preservation, visual, structural, and expert-evaluation metrics.
- [`tiered-prompts.md`](tiered-prompts.md) — defines the controlled Level 1 (Strong), Level 2 (Moderate), and Level 3 (Light) simplification prompts.
- [`quantitative-results.md`](quantitative-results.md) — records readability results and the preliminary integrated evaluation.
- [`semantic-validation-results.md`](semantic-validation-results.md) — records semantic, factual, hallucination, link-preservation, and structural validation findings.
- [`visual-metrics-results.md`](visual-metrics-results.md) — records the pyaesthetics visual-analysis results.
- [`readability_metrics.py`](readability_metrics.py) — calculates FKGL, average sentence length, word count, and sentence count from the HTML evidence.
- [`visual_metrics.py`](visual_metrics.py) — performs pyaesthetics analysis on the captured webpage screenshots.

## Testing Evidence

The `evidence/` directory contains five controlled webpage datasets:

- A1 — UQ Final Grades
- B1 — Healthdirect Stroke
- C1 — UQ Assessment Procedure
- D1 — Brisbane City Council services and requests
- E1 — Healthdirect homepage

Each dataset contains the Original webpage and Level 1, Level 2, and Level 3 simplification evidence in both HTML and screenshot form, together with a dataset README.

The same Original HTML is used independently for each simplification level so that Level 1, Level 2, and Level 3 can be compared under controlled conditions.

## Current Evaluation Status

Readability analysis has been completed for all 20 HTML samples.

Visual analysis using pyaesthetics has been completed for all 20 screenshots.

Semantic validation has been completed for the 15 simplified outputs.

The current results are preliminary because expert qualitative evaluation is still pending.

A lower readability or visual-complexity score is not sufficient on its own for an output to pass. Critical semantic loss, factual errors, hallucinated information, or loss of important links can result in failure even when readability improves.