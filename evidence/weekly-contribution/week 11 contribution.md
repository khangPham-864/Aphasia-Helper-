# Week 11 Contribution Evidence

## Team Progress
This week, the team heavily focused on testing, evaluation, and system refinement ahead of the final report. Major efforts included consolidating data from 15-16 student evaluation sessions to identify high-priority issues, refining backend AI prompts to improve text simplification and retention of key facts, and conducting accessibility audits against WCAG standards. On the frontend, the team enhanced the UI with hover tooltips, implemented page size limits and block lists for dynamic websites to prevent token drain, and researched and implemented a mocked user API token top-up system. 

## Individual Contributions

**Le Nguyen Khang Pham**
- Contribution: Added hover tooltips to the extension popup's slider icons, Auto and Save pages toggles, and action buttons. Tested Aphasia Helper on Fandom homepage/Auth page, confirming ad removal and automatic simplification logic on same-tab navigation. 
- Evidence: UI improvements visible in the popup; tested validation notes identifying missing original content and form controls that need checking.
- Related issue, commit, pull request, design file, test, or document: Pull Request #170

**Michael Bull**
- Contribution: Conducted a 4th student evaluation interview. Implemented a block list feature with an error message to prevent users from simplifying common dynamic websites. Implemented a page size limit to prevent excessive token usage, alongside an override setting. Updated frontend documentation to match the current codebase.
- Evidence: Functional block list and page size limit logic in the codebase; updated documentation files; interview notes.
- Related issue, commit, pull request, design file, test, or document: Commits for interview and page size limit; Pull Requests for block list and frontend docs updates.

**Chengming Zhang**
- Contribution: Consolidated 16 Student Evaluation Reports into a Conclusion document. Analysed feedback frequency to prioritise final suggestions. Revised backend simplification prompts to keep important information while making pages shorter/cleaner, and tested these changes iteratively across three webpages.
- Evidence: "Student Evaluation Conclusion" document; "Final Suggestions.md" report; Test results for the revised backend prompts.
- Related issue, commit, pull request, design file, test, or document: Issue #174, Pull Request #173

**Zixuan Cheng**
- Contribution: Modified and updated AI prompts based on expert and student feedback. Conducted a new round of user testing (3 participants) to validate adjusted prompts and the side panel interface. Researched and implemented a mocked User AI Token Top-up workflow. Documented and uploaded weekly meeting notes.
- Evidence: Written "User AI Token Support Research Report"; formal meeting notes uploaded to MS Teams; token top-up mock functionality in the extension.
- Related issue, commit, pull request, design file, test, or document: Pull Request #169, Pull Request #173

**Yiwen Pan (Ethen)**
- Contribution: Analysed 15 student evaluations to write a consolidated findings report with 9 prioritised developer recommendations. Migrated testing work into the `tests/` folder and wrote a README. Ran a side-by-side comparison of 3 prompt versions. Conducted an automated accessibility audit of simplified output against WCAG using axe (covering 37 files) and documented findings.
- Evidence: Consolidated findings report; new `tests/` directory structure with README; side-by-side prompt comparison report; WCAG audit results document.
- Related issue, commit, pull request, design file, test, or document: Task #182, Pull Request #183, Pull Request #184

## Completed Issues or Tasks
- [Pull Request #169: Adjust prompts]
- [Pull Request #170: Extension Update and Ad-Page Test]
- [Pull Request #173: Implement mockup AI token top-up, User AI Token Support Report, student evaluation]
- [Issue #174: Revised backend simplification prompts]
- [Task #182: Audit the simplified output against WCAG]
- [Pull Request #183: Migrate tests, run prompt comparisons, and accessibility audit]
- [Pull Request #184: Consolidated findings report from student evaluations]

## Key Decisions
- **Decision 1:** To use frequency analysis on the consolidated student evaluations as the primary basis for prioritising final UI/UX and prompt improvements.
- **Decision 2:** To implement a mock subscription page and UI button for the User API token support, rather than a full authentication/database mechanism, due to severe time constraints.
- **Decision 3:** To implement a page size limit to prevent users from accidentally using all of their tokens on a single massive webpage.

## Problems or Risks
- **Problem 1:** Finding actual target users (patients with aphasia) for testing has been unsuccessful so far, forcing reliance on student and expert evaluations.
- **Problem 2:** Current API token restrictions pose a risk for smooth demonstrations during the final presentation; an alternative solution is urgently needed.
- **Problem 3:** Balancing the AI output so that pages are shorter and cleaner visually, without accidentally omitting essential information or minority observations.

## Next Steps
- **Next step 1:** Discuss and apply the remaining priority UI/UX and prompt fixes identified in the final student evaluation reports.
- **Next step 2:** Finalise all system documentation, conduct final stress testing for bugs, and prepare the project for the final report and demo presentation.
