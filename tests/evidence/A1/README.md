# A1 — Original Baseline

## Dataset Information

- **Dataset ID:** A1
- **Category:** Simple Informational Page
- **Source:** The University of Queensland — Final Grades
- **Source URL:** https://my.uq.edu.au/information-and-services/manage-my-program/exams-and-assessment/final-grades
- **Capture Date:** 6 September 2026
- **Capture Type:** Original webpage baseline

## Selection Rationale

This webpage provides relatively clear informational content and structure. It is used to evaluate whether stronger simplification improves accessibility without causing unnecessary over-simplification or loss of important information.

## Baseline Evidence

- `A1-original.png` — screenshot of the original rendered webpage before simplification.
- `A1-original.html` — saved HTML source of the original webpage before simplification.

## Planned Comparison

The same baseline content will be evaluated under the three controlled simplification levels defined in `tests/tiered-prompts.md`:

- Level 1 — Strong simplification
- Level 2 — Moderate simplification
- Level 3 — Light simplification

The Original, Level 1, Level 2, and Level 3 outputs will be compared using the evaluation framework defined in `tests/metrics-framework.md` and `tests/testing-protocol.md`.

## Level 1 — Strong Simplification Evidence

The A1 baseline webpage was transformed using the controlled Level 1 — Strong Simplification prompt defined in `tests/tiered-prompts.md`.

### Generated Evidence

- `A1-L1.html` — Level 1 transformed HTML output generated from the A1 baseline.
- `A1-L1.png` — screenshot of the rendered Level 1 output.

### Generation Conditions

- **Dataset ID:** A1
- **Simplification Level:** Level 1 — Strong Simplification
- **Input:** `A1-original.html`
- **Prompt Source:** `tests/tiered-prompts.md`
- **Output:** `A1-L1.html`
- **Generation Date:** 6 September 2026

The generated output has been preserved without manual rewriting so that it can be evaluated consistently against the original baseline and the later Level 2 and Level 3 outputs.

Quantitative metrics, semantic-preservation checks, structural evaluation, and the final acceptance decision will be recorded during the controlled evaluation stage.

## Level 2 — Moderate Simplification Evidence

- `A1-L2.html` — HTML output generated using the controlled Level 2 (Moderate Simplification) prompt.
- `A1-L2.png` — screenshot of the rendered Level 2 output.

### Initial Observation

The Level 2 output preserves more of the original webpage structure and visual identity than Level 1 while moderately simplifying the language and content presentation.

Important navigation, links, headings, grade information, and page sections remain present. However, the rendered output shows noticeable layout inconsistencies, particularly in the header and navigation area. These issues will be evaluated later using the visual, structural, semantic-preservation, and readability criteria defined in the testing framework.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 3 — Light Simplification Evidence

- `A1-L3.html` — HTML output generated using the controlled Level 3 (Light Simplification) prompt.
- `A1-L3.png` — screenshot of the rendered Level 3 output.

### Initial Observation

The Level 3 output preserves most of the original webpage wording, information structure, navigation, visual identity, links, and content hierarchy while applying only light language simplification.

Compared with Levels 1 and 2, the rendered result remains closest to the original webpage. The output therefore provides a useful comparison point for evaluating whether lower-intensity simplification improves readability while maintaining stronger structural and semantic fidelity.

Some differences in local rendering and interactive behaviour may remain because the saved HTML is evaluated outside the original live webpage environment. No manual corrections were made to the generated HTML before recording this evidence.