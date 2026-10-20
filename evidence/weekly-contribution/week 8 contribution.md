# Week 8 Contribution Evidence

## Team Progress

This week, the team focused on refining the project's foundational logic, UI mockups, and testing protocols based on direct consultation with an expert (Peter Worthy). The team refined the three-tier simplification prompts to better preserve essential semantic information while improving readability. We also revised our Expert Evaluation Protocol, shifting it to a "pluralistic walkthrough" evaluated against Nielsen's heuristics and system requirements. On the development front, initial prototypes for HTML caching were built, and the UI was redesigned to feature square buttons (to accommodate motor accessibility issues common with aphasia) and dynamic states. The team also produced comprehensive reports on competitor analysis, auto-switching ethics, and caching system ethics.

## Individual Contributions

**Chengming Zhang**

* Contribution: Refined Level 1, 2, and 3 simplification prompts based on expert feedback and Round 1 testing issues. Integrated requirements for information grouping, critical information findability, and visual cues. Updated the Testing Protocol and Evaluation Metrics Framework. Documented and preserved Round 1 results as a baseline for comparison.

* Evidence: Updated "Testing Protocol", "Evaluation Metrics Framework", and "Tiered Simplification Prompts" documents. 

* Related issue, commit, pull request, design file, test, or document: Issues #78, #79.

**Zixuan Cheng**

* Contribution: Completed a detailed "Competitor Analysis" report comparing General AI Text Simplifiers, Web Accessibility Tools, and Clinical AAC Apps. Conducted a preliminary interview with Peter alongside Ethan to review the interview protocol and transformed the recording into a transcript. Coordinated with Peter to recruit two individuals with aphasia for upcoming interviews.

* Evidence: "Competitor Analysis - Say It Differently_Real-Time V2.pdf" report; Protocol review interview transcript.

* Related issue, commit, pull request, design file, test, or document: Docs uploaded to `team-04-fantastic-4/docs/Competitor Analysis`.

**Michael Bull**

* Contribution: Created reports detailing the ethics and implementation details of an automatic switching feature (ensuring an opt-out mechanism) and a caching system. Created a new mockup UI design incorporating feedback from the session with Peter Worthy.

* Evidence: Ethics/details reports on auto-switching and caching; New UI mockup design files.

* Related issue, commit, pull request, design file, test, or document: Pull Requests linked to the ethics reports and UI mockups.

**Yiwen Pan (Ethen)**

* Contribution: Walked Peter Worthy through the Expert Evaluation Protocol, leading to a pivot toward a pluralistic walkthrough method against Nielsen's 10 usability heuristics. Presented UI mockups to Peter, documenting 7 design decisions and 6 deferred questions. Raised ethical questions regarding user autonomy with auto-simplify. Recorded, transcribed, and summarized the session.

* Evidence: Updated Expert Evaluation Protocol; Handout sheets for heuristics and requirements; "UI mock-up feedback" summary document; Session transcripts.

* Related issue, commit, pull request, design file, test, or document: Task #46.

**Le Nguyen Khang Pham**

* Contribution: Finalized the design of the popup UI based on expert evaluation, adding thick borders and combining the "Make easy" and "Show original" toggles into a single, dynamic status-dependent button. Prototyped the initial caching design for previously simplified HTML pages.

* Evidence: New UI components (thick borders, dynamic action button) visible in the extension; caching mechanism codebase.

* Related issue, commit, pull request, design file, test, or document: Pull Request #75.

## Completed Issues or Tasks

* \[Issue #78: Refined Tiered Simplification Prompts]
* \[Issue #79: Updated Testing Protocol and Evaluation Metrics Framework]
* \[Task #46: Testing team evaluate questions during interview]
* \[Pull Request #75: Prototype initial caching designs]
* \[Document: Competitor Analysis - Say It Differently_Real-Time V2]

## Key Decisions

* **Decision 1:** Transitioned the Expert Evaluation approach from a standard structured review to a "pluralistic walkthrough" evaluating the system against Nielsen's ten usability heuristics and our project requirements.
* **Decision 2:** Based on expert feedback regarding motor accessibility (as aphasia is often stroke-related), all UI buttons should be square rather than long and thin to make them easier targets.
* **Decision 3:** Addressed the ethical concern of "always-on" auto-simplify affecting reading recovery by framing it around user autonomy; users must always have the option to toggle automatic switching off.
* **Decision 4:** Simplification must not achieve lower complexity by deleting essential information. Moving forward, Level 1 permits strong restructuring, Level 2 moderate, and Level 3 must preserve the original structure entirely unless clear accessibility problems exist.

## Problems or Risks

* **Problem 1:** Severe delays in scheduling the expert/user interviews. Peter is coordinating with hospital-based clinicians, so timing is outside the team's control, temporarily slowing down feature development that requires user validation.
* **Problem 2:** Round 1 testing revealed that improving readability scores (e.g., FKGL) does not guarantee successful simplification, as Level 3 prompts suffered from critical semantic-preservation failures.
* **Problem 3:** Implementing the caching techniques is technically challenging because the current design passes entire HTML pages for processing, limiting available optimization choices.
* **Problem 4:** Transitioning the traditional extension popup into a persistent side-panel layout is presenting unexpected UI and technical roadblocks.

## Next Steps

* **Next step 1:** Finalize scheduling and conduct the pluralistic walkthrough interviews with the aphasia participants, using the newly prepared heuristic handout sheets.
* **Next step 2:** Run controlled Round 2 prompt testing using the refined Level 1, 2, and 3 prompts, and compare the semantic-preservation results against the Round 1 baseline.
* **Next step 3:** Continue working on the Side Panel UI transition and implement the API flows for the 3-level simplification logic.
* **Next step 4:** Refine and test the HTML caching prototype to ensure it works correctly with the newly simplified structures.
