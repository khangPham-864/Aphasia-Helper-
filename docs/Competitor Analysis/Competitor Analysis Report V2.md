# Design Consideration Competitor Analysis


## 1. Feasible functions to include:

*   **Automatic conversion of website whitelist (refer to Helperbird):** Once Helperbird is set up, it will remain effective continuously. Currently, our extension requires manual activation each time. We can add a "whitelist" switch. When users add their frequently visited websites, the system will automatically simplify the content the next time they visit these websites, further reducing the number of steps required.
*   **Audio-visual combination assistance (refer to Tactus Therapy):** Professional rehabilitation application emphasizes the combination of "visual + auditory." We can add a lightweight Text-to-Speech (TTS) feature so patients can listen to sentences while reading simplified sentences, thereby enhancing their comprehension ability.
*   **Multi-Level simplification options (refer to QuillBot):** QuillBot allows choosing different rewriting styles. This aligns with our current "three-level simplification" design, providing patients with a reliable way to select the most comfortable reading mode.

## 2. What makes us different & better:

*   **Unique Market Position:** There is currently no browser extension specifically designed to help aphasia patients easily understand web pages. This is our greatest opportunity.
*   **Simpler than general AI tools (contrast with Wordtune/QuillBot):** Those are used for general polishing and are too complex to use (requiring precise selection of sentences and clicking menus to rewrite), while we provide "one-click operation" to translate the whole page without complex cognitive load.
*   **Solving the fundamental problem (contrast with Helperbird):** Helperbird only adjusts visual aspects such as fonts and colors, while we will reorganize complex long sentences to help patients truly understand the content.
*   **Access to the outside world (contrast with Tactus Therapy):** Tactus is a closed rehabilitation application that focuses on teaching patients "how to express". We, on the other hand, assist patients in "receiving" information and help them independently browse and understand the content on internet web pages.
*   **Privacy Protection:** In addition, to protect user’s privacy, we use a stateless backend where data is processed and then discarded, ensuring user privacy is never stored.

## 3. Iteration and optimization suggestions:

*   **Hover to see original text:** Since we replace the whole page, patients may be curious about the original text. We can implement a function where, when the user hovers the mouse over a certain sentence, a bubble will pop up to display the original text for comparison.
*   **Prioritize colors and icons over text:** Aphasia patients struggle with reading; so we could use colors and icons to avoid dry text. For example:
    *   Enhance state recognition using color psychology. For example, use a gentle green checkmark ✅ for the “Done" state and an orange alert ⚠️ for errors to reduce the cognitive load of reading status text. Color is more intuitive than text.
    *   Since text parsing is the core challenge of aphasia, it is necessary to pair short texts with intuitive icons (e.g., "text reduction 📝" represents "make simpler", "eyes 👁️" represent "display original content"), in order to bypass language processing barriers.
*   **Customizable settings menu:** Add a dedicated settings page where users can personalize their experience. This could include options to switch between different AI models and a toggle for light/dark modes to reduce visual fatigue and improve accessibility.
