# B1 — Original Baseline

## Dataset Information

- **Dataset ID:** B1
- **Category:** Dense Informational Page
- **Source:** Healthdirect Australia — Stroke
- **Source URL:** https://www.healthdirect.gov.au/stroke
- **Capture Date:** 6 September 2026
- **Capture Type:** Original webpage baseline

## Selection Rationale

This webpage contains extensive health information across multiple content sections, including key facts, symptoms, treatment information, rehabilitation-related content, emergency guidance, and supporting navigation. It is used to evaluate whether simplification can improve readability while preserving important information, factual accuracy, and critical health-related meaning.

## Baseline Evidence

- `B1-original.png` — screenshot of the original rendered webpage before simplification.
- `B1-original.html` — saved HTML source of the original webpage before simplification.

## Planned Comparison

The same baseline content will be evaluated under the three controlled simplification levels defined in `tests/tiered-prompts.md`:

- Level 1 — Strong simplification
- Level 2 — Moderate simplification
- Level 3 — Light simplification

The Original, Level 1, Level 2, and Level 3 outputs will be compared using the evaluation framework defined in `tests/metrics-framework.md` and `tests/testing-protocol.md`.

## Level 1 — Strong Simplification Evidence

- `B1-L1.html` — HTML output generated using the controlled Level 1 (Strong Simplification) prompt.
- `B1-L1.png` — screenshot of the rendered Level 1 output.

### Initial Observation

The Level 1 output substantially reduces sentence length and linguistic complexity while preserving important stroke information, emergency instructions, key facts, and relevant links.

The output also significantly simplifies the original webpage structure and visual presentation. Some original visual elements and webpage functionality are not fully preserved, including the Healthdirect logo rendering and parts of the original navigation and layout. These issues will be evaluated later using the visual, structural, semantic-preservation, and functionality criteria defined in the testing framework.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 2 — Moderate Simplification Evidence

- `B1-L2.html` — HTML output generated using the controlled Level 2 (Moderate Simplification) prompt.
- `B1-L2.png` — screenshot of the rendered Level 2 output.

### Initial Observation

The Level 2 output moderately reduces sentence and vocabulary complexity while preserving more of the original wording and information detail than Level 1.

Important stroke information, emergency instructions, navigation links, key facts, and major content sections remain present. However, much of the original Healthdirect visual styling and layout is not preserved in the local rendered output, and some visual resources such as the Healthdirect logo do not render correctly. These issues will be evaluated later using the visual, structural, semantic-preservation, and functionality criteria defined in the testing framework.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 3 — Light Simplification Evidence

- `B1-L3.html` — HTML output generated using the controlled Level 3 (Light Simplification) prompt.
- `B1-L3.png` — screenshot of the rendered Level 3 output.

### Initial Observation

The Level 3 output preserves more of the original wording, terminology, information detail, and content structure than Levels 1 and 2 while applying only light simplification.

Important stroke information, emergency instructions, major navigation links, key facts, and content relationships remain present. However, the local rendered output still does not fully preserve the original Healthdirect visual styling and branding, and some visual resources such as the logo do not render correctly.

Compared with Levels 1 and 2, Level 3 remains closest to the original content while still making selected language easier to process. These differences will be evaluated later using the readability, semantic-preservation, visual, structural, and functionality criteria defined in the testing framework.

No manual corrections were made to the generated HTML before recording this evidence.