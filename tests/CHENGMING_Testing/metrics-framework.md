# Simplification Evaluation Metrics Framework

## 1. Objective

This document defines the quantitative and qualitative metrics used to evaluate webpage simplification in the Aphasia Helper project.

---

## 2. Readability Evaluation

### 2.1 Flesch-Kincaid Grade Level (FKGL)

#### Purpose

The Flesch-Kincaid Grade Level (FKGL) will be used as a quantitative readability metric to estimate the reading difficulty of the textual content before and after simplification.

In this project, FKGL will help determine whether the tiered simplification prompts produce measurable reductions in reading difficulty.

#### Measurement Method

FKGL is calculated using average sentence length and average syllables per word:

FKGL = 0.39 × (total words / total sentences)
     + 11.8 × (total syllables / total words)
     - 15.59

A lower FKGL score generally represents text that requires a lower reading grade level.

For each test webpage, FKGL will be measured for:

- Original content
- Level 1 simplified content
- Level 2 simplified content
- Level 3 simplified content

Only the visible textual content of the webpage should be evaluated. HTML tags and other non-visible markup should not be treated as readable text.

#### Intended Use in This Project

FKGL will be used to:

1. Establish the readability baseline of the original webpage.
2. Measure the change in readability after simplification.
3. Compare the readability produced by Level 1, Level 2, and Level 3 prompts.
4. Determine whether the prompt tiers produce distinguishable levels of simplification.
5. Support quantitative comparison alongside other language, semantic, visual, and expert-evaluation metrics.

The strongest simplification tier is expected to produce the lowest reading grade level, while lighter simplification should remain closer to the original content.

The project's existing expert research suggests approximately Year 5 reading level as an important reference point for highly simplified content. This will be treated as a design target to investigate rather than, by itself, proof that an output is aphasia-friendly.

#### Interpretation

FKGL results will be interpreted comparatively rather than used as the sole measure of success.

The expected general relationship is:

Level 1 FKGL < Level 2 FKGL < Level 3 FKGL < Original FKGL

This relationship represents the intended simplification ordering. Individual results may vary depending on the source webpage and must also satisfy semantic-preservation and accessibility requirements.

#### Limitations

FKGL does not directly measure whether a person with aphasia can understand the content.

It does not evaluate:

- preservation of meaning
- factual accuracy
- hallucinated information
- clarity of information relationships
- webpage layout
- typography
- images or icons
- visual complexity
- link functionality
- individual differences in comprehension

FKGL is therefore treated as one quantitative readability indicator within the broader testing framework, rather than a standalone measure of aphasia accessibility.

Readability results can also vary depending on text extraction, formatting, sample size, and the implementation used to calculate the score. The same extraction and calculation procedure should therefore be used for all Original, Level 1, Level 2, and Level 3 samples.

---

## 3. Visual and Structural Evaluation

### 3.1 pyaesthetics

#### Purpose

pyaesthetics will be used as a supporting quantitative visual-analysis tool for comparing the rendered appearance of original and simplified webpages.

Unlike Flesch-Kincaid, which evaluates textual readability, pyaesthetics analyses visual features of still images. In this project, rendered webpage screenshots can therefore be used as the input for visual comparison.

#### Measurement Method

For each selected test webpage, screenshots will be captured under consistent display conditions for:

- Original webpage
- Level 1 simplified webpage
- Level 2 simplified webpage
- Level 3 simplified webpage

pyaesthetics can extract multiple visual features from still images, including:

- visual complexity
- brightness
- contrast
- saturation
- colorfulness
- symmetry
- visual and textual area
- ratio between visual and textual areas
- number of images

The same screenshot dimensions, viewport conditions, and analysis procedure should be used across all versions of the same webpage.

#### Intended Use in This Project

The primary purpose of pyaesthetics in this project is to support quantitative comparison of visual characteristics before and after webpage simplification.

Visual complexity is particularly relevant because the project aims to reduce unnecessary visual load and make information easier to process.

Selected pyaesthetics features may be used to:

1. Compare visual complexity between original and simplified webpages.
2. Identify whether different simplification tiers produce measurable visual changes.
3. Compare the balance between textual and visual content.
4. Supplement expert evaluation of layout clarity and visual accessibility.
5. Provide quantitative evidence alongside readability and semantic-preservation metrics.

pyaesthetics will be treated as a supporting visual-analysis tool rather than a direct measure of aphasia accessibility.

#### Interpretation

pyaesthetics outputs will be interpreted comparatively.

For each webpage, the original screenshot will provide a baseline and the Level 1, Level 2, and Level 3 screenshots will be compared against that baseline.

A reduction in an individual visual-complexity measure may support evidence that a simplified page is visually less complex. However, lower visual complexity will not automatically be interpreted as better accessibility.

The results must be considered together with expert evaluation because a visually simpler page may still have poor information hierarchy, confusing icons, missing content, or inappropriate relationships between text and images.

#### Limitations

pyaesthetics analyses visual features of still images and does not directly evaluate HTML semantics, webpage functionality, or user comprehension.

It cannot independently determine whether:

- a webpage is understandable for a person with aphasia
- important information has been preserved
- the meaning of the original content remains accurate
- links and interactive elements remain functional
- information is logically organised
- icons are meaningful to the intended user
- the simplified page is easier for an individual user to understand

Results may also be affected by screenshot dimensions, viewport size, rendering conditions, dynamic webpage content, and other visual differences unrelated to simplification.

For this reason, pyaesthetics will be used as a supporting quantitative metric and its results will be combined with readability measures, semantic-preservation checks, functional validation, and expert qualitative evaluation.

---

## 4. Additional Quantitative Metrics

Flesch-Kincaid will not be used alone. Additional quantitative language metrics will be collected to provide a more direct description of how the tiered prompts change the source content.

### 4.1 Average Sentence Length

#### Purpose

Average Sentence Length (ASL) measures the average number of words contained in each sentence.

Short and simple sentences are an important characteristic of aphasia-friendly written information. This metric will therefore be used to determine whether simplification reduces sentence length in a measurable way.

#### Measurement Method

Average Sentence Length will be calculated as:

ASL = total words / total sentences

The metric will be recorded for:

- Original content
- Level 1 simplified content
- Level 2 simplified content
- Level 3 simplified content

#### Expected Result

The stronger simplification tiers are expected to produce shorter average sentence lengths.

The intended general relationship is:

Level 1 ASL < Level 2 ASL < Level 3 ASL < Original ASL

For strong simplification, approximately five words per sentence will be treated as an aphasia-friendly design reference rather than an absolute pass/fail requirement.

---

### 4.2 Vocabulary Complexity

#### Purpose

Vocabulary Complexity evaluates whether difficult, uncommon, technical, abstract, or unnecessarily complex words are reduced during simplification.

This metric complements Flesch-Kincaid because readability formulas alone cannot fully describe whether the vocabulary selected by the model is appropriate for the intended audience.

#### Measurement Method

The evaluation will examine changes in:

- difficult or uncommon words
- jargon
- unexplained acronyms
- unnecessarily technical language
- abstract or figurative expressions
- unnecessarily long or complex words

Where a technical or unfamiliar term is essential to the meaning of the webpage, the preferred behaviour is to retain the term and provide a short plain-language explanation rather than remove important information.

#### Expected Result

Level 1 should use the simplest vocabulary.

Level 2 should provide moderate vocabulary simplification.

Level 3 should preserve more of the original terminology while simplifying unnecessarily difficult language.

All levels must preserve the original meaning.

---

### 4.3 Content Length

#### Purpose

Content Length measures how the amount of textual information changes after simplification.

The purpose of this metric is to identify excessive expansion or excessive deletion rather than to assume that shorter content is automatically better.

#### Measurement Method

Total visible word count will be recorded for:

- Original content
- Level 1 simplified content
- Level 2 simplified content
- Level 3 simplified content

The percentage change from the original content will also be recorded.

Percentage Change = ((simplified word count - original word count) / original word count) × 100

#### Interpretation

A reduction in word count may indicate that unnecessary wording has been removed.

However, a lower word count is not automatically a successful result.

Content reduction must not cause:

- loss of important information
- loss of instructions
- loss of warnings
- loss of contact information
- loss of dates, numbers, or factual details
- changes to the intended meaning

Similarly, unnecessary expansion may increase cognitive load even when the language itself is simpler.

Content Length will therefore be interpreted together with semantic-preservation metrics and expert evaluation.

#### Expected Result

Simplified content should reduce unnecessary linguistic complexity without removing essential information.

Differences between Level 1, Level 2, and Level 3 should reflect their intended simplification intensity while maintaining semantic completeness.
---

## 5. Semantic Preservation Metrics

Semantic preservation is a mandatory requirement for all simplification levels.

A simplified webpage must become easier to process without changing the essential meaning of the original content. Readability improvement alone will not be considered sufficient evidence of successful simplification.

### 5.1 Important Information Preservation

#### Purpose

This metric evaluates whether essential information from the original webpage remains available after simplification.

Important information may include:

- main ideas
- instructions
- warnings
- eligibility requirements
- dates and times
- prices
- names
- addresses
- phone numbers
- email addresses
- opening hours
- important actions
- other information required to understand or use the webpage

#### Measurement Method

Before simplification, important information items will be identified from the original webpage.

The simplified output will then be checked against this reference list.

Each information item will be recorded as:

- Preserved
- Partially Preserved
- Missing
- Incorrectly Modified

#### Expected Result

All critical information should be preserved across Level 1, Level 2, and Level 3.

A lower readability level must not be achieved by deleting information required to understand or use the webpage.

---

### 5.2 Factual Accuracy

#### Purpose

Factual Accuracy evaluates whether information retained in the simplified webpage remains consistent with the original webpage.

#### Measurement Method

Original and simplified content will be compared for changes to factual information, including:

- numbers
- dates
- times
- prices
- names
- locations
- contact details
- quantities
- conditions
- instructions
- warnings

Factual changes will be recorded and reviewed.

#### Expected Result

Simplification should not alter factual information.

Changes to wording are acceptable when meaning is preserved, but changes to the underlying facts are not acceptable.

A critical factual alteration will be treated as a failure regardless of improvements in readability.

---

### 5.3 Hallucination Detection

#### Purpose

Hallucination Detection identifies information introduced by the language model that is not supported by the original webpage.

#### Measurement Method

The simplified output will be compared with the original source to identify unsupported additions.

Potential hallucinations include:

- invented facts
- invented instructions
- invented warnings
- invented contact information
- invented dates or numbers
- invented services or eligibility conditions
- unsupported explanations presented as factual information

Each suspected hallucination will be recorded and manually reviewed.

#### Expected Result

The simplified output should contain no unsupported factual claims.

Helpful rewording or explanation may be acceptable when it does not introduce new factual claims or alter the meaning of the source.

Critical hallucinations will result in test failure.

---

### 5.4 Link Preservation

#### Purpose

Link Preservation evaluates whether important hyperlinks remain available and correctly connected to their original destinations after HTML simplification.

This directly evaluates the existing prompt requirement that links must be preserved and functional.

#### Measurement Method

For each test webpage, important hyperlinks will be identified before simplification.

The simplified webpage will then be checked for:

- presence of the link
- preservation of the destination URL
- meaningful link text or representation
- basic link functionality

Original and simplified link information will be compared.

#### Expected Result

Important links should remain present and point to the correct destination.

Simplifying the visible link text is acceptable when it improves clarity and does not change the destination or intended meaning.

Removal, corruption, or incorrect modification of an essential link will be treated as a failure.

---

### 5.5 Semantic Preservation Interpretation

Semantic preservation will be evaluated independently from readability improvement.

A simplified output will not be considered successful solely because it achieves a lower Flesch-Kincaid Grade Level or shorter sentence length.

Successful simplification requires both:

1. measurable improvement in accessibility or readability; and
2. preservation of essential meaning and factual information.

This prevents aggressive simplification from receiving a positive evaluation when readability improves at the cost of information accuracy or completeness.

---

## 6. Visual and Accessibility Metrics

Visual and accessibility evaluation will determine whether webpage simplification improves the presentation and organisation of information without introducing new usability barriers.

These metrics complement the quantitative visual features collected through pyaesthetics.

### 6.1 Visual Complexity

#### Purpose

Visual Complexity evaluates whether the simplified webpage reduces unnecessary visual load and presents information in a clearer form.

#### Measurement Method

Original and simplified webpages will be compared using:

- selected pyaesthetics visual-complexity features
- amount and density of visible content
- separation between content sections
- use of whitespace
- number and arrangement of visual elements
- expert qualitative evaluation

All screenshots used for quantitative comparison should be captured under consistent viewport and rendering conditions.

#### Expected Result

Simplified webpages should reduce unnecessary visual complexity where appropriate.

However, lower visual complexity alone will not automatically be considered better. Essential information, meaningful images, controls, and webpage functionality must still be preserved.

---

### 6.2 Layout Consistency

#### Purpose

Layout Consistency evaluates whether information is presented using predictable and consistent visual patterns.

#### Measurement Method

The evaluation will check consistency in:

- headings
- typography
- content sections
- spacing
- cards or information groups
- buttons and controls
- icons
- placement of similar types of information

#### Expected Result

Simplified webpages should use a clear and consistent visual hierarchy.

Elements with similar purposes should be presented consistently, and simplification should not introduce unnecessary or unpredictable layout changes.

---

### 6.3 Information Grouping and Meaningful Sequence

#### Purpose

This metric evaluates whether related information is clearly grouped and presented in a meaningful and predictable sequence.

#### Measurement Method

The evaluation will check whether:

- related headings, text, links, and visual content are clearly grouped
- different information groups are clearly separated
- information follows a meaningful sequence
- relationships between related information remain clear

#### Expected Result

Simplified webpages should make information relationships and reading order clear without removing essential content.

---

### 6.4 Important Information Findability

#### Purpose

Important Information Findability evaluates whether users can easily identify and locate the most important information and actions on the simplified webpage.

Important information may include:

- contact details
- phone numbers
- email addresses
- addresses
- opening hours
- warnings
- instructions
- important links
- primary actions
- help information

#### Measurement Method

Important information will first be identified on the original webpage.

The simplified versions will then be evaluated to determine whether this information is:

- preserved
- visually identifiable
- logically grouped
- easy to locate
- clearly labelled

Expert evaluation will be used to assess whether the simplified presentation improves information findability.

#### Expected Result

Important information should be at least as easy to locate as in the original webpage and should ideally become easier to identify in the stronger simplification tiers.

No important information should become hidden or difficult to locate as a result of simplification.

---

### 6.5 Link, Icon, and Visual Cue Clarity

#### Purpose

Link, Icon, and Visual Cue Clarity evaluates whether links, icons, and other visual cues support understanding rather than introduce ambiguity or additional cognitive load.

#### Measurement Method

Links, icons, and visual cues will be evaluated for:

- clarity and relevance
- consistency
- familiarity
- proximity to related text or controls
- meaningful use of icons with text
- whether important links are clearly identifiable
- whether link presentation relies unnecessarily on underlining alone
- potential ambiguity or unnecessary visual clutter

Expert qualitative evaluation will be used where interpretation cannot be determined reliably through automated metrics.

#### Expected Result

Links, icons, and visual cues should have a clear and consistent relationship with the associated text, action, or information.

They should not introduce misleading meaning, replace essential textual information without sufficient context, or create unnecessary visual clutter.

---

### 6.6 Visual and Accessibility Interpretation

Visual accessibility will not be determined by a single automated score.

Successful visual simplification should demonstrate an appropriate combination of:

1. manageable visual complexity;
2. consistent layout and information hierarchy;
3. improved or preserved information findability;
4. meaningful and understandable visual cues; and
5. preservation of essential content and functionality.

Quantitative visual measures will therefore be interpreted together with expert qualitative evaluation.

---

## 7. Expert Evaluation Metrics

Expert qualitative evaluation will be used to assess aspects of simplification that cannot be reliably determined through automated readability or visual metrics alone.

The same evaluation criteria will be applied to the Original, Level 1, Level 2, and Level 3 samples to support consistent comparison.

### 7.1 Expert Rating Dimensions

Experts will evaluate the following dimensions:

1. Language Clarity
2. Ease of Reading
3. Semantic Preservation
4. Important Information Preservation
5. Information Findability
6. Layout Clarity
7. Icon and Visual Cue Clarity
8. Overall Aphasia Suitability

### 7.2 Rating Scale

Each applicable dimension will use a consistent 1–5 rating format:

- 1 = Very Poor
- 2 = Poor
- 3 = Acceptable
- 4 = Good
- 5 = Very Good

A "Not Applicable" option may be used when a criterion does not apply to a particular webpage.

Experts should also provide short qualitative comments to explain important ratings, problems, or observations.

### 7.3 Language Clarity

Evaluate whether the language is direct, understandable, and free from unnecessary complexity.

Expected successful outputs should use clear wording appropriate to the intended simplification level.

### 7.4 Ease of Reading

Evaluate whether sentences, vocabulary, and overall textual presentation make the content easier to process.

This rating complements quantitative readability measures such as Flesch-Kincaid Grade Level and Average Sentence Length.

### 7.5 Semantic Preservation

Evaluate whether the simplified content communicates the same essential meaning as the original webpage.

Major changes to meaning should be recorded as critical issues.

### 7.6 Important Information Preservation

Evaluate whether information required to understand or use the webpage remains available after simplification.

Missing critical information should be recorded separately even if the overall rating is otherwise positive.

### 7.7 Information Findability

Evaluate whether important information and actions are easy to identify and locate.

Examples include contact details, instructions, warnings, important links, opening hours, locations, and primary actions.

### 7.8 Layout Clarity

Evaluate whether the visual hierarchy, grouping, spacing, and organisation of content support understanding.

The simplified page should not introduce unnecessary visual confusion or inconsistent structure.

### 7.9 Icon and Visual Cue Clarity

Evaluate whether icons, images, and other visual cues have clear and appropriate meanings.

Ambiguous, misleading, or unnecessary visual elements should be identified in qualitative comments.

### 7.10 Overall Aphasia Suitability

Experts will provide an overall judgement of how suitable the output appears for the intended aphasia-support context.

This rating should consider language, information preservation, visual presentation, and cognitive accessibility together rather than relying on a single metric.

### 7.11 Expert Evaluation Interpretation

Expert ratings will be analysed together with quantitative metrics.

A high readability score alone will not override critical problems such as:

- loss of essential meaning
- factual errors
- hallucinated information
- missing important information
- broken essential links
- misleading visual cues

Where multiple experts participate, individual ratings should be collected using the same criteria before results are consolidated.

Differences between expert ratings should be documented rather than silently removed.

Quantitative scores and qualitative comments will both be retained as testing evidence.

---

## 8. Final Metrics Selection

The final evaluation framework combines quantitative metrics, structured manual validation, and expert qualitative evaluation.

No single metric will be used independently to determine whether a simplified webpage is successful.

### 8.1 Final Metrics Framework

| Evaluation Category | Metric | Evaluation Method | Primary Purpose |
|---|---|---|---|
| Readability | Flesch-Kincaid Grade Level (FKGL) | Quantitative / Automated | Measure changes in estimated reading difficulty |
| Readability | Average Sentence Length (ASL) | Quantitative / Automated | Measure whether sentences become shorter |
| Language | Vocabulary Complexity | Structured Review | Evaluate reduction of difficult, technical, or unnecessarily complex language |
| Content | Content Length | Quantitative / Automated | Measure changes in visible word count and identify excessive deletion or expansion |
| Semantic Preservation | Important Information Preservation | Structured Manual Review | Determine whether essential information remains available |
| Semantic Preservation | Factual Accuracy | Structured Manual Review | Detect incorrect changes to facts, numbers, dates, names, instructions, or conditions |
| Semantic Preservation | Hallucination Detection | Structured Manual Review | Detect unsupported information introduced during simplification |
| Structure | Link Preservation | Technical / Manual Validation | Confirm that important links remain present and point to the correct destinations |
| Visual | pyaesthetics Visual Features | Quantitative / Automated | Compare selected visual characteristics of rendered webpage screenshots |
| Accessibility | Visual Complexity | Quantitative + Expert Review | Evaluate whether unnecessary visual load is reduced appropriately |
| Accessibility | Layout Consistency | Expert / Structured Review | Evaluate consistency of hierarchy, spacing, and presentation |
| Accessibility | Information Grouping and Meaningful Sequence | Expert / Structured Review | Evaluate whether related information is clearly grouped and presented in a meaningful order |
| Accessibility | Important Information Findability | Expert / Structured Review | Evaluate whether important information and actions are easy to locate |
| Accessibility | Link, Icon, and Visual Cue Clarity | Expert Review | Evaluate whether links and visual cues support understanding without introducing ambiguity |
| Overall Accessibility | Overall Aphasia Suitability | Expert Review | Provide an integrated expert judgement of the simplified output |

### 8.2 Evaluation Method Groups

The final metrics are organised into four complementary evaluation methods.

#### A. Automated Quantitative Evaluation

This group includes:

- Flesch-Kincaid Grade Level
- Average Sentence Length
- Content Length
- selected pyaesthetics visual features

These metrics provide repeatable numerical evidence for comparison between Original, Level 1, Level 2, and Level 3 outputs.

#### B. Structured Language and Semantic Review

This group includes:

- Vocabulary Complexity
- Important Information Preservation
- Factual Accuracy
- Hallucination Detection

These checks evaluate aspects that cannot be safely determined from readability scores alone.

#### C. Technical and Structural Validation

This group includes:

- Link Preservation
- preservation of essential webpage content
- basic output usability
- visual and structural integrity

These checks determine whether simplification damages important webpage content or structure.

#### D. Expert Qualitative Evaluation

This group includes:

- Language Clarity
- Ease of Reading
- Semantic Preservation
- Important Information Preservation
- Information Findability
- Layout Clarity
- Icon and Visual Cue Clarity
- Overall Aphasia Suitability

Expert evaluation provides human judgement for accessibility characteristics that automated metrics cannot reliably determine.

### 8.3 Evaluation Principle

A successful simplified output must demonstrate improvement in readability or accessibility while maintaining semantic and factual integrity.

The evaluation will therefore follow this principle:

**Successful Simplification = Readability Improvement + Semantic Preservation + Structural Integrity + Acceptable Expert Evaluation**

Improvement in one category must not compensate for a critical failure in another category.

For example, an output with a substantially lower Flesch-Kincaid Grade Level will still fail if it:

- removes critical information
- changes important facts
- introduces hallucinated information
- breaks an essential link
- significantly changes the intended meaning

### 8.4 Comparison Structure

For each selected test webpage, results will be organised using the following comparison structure:

| Metric | Original | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| FKGL | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Average Sentence Length | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Content Length | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Vocabulary Complexity | Baseline | Structured review | Structured review | Structured review |
| Important Information Preservation | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Factual Accuracy | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Hallucination Detection | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Link Preservation | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Visual Metrics | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Expert Evaluation | Baseline | Pending | Pending | Pending |

This structure will allow the three simplification tiers to be compared against the same original webpage baseline. Current dataset-specific results are documented in `quantitative-results.md`, `semantic-validation-results.md`, and `visual-metrics-results.md`.

### 8.5 Current Framework Status

The metrics framework and the intended Level 1, Level 2, and Level 3 simplification behaviours are now defined.

Universal, level-specific, and critical failure conditions are documented in `testing-protocol.md`.

Exact numerical thresholds remain provisional and should be refined only after representative samples have been generated and evaluated.

This allows thresholds to be informed by observed prompt behaviour, quantitative results, and expert feedback rather than being selected arbitrarily before testing evidence is available.

---

## 9. Research References

The metrics framework was informed by external readability, text-simplification, visual-analysis, and cognitive-accessibility research in addition to the project's own expert findings.

### 9.1 Readability

Jindal, P. and MacDermid, J. C. (2017). *Assessing reading levels of health information: Uses and limitations of Flesch formula*. Education for Health, 30(1), 84–88.

This research supports the use of Flesch-Kincaid as a simple readability indicator while highlighting that readability formulas do not account for factors such as layout, images, typography, individual comprehension, or prior knowledge.

### 9.2 Visual Analysis

Gabrieli, G. et al. *pyaesthetics: A Python package for the quantitative analysis of visual aesthetics of still images*.

The pyaesthetics package supports extraction of visual characteristics including visual complexity, brightness, contrast, saturation, colorfulness, symmetry, image count, and visual/textual area measures.

### 9.3 Factuality in Text Simplification

Devaraj, A., Sheffield, W., Wallace, B. C., and Li, J. J. (2022). *Evaluating Factuality in Text Simplification*. Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics, 7331–7345. DOI: 10.18653/v1/2022.acl-long.506

This research demonstrates that automated text simplification may introduce unsupported information or omit important information, supporting the inclusion of Factual Accuracy, Hallucination Detection, and Important Information Preservation in this framework.

### 9.4 Cognitive Accessibility

World Wide Web Consortium (W3C), Web Accessibility Initiative. *Cognitive Accessibility Guidance: Supplemental Guidance to WCAG 2*.

Relevant guidance includes:

- helping users find important information
- using clear and understandable page structure
- maintaining consistent visual design
- using familiar and unambiguous icons
- reducing unnecessary cognitive load

The W3C material is used as supporting cognitive-accessibility guidance and is not treated as a standalone aphasia-specific evaluation standard.

### 9.5 Project Expert Findings

The project's prior expert research and prototype feedback also informed the selection of language, layout, information-findability, and visual-support criteria.

Internal project evidence should be linked to the relevant interview, research, or prototype-feedback documentation where available.