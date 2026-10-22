# Expert Evaluation

We could not test with people with aphasia within the course, so expert feedback was our closest view of their needs. This folder holds every expert session: what we showed, what the expert said, and what we changed because of it.

Most sessions were with **Dr Peter Worthy**, who researches accessible design for people with communication impairments. In Week 9, a second expert reviewer looked at our simplified pages.

---

## Timeline

| When | Expert | What we showed | Main feedback | What it changed |
|---|---|---|---|---|
| Before Week 6 | Dr Worthy | Nothing yet: requirements interview | People with aphasia struggle with too many words, long sentences and crowded layouts. Use short sentences and common words (about Year 5), separate blocks, consistent icons, and links that are not marked by underline alone. Never lose important information | Became our requirements and the rules in our prompts, such as protected facts and one icon per category |
| Around Week 6 | Dr Worthy | First prototype, in class | Use sans-serif text. Test on many kinds of pages, including hard ones. Keep images that matter. Flesch-Kincaid and pyaesthetics can measure the output | Led to our output testing: four very different test pages, measured with Flesch-Kincaid ([`tests/output-quality`](../../tests/output-quality/)) |
| Week 7 | Dr Worthy | Two popup mockups | Use a side panel with a thick white border instead of a popup. Keep the Auto toggle visible. Use large square buttons for users with reduced hand control. Use plain labels: "Make easier", "Show original". Label only the slider ends. Suggested a pluralistic walkthrough with several speech pathologists | Side panel, large buttons, "Make easy" and "Show original" labels, slider with icons at each end. The walkthrough could not be scheduled, so feedback was collected one session at a time |
| Week 9 | Second expert reviewer | Simplified pages and the side panel | Explain what Auto and Save pages do. Use one column, not cards side by side. Add more space. Keep the same style across levels. Prepare a clear protocol for user testing | One-column layout in the v2 prompt. Tooltips on every control. Written protocol for the student sessions |
| Week 11 | Dr Worthy | Test results, accessibility audit and student findings | The approach suits people with aphasia: it reduces both visual complexity and language level. Keep one main image at the top. Links: no underline, but colour **and** an icon. Use three buttons instead of the slider and rename "Save pages" to "Save". Keep Auto and the current page length | Confirmed the core approach. Remaining changes recorded as future work ([`expert-feedback-week11.md`](expert-feedback-week11.md)) |

---

## Files

| Session | File | What it is |
|---|---|---|
| Before Week 6 | [`interviewTranscript.md`](interviewTranscript.md) | Edited transcript of the requirements interview |
| | [`interviewFinding.md`](interviewFinding.md) | Findings from that interview, grouped by topic |
| Around Week 6 | [`expert-prototypeFeedback.md`](expert-prototypeFeedback.md) | Notes from showing the first prototype |
| Week 7 | [`../UI-Mockup/ui-mockup-feedback-peter-worthy-v2.md`](../UI-Mockup/ui-mockup-feedback-peter-worthy-v2.md) | Full summary of the mockup review |
| | [`../UI-Mockup/ui-mockup-feedback-week7.md`](../UI-Mockup/ui-mockup-feedback-week7.md) | Short list of action items for the team |
| | [`interviewTranscript/interview_0908.md`](interviewTranscript/interview_0908.md) | Raw transcript |
| Week 9 | [`expert-feedback-week9.md`](expert-feedback-week9.md) | Summary with priorities for frontend and prompts |
| | [`interviewTranscript/interview_0922.md`](interviewTranscript/interview_0922.md) | Raw transcript |
| Week 11 | [`expert-evaluation-protocol-week11.md`](expert-evaluation-protocol-week11.md) | Plan and questions for the session |
| | [`expert-feedback-week11.md`](expert-feedback-week11.md) | Summary, what it confirms, and future work |
| | [`interviewTranscript/Expert-interviewTranscript-CHENGMING.md`](interviewTranscript/Expert-interviewTranscript-CHENGMING.md) | Raw transcript |
| All sessions | [`Expert-Feedback-Conclusion-CHENGMING.md`](Expert-Feedback-Conclusion-CHENGMING.md) | Recommendations combined from every session |
| Not used | [`expert-evaluation-protocol.md`](expert-evaluation-protocol.md) | Plan for a structured walkthrough in Week 8. It did not go ahead, because no time could be found with several experts at once |
| Not used | [`expert-feedback-collection-template.md`](expert-feedback-collection-template.md) | Note-taking sheet for that walkthrough. Not used, because the walkthrough did not happen |

The raw transcripts were generated automatically from audio recordings and contain transcription errors. Use the summaries for the main points.

---

## How expert and student feedback were combined

When student feedback and expert advice disagreed, we followed the expert, because the students did not have aphasia. For example, students asked for shorter pages, but Dr Worthy advised that understanding matters more than scrolling for people with aphasia, so we kept the length. Where they agreed, such as on the confusing slider and the unclear "Save pages" label, we gave the change a higher priority.

Student results are in [`evidence/user-testing/student-evaluation/`](../../evidence/user-testing/student-evaluation/).

---

## Limitations

- **Mostly one expert.** Four of the five sessions were with Dr Worthy. The planned walkthrough with several experts did not happen.
- **No people with aphasia.** Experts can tell us what is likely to work, not whether it does. Testing with people with aphasia is the most important next step.
- **Short, informal sessions.** Most sessions were held during studio time, so we could show only part of the system each time.
