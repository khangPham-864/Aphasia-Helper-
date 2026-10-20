# Aphasia Helper - User Stories

## [User Story 1]: Core Page Simplification
**Type:** User Story

**User Story**
As a person with aphasia, I want to click a single "Make easy" button, so that the complex text on the webpage is rewritten into simple, clear words that I can understand without losing the core meaning.

**Acceptance Criteria**
- When the user clicks the "Make easy" button in the side panel, the UI immediately shows a "Processing..." status and a loading spinner.
- The extension extracts the webpage content and replaces it in-place with aphasia-friendly HTML returned by the backend.
- Once simplified, the button changes to "Show original", allowing the user to seamlessly revert the page back to its original state.
- If the user attempts to simplify a blocked, highly interactive site (e.g., Gmail, Google Docs), the system aborts and displays the message: "This app cannot be made easy. Try a normal web page."


---

## [User Story 2]: Adjustable Simplification Levels
**Type:** User Story

**User Story**
As a user with aphasia (or their caregiver), I want to adjust the simplification difficulty using a visual slider, so that the resulting text perfectly matches my current reading ability and cognitive capacity.

**Acceptance Criteria**
- The side panel features a slider with three distinct levels (1: Simple, 2: Standard, 3: Complex).
- The slider utilizes visual bar icons (indicating text density) on either side to minimize the reliance on complex text labels.
- Moving the slider and initiating a simplification maps directly to backend prompt rules (e.g., Level 1 targets US Grade 2-3 with a strict single-column layout; Level 3 targets Grade 6-8 retaining most original wording).
- The selected level is saved locally so the user does not have to readjust it for every new page.

---

## [User Story 3]: Persistent Side Panel UI
**Type:** User Story

**User Story**
As a user with cognitive load difficulties, I want the extension to open in a persistent side panel rather than a standard popup, so that the interface doesn't accidentally close and interrupt my workflow when I misclick on the main webpage.

**Acceptance Criteria**
- Clicking the extension icon in the Chrome toolbar opens the application in the browser's persistent Side Panel.
- The side panel remains open and maintains its exact state (e.g., Ready, Processing, DONE!) even if the user interacts with the webpage or navigates to a new page in the same tab.
- The interface provides a clear top-left settings icon to access advanced configurations without leaving the panel.

---

## [User Story 4]: AI Model Switching
**Type:** User Story

**User Story**
As a speech pathologist or caregiver, I want to switch between different AI models (like Gemini or ChatGPT) in a protected settings menu, so that I can configure the most effective simplification style for my patient's specific aphasia subtype.

**Acceptance Criteria**
- The settings view contains a dropdown menu labeled "AI Model" offering at least two choices (e.g., Gemini, ChatGPT).
- Changing the model immediately saves the preference to Chrome's local storage and triggers a cache clearance (`CACHE_CLEAR`) to prevent mixing outputs from different models.
- Subsequent simplification requests send the selected `provider` flag to the FastAPI backend, which dynamically routes the request to the corresponding LLM wrapper.
- The setting remains hidden from the main view to prevent overwhelming the primary user.
