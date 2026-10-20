# Risk: Difficulty Recruiting Target Users (Aphasia Patients)
## Description
Inability to find and recruit people living with aphasia for usability testing due to medical privacy constraints, scheduling difficulties with hospitals, and the rarity of the condition.
## Likelihood
High
## Impact
High
## Mitigation Plan
Engage early with domain experts (Dr. Peter Worthy) to connect with speech pathologists and design an expert evaluation protocol.
## Contingency Plan
Pivot to using proxy users (university students) for general UI/UX feedback. For accessibility validation, conduct heuristic "pluralistic walkthroughs" with speech pathologists evaluating the system against Nielsen's heuristics and specific aphasia requirements.
## Owner
Zixuan Cheng/Yiwen Pan/Chengming Zhang
## Status
Monitoring

---

# Risk: LLM Semantic Preservation Failure
## Description
The AI model (Gemini) over-simplifies the text during the transformation process, resulting in the loss of critical facts, names, dates, warnings, or instructions (especially evident in Level 3 simplification).
## Likelihood
Medium
## Impact
High
## Mitigation Plan
Implement strict prompt guardrails and a 3-tier simplification system (L1 Strong, L2 Moderate, L3 Light) with explicit instructions. Utilize a multi-dimensional evaluation approach (Readability + Semantic Preservation + Structural Integrity).
## Contingency Plan
Revise backend prompts based on side-by-side A/B testing. If semantic loss is detected on specific tiers, force the LLM to preserve the original HTML structure and only apply light vocabulary substitutions.
## Owner
All team members
## Status
Monitoring

---

# Risk: Inadvertent Exposure of Sensitive Browsing Data
## Description
The browser extension extracts webpage content (which may contain private or sensitive information, such as medical booking portals) and sends it to a third-party LLM for processing, risking data privacy breaches.
## Likelihood
Medium
## Impact
High
## Mitigation Plan
Adopt a strict "privacy-by-design" architecture. Extract only specific DOM elements, do not store browsing history persistently on the backend, and maintain user cognitive preferences locally in the browser. 
## Contingency Plan
Implement a domain blocklist to prevent the extension from operating on highly sensitive or dynamic web pages. For the final demo, isolate the prototype to operate only on pre-approved, non-sensitive pages (e.g., Wikipedia, UQ course pages).
## Owner
Khang Pham / Michael Bull
## Status
Monitoring

---

# Risk: Siloed Work and Team Misalignment
## Description
Team members work independently without communicating technical or design decisions. This leads to severe merge conflicts, duplicated effort, and the risk of failing the course's teamwork assessment criteria despite building a functional product.
## Likelihood
Medium
## Impact
High
## Mitigation Plan
Restructure the group into dedicated Development and Testing sub-teams. Overhaul the GitHub Project board using an Epic -> Feature -> Task hierarchy, mandating PR evidence and strict deadlines for every task.
## Contingency Plan
Halt all new technical feature development immediately to focus entirely on communication, role clarity, system stability, and collaborative documentation.
## Owner
All team member
## Status
Resolved

---

# Risk: API Token Exhaustion and 503 Errors
## Description
Processing large, text-heavy web pages consumes massive amounts of LLM tokens. This exhausts the API limits, resulting in frequent 503 HTTP errors, empty responses, and crashing the extension during demonstrations.
## Likelihood
High
## Impact
Medium
## Mitigation Plan
Implement a local caching system using IndexedDB (storing up to 100 records for 24 hours) so previously simplified pages don't require new API calls. Implement specific error handling in the UI (e.g., specific 503/502 messages) to inform the user.
## Contingency Plan
Implement a strict page size limit to prevent users from simplifying massive pages in one go. Develop a mock "User API Token Top-up" UI to simulate a subscription model for the final presentation if the free tier runs out.
## Owner
Khang Pham
## Status
Monitoring

---

# Risk: UI/UX Motor Accessibility Issues
## Description
The traditional browser extension popup features small, thin buttons. Because aphasia is often caused by strokes, users may also suffer from motor impairments, making it difficult to click these small targets.
## Likelihood
Low
## Impact
Medium
## Mitigation Plan
Transition the extension UI from a small popup to a persistent, wider Side Panel layout. Redesign all interaction points to use large, square buttons rather than thin text links.
## Contingency Plan
If the side panel introduces severe technical bugs with tab-switching, revert to the popup but increase the minimum CSS dimensions of all interactive elements to meet WCAG target size guidelines.
## Owner
Khang Pham / Michael Bull/Zixuan Cheng
## Status
Resolved
