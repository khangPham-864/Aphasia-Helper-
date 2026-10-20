# Week 6 & 7 Contribution Evidence

## Team Progress

During Weeks 6 and 7, the team made major pivots in project management and workflow based on direct feedback from the tutor following Checkpoint 1. To address concerns about working in silos, the group was formally restructured into dedicated Development and Testing teams to foster genuine collaboration. The GitHub Project Board was completely overhauled to an Epic -> Feature -> Task structure, mandating strict start/due dates and evidence for all pull requests. 

On the technical and research side, the team prepared heavily for upcoming expert interviews. The testing team finalized an initial testing framework featuring three controlled simplification levels (L1 Strong, L2 Moderate, L3 Light) and generated sample outputs across 5 webpages using Gemini LLM. The development team designed new UI mockups for the browser extension (featuring "Ready", "Processing", and "Done" states) to present during the expert review. Finally, a requirements traceability matrix was built to map the initial expert interview requirements directly to the current codebase.

## Individual Contributions

**Chengming Zhang**

* Contribution: Completed the initial testing framework for webpage simplification (readability, semantic preservation, visual complexity, expert evaluation criteria). Designed 3 controlled simplification levels (L1, L2, L3) with acceptance criteria. Tested 5 representative webpages and compiled quantitative, semantic, and visual evaluation evidence.
* Evidence: Testing Protocol; Metrics Framework; Tiered Prompts and Acceptance Criteria; Quantitative and Integrated Testing Results documents.
* Related issue, commit, pull request, design file, test, or document: Evidence uploaded to `ZCM Testing/tests/` repository branches.

**Zixuan Cheng**

* Contribution: Managed Checkpoint 1 report submission and updated AI API configurations in the `.env` file. Supported the team restructuring and led the Testing Team task distribution. Executed Chengming's leveled prompts using the Gemini LLM to generate HTML files for analysis. Overhauled the GitHub project board (adding dates/evidence constraints) to address tutor feedback.
* Evidence: Checkpoint 1 submission document; AI-generated text HTML files; Updated `.env` file; Formatted meeting notes.
* Related issue, commit, pull request, design file, test, or document: Pull Request #23 (LLM upload `.env` file).

**Yiwen Pan (Ethen)**

* Contribution: Transitioned to the expert interview workstream. Built a requirements traceability matrix mapping Peter's 11 initial interview requirements against current codebase implementation. Completed the Expert Feedback Collection Template (UI usability, text preferences, feature prioritization). Drafted the Expert Evaluation Protocol to structure the upcoming session.
* Evidence: Requirements Traceability Matrix; Expert Feedback Collection Template; Expert Evaluation Protocol draft.
* Related issue, commit, pull request, design file, test, or document: Task #45, Task #37.

**Le Nguyen Khang Pham**

* Contribution: Created mockup popup UI designs for the web extension based on preparation for the expert evaluation. Designed three distinct visual states for the extension: Ready, Processing, and Done.
* Evidence: Mockup UI images (uploaded documents showing extension states and toggles).
* Related issue, commit, pull request, design file, test, or document: Pull Request #50 (Mock pop-up design for expert evaluation); Commit `6308e65`.

**Michael Bull**

* Contribution: Led the team restructuring effort to resolve internal communication issues. Reorganized the GitHub project board into a new Epic/Feature/Task structure and enforced date/evidence tracking. Created a UI mockup design with explanations of design choices for the upcoming expert interview.
* Evidence: Updated GitHub Project Board structure; UI Mockup design file/report.
* Related issue, commit, pull request, design file, test, or document: PR link for mockup design and design choices.

## Completed Issues or Tasks

* [Task #37: Draft Expert Evaluation Protocol]
* [Task #45: Create Expert Feedback Collection Template]
* [Pull Request #50: Mock pop-up design for expert evaluation]
* [Pull Request #23: LLM chore: upload .env file]
* [Task: Checkpoint 1 Document Submission]
* [Task: Testing Protocol & Metrics Framework Generation]

## Key Decisions

* **Decision 1:** Restructure the group into dedicated Development and Testing sub-teams to eliminate "siloed" work and enforce genuine, visible collaboration as mandated by the tutor.
* **Decision 2:** Completely overhaul the GitHub project board structure to use Epics (team goals), Features (sub-team goals), and Tasks (individual work) with mandatory PR links and dates before closing.
* **Decision 3:** Adopt a multi-dimensional evaluation approach for simplification (readability improvement + semantic preservation + structural integrity) rather than relying on a single readability score, as critical information loss counts as a failure.
* **Decision 4:** The upcoming expert evaluation will strictly assess what has already been built against the requirements from the first interview, rather than gathering new initial requirements.

## Problems or Risks

* **Problem 1:** Internal team management challenges: ambiguity in roles and a lack of cross-communication caused the team to fracture into silos, risking failure of the course regardless of technical output.
* **Problem 2:** Recruiting direct target users (people with aphasia) is highly difficult. The team must rely on Peter Worthy to connect them with experienced speech pathologists instead.
* **Problem 3:** Technical roadblocks for the testing team: running the system locally defaults to a mock provider that returns unchanged pages, requiring explicit API keys and specific model confirmations to generate real test samples.
* **Problem 4:** Improving reading difficulty scores (like Flesch-Kincaid) does not guarantee successful simplification, as AI outputs sometimes introduce severe semantic or structural issues.

## Next Steps

* **Next step 1:** Conduct the expert interviews with speech pathologists to gather feedback on the current UI mockups and LLM prompt outputs.
* **Next step 2:** Complete Task #46 (Compile AI Simplification Samples for Interview) to ensure multi-model outputs are ready for the experts to review.
* **Next step 3:** Begin planning and implementing the next major technical feature: the UI and backend options for the "Level of Simplification" slider.
