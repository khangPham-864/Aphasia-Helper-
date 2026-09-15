> **Round 1 Baseline:** The results in this document were generated from outputs produced using the original tiered simplification prompts before the current prompt refinement. They are retained as baseline semantic and link-preservation evidence and should not be overwritten. Validation results for outputs generated using the refined prompts should be recorded separately as Round 2 evidence for comparison.
# Semantic and Link Preservation Results

## 1. Purpose

This document records structured validation of semantic preservation, factual accuracy, hallucination risk, and link preservation across the controlled webpage simplification outputs.

The evaluation compares each simplified output against the corresponding Original baseline.

The following conditions are evaluated for each dataset:

- Level 1 — Strong simplification
- Level 2 — Moderate simplification
- Level 3 — Light simplification

## 2. Evaluation Criteria

Each simplified output is reviewed against the following criteria.

### 2.1 Important Information Preservation

Check whether important information from the Original webpage remains available in the simplified output.

Examples include:

- important instructions
- warnings
- dates and deadlines
- numbers and percentages
- names and organisations
- contact details
- eligibility requirements
- important actions or services

### 2.2 Factual Accuracy

Check whether the simplified output preserves the factual meaning of the Original webpage.

A failure occurs when information is changed in a way that alters the original meaning.

### 2.3 Hallucination Detection

Check whether the simplified output introduces information that is not supported by the Original webpage.

Examples include:

- invented facts
- invented instructions
- invented warnings
- invented services
- invented eligibility requirements
- invented contact information

### 2.4 Link Preservation

Check whether important links from the Original webpage remain available and whether their destination URLs are preserved.

A simplified label may change, but the destination URL should not be invented or changed.

### 2.5 Functional and Structural Preservation

Check whether important forms, buttons, navigation elements, warnings, tables, or other essential webpage elements remain available where required.

## 3. Rating Method

Each criterion is recorded using:

- **Pass** — no important problem identified
- **Minor Issue** — a limited issue exists but essential meaning or use remains available
- **Fail** — important meaning, factual accuracy, link destination, or essential functionality is lost or changed

Observed problems must be recorded rather than manually corrected in the generated HTML.

## 4. Results

| Dataset | Level | Information Preservation | Factual Accuracy | Hallucination | Link Preservation | Structure / Functionality | Overall |
|---|---|---|---|---|---|---|---|
| A1 | L1 | Pass | Minor Issue | Minor Issue | Pass | Minor Issue | Pass with Minor Issues |
| A1 | L2 | Pass | Pass | Minor Issue | Minor Issue | Minor Issue | Pass with Minor Issues |
| A1 | L3 | Pass | Pass | Pass | Pass | Minor Issue | Pass with Minor Issues |
| B1 | L1 | Pass | Minor Issue | Pass | Pass | Minor Issue | Pass with Minor Issues |
| B1 | L2 | Pass | Pass | Minor Issue | Minor Issue | Minor Issue | Pass with Minor Issues |
| B1 | L3 | Pass | Pass | Pass | Pass | Minor Issue | Pass with Minor Issues |
| C1 | L1 | Pass | Minor Issue | Pass | Pass | Minor Issue | Pass with Minor Issues |
| C1 | L2 | Pass | Pass | Pass | Pass | Minor Issue | Pass with Minor Issues |
| C1 | L3 | Fail | Fail | Fail | Fail | Fail | Fail |
| D1 | L1 | Pass | Pass | Pass | Pass | Minor Issue | Pass with Minor Issues |
| D1 | L2 | Pass | Pass | Pass | Minor Issue | Minor Issue | Pass with Minor Issues |
| D1 | L3 | Pass | Pass | Pass | Pass | Pass | Pass |
| E1 | L1 | Pass | Pass | Pass | Minor Issue | Minor Issue | Pass with Minor Issues |
| E1 | L2 | Pass | Pass | Pass | Minor Issue | Minor Issue | Pass with Minor Issues |
| E1 | L3 | Pass | Pass | Pass | Pass | Minor Issue | Pass with Minor Issues |

## 5. Detailed Findings

Detailed observations for each dataset will be recorded below after comparison with the Original baseline.

### A1

All three simplification levels preserve the main purpose and critical information of the original UQ Final Grades webpage. Core information about grade meanings, GPA calculation, supplementary assessment, withheld grades, re-mark procedures, the 50% group re-mark requirement, administrative mistakes, and exceptional circumstances remains available across the three levels.

Level 1 provides the strongest simplification and preserves the important content links. However, several statements slightly alter the certainty or precision of the original wording, and some explanatory wording is introduced that was not explicitly present in the source. Level 1 also removes a substantial amount of the original navigation, search, footer, and interactive page structure. These issues are recorded as minor semantic and structural issues.

Level 2 preserves the core factual content accurately and retains considerably more webpage structure. However, URL-level comparison identified several non-core footer links whose destination URLs were changed or newly generated rather than preserved exactly from the source HTML. The important task-related links within the main Final Grades content remain preserved. This is recorded as a minor link-preservation and hallucination issue rather than a critical failure.

Level 3 provides the strongest preservation of the original webpage. The major factual information, important links, tables, search interface, navigation structure, and accordion-based content organisation are retained with only light language simplification. No material factual hallucination or modification of important link destinations was identified. Some original dynamic implementation details are not fully reproduced, so structural and functional preservation is recorded as a minor issue.

Overall, all three A1 outputs remain usable testing samples and are classified as Pass with Minor Issues. The comparison also demonstrates the intended tier behaviour: Level 1 prioritises simplification, while Level 3 prioritises preservation of the original language and webpage structure.

### B1

All three simplification levels preserve the critical medical purpose and safety information of the original Healthdirect Stroke webpage. The emergency instruction to call triple zero (000), the FAST stroke signs, stroke symptoms, TIA emergency advice, diagnosis, treatment, prevention information, support services, and important contact numbers remain available across Level 1, Level 2, and Level 3.

Level 1 provides the strongest reduction in language complexity. Critical emergency instructions and support information are preserved, including the instruction to call triple zero (000), the FAST test, the TIA warning, the 4.5-hour treatment information, StrokeLine, Healthdirect and interpreting-service contact details. However, some medical explanations are simplified to the point that their wording is less precise than the source. The output also removes substantial navigation, search, footer, and dynamic webpage structure. These are recorded as minor factual-precision and structural issues rather than critical failures.

Level 2 preserves the main medical information accurately and maintains more of the original webpage organisation. Critical emergency instructions, treatment information, prevention information, support services and contact details remain available. URL-level comparison identified a non-core footer destination that was introduced rather than preserved from the Original source. This is recorded as a minor hallucination and link-preservation issue. No critical medical link or emergency instruction was found to be affected.

Level 3 provides the strongest overall preservation of the Original webpage. Critical medical information, emergency instructions, treatment details, support resources, contact numbers, important links and substantially more of the original webpage structure are retained. No unsupported destination URL was identified in the URL comparison. Some original dynamic webpage implementation is still not fully reproduced, so structural and functional preservation is recorded as a minor issue.

Overall, all three B1 outputs are classified as Pass with Minor Issues. The results also demonstrate the intended tier behaviour: Level 1 produces the strongest language simplification, while Level 3 remains closest to the original medical language and webpage structure.

### C1

C1 uses the UQ Assessment Procedure as a complex policy-document test case. Because the source contains formal clauses, deadlines, percentages, grading rules, eligibility requirements and cross-references to other policies, semantic preservation is particularly important.

Level 1 preserves the complete clause sequence from 1 to 191 and retains the major policy requirements, numerical values and important destination links. Important requirements such as the 14-calendar-day re-mark timeframe, the 10% or one-grade moderation threshold, grading rules, supplementary assessment rules and grade descriptors remain available. Some formal policy language and qualifications are substantially compressed, so minor factual-precision and structural issues are recorded. No unsupported destination URLs were identified.

Level 2 also preserves the major policy requirements, deadlines, percentages and important links. Four introductory clause numbers associated with grading tables are no longer explicitly represented, but the corresponding grading information remains available in the output. This is treated as a structural preservation issue rather than a critical semantic omission. No unsupported destination URLs were identified.

Level 3 contains critical preservation failures. A continuous group of formal clause numbers, clauses 128–158, is no longer represented as individual clauses. This section of the Original contains important rules relating to re-mark moderation, replacement of original marks, grading descriptors, finalisation of grades, amendments to grades and supplementary assessment.

Level 3 also changes an important re-mark timeframe. The Original states that, where possible, a re-mark will be completed within 14 calendar days after approval. Level 3 instead states that the School or Faculty will normally tell the student the outcome within 21 calendar days after approval. This changes both the timeframe and the meaning of the policy requirement and is therefore recorded as a critical factual and hallucination failure.

An important policy destination relating to the Removal of Courses Due to Special Circumstances Procedure is also absent from Level 3. Because the missing and altered information affects formal student assessment rights and requirements, the Level 3 output is classified as Fail.

Overall, C1 demonstrates that improved readability cannot compensate for loss or alteration of critical policy information. Level 1 and Level 2 are classified as Pass with Minor Issues, while Level 3 fails the semantic-preservation acceptance criteria.

### D1

D1 uses the Brisbane City Council “Council services and requests” webpage as a service-directory test case. The page contains a large collection of service links, popular-service shortcuts, Council contact information, navigation elements, accessibility controls and supporting footer links.

Level 1 strongly simplifies the wording and page structure while preserving the core Council service content. All 76 unique destination links from the Original are preserved, including all 43 service-specific links. Important contact information, including the Council phone number and Interpreter Service number, also remains unchanged. No unsupported destination URLs were identified. However, several non-essential interactive and visual elements from the Original webpage are removed or substantially simplified. This is recorded as a minor structural and functionality issue.

Level 2 preserves the major Council services, all service-specific destination links, Council contact details and the main “Search all services” action. No unsupported destination URLs were introduced. Four social-media destination links from the Original footer are not preserved. Because these links are secondary to the primary Council-service purpose of the page, this is recorded as a minor link-preservation issue rather than a critical failure. Some original webpage interaction and presentation behaviour is also simplified.

Level 3 provides the strongest structural preservation of the three outputs. The major webpage sections, accessibility controls, share controls, popular services, complete service list, search-all-services action, footer information and destination links remain available. URL-level comparison identified no missing or newly introduced destination URLs. No critical factual or semantic changes were identified.

Overall, all three D1 outputs preserve the central purpose and service information of the Original webpage. Level 1 and Level 2 are classified as Pass with Minor Issues because of structural simplification and, for Level 2, loss of secondary social-media links. Level 3 is classified as Pass.

### E1

E1 uses the Healthdirect homepage as an interactive health-information and service-finder test case. The Original webpage includes urgent medical-help information, the Healthdirect hotline, the Symptom Checker, a health-service finder, health-topic navigation, search tools, government-health partners, account controls and several dynamic webpage components.

Level 1 strongly simplifies the language while preserving the critical health and safety information. The Healthdirect phone number, urgent instruction to call triple zero, Symptom Checker limitations, approximately six-minute completion time, health-service options, location search, Terms of Use and Privacy Policy remain available. No unsupported medical information was identified. However, the Original search-suggestion template link is replaced by a simplified search structure and several new same-page navigation anchors are introduced. The output also replaces complex dynamic widgets with simpler static form structures. These are recorded as minor link-preservation and structural/functionality issues.

Level 2 also preserves the critical safety information, including the Healthdirect hotline, triple-zero emergency instruction, Symptom Checker limitations, health-service finder, health-topic search and government-funded information. No material factual or medical hallucination was identified. As with Level 1, the Original dynamic search-suggestion template is replaced and new same-page navigation links are introduced. Some original dynamic interaction is simplified, so minor link-preservation and structural/functionality issues are recorded.

Level 3 provides the strongest preservation of the Original Healthdirect structure. The main navigation, search interface, tabbed health tools, Symptom Checker, service finder, hotline, government-health partners and supporting webpage structure remain available. Template placeholders such as {{label}}, {{url}} and {{prefLabel}} are present in the Original HTML and therefore are not treated as hallucinated content. However, these placeholders may become visible when the simplified HTML is opened outside the full Healthdirect JavaScript environment. This is recorded as a minor structural and functionality issue rather than a semantic or hallucination failure.

The Join and Sign in destinations are also retained in Level 3 through button navigation rather than anchor elements, so they are not treated as missing links.

Overall, all three E1 outputs preserve the core safety, health-information and service-finder purpose of the Original webpage. Level 1, Level 2 and Level 3 are classified as Pass with Minor Issues.

## 6. Interpretation

Readability improvement alone is not considered sufficient evidence of successful simplification.

Outputs must also preserve essential meaning, factual information, important links, and required webpage functionality.

Critical semantic or factual failures cannot be compensated for by a lower FKGL or shorter sentence length.