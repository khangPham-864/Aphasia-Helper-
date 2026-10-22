# C1 — Original Baseline

## Dataset Information

- **Dataset ID:** C1
- **Category:** Complex / Professional Page
- **Source:** The University of Queensland — Assessment Procedure
- **Source URL:** https://policies.uq.edu.au/document/view-current.php?id=184
- **Capture Date:** 6 September 2026
- **Capture Type:** Original webpage baseline

## Selection Rationale

This webpage contains formal policy language, professional terminology, complex sentence structures, numbered requirements, conditions, and detailed procedural information. It is used to evaluate whether simplification can reduce linguistic complexity while preserving policy meaning, factual accuracy, important requirements, and document structure.

## Baseline Evidence

- `C1-original.png` — screenshot of the original rendered webpage before simplification.
- `C1-original.html` — saved HTML source of the original webpage before simplification.

## Planned Comparison

The same baseline content will be evaluated under the three controlled simplification levels defined in `tests/tiered-prompts.md`:

- Level 1 — Strong simplification
- Level 2 — Moderate simplification
- Level 3 — Light simplification

The Original, Level 1, Level 2, and Level 3 outputs will be compared using the evaluation framework defined in `tests/metrics-framework.md` and `tests/testing-protocol.md`.

## Level 1 — Strong Simplification Evidence

- `C1-L1.html` — HTML output generated using the controlled Level 1 (Strong Simplification) prompt.
- `C1-L1.png` — screenshot of the rendered Level 1 output.

### Initial Observation

The Level 1 output applies strong language simplification to the UQ Assessment Procedure while retaining the main document structure and navigation.

Complex policy content is frequently divided into shorter and more direct sentences. Several headings and navigation labels are also simplified, such as "Main rules", "Detailed requirements", and "Meaning of terms". Important numerical information, policy sections, assessment requirements, tables, and major links remain present in the generated output.

The rendered page also retains much of the original UQ visual structure, including the header, navigation menu, document navigation, section hierarchy, and general page layout. This provides useful evidence for evaluating whether strong language simplification can improve readability while preserving important information and structural context.

The output will later be evaluated against the Original, Level 2, and Level 3 versions using the readability, semantic-preservation, visual, structural, and functionality criteria defined in the testing framework.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 2 — Moderate Simplification Evidence

- `C1-L2.html` — HTML output generated using the controlled Level 2 (Moderate Simplification) prompt.
- `C1-L2.png` — screenshot of the rendered Level 2 output.

### Initial Observation

The Level 2 output applies moderate language simplification to the UQ Assessment Procedure while preserving a substantial amount of the original information, terminology, document structure, and policy detail.

Long or complex policy statements are generally rewritten using clearer and more direct language, while necessary assessment terminology is retained. Important policy requirements, numerical information, deadlines, percentages, grading information, tables, document sections, and major links remain present in the generated output.

The rendered output preserves the main UQ policy-page structure, including the document title, breadcrumb navigation, document options, contents navigation, section hierarchy, tables, and overall two-column document layout. Some differences remain in the visual presentation of the UQ header and styling compared with the original webpage.

Compared with Level 1, Level 2 retains more detail and more of the original sentence structure while still reducing language complexity. This is consistent with the intended progression from Strong to Moderate simplification.

The output will later be compared with the Original, Level 1, and Level 3 versions using the readability, semantic-preservation, visual, structural, and functionality criteria defined in the testing framework.

No manual corrections were made to the generated HTML before recording this evidence.

## Level 3 — Light Simplification Evidence

- `C1-L3.html` — HTML output generated using the controlled Level 3 (Light Simplification) prompt.
- `C1-L3.png` — screenshot of the rendered Level 3 output.

### Initial Observation

The Level 3 output applies light simplification and preserves much of the original UQ Assessment Procedure visual presentation and document structure.

The rendered output retains the UQ header, breadcrumb navigation, document-version controls, left-side document navigation, section hierarchy, typography, and overall two-column policy layout. Compared with Levels 1 and 2, the Level 3 presentation remains visually closest to the original webpage.

However, inspection of the generated HTML identified significant information loss in later sections of the document. Some clauses and detailed policy content are omitted or replaced by substantially shorter summaries. For example, content following clause 127 is incomplete, several detailed grading and finalisation requirements are condensed, and parts of the supplementary-assessment section are not fully preserved.

This creates an important semantic-preservation issue despite the strong preservation of the original visual structure. The result demonstrates that lighter language simplification does not necessarily guarantee better preservation of complete source information.

The output will therefore be retained unchanged as raw testing evidence and evaluated against the Original, Level 1, and Level 2 versions using the readability, semantic-preservation, visual, structural, and functionality criteria defined in the testing framework.

No manual corrections were made to the generated HTML before recording this evidence.