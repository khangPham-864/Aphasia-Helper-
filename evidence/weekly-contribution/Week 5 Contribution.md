# Week 5 Contribution Evidence

## Team Progress

This week marked the foundational setup for Project 15 ("Say It Differently: Real-Time Web Translation"). The team officially finalized project allocation, divided roles based on technical strengths, and submitted the Team Pitch video and Statement of Work (SoW). Significant progress was made on the system architecture, including the creation of a C4 Level 2 Container Diagram and the initial setup of the backend repository. The team successfully connected the frontend and backend via an API gateway. On the research front, the team investigated aphasia accessibility requirements, formulated draft LLM prompts, created an early UI mockup, and conducted a critical foundational interview with Dr. Peter Worthy to understand specific web barriers (dense text, visual clutter) for individuals with aphasia.

## Individual Contributions

**Chengming Zhang**

* Contribution: Led team task allocation and delivery planning, breaking Project 15 into implementable work packages based on skill distribution. Took ownership of the Privacy & Security architecture, establishing a "privacy-by-design" approach (local filtering, minimal data transmission). Provided cross-component technical support across the extension, DOM extractor, and backend API.

* Evidence: "C4 Level 2 - Container Diagram"; Backend code snippets (`errors.py`, `transform.py`); documented workload estimations.

* Related issue, commit, pull request, design file, test, or document: Pull Requests #3, #4, #5, #6 (Code reviews/support).

**Zixuan Cheng**

* Contribution: Managed the QA process during the studio and documented tutor feedback. Finalized modifications for the Statement of Work (SoW) and submitted the Team Pitch video. Conducted backend R&D to evaluate frameworks, developed the initial version of the backend project, and pushed the scaffolding to the team's GitHub repository.

* Evidence: Feedback collection documentation; Initial backend codebase creation.

* Related issue, commit, pull request, design file, test, or document: Branch/Commit `cheng351-patch-2` ("Created demo program for testing purposes").

**Michael Bull**

* Contribution: Conducted background research into aphasia and methods for accessible design. Created a draft LLM prompt based on this research. Developed a mockup prototype application for early feedback to clarify the design direction. 

* Evidence: Mockup prototype application codebase.

* Related issue, commit, pull request, design file, test, or document: Commit `8ce2df7`.

**Le Nguyen Khang Pham**

* Contribution: Connected the frontend and backend through the API gateway, confirming the full request flow. Improved API reliability through validation and error handling. Conducted a comprehensive interview with Dr. Peter Worthy to identify key web accessibility barriers for people with aphasia (e.g., underlining on links, visually complex layouts).

* Evidence: API Gateway integration codebase; Full interview transcript with Dr. Peter Worthy.

* Related issue, commit, pull request, design file, test, or document: Pull Requests #4, #5, #6.

## Completed Issues or Tasks

* \[Task: Submit Team Pitch Video and Statement of Work\]

* \[Task: Project 15 Task Allocation and Delivery Planning\]

* \[Task: Conduct foundational aphasia research and expert interview\]

* \[Pull Request #4: Containerise built semantic engine in the backend\]

* \[Pull Request #5: Solve API Gateway issue and allow backend to return correct status code\]

* \[Pull Request #6: Refactor the backend codebase\]

* \[Commit `8ce2df7`: Push mockup prototype application\]

* \[Commit `cheng351-patch-2`: Add demo program for testing\]

## Key Decisions

* **Decision 1:** Allocated tasks based strictly on member technical capabilities (data science, software dev, frontend dev) rather than generic assignment, establishing a clearer delivery structure and reducing overlap.

* **Decision 2:** Adopted "Privacy-by-Design" as a core architectural constraint from day one, meaning the system will rely on local content filtering, stateless backend endpoints (`POST /transform`), and no persistent storage of browsing content.

* **Decision 3:** Decided on a specific backend tech stack (FastAPI/Python) after evaluating project requirements and team proficiency.

* **Decision 4:** Based on expert insights, decided the system must address visual clutter and layout consistency (e.g., clear icons, removing hyperlink underlines, consistent placement of text/images) in addition to just simplifying text.

## Problems or Risks

* **Problem 1:** Interviewing direct target users (people with aphasia) is highly difficult due to ethical approvals and the rarity of the condition. The team is mitigating this by relying on domain experts like Peter Worthy.

* **Problem 2:** LLM processing latency is a significant risk. Sending requests to an LLM is inherently slow and could impede the real-time usability of the extension.

* **Problem 3:** Integration challenges arose early because errors appeared differently across the frontend, API gateway, and backend, making debugging difficult.

* **Problem 4:** Balancing Privacy vs. Functionality: the extension must transform meaningful content while actively minimizing the browsing data exposed to the cloud backend.

## Next Steps

* **Next step 1:** Define and document the initial API endpoints and JSON structures for the frontend team to consume.

* **Next step 2:** Begin building the DOM extractor and DOM reconstructor to map transformed content back to the correct webpage blocks securely.

* **Next step 3:** Present the initial prototype and mockups to Peter Worthy to gather feedback and lock in the scope for the Checkpoint 1 submission.
