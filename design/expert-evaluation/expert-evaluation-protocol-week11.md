# Expert Evaluation Protocol — Week 11 Follow-up

**Project:** Project 15 — Say It Differently: Real-Time Web Translation
**Team:** 04 — Fantastic 4
**Expert:** Dr Peter Worthy
**Session:** Week 11, approximately 30 minutes
**Protocol owner:** Ethan (Yiwen Pan)
**Status:** v1.0

---

## 1. Purpose

Since our previous sessions, the team has evaluated the system's output in three
ways. This session has two aims:

1. To share what that evaluation found, particularly where it relates to your
   earlier advice.
2. To ask for your judgement on decisions the team cannot make from the evidence
   alone.

The outcomes of this session will inform the final prototype and the evaluation
and ethics sections of our final report.

---

## 2. Previous Sessions

| Session | Reviewer | Focus | Record |
|---|---|---|---|
| Initial interview | Dr Worthy | Requirements — what people with aphasia need from web content | `design/interviewTranscript.md`, `design/interviewFinding.md` |
| Week 7 check-in | Dr Worthy | Interface mockup — panel, buttons, labels, slider | `week7-ui-mockup-feedback-actions.md` |
| Week 9 review | Second expert reviewer | Simplified page layout, controls, consistency across levels | `expert-feedback-week9.md` |

---

## 3. Evaluation Since the Last Session

| Method | What we did | Scale | Report |
|---|---|---|---|
| Prompt output testing | Measured reading level and page content for three prompt versions on the same four web pages | 31 outputs | `prompt-version-comparison.md` |
| Accessibility audit | Automated WCAG check of original and simplified pages using axe | 37 files | `audit-results.md` |
| Student usability sessions | Task-based sessions with university students | 15 sessions | `student-evaluation-analysis-Ethan.md` |

### Key results

- **Reading level.** 4 of 31 outputs met their reading level target. No Level 1
  output met its target of Year 2–3; the closest reached Year 3.7.
- **Images and links.** Every output removed every image (Riverfire: 26 images
  reduced to 0). Links were reduced by 85–95% (Riverfire, current prompt,
  Level 1: 93 links reduced to 2).
- **Accessibility.** Our output shows fewer automated accessibility failures than
  the original pages, but mainly because the elements that failed — images,
  buttons and links — were removed. 6 of 33 outputs failed at least one WCAG
  rule, 5 of them at Level A.
- **Interface.** 11 of 15 students had difficulty with the level slider, and 6
  could not explain what the Auto toggle does.
- **Information loss.** Students almost always reported that nothing important
  was missing. However, 2 of the 6 asked a harder comprehension question could
  not answer it from the simplified page.

**Limitation.** Participants were university students without aphasia. Their
feedback is reliable on interface clarity, but findings about language
difficulty need confirmation with people with aphasia.

---

## 4. Earlier Advice and What the Evidence Shows

| Earlier advice | Source | What our evaluation found | Question |
|---|---|---|---|
| Use consistent, meaningful images and icons alongside words | Initial interview | All images are removed; students described Level 1 as "childish" | Q1 |
| Preserve important information | Initial interview | No rule defines what is important; students could not detect what was missing | Q2 |
| Simplify to around a Year 5 reading level | Initial interview | No Level 1 output (Year 2–3 target) or Level 2 output (Year 5 target) met its target | Q3 |
| Remove link underlines and use an indicative icon | Initial interview | The model removes underlines but adds no icon, which fails WCAG 1.4.1 | Q4 |
| Label only the two ends of the slider | Week 7 | 11 of 15 students struggled with the slider; the second reviewer noted the levels need descriptions | Q6 |
| Keep layout consistent across different websites | Initial interview | Output follows each site's own colours; the second reviewer asked whether this was intentional | Q7 |

---

## 5. Format

- **Duration:** about 30 minutes
- **Recording:** audio only, with verbal consent at the start. The recording is
  kept in the team channel, not the public repository.
- **Materials:** before and after screenshots of the Riverfire and Metro South
  pages; the three reports listed in Section 3.
- **Follow-up:** we will send a short summary of the decisions and resulting
  changes after the session.

---

## 6. Questions

### Module A — Content

**Q1. Which images should be kept?**
Our tool currently removes every image. Some were decorative, but some may have
carried meaning. Research on aphasia-friendly materials suggests relevant images
can help, while some readers find certain styles of image childish — and
students described our Level 1 output the same way. How should the tool decide
which images to keep, and what kind of image is most appropriate: photographs,
icons or illustrations?

**Q2. What must never be removed?**
Students consistently reported that nothing important was missing, yet some
could not answer questions about the page. Readers cannot notice information
they never saw, so we need an explicit rule. Which categories of information
must never be removed — for example contact details, dates and times, prices,
eligibility conditions or warnings?

**Q3. Is our reading level target realistic?**
In our first interview, the target was around a Year 5 reading level. Our
Level 1 aims lower, at Year 2–3. Three separately written prompt sets never
reached Year 2–3, and none reached Year 5 exactly at Level 2. Is the Level 1
target realistic, and should the three levels be anchored differently?

### Module B — Accessibility

**Q4. Link underlines or icons?**
You suggested removing link underlines and using an indicative icon instead. Our
model removes the underline but does not add an icon, so links are shown by
colour alone. This fails WCAG 1.4.1 (Use of Colour). Would you still recommend
the icon approach, or should we keep the underline?

**Q5. What level of accessibility evidence is expected?**
We are using WCAG 2.2 Level AA as our benchmark. Automated checks cover only
part of WCAG. For a project at this stage, what accessibility evidence would you
expect us to provide?

### Module C — Interface and Consistency

**Q6. Slider labels.**
You recommended labelling only the two ends of the slider. In our student
sessions, 11 of 15 participants had difficulty with it, and some read its icons
in the opposite direction. The second reviewer also noted that users will not
know what each level means. Would labelling all three positions be acceptable,
or is there a better approach?

**Q7. One style for every website?**
The simplified page currently keeps each website's colours. Our first interview
asked for consistency across different websites, so users always know where to
look. Should we use one fixed style for all sites, or keep each site's colours?

### Module D — Next Steps

**Q8. Testing with people with aphasia.**
All usability testing so far has been with students. We understand it has been
difficult to arrange sessions with speech pathologists. Is there a realistic
option before our final report? If not, how would you recommend we describe this
limitation?

### Closing

- Is there anything we should evaluate that we have not asked about?
- Thank Dr Worthy; offer a short summary of the changes made as a result of
  this session.
