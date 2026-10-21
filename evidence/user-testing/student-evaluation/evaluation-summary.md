# Evaluation Summary: Aphasia Helper (Say It Differently)

## Date
October 2026

## Purpose
This user testing aimed to evaluate the usability, comprehensibility, and potential risk of information loss of the Aphasia Helper browser extension when assisting users in understanding complex web content (simplifying text, adjusting readability).

## Method
The evaluation was conducted by 5 team members (Chengming, Khang, Michael, Yiwen, Zixuan) who performed task-based usability testing and semi-structured interviews with 15-16 university students (majoring in fields such as computer science, information technology, electrical engineering, marketing, and business). The testing process included: first impression evaluation (without clicking), specific task execution (simplifying web pages, adjusting levels, finding specific links, etc.), comparison of three simplification levels, and summary feedback.

## Participants
A total of 15 to 16 university students participated in this evaluation. Most participants had a technical or business background, none had aphasia, and only one had some background knowledge in accessibility design. Therefore, the results of this evaluation represent formative usability feedback from general university students, not proof of actual effectiveness for people with aphasia.

## Key Findings
*   **Widespread confusion with the Slider interaction:** The slider was the most confusing control in the test. 11 out of 15 participants had difficulty with it, including not understanding the meaning of the sliding direction, misreading the icons on both ends (some thought left meant less information, while others thought it meant more), and not knowing the specific meaning of the default middle position. Some users mistook it for a progress bar and suggested changing it to buttons with clear text labels (such as Low/Med/High, or 1/2/3).
*   **"Auto" function is vaguely defined and cumbersome to operate:** 6 participants did not understand the specific role of "Auto" and made incorrect guesses such as "read aloud" or "auto-correct". In actual operation, users found that moving the slider did not immediately change the page; they had to turn on "Auto" first for it to take effect. This dual-operation logic was considered unreasonable and confusing.
*   **"Save pages" button is highly prone to misunderstanding:** At least 5 participants misunderstood this function, incorrectly interpreting it as downloading the web page, saving as a PDF, or bookmarking it for offline use.
*   **High risk of silent information loss:** During the reading comprehension test session, although almost all students claimed in their self-reports that the simplified pages did not lose important information, when asked specific questions about technical details, some participants could not find the answers in the simplified text and even gave incorrect answers. This indicates that during the simplification process, critical information (such as security vulnerability warnings) was silently deleted without the readers noticing.
*   **Most simplified pages have overly long layouts:** Although the most simplified versions were easy to scan, they used too many information boxes, making the pages too long vertically and requiring extensive scrolling. Additionally, due to the overly simple format, some participants felt it looked "childish" and lacked professional tone.
*   **User preference is significantly influenced by prior knowledge:** Most participants (7 people) preferred the middle level (Level 2), believing it struck the best balance between improving readability and retaining useful information. However, this preference was directly related to background knowledge: students with weaker domain knowledge tended to prefer the simplest level, while students with strong technical backgrounds preferred the most detailed level to retain the full technical context.

## Changes Made
*   **Renaming and Labeling:** Plan to add hover text (tooltips) to the "Auto" and "Save pages" functions to explain their exact behaviors. Consider renaming "Save pages" to a more accurate name like "Save history". Plan to add clear text labels (Low, Med, High) to the slider or consider replacing it entirely with distinct buttons.
*   **Compacting Page Layout:** Plan to place related short items in the simplified pages side-by-side on the same row (e.g., condensing 12 rows into 3) to reduce vertical scrolling. Restrict the use of prominent box styling to truly critical information only.
*   **Separating Simplification Logic:** Plan to adjust "content retention" and "reading level" as independent parameters within the LLM Prompts to ensure Level 2 and Level 3 have distinguishable differences in how much actual content they keep, rather than just changing sentence structure.

## Remaining Issues
*   **Lack of Target User Validation:** The report emphasizes that university students' preferences (such as favoring Level 2) cannot be directly used as the default design setting for people with aphasia. The actual effectiveness of the tool must still be validated by accessibility experts and real aphasia patients.
*   **Expert Intervention Needed to Determine Defaults and Loss Tolerance:** There is still no clear rule defining which categories of information absolutely cannot be deleted during the simplification process. The team needs to prioritize resolving this issue in upcoming expert panel interviews, as well as establishing which level should be set as the default.
