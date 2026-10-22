# Project Requirements Specification: Aphasia Helper (Say It Differently)

## 1. Project Overview & Scope
Aphasia Helper ("Say It Differently: Real-Time Web Translation") is a privacy-first browser extension designed to assist individuals with receptive aphasia in consuming digital web content. Unlike general-purpose AI writing tools that require high-cognitive interactions (e.g., highlighting text, navigating complex menus) or sensory tools that only alter fonts, this system provides frictionless, page-level syntactic simplification. The tool leverages Large Language Models (LLMs) via a stateless backend to lower the reading grade of complex web pages while preserving critical factual information, ultimately fostering digital autonomy for the aphasia community.

## 2. Target Audience
*   **Primary Users:** Patients with  aphasia who experience cognitive barriers when decoding complex syntactic structures, long sentences, and dense digital text.
*   **Secondary Users (Configurators):** Speech-language pathologists (SLPs), caregivers, and family members who pre-configure the tool's advanced settings (e.g., simplification levels, AI models) to match the primary user's specific clinical needs.

## 3. Functional Requirements (FR)

| ID | Category | Requirement Description |
| :--- | :--- | :--- |
| **FR-01** | **Core Simplification** | The system must extract the main body content of the active webpage and replace it with syntactically simplified, aphasia-friendly HTML via a single-click interaction. |
| **FR-02** | **Tiered Simplification** | The system must offer three distinct simplification levels: <br>• **Level 1 (Simple):** US Grade 2-3, maximum simplification, single-column card layout, large text.<br>• **Level 2 (Standard):** US Grade 5, moderate simplification, clean margins.<br>• **Level 3 (Complex):** US Grade 6-8, light simplification focusing only on removing unnecessarily complex vocabulary. |
| **FR-03** | **Protected Facts** | The system must strictly preserve critical real-world entities during simplification, including dates, times, prices, phone numbers, addresses, and eligibility conditions, without rounding or hallucinating details. |
| **FR-04** | **Original Restoration** | Users must be able to seamlessly revert the simplified webpage back to its original HTML state via a "Show original" toggle. |
| **FR-05** | **Multi-Model Support** | The system must allow users (or caregivers) to switch the underlying AI generation engine (e.g., between Google Gemini and OpenAI) via an Advanced Settings menu. |
| **FR-06** | **Persistent UI** | The user interface must be rendered as a persistent browser "Side Panel" rather than a traditional popup to prevent the interface from closing upon accidental misclicks. |
| **FR-07** | **Token Simulation** | The system must include a simulated "User AI Token Top-up" workflow to track usage and mock the experience of purchasing processing credits. |
| **FR-08** | **Local Caching** | The system must cache previously simplified pages locally to ensure instantaneous loading on repeat visits, bypassing the need for redundant API calls. |

## 4. Non-Functional Requirements (NFR)

| ID | Category | Requirement Description |
| :--- | :--- | :--- |
| **NFR-01** | **Privacy by Design** | The backend architecture must be entirely stateless. It must not utilize a database to store user requests, API keys, or web histories. Cross-Origin Resource Sharing (CORS) must explicitly reject credential transmission (`allow_credentials=False`). |
| **NFR-02** | **Data Security** | The system must implement a strict `BLOCKED_SITES` protocol, disabling the extension on sensitive domains (e.g., webmail, live chat, banking) to prevent the inadvertent transmission of highly sensitive Personally Identifiable Information (PII). |
| **NFR-03** | **Usability (Cognitive)** | The interface must minimize reliance on text. It must utilize universally recognizable, high-contrast icons and color psychology (e.g., green ✅ for success, orange ⚠️ for errors) to communicate system status. |
| **NFR-04** | **Usability (Navigation)** | Complex configurations (Model selection, Token top-ups) must be hidden within a "Protected Advanced Settings" view, ensuring the primary interface remains a distraction-free, one-button interaction. |
| **NFR-05** | **Data Currency (Safety)** | To prevent users from acting on stale or outdated information (e.g., old medical appointments), the local cache (IndexedDB) must automatically sweep and delete entries older than 14 days, and strictly cap storage at 100 entries. |
| **NFR-06** | **Performance** | The backend API must handle requests asynchronously and implement appropriate timeout thresholds (e.g., 240 seconds for Gemini) to prevent UI hanging during heavy LLM generation. |

## 5. Technical Constraints & Architecture
1.  **Frontend Framework:** Must be implemented as a Google Chrome Extension utilizing Manifest V3 (MV3).
2.  **Storage:** Client-side caching must utilize the browser's native IndexedDB (via Service Worker) to isolate data from the host webpage's context.
3.  **Backend Framework:** Must be built using Python and FastAPI, acting as a stateless API gateway.
4.  **Third-Party Integrations:** The backend must interface with external LLMs via official SDKs (e.g., `google-genai`, `openai`). The project assumes the use of "zero-retention" enterprise API tiers to comply with data minimization and the Australian Privacy Act 1988.
