# D1 — Original Baseline

## Dataset Information

- **Dataset ID:** D1
- **Category:** Action-Oriented Page
- **Source:** Brisbane City Council — Council Services and Requests
- **Source URL:** https://www.brisbane.qld.gov.au/online-services/council-services-and-requests
- **Capture Date:** 6 September 2026
- **Capture Type:** Original webpage baseline

## Selection Rationale

This webpage contains multiple service links, action-oriented navigation options, contact pathways, and service request entry points. It is used to evaluate whether simplification preserves important actions, destination links, functional information, and the findability of essential services.

## Baseline Evidence

- `D1-original.png` — screenshot of the original rendered webpage before simplification.
- `D1-original.html` — saved HTML source of the original webpage before simplification.

## Planned Comparison

The same baseline content will be evaluated under the three controlled simplification levels defined in `tests/tiered-prompts.md`:

- Level 1 — Strong simplification
- Level 2 — Moderate simplification
- Level 3 — Light simplification

The Original, Level 1, Level 2, and Level 3 outputs will be compared using the evaluation framework defined in `tests/metrics-framework.md` and `tests/testing-protocol.md`.

## Level 1 — Strong Simplification Evidence

- `D1-L1.html` — HTML output generated using the controlled Level 1 (Strong Simplification) prompt.
- `D1-L1.png` — screenshot of the rendered Level 1 output.

### Initial Observation

The Level 1 output applies strong simplification to the Brisbane City Council services and requests page.

The introductory information is divided into short and direct statements. Service names are also simplified where appropriate, making common actions such as contacting Council, changing contact details, reporting grass cutting, disputing a fine, and requesting Council information easier to identify.

The generated output retains a large range of Council services and requests, important navigation links, contact information, telephone numbers, interpreter information, and access to other Council services.

The rendered page substantially reduces the visual complexity of the original webpage. Important actions are presented prominently, with a clear heading structure, increased spacing, and large service links. This makes the main purpose of the page and commonly used actions easier to locate.

The output introduces noticeable changes to the original visual presentation and page structure. These changes will later be evaluated using the visual-complexity, layout-consistency, link-preservation, information-preservation, and functionality criteria defined in the testing framework.

The output will also be compared with the Original, Level 2, and Level 3 versions to determine whether the stronger simplification improves accessibility without unacceptable loss of information or functionality.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 2 — Moderate Simplification Evidence

- `D1-L2.html` — HTML output generated using the controlled Level 2 (Moderate Simplification) prompt.
- `D1-L2.png` — screenshot of the rendered Level 2 output.

### Initial Observation

The Level 2 output applies moderate simplification to the Brisbane City Council services and requests page while retaining a substantial amount of the original service information and page structure.

The introductory content is rewritten using clearer and more direct language. Service labels are simplified where appropriate, while more original terminology and detail are retained than in Level 1. Important Council services, the A–Z service list, contact information, telephone numbers, interpreter information, and major navigation links remain present.

The rendered output uses a clear content hierarchy with prominent headings, grouped popular services, readable spacing, and a structured service list. Compared with Level 1, Level 2 preserves more information and presents a denser layout while still reducing language complexity.

A visual-resource issue is visible in the rendered output because the Brisbane City Council logo does not load correctly when the generated HTML is opened locally. The output also contains share controls whose behaviour may differ from the original webpage when executed from a local HTML file. These issues will be retained as part of the raw testing evidence and assessed later under visual-resource, structural-integrity, link-preservation, and functionality criteria.

The output will be compared with the Original, Level 1, and Level 3 versions using the readability, semantic-preservation, visual, structural, and functionality criteria defined in the testing framework.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 3 — Light Simplification Evidence

- `D1-L3.html` — HTML output generated using the controlled Level 3 (Light Simplification) prompt.
- `D1-L3.png` — screenshot of the rendered Level 3 output.

### Initial Observation

The Level 3 output applies light simplification to the Brisbane City Council services and requests page while preserving a large amount of the original wording, service names, HTML structure, navigation, and supporting page content.

Compared with Levels 1 and 2, the Level 3 output remains closest to the original source content. Popular services, the full A–Z service list, Council contact information, telephone numbers, interpreter information, social links, footer information, and major navigation elements remain present.

However, the locally rendered output shows substantial visual-resource and styling problems. The Brisbane City Council logo does not load, and the original stylesheet and script resources are referenced using site-relative paths. When the generated HTML is opened as a local file, these resources cannot be resolved correctly. As a result, much of the page is displayed using default browser styling, and several original interface components lose their intended visual presentation.

This creates a significant contrast between semantic preservation and visual preservation. Level 3 retains more of the original content and structure, but its dependence on original website resources reduces the quality of the standalone rendered result.

These issues will be retained as part of the raw testing evidence and evaluated under visual-resource preservation, layout consistency, structural integrity, functionality, readability, and semantic-preservation criteria.

The output will be compared with the Original, Level 1, and Level 2 versions using the evaluation framework defined in the testing protocol.

No manual corrections were made to the generated HTML before recording this evidence.