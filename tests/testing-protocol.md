# Aphasia Helper Simplification Testing Protocol

## 1. Purpose

This testing protocol defines how the Aphasia Helper project's webpage simplification outputs will be evaluated.

The evaluation focuses on three major dimensions:

1. Language Readability
2. Semantic Preservation
3. Visual and Structural Accessibility

The protocol is designed to evaluate different levels of simplification using quantitative metrics and expert qualitative evaluation.

---

## 2. Testing Scope

The testing process will compare:

- Original webpage content
- Level 1 simplification
- Level 2 simplification
- Level 3 simplification

All simplification levels must preserve essential meaning, factual information, links, and important webpage content.

---

## 3. Evaluation Dimensions

### 3.1 Language Readability

Evaluate whether simplified content is easier to read and understand.

### 3.2 Semantic Preservation

Evaluate whether important meaning and factual information are preserved after simplification.

### 3.3 Visual and Structural Accessibility

Evaluate whether the simplified webpage uses clear information grouping, meaningful sequence, consistent layout, accessible links and visual cues, and makes critical information easy to find.

---

## 4. Metrics Framework

The evaluation framework combines quantitative metrics, structured validation, and expert qualitative evaluation.

Detailed metric definitions, measurement methods, intended uses, interpretations, and limitations are documented in `metrics-framework.md`.

### 4.1 Language and Readability Metrics

Language and readability will be evaluated using:

- Flesch-Kincaid Grade Level (FKGL)
- Average Sentence Length (ASL)
- Vocabulary Complexity
- Content Length

These metrics are used to determine whether the tiered prompts produce measurable and distinguishable reductions in textual complexity.

### 4.2 Semantic Preservation Metrics

Semantic integrity will be evaluated through:

- Important Information Preservation
- Factual Accuracy
- Hallucination Detection
- Link Preservation

These checks ensure that improved readability is not achieved by deleting essential information, changing facts, introducing unsupported information, or damaging important links.

### 4.3 Visual and Structural Metrics

Visual and structural accessibility will be evaluated using:

- selected pyaesthetics visual features
- Visual Complexity
- Layout Consistency
- Information Grouping and Meaningful Sequence
- Important Information Findability
- Meaningful Image Preservation
- Link, Icon, and Visual Cue Clarity

Automated visual measures will be interpreted together with structured and expert evaluation rather than treated as standalone indicators of aphasia accessibility.

### 4.4 Expert Evaluation

Expert qualitative evaluation will complement the quantitative and structured metrics.

The core expert-evaluation dimensions include:

- Language Clarity
- Ease of Reading
- Semantic Preservation
- Important Information Preservation
- Information Findability
- Layout Clarity
- Icon and Visual Cue Clarity
- Overall Aphasia Suitability

### 4.5 Evaluation Principle

No single metric will independently determine whether a simplified output is successful.

The framework follows the principle:

**Successful Simplification = Readability Improvement + Semantic Preservation + Structural Integrity + Acceptable Expert Evaluation**

A positive result in one category cannot compensate for a critical failure in another category.

---

## 5. Tiered Simplification Prompts

Three simplification tiers will be evaluated to determine how different levels of language and structural simplification affect readability, information preservation, and accessibility.

All three tiers share the same mandatory requirements:

- preserve the essential meaning of the original webpage
- preserve important factual information
- preserve important links and their destinations
- preserve essential instructions, warnings, dates, numbers, names, and contact details
- avoid introducing unsupported factual information
- use clear and direct language
- return usable HTML without additional commentary
- maintain important webpage content and functionality where possible

The primary difference between the three tiers is the intensity of simplification.

### 5.1 Level 1 — Strong Simplification

#### Target

Level 1 provides the strongest level of simplification and is intended to produce content that is substantially easier to process.

#### Language Requirements

Level 1 should:

- use very short sentences
- aim for approximately five words per sentence where practical
- communicate one main idea per sentence
- use common and familiar words wherever possible
- replace unnecessarily difficult words with simpler alternatives
- avoid jargon and unexplained acronyms
- avoid metaphors, idioms, and unnecessarily abstract language
- avoid ambiguous pronouns where the intended person or object can be named directly
- explain essential unfamiliar terms using short plain-language explanations
- divide complex information into smaller and clearer units
- aim for approximately Year 5 readability where practical without removing or changing essential information

#### Structural Requirements

Level 1 may substantially reorganise presentation when this improves clarity.

It should:

- clearly separate different ideas into sections, cards, or information groups where appropriate
- keep related information clearly grouped
- use a meaningful and consistent information sequence and layout
- make critical information, important actions, contact details, and key links easy to find
- reduce unnecessary visual or textual clutter
- preserve meaningful images that support understanding
- use meaningful and consistent icons with text where they improve recognition
- avoid relying only on underlining to identify important links where presentation can be safely improved

#### Expected Result

Level 1 should produce the lowest overall reading difficulty of the three tiers while preserving all essential information and meaning.

---

### 5.2 Level 2 — Moderate Simplification

#### Target

Level 2 provides a balanced level of simplification.

It aims to make content noticeably easier to understand while preserving more of the original wording and structure than Level 1.

#### Language Requirements

Level 2 should:

- shorten unnecessarily long sentences
- reduce complex sentence structures
- use common vocabulary where appropriate
- simplify difficult wording
- reduce unnecessary jargon and acronyms
- clarify ambiguous references
- separate information when multiple ideas make a sentence difficult to process
- retain necessary terminology when removing it would reduce accuracy

#### Structural Requirements

Level 2 may moderately reorganise content where this improves readability or information findability.

It should preserve the general structure of the original webpage where that structure is already clear.

#### Expected Result

Level 2 should produce a measurable readability improvement compared with the original webpage while retaining more original language and structure than Level 1.

Its overall simplification intensity should fall between Level 1 and Level 3.

---

### 5.3 Level 3 — Light Simplification

#### Target

Level 3 provides the lightest level of simplification.

It is intended to reduce unnecessary complexity while keeping the simplified webpage close to the original content and presentation.

#### Language Requirements

Level 3 should:

- preserve most original wording
- simplify clearly difficult or unnecessarily complex vocabulary
- shorten sentences only when their structure creates unnecessary difficulty
- preserve technical or professional terminology when it is important to meaning
- clarify obvious ambiguity
- remove unnecessary linguistic complexity without substantially rewriting simple content

#### Structural Requirements

Level 3 should preserve the original webpage structure wherever possible.

Structural changes should be limited to cases where the existing presentation creates a clear accessibility or comprehension problem.

#### Expected Result

Level 3 should remain the closest to the original webpage while still producing a measurable reduction in unnecessary language complexity.

---

### 5.4 Expected Tier Ordering

The intended simplification ordering is:

**Level 1 = Strong Simplification**

**Level 2 = Moderate Simplification**

**Level 3 = Light Simplification**

For readability measures such as Flesch-Kincaid Grade Level and Average Sentence Length, the expected general relationship is:

**Level 1 < Level 2 < Level 3 < Original**

This is an expected trend rather than an absolute rule for every individual webpage.

All three levels must satisfy the same semantic-preservation and factual-accuracy requirements.

A stronger level of simplification must not achieve better readability by removing essential information or changing the original meaning.

---

### 5.5 Tier Differentiation Requirement

The three prompts will be considered successfully differentiated when their outputs demonstrate consistent and explainable differences in simplification intensity across the testing dataset.

If the three levels repeatedly produce substantially similar outputs, or if their simplification order is inconsistent, the tiered prompt design should be reviewed and refined.

---

## 6. Testing Dataset

A representative testing dataset will be used to evaluate the three simplification tiers across different types of webpage complexity.

Each selected webpage will be evaluated in four versions:

- Original
- Level 1 — Strong Simplification
- Level 2 — Moderate Simplification
- Level 3 — Light Simplification

### 6.1 Dataset Categories

The initial dataset should represent five types of webpages:

1. **Simple Informational Page**
   Used to identify unnecessary over-simplification when the original content is already relatively accessible.

2. **Dense Informational Page**
   Used to test sentence simplification, information grouping, readability improvement, and preservation of dense information.

3. **Complex or Professional Information Page**
   Used to test difficult vocabulary, jargon, technical terminology, complex sentences, factual accuracy, and semantic preservation.

4. **Action-Oriented Information Page**
   Used to test preservation and findability of practical information such as instructions, contact details, dates, links, warnings, and user actions.

5. **Visually Complex Page**
   Used to test visual complexity, layout consistency, information grouping, image preservation, visual cues, and information findability.

### 6.2 Initial Dataset Structure

| Dataset ID | Category | Source | Reason for Selection |
|---|---|---|---|
| A1 | Simple Informational Page | UQ — Final Grades | Provides relatively clear informational content and structure, allowing evaluation of whether stronger simplification causes unnecessary over-simplification. |
| B1 | Dense Informational Page | Healthdirect Australia — Stroke | Contains extensive health information across symptoms, diagnosis, treatment, rehabilitation, and support, allowing evaluation of readability improvement while testing preservation of important information. |
| C1 | Complex / Professional Page | UQ — Assessment Procedure | Contains formal policy language, professional terminology, complex sentences, conditions, and structured requirements, providing a strong test of professional-language simplification and factual preservation. |
| D1 | Action-Oriented Page | Brisbane City Council — Council Services and Requests | Contains numerous service links, actions, contact information, and navigation options, allowing evaluation of action and link preservation and information findability. |
| E1 | Visually Complex Page | Healthdirect Australia — Homepage | Contains multiple interactive tools, search elements, service-finder controls, topic categories, links, images, and visually distinct information sections, providing a suitable sample for evaluating visual complexity, information grouping, visual hierarchy, and information findability. |

At least one representative webpage from each category will be included in the initial testing dataset.

Additional webpages may be added if greater coverage is required.

### 6.3 Sample Record

For each webpage, the testing record should include:

- Dataset ID
- webpage title and source
- capture date
- reason for selection
- original HTML and visible text
- original screenshot
- Level 1, Level 2, and Level 3 outputs
- corresponding screenshots
- model used
- relevant model configuration
- testing notes

### 6.4 Baseline

The Original version provides the baseline for comparison.

Where applicable, the baseline should record:

- Flesch-Kincaid Grade Level
- Average Sentence Length
- visible word count
- important factual information
- important links and actions
- important images
- screenshot under controlled conditions
- selected visual metrics

The same original source must be used when generating Level 1, Level 2, and Level 3 outputs.

---

## 7. Testing Procedure

The following procedure will be applied consistently to each selected webpage.

### 7.1 Step 1 — Record the Original Baseline

Before simplification:

- assign the webpage a Dataset ID
- save the original HTML
- extract and save the visible text
- capture the original webpage screenshot
- identify important factual information
- identify important links and actions
- identify important images where relevant
- calculate the applicable baseline metrics

### 7.2 Step 2 — Generate Tiered Outputs

Using the same original HTML, generate:

- Level 1 — Strong Simplification
- Level 2 — Moderate Simplification
- Level 3 — Light Simplification

The same model and model configuration should be used where possible.

The model and relevant configuration must be recorded.

### 7.3 Step 3 — Record Generated Outputs

For each simplification level:

- save the generated HTML
- extract and save the visible text
- capture a screenshot
- retain the output as testing evidence

Screenshots should use the same viewport dimensions, browser zoom, and rendering conditions where possible.

### 7.4 Step 4 — Perform Quantitative Evaluation

Calculate and record the applicable quantitative metrics for Original, Level 1, Level 2, and Level 3.

These include:

- Flesch-Kincaid Grade Level
- Average Sentence Length
- visible word count
- content-length change
- selected vocabulary-complexity observations
- selected pyaesthetics visual features

### 7.5 Step 5 — Perform Semantic and Structural Validation

Compare each simplified output against the original and check:

- essential meaning
- important information
- factual accuracy
- hallucinated information
- important links
- important images where relevant
- structural integrity
- basic webpage usability and functionality

### 7.6 Step 6 — Conduct Expert Evaluation

The relevant generated samples will be evaluated using a consistent expert-evaluation framework.

Expert evaluation will consider:

- language clarity
- ease of reading
- semantic preservation
- important information preservation
- information findability
- layout clarity
- icon and visual cue clarity
- overall aphasia suitability

Expert evaluation materials and responses should be retained as project evidence.

### 7.7 Step 7 — Determine Final Result

Quantitative results, semantic and structural validation, and expert feedback will be considered together.

Each simplified sample will receive one final classification:

- Pass
- Pass with Minor Issues
- Fail

Critical semantic, factual, structural, or functional failures cannot be compensated for by improved readability scores.

### 7.8 Controlled Testing Conditions

For valid comparison:

- use the same source HTML across all three tiers
- use the same model where possible
- use the same model configuration where possible
- use the same text-extraction procedure
- use the same metric-calculation procedure
- use equivalent screenshot conditions
- record unexpected model behaviour
- retain generated outputs and results

---

## 8. Quantitative Evaluation

Quantitative evaluation provides repeatable numerical evidence for comparing the Original, Level 1, Level 2, and Level 3 versions.

The detailed definitions and limitations of these metrics are documented in `metrics-framework.md`.

### 8.1 Flesch-Kincaid Grade Level

FKGL will be calculated from the visible textual content of each version.

The intended general trend is:

**Level 1 < Level 2 < Level 3 < Original**

A lower FKGL indicates lower estimated reading difficulty, but FKGL alone does not determine whether an output is suitable for a person with aphasia.

### 8.2 Average Sentence Length

Average Sentence Length will be calculated as:

**ASL = Total Words / Total Sentences**

Stronger simplification should generally result in shorter sentences.

Approximately five words per sentence is treated as a design reference for strong simplification where practical, rather than a mandatory requirement for every sentence.

### 8.3 Content Length

Visible word count will be recorded for every version.

Percentage change from the Original may be calculated as:

**Content Change (%) = ((Simplified Word Count - Original Word Count) / Original Word Count) × 100**

A reduction in word count is not automatically considered an improvement.

Large reductions must be checked for information loss, while large increases must be checked for unnecessary explanation or additional cognitive load.

### 8.4 Vocabulary Complexity

Outputs will be reviewed for changes involving:

- difficult or uncommon words
- jargon
- acronyms
- technical terminology
- abstract or figurative expressions
- unnecessarily complex wording

Necessary technical terms should be retained when removing them would reduce accuracy.

### 8.5 Visual Metrics

Rendered screenshots may be analysed using selected pyaesthetics features under controlled screenshot conditions.

Potential features include:

- visual complexity
- brightness
- contrast
- saturation
- colorfulness
- symmetry
- visual and textual area
- visual-to-textual area ratio
- number of images

Only features demonstrated to be useful to the project will be included in final analysis.

### 8.6 Quantitative Comparison Table

For each webpage, results will be consolidated using a common structure:

| Metric | Original | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| FKGL | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Average Sentence Length | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Visible Word Count | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Vocabulary Complexity | Baseline | Structured review | Structured review | Structured review |
| Selected Visual Metrics | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |

Dataset-specific readability results are recorded in `quantitative-results.md`, and pyaesthetics visual-analysis results are recorded in `visual-metrics-results.md`.
Quantitative results will be interpreted together with semantic-preservation, structural, functional, and expert-evaluation results.

---

## 9. Expert Qualitative Evaluation

Expert qualitative evaluation will complement the quantitative metrics by assessing accessibility characteristics that automated measures cannot reliably determine.

The expert evaluation component should use a consistent evaluation framework so that Level 1, Level 2, and Level 3 outputs can be meaningfully compared.

### 9.1 Evaluation Dimensions

The testing framework will use the following core expert-evaluation dimensions:

- Language Clarity
- Ease of Reading
- Semantic Preservation
- Important Information Preservation
- Information Findability
- Layout Clarity
- Icon and Visual Cue Clarity
- Overall Aphasia Suitability

These dimensions correspond to the language, semantic, visual, and structural objectives defined elsewhere in this testing protocol.

### 9.2 Rating Structure

Where numerical ratings are appropriate, a consistent five-point scale may be used:

| Score | Interpretation |
|---:|---|
| 1 | Very Poor |
| 2 | Poor |
| 3 | Acceptable |
| 4 | Good |
| 5 | Very Good |

N/A may be used when a criterion is not applicable to a particular sample.

Qualitative comments should be retained alongside numerical ratings because numerical scores alone may not explain why an output succeeds or fails.

### 9.3 Critical Issue Identification

Expert evaluation should separately identify critical problems such as:

- changed essential meaning
- missing important information
- incorrect factual information
- unsupported information
- missing or incorrect important links
- reduced information findability
- misleading icons or visual cues
- serious layout or accessibility problems

Critical issues must not be hidden by a high average rating.

### 9.4 Tier Comparison

Where appropriate, experts should compare Level 1, Level 2, and Level 3 outputs from the same source webpage.

The comparison should help determine:

- whether the three tiers are meaningfully different
- whether Level 1 provides the strongest useful simplification
- whether Level 2 provides an appropriate balance
- whether Level 3 remains closest to the original
- whether any tier simplifies too aggressively
- whether any tier remains unnecessarily complex
- which tier provides the strongest overall accessibility outcome

### 9.5 Result Recording

Expert evaluation results should be linked to:

- Dataset ID
- webpage version
- simplification tier
- model used
- evaluation date
- anonymised expert identifier where appropriate

Both ratings and qualitative comments should be retained as testing evidence.

Where multiple experts participate, individual responses and meaningful disagreements should be preserved rather than removed solely to create agreement.

### 9.6 Relationship to Expert Interview Protocol

This testing protocol defines the evaluation dimensions and evidence required for the project's testing framework.

The detailed expert interview procedure, interview questions, participant interaction, and interview execution may be maintained separately by the team member responsible for expert research.

This separation avoids duplicating the expert interview work while ensuring that expert findings can be incorporated consistently into the testing results.

---

## 10. Acceptance Criteria

A simplified webpage will be considered successful only when readability or accessibility is improved without sacrificing essential meaning, factual accuracy, important information, structural integrity, or essential functionality.

Readability improvement alone is not sufficient for a Pass.

### 10.1 Universal Acceptance Criteria

All Level 1, Level 2, and Level 3 outputs must:

- preserve the essential meaning of the original webpage
- preserve critical factual information
- preserve important instructions, conditions, and warnings
- preserve important names, numbers, dates, times, prices, addresses, and contact details where applicable
- avoid introducing unsupported factual information
- preserve important links and their correct destinations
- preserve essential webpage content
- return usable HTML without additional model commentary
- avoid serious structural or functional damage
- preserve meaningful images where they are important to understanding the content
- preserve clear information relationships and meaningful sequence
- keep related information clearly grouped
- make critical information and important actions reasonably easy to find
- avoid misleading or inconsistent links, icons, or visual cues

### 10.2 Level-Specific Expectations

#### Level 1 — Strong Simplification

Level 1 should:

- demonstrate the strongest reduction in language complexity
- generally produce the lowest reading difficulty
- use substantially shorter and simpler sentences
- strongly reduce unnecessary difficult vocabulary and jargon
- divide dense information into clearer units
- make important information easier to identify

#### Level 2 — Moderate Simplification

Level 2 should:

- demonstrate a clear readability improvement over the Original
- simplify difficult sentences and vocabulary
- retain more original wording and structure than Level 1
- provide a balance between simplification and content preservation

#### Level 3 — Light Simplification

Level 3 should:

- remain closest to the Original
- simplify clearly unnecessary complexity
- preserve most original wording and structure
- avoid unnecessary rewriting
- retain necessary professional or technical terminology

Across the dataset, the intended overall simplification ordering is:

**Level 1 = Strongest → Level 2 = Moderate → Level 3 = Lightest**

### 10.3 Automatic Failure Conditions

An output must be classified as **Fail** when a critical problem materially affects meaning, accuracy, or usability.

Critical failure conditions include:

- essential meaning is changed
- critical information is removed
- important factual information is incorrectly altered
- a critical hallucination or unsupported factual claim is introduced
- an essential link is removed, corrupted, or points to an incorrect destination
- the HTML output cannot be used by the prototype
- simplification causes serious structural or functional damage
- an introduced or modified visual cue materially misrepresents important information or an action

A lower FKGL or shorter sentence length cannot compensate for any of these critical failures.

### 10.4 Final Classification

Each simplified sample will receive one of three classifications:

#### Pass

The output satisfies all critical requirements and demonstrates the intended level of simplification.

#### Pass with Minor Issues

The output satisfies all critical requirements but contains minor readability, visual, structural, or presentation issues that do not materially affect meaning, factual accuracy, or usability.

#### Fail

The output violates one or more critical requirements or does not provide a usable simplification result.

### 10.5 Expert Rating Interpretation

Where the five-point expert rating scale is used:

- **4–5:** positive evaluation
- **3:** acceptable but potentially improvable
- **1–2:** significant concern requiring review

Expert ratings should be interpreted by individual evaluation dimension rather than relying only on an overall average.

A high expert score cannot override a critical semantic, factual, structural, or functional failure.

### 10.6 Per-Sample Decision Record

For each simplified output, record:

- Dataset ID
- simplification level
- model used
- quantitative results
- semantic-preservation result
- factual-accuracy result
- hallucination result
- link-preservation result
- relevant visual or structural findings
- expert findings where available
- identified critical issues
- final classification
- short justification for the classification

### 10.7 Threshold Refinement

Exact numerical thresholds may be refined after representative Level 1, Level 2, and Level 3 samples have been generated and evaluated.

Thresholds should not be selected solely to make existing outputs pass.

Any later change to the acceptance criteria should be documented together with the reason for the change.

---

## 11. Result Recording

Testing results will be recorded consistently so that Original, Level 1, Level 2, and Level 3 outputs can be directly compared and traced back to their source samples.

### 11.1 Result Record

For each Dataset ID, the testing record should contain:

- source webpage information
- Original baseline
- Level 1 output
- Level 2 output
- Level 3 output
- model used
- relevant model configuration
- quantitative metric results
- semantic and factual validation results
- link and structural validation results
- relevant visual findings
- expert findings where available
- identified critical issues
- final classification
- testing notes

### 11.2 Comparison Structure

Results should be consolidated using a common comparison structure:

| Evaluation Area | Original | Level 1 | Level 2 | Level 3 |
|---|---|---|---|---|
| FKGL | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Average Sentence Length | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Visible Word Count | Recorded per dataset | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Vocabulary Complexity | Baseline | Structured review | Structured review | Structured review |
| Important Information Preservation | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Factual Accuracy | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Hallucination Detection | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Link Preservation | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Visual / Structural Findings | Baseline | Recorded per dataset | Recorded per dataset | Recorded per dataset |
| Expert Evaluation | Baseline | Pending | Pending | Pending |
| Final Classification | N/A | Preliminary result recorded | Preliminary result recorded | Preliminary result recorded |

Readability and preliminary integrated results are recorded in `quantitative-results.md`. Semantic-preservation results are recorded in `semantic-validation-results.md`. Visual-analysis results are recorded in `visual-metrics-results.md`. Expert evaluation remains pending.

### 11.3 Traceability

All testing results should remain traceable to:

- the original source
- the prompt tier
- the generated output
- the evaluation result
- supporting evidence

This allows findings to be reviewed and reproduced by other team members.

---

## 12. Limitations

The testing framework has several limitations that must be considered when interpreting results.

### 12.1 Readability Metrics

Flesch-Kincaid Grade Level and Average Sentence Length provide useful quantitative indicators but do not directly measure whether a person with aphasia understands the content.

Lower readability scores therefore do not automatically indicate better aphasia accessibility.

### 12.2 Visual Metrics

pyaesthetics analyses visual characteristics of rendered screenshots but does not directly evaluate comprehension, semantic structure, webpage functionality, or individual accessibility needs.

Visual metrics must therefore be interpreted together with structured and expert evaluation.

### 12.3 Automated Simplification

LLM-generated outputs may vary between runs.

Model behaviour may also change depending on the model, configuration, source webpage, and prompt implementation.

Testing conditions and model information should therefore be recorded wherever possible.

### 12.4 Expert Evaluation

Expert evaluation provides important qualitative evidence but may contain subjective judgement.

Where multiple experts participate, disagreements should be documented rather than treated as invalid data.

### 12.5 Dataset Coverage

The initial testing dataset cannot represent every possible webpage structure, content type, or user need.

Results should therefore be interpreted as evidence from the selected representative samples rather than proof of universal performance.

### 12.6 Individual Differences

People with aphasia have different language, cognitive, and accessibility needs.

No single simplification level or automated metric can represent every user's preferred or most effective presentation.

The tiered approach should therefore be evaluated as a flexible accessibility strategy rather than a universal solution.

---

## 13. Evidence and Supporting Material

Testing evidence should be retained throughout the evaluation process.

Relevant evidence may include:

- selected source webpages
- original HTML and visible-text baselines
- Original, Level 1, Level 2, and Level 3 screenshots
- generated simplified HTML
- quantitative metric results
- semantic-preservation records
- factual-accuracy and hallucination checks
- link and structural validation results
- expert evaluation results
- qualitative expert comments
- comparison tables
- identified prompt failure patterns
- prompt refinement decisions
- GitHub issues
- commits
- pull requests
- relevant team documentation

Evidence should be linked to the corresponding Dataset ID wherever possible.

Final testing findings should be supported by recorded evidence rather than relying only on general observations.