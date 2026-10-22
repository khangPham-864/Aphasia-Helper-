# Design

This folder shows how we understood our users, which designs we tried, and how expert and user feedback changed the prototype.

We could not work directly with people with aphasia during the course, so expert reviews and student usability sessions were our main sources of feedback.

---

## Expert and student evaluation

Owner: Ethan (Yiwen Pan)

### Expert evaluation

Folder: [`expert-evaluation/`](expert-evaluation/). Start with its [`README.md`](expert-evaluation/README.md), which has the full timeline and file list.

| Week | Expert | What we showed | What it changed |
|---|---|---|---|
| 7 | Dr Peter Worthy | Two popup mockups | Side panel with a clear border instead of a popup. Large square buttons. Plain labels ("Make easy", "Show original"). Auto toggle kept visible on the main panel |
| 9 | Second expert reviewer | Simplified pages and the side panel | One-column layout instead of cards side by side. More space. The same style across levels. Tooltips on every control |
| 11 | Dr Peter Worthy | Test results, accessibility audit and student findings | Confirmed the core approach: it reduces both visual complexity and language level. Recorded as future work: three buttons instead of the slider, "Save" instead of "Save pages", one main image per page, and an icon in front of every link |

The Week 7 feedback is in [`UI-Mockup/ui-mockup-feedback-peter-worthy-v2.md`](UI-Mockup/ui-mockup-feedback-peter-worthy-v2.md) and [`UI-Mockup/ui-mockup-feedback-week7.md`](UI-Mockup/ui-mockup-feedback-week7.md), next to the mockups it reviewed.

### Student evaluation

Folder: [`student-evaluation/`](student-evaluation/). Analysis: [`student-evaluation-analysis-Ethan.md`](student-evaluation/student-evaluation-analysis-Ethan.md)

Five team members each ran sessions with university students. The analysis covers the 15 first-round sessions. The raw session notes are in [`evidence/user-testing/student-evaluation/`](../evidence/user-testing/student-evaluation/).

Main findings:
- **The slider was the most confusing control.** 11 of 15 participants had some difficulty with it.
- **Auto and "Save pages" were unclear.** 6 participants could not say what Auto does, and 5 guessed "Save pages" was a different feature.
- **People could not tell when information had been lost.** Almost everyone said nothing was missing, but some could not answer questions about the page.
- **Level 2 was the most popular,** chosen by 7 of the 11 who stated a preference. Which level people wanted depended on how much they already knew.
- **The simplified pages were too long,** with too many boxes.

The report ends with 9 recommendations in priority order.

### How expert and student feedback were combined

When students and the expert disagreed, we followed the expert, because the students did not have aphasia. For example, students asked for shorter pages, but Dr Worthy advised that understanding matters more than scrolling, so we kept the page length. Where they agreed, such as on the slider and the "Save pages" label, we gave the change a higher priority.

### Limitations

- **No people with aphasia took part.** Experts can tell us what is likely to work, and students can test the controls, but neither can show that people with aphasia understand the simplified pages.
- **Mostly one expert.** The planned walkthrough with several experts did not happen.
- **Comprehension questions were asked in only 6 of 15 student sessions,** so the information-loss finding is suggestive rather than conclusive.
