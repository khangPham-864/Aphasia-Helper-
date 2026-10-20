# Week 9 Contribution Evidence

## Team Progress

This week, the team made significant structural changes to both the codebase and the project plan. On the technical side, the frontend was completely refactored from a traditional popup to a Side Panel interface, and three distinct levels of text simplification were implemented. A new caching system using IndexedDB was introduced, along with a refresh button to regenerate simplified pages. On the research and evaluation front, the team conducted a Round 1 Usability Evaluation (Cognitive Walkthrough), completed an Ethics & Privacy Investigation regarding multi-AI model selection, and updated the Competitor Analysis report. Due to severe delays in scheduling aphasia expert interviews, the team strategically pivoted to plan student evaluation interviews and side-by-side prompt (A/B) testing instead.

## Individual Contributions

**Chengming Zhang**

* Contribution: Completed Round 1 Usability Evaluation using a Cognitive Walkthrough. Conducted an Ethics and Privacy Investigation based on DECO3801 principles, tracing webpage content through the extension and AI. Integrated this research with Zixuan's findings to produce final recommendations. Updated GitHub with independent investigation tasks.

* Evidence: "Round 1 Usability Evaluation" document; "Final Integrated Ethics and Privacy Report"; Evidence tree repository.

* Related issue, commit, pull request, design file, test, or document: Issues #110, #117, #118.

**Zixuan Cheng**

* Contribution: Researched the ethical, privacy, and data security implications of a "multi-AI model selection" feature. Updated and presented the "Competitor Analysis Report V2". Refactored the frontend UI architecture from a popup to a side Panel. Optimized backend file structure, updated AI prompts, and documented/uploaded weekly meeting notes.

* Evidence: Multi-AI Model Report; Competitor Analysis Report V2; Frontend UI Side Panel commits; Meeting notes.

* Related issue, commit, pull request, design file, test, or document: Pull Request #122, Pull Request #97 (Merge contribution).

**Michael Bull**

* Contribution: Structured the team's workflow by creating a comprehensive weekly plan and meeting agenda. Developed the caching system using indexedDB. Modified the frontend to add a refresh button for page regeneration. Selected 2 websites and wrote 3 prompts for the level of simplification testing.

* Evidence: Meeting agenda; Caching system codebase; Refresh button functionality; 3 test prompts.

* Related issue, commit, pull request, design file, test, or document: Pull Requests for caching, refresh button, and prompt testing.

**Yiwen Pan (Ethen)**

* Contribution: Coded three testable prompts based on previous expert feedback and updated the `prompt.py` file to incorporate the latest UI features. Ran pilot tests of these prompts across four web pages, saved results for comparison, and generated a V1 test report. Compiled an analysis document from the Week 7 meeting with Peter.

* Evidence: Updated `prompt.py`; V1 test report; Week 7 expert opinion document.

* Related issue, commit, pull request, design file, test, or document: Issue #121.

**Le Nguyen Khang Pham**

* Contribution: Implemented three distinct levels of simplification into the UI to allow for prompt testing. Resolved a major merge conflict between the caching integration and the new side panel UI. Fixed a UI bug where the side panel wouldn't update when switching tabs while processing a page.

* Evidence: UI displaying three levels of simplification; functional caching and side panel integration; bug fix for tab-switching.

* Related issue, commit, pull request, design file, test, or document: Pull Request #100, Pull Request #97, Pull Request #103.

## Completed Issues or Tasks

* \[Issue #110, #117, #118: Ethics & Privacy Investigations and Usability Eval\]

* \[Issue #121: Confirm specific expert review time with Peter\]

* \[Pull Request #97: Resolve merge conflict and integrate caching mechanism\]

* \[Pull Request #100: Add level of simplifications\]

* \[Pull Request #103: Refresh side panel when tabs/pages change\]

* \[Pull Request #122: Update prompt and backend file structure\]

## Key Decisions

* **Decision 1:** The team decided to wind down work on new features to prioritize system stability, testing, and evaluation.

* **Decision 2:** Due to expert interview delays, the team decided to pivot and conduct interviews with students to gather UI feedback, while acknowledging their limited ability to provide aphasia-specific feedback.

* **Decision 3:** Decided to treat side-by-side prompt comparisons as a formal form of A/B testing to generate evaluation evidence in the absence of immediate expert feedback.

## Problems or Risks

* **Problem 1:** A severe delay in expert testing. The contact (Peter) cannot find a suitable time for the speech pathologists, meaning the team lacks direct aphasia-user feedback.

* **Problem 2:** Technical communication gaps caused rework. A misunderstanding of the codebase architecture led to a flawed frontend PR (Zixuan), which had to be reverted and corrected by Khang.

* **Problem 3:** Because the UI and AI model were actively changing during pilot testing, previous pilot test results cannot be directly compared with new ones, requiring tests to be re-run.

## Next Steps

* **Next step 1:** Conduct alternative evaluation interviews with university students and analyze the results.

* **Next step 2:** Stress-test the new side panel, levels of simplification, and caching system to ensure they integrate seamlessly without bugs.

* **Next step 3:** Prepare concrete observation points and A/B test evidence for the eventual in-person expert/user session once scheduled.
