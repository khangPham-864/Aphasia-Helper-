# Assessment Report: Feature Proposal for Introducing Multiple AI Models for Web Content Simplification

## Executive Summary
The primary objective of this project is to assist individuals living with aphasia by simplifying complex web content into more accessible formats. This report evaluates a proposal to allow users to select from different generative AI models to perform these simplifications. By offering model choice, the tool aims to better cater to the diverse linguistic needs of the aphasia community. This assessment integrates ethical, privacy, and technical findings to ensure the implementation aligns with core project principles: Self-determination, Responsibility, Net Benefit, Accessibility, and Purpose. Key considerations include mitigating cognitive load, securing sensitive user data, and ensuring clinical relevance through expert-guided design.

## 1. Ethics and Autonomy
The introduction of multiple AI models is fundamentally an effort to foster independence and autonomy. By allowing users or their caregivers to choose specific models, the tool supports the principle of self-determination, acknowledging that "one size does not fit all" in language cognitive support.

*   **Fostering Independence:** Choice allows users to find the specific "voice" or simplification style that resonates most with their cognitive processing. However, this must be balanced against the risk of increased cognitive load. If model selection is presented without clear guidance, it may confuse users, counteracting the goal of simplification.
*   **Accuracy and Hallucination:** A significant ethical risk in using generative AI is "hallucination"—where the model generates factually incorrect but plausible-sounding text. For a user with aphasia, identifying these errors is exceptionally difficult. Responsibility dictates that the system must prioritize models with high fidelity to the source text.
*   **Clarity of Choice:** As identified in the initial project audit, there is a risk of cognitive overload if simplification levels are unclear. To resolve this, the tool must move away from technical jargon (like model names) and toward outcome-focused descriptions. Instead of choosing "GPT-4" or "Claude," users should be presented with choices such as "Standard Simplification" or "Summary with Keywords," ensuring the user understands the expected result of their choice.

## 2. Privacy and Data Security
Integrating external AI models introduces significant privacy challenges, particularly regarding how data is captured and shared.

*   **Transparency of Data Flow:** Current findings indicate that users may not realize their active page content is being sent to an external AI service. Clear, accessible disclosures are required before any data transmission occurs.
*   **Data Minimization and Redaction:** The current technical implementation captures broad HTML via `document.body.innerHTML`. This is a high-risk practice as it may include sensitive personal information, advertisements, or private account details. A robust redaction step is necessary to filter out non-essential or sensitive content before it reaches the AI provider.
*   **Provider Privacy and Retention:** Different AI providers have varying policies regarding data retention and training. The project must prioritize providers that offer "zero-retention" APIs or guarantee that user data will not be used to train future models, protecting the long-term privacy of the aphasia community.
*   **Storage and Labeling:** The "Save pages" feature currently uses IndexedDB for 24-hour local storage with a 100-entry limit. The audit suggests the wording for this feature is unclear. Recommendations include renaming this to "Temporary Saved Pages" and providing clear indicators of when data will be automatically deleted.

## 3. Expert and Research Feedback
To ensure the tool is clinically effective, the design must be informed by both speech-language pathology and user experience research.

*   **Clinical Customisation:** Aphasia manifests in various subtypes (e.g., Broca’s, Wernicke’s). Experts suggest that different models or prompts might be better suited for specific subtypes—some users may need short, punchy sentences, while others benefit more from visual aids and keyword highlighting.
*   **UI and Interaction Design:** To prevent overwhelming the user, the UI should use large, square buttons with high-contrast icons. Model selection should not be on the primary interface. Instead, it should be housed in "Protected Advanced Settings," allowing a speech therapist or carer to configure the optimal model once, leaving the user with a simple, distraction-free "Simplify" button.
*   **Simplification Validation:** The difference between "Simple" and "Standard" levels must be validated through a Pluralistic Walkthrough. This involves experts and users reviewing the AI output to ensure the "Simple" level actually reduces linguistic complexity without losing the core meaning of the content.

## 4. Implementation and Architecture
The transition to a multi-model system requires a shift from a hard-coded approach to a flexible, modular architecture.

*   **Current State:** The system currently functions by passing `content.js` data through a local backend directly to a single LLM provider, which returns simplified HTML.
*   **Unified Prompt Architecture:** We propose a unified prompt layer in the backend. This layer will translate a single user request into the specific prompt formats required by different models (e.g., OpenAI, Anthropic, or local models), ensuring consistent output quality regardless of the chosen engine.
*   **Content Extraction:** Rather than sending the entire `document.body.innerHTML`, the architecture should implement a "Readability" script to extract only the main text and essential headings. This reduces the data footprint, lowers API costs, and increases the speed of simplification.
*   **Configuration Management:** The "Advanced Settings" menu must be designed to persist model choices locally so that the user does not have to re-select their preferred settings for every new page or session.

## 5. Recommendation on How to Proceed
We recommend a phased approach to implementing the multi-model feature to ensure safety and usability:

*   **Backend A/B Testing:** Evaluate different models on the backend to measure accuracy, speed, and the effectiveness of data extraction scripts. This should be done internally without exposing the complexity to end-users.
*   **Pluralistic Walkthrough:** Conduct a formal review session with aphasia experts and accessibility specialists to test the proposed UI and the quality of the simplification levels.
*   **Immediate Privacy Fixes:** Prior to the full feature rollout, implement accessible AI disclosures, a content redaction step, and clarify the "Save pages" local storage behavior.
*   **Future Customised Evolution:** Eventually, allow for "Profile" creation where speech therapists or carers can pre-configure the most effective AI model and simplification style for the specific individual using the tool.
