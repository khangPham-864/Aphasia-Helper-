# Week 10 Contribution Evidence

## Team Progress

This week, the team's primary focus was conducting extensive user and expert testing, alongside preparing for the Checkpoint 2 report. The team successfully conducted 15 in-person student evaluations using a newly finalized, shared evaluation protocol (Versions 1 & 2) to ensure consistency. We also held an additional Aphasia Expert interview to gather targeted accessibility feedback. On the technical side, the team implemented a new "Settings" UI to switch AI models, improved the system's error handling by displaying specific HTTP status messages (like 503 for Gemini failures), and updated backend prompts (`prompt.py`) based on the expert feedback. 

## Individual Contributions

**Chengming Zhang**

* Contribution: Conducted an additional Aphasia Expert Interview. Finalised the shared Team Interview Evaluation Protocol (V1 & V2) with Michael. Completed 3 in-person student evaluations.
* Evidence: Additional expert interview notes; Team Evaluation Protocol docs; Transcripts, insight reports, and suggestions for 3 participants.
* Related issue, commit, pull request, design file, test, or document: `general-interview-protocol.md`, `CHENGMING/` interview folders.

**Zixuan Cheng**

* Contribution: Recorded and transcribed the expert interview during the studio session. Designed and implemented the "Settings" feature in the side panel for switching AI models. Conducted 3 prototype evaluation interviews with qualitative analysis. Led the Checkpoint 2 report preparation and drafted the main body. Recorded and uploaded team meeting notes.
* Evidence: Expert interview transcript; functional Settings UI in the extension; 3 interview transcripts & analysis; Checkpoint 2 report draft; Meeting notes.
* Related issue, commit, pull request, design file, test, or document: Pull Request #147, Pull Request #155.

**Le Nguyen Khang Pham**

* Contribution: Replaced generic warning messages with specific error status codes (503 for Gemini failures/empty responses, 502 for backend connection failures) in the side panel. Conducted 3 Aphasia Helper evaluation interviews.
* Evidence: Improved error handling functionality in the UI; Interview transcripts and findings for 3 participants.
* Related issue, commit, pull request, design file, test, or document: Pull Request #144, Pull Request #146.

**Michael Bull**

* Contribution: Contributed to the Checkpoint 2 report, focusing on the future work section. Co-created the student interview protocol with Chengming. Conducted and formatted results for 3 student interviews. Conducted initial testing and identified issues to be resolved.
* Evidence: Checkpoint 2 documentation contributions; Student interview protocol; 3 formatted interview results; Documented testing issues.
* Related issue, commit, pull request, design file, test, or document: Mentioned as PRs and Docs in the report.

**Yiwen Pan (Ethen)**

* Contribution: Generated the transcript and analysis report for Week 9 expert interviews. Reorganized the LOS-testing file directory and completed main testing. Updated `prompt.py` based on expert feedback. Conducted 3 student interviews.
* Evidence: "Expert Feedback Week 9 Summary" report; updated `prompt.py` file; new testing directory structure; Test report; 3 student interview records.
* Related issue, commit, pull request, design file, test, or document: `expert-feedback-week9`, `prompt.py`.

## Completed Issues or Tasks

* [Pull Request #144: Better error messages]
* [Pull Request #146: Add student evaluation interviews (Khang)]
* [Pull Request #147: Implement the settings feature and add student evaluation]
* [Pull Request #155: Upload week 9 meeting notes, checkpoint 2 report link, and expert interview transcript]
* [Task: Finalise Team Interview Evaluation Protocol V1 & V2]
* [Task: Complete 15 Student Evaluation Interviews across the team]

## Key Decisions

* **Decision 1:** Stop all work on new features and instead focus entirely on ensuring the system is finalised, stress-tested, and ready for the final report.
* **Decision 2:** Use a shared, standardized evaluation protocol for all team interviews to improve consistency and make participant feedback easier to compare.

## Problems or Risks

* **Problem 1:** Slight delays in finishing the interviews on time mean the analysis and planning of bug fixes will have to wait until after the Checkpoint 2 submission.
* **Problem 2:** Analyzing qualitative data from 15 students requires careful synthesis to distinguish between general usability complaints and aphasia-specific accessibility concerns.
* **Problem 3:** 503 errors are frequently encountered during testing, necessitating the use of scripts to resolve them and requiring close communication with the team.
* **Problem 4:** UI/UX issues identified during testing: first-time users struggle with the Auto toggle/sliders, and simplified pages can sometimes become vertically long, requiring excessive scrolling.

## Next Steps

* **Next step 1:** Analyze all 15 student interview records systematically to identify prioritized optimizations for the project.
* **Next step 2:** Implement the specific design changes identified during the expert and student interviews.
* **Next step 3:** Finalise the documentation for the system, stress test the codebase, and fix any bugs ahead of the final presentation.
