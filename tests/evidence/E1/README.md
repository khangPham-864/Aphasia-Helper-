# E1 — Original Baseline

## Dataset Information

- **Dataset ID:** E1
- **Category:** Visually Complex Page
- **Source:** Healthdirect Australia — Homepage
- **Source URL:** https://www.healthdirect.gov.au/
- **Capture Date:** 6 September 2026
- **Capture Type:** Original webpage baseline

## Selection Rationale

This webpage contains multiple visual and interactive elements, including a large hero image, multi-level navigation, search functionality, health information entry points, service-finder options, and visually distinct content sections. It is used to evaluate visual complexity, information grouping, layout consistency, information findability, and preservation of meaningful visual and functional elements during simplification.

## Baseline Evidence

- `E1-original.png` — screenshot of the original rendered webpage before simplification.
- `E1-original.html` — saved HTML source of the original webpage before simplification.

## Planned Comparison

The same baseline content will be evaluated under the three controlled simplification levels defined in `tests/tiered-prompts.md`:

- Level 1 — Strong simplification
- Level 2 — Moderate simplification
- Level 3 — Light simplification

The Original, Level 1, Level 2, and Level 3 outputs will be compared using the evaluation framework defined in `tests/metrics-framework.md` and `tests/testing-protocol.md`.

## Level 1 — Strong Simplification Evidence

- `E1-L1.html` — HTML output generated using the controlled Level 1 (Strong Simplification) prompt.
- `E1-L1.png` — screenshot of the rendered Level 1 output.

### Initial Observation

The Level 1 output applies strong simplification to the Healthdirect homepage.

Complex health information is frequently rewritten using short and direct sentences. Important actions and safety information remain prominent, including the Healthdirect phone number, urgent-help instructions, the Symptom Checker, health-service search, health topics, and important privacy and terms links.

The output retains a broad range of original Healthdirect content, including health tools, service-search options, health-topic links, government partner information, contact information, and supporting footer content.

However, the locally rendered output shows significant visual-resource and styling loss. The Healthdirect logo does not load correctly and the original stylesheet is referenced through a site-relative path. When the generated HTML is opened locally, these resources cannot be resolved correctly, causing much of the page to display using default browser styling.

This creates a clear difference between content preservation and visual preservation. The Level 1 output strongly simplifies the language and retains many important health actions and facts, but the standalone rendering does not preserve the original Healthdirect visual presentation.

These issues will be retained as part of the raw testing evidence and evaluated later using readability, semantic-preservation, visual-resource preservation, layout consistency, structural-integrity, and functionality criteria.

The output will be compared with the Original, Level 2, and Level 3 versions using the evaluation framework defined in the testing protocol.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 2 — Moderate Simplification Evidence

- `E1-L2.html` — HTML output generated using the controlled Level 2 (Moderate Simplification) prompt.
- `E1-L2.png` — screenshot of the rendered Level 2 output.

### Initial Observation

The Level 2 output applies moderate simplification to the Healthdirect homepage while retaining more of the original information and terminology than Level 1.

Important health and safety information remains present, including the Healthdirect phone number, the triple zero emergency instruction, the Symptom Checker, health-service search, health topics, government partner information, privacy and terms links, and supporting footer content.

Compared with Level 1, the Level 2 output uses longer and more complete sentences while still reducing unnecessary language complexity. This is consistent with the intended progression from Strong to Moderate simplification.

The locally rendered output shows significant visual-resource and styling loss. The Healthdirect logo does not load correctly and the original stylesheet is referenced using a site-relative path. As a result, the standalone local page is displayed largely using default browser styling rather than the intended Healthdirect visual presentation.

A minor generated-text issue is also present in the browser-support message, where the phrase "continue can continue" contains an unintended repetition. This issue is retained unchanged as part of the raw testing evidence.

These observations will be evaluated later using readability, semantic-preservation, visual-resource preservation, layout consistency, structural-integrity, functionality, and language-quality criteria.

The output will be compared with the Original, Level 1, and Level 3 versions using the evaluation framework defined in the testing protocol.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 3 — Light Simplification Evidence

- `E1-L3.html` — HTML output generated using the controlled Level 3 (Light Simplification) prompt.
- `E1-L3.png` — screenshot of the rendered Level 3 output.

### Initial Observation

The Level 3 output applies light simplification to the Healthdirect homepage while preserving a large amount of the original wording, page structure, navigation, interactive components, health tools, and supporting content.

Compared with Levels 1 and 2, Level 3 remains closer to the original webpage. The Healthdirect navigation, health-topic structure, Symptom Checker, Service Finder, hotline information, government partner information, footer links, language resources, and supporting health information remain present.

However, the locally rendered output shows substantial visual-resource and functionality problems. The Healthdirect stylesheet, images, and JavaScript files are referenced using site-relative paths and therefore do not load correctly when the generated HTML is opened as a local file. As a result, much of the page is displayed using default browser styling and several original interface components do not behave as intended.

A dynamic template placeholder is also visible in the rendered page as `{{label}}`. The corresponding HTML contains template values such as `{{url}}` and `{{label}}` that would normally be replaced by the original website's JavaScript. Because the required scripts do not function correctly in the standalone local version, these placeholders remain visible.

This demonstrates a trade-off between source-structure preservation and standalone rendering reliability. Level 3 preserves more of the original Healthdirect implementation than Levels 1 and 2, but its stronger dependence on original website resources and scripts leads to poorer visual and functional preservation when rendered independently.

These issues will be retained as part of the raw testing evidence and evaluated under readability, semantic-preservation, visual-resource preservation, layout consistency, structural integrity, and functionality criteria.

The output will be compared with the Original, Level 1, and Level 2 versions using the evaluation framework defined in the testing protocol.

No manual corrections were made to the generated HTML before recording this evidence.