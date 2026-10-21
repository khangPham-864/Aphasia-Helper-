# Student Evaluation — Analysis and Recommendations

**Project 15 · Say It Differently (Aphasia Helper)**
**Team 04 — Fantastic 4**
**Written by:** Ethan (Yiwen Pan)
**Date:** 12 October 2026

**Source data:** 15 student evaluation sessions run by Chengming, Khang, Michael, Yiwen and Zixuan, three participants each. Participants were university students in computer science, IT, electrical engineering, marketing and business. None had aphasia, and only one had any accessibility background.

---

## Read this first: what student testing can and cannot tell us

Our users are people with aphasia. Our testers were university students. That gap decides which findings we should act on.

**Findings we can trust**

- Whether a control can be worked out without being told what it does. If a computer science student cannot guess what a button does, someone with a language impairment will not do better.
- Whether the three levels are actually distinguishable.
- Whether information survives simplification. This is measured by asking comprehension questions, not by asking people how they feel.
- Layout problems such as excessive scrolling.

**Findings we should not act on directly**

- "This is easy to read." Students read at an adult level. Their sense of easy is not our users' sense of easy.
- "Nothing important is missing." See Finding 5 — students said this and were wrong.
- Which level is best overall. Students chose based on their own reading ability, which is not the ability we are designing for.

Everything below is sorted accordingly.

---

## Finding 0 — A labelling problem to fix before anyone quotes this data

**The team recorded the three levels in two opposite directions.**

| Interviewer | Recorded as simplest |
|---|---|
| Chengming, Khang, Zixuan | Level 1 |
| Michael, Yiwen | Level 3 |

The project definition is **Level 1 = Simple, Level 2 = Standard, Level 3 = Complex**, so Chengming, Khang and Zixuan match the spec and Michael and Yiwen are reversed.

The good news is that the descriptions agree even where the numbers do not. The version described as "boxes", "cards", "childish" and "for kids" is the same artefact in every set of notes — Michael and Yiwen simply numbered it 3 instead of 1. So the data is usable once relabelled, and this report uses the correct mapping throughout.

**Why it matters beyond bookkeeping.** Two interviewers, both of whom wrote the prompts themselves, independently assumed the slider ran the other way. If the people who built it read the direction backwards, the interface is not communicating the direction. That is the same problem the participants report in Finding 1.

**Do this**

1. Relabel the five reversed session records before any of this goes into the final report.
2. Check what the slider position actually sends to the backend. If the leftmost position sends level 1, confirm the icon at that end is the one showing *less* text.
3. Treat comprehension results as provisional until step 1 is done — we currently cannot be certain which version each comprehension question was asked about.

---

## Finding 1 — The slider is the single most confusing control

Eleven of fifteen participants had some difficulty with it. The problems are distinct and need separate fixes.

**It does not look draggable.** One participant "didn't realize the slider could be dragged, I thought it was just a progress bar". Another said "they do not slide; they just choose a level", and asked for buttons instead.

**The default middle position is ambiguous.** Two participants did not know whether the middle meant the page was already partly simplified or still original.

**The icons are read in opposite directions by different people.** This is the clearest evidence in the whole study:

| Participant | What they thought the left icon meant |
|---|---|
| Zixuan P1 | fewer lines, less text |
| Zixuan P2 | sparse layout |
| Zixuan P3 | a short article |
| Khang P1 | less information |
| Yiwen S1 | the original, densely packed page |
| Chengming P1, P2 | unsure, could not connect them to levels |

Three participants read left as *less*, one read left as *more*, and two could not read them at all. Some of these were marked "correct" in our own notes, which means we have been scoring contradictory answers as right.

**Recommendation**

- Add text labels to the three positions. Participants asked for this unprompted — "add three small text labels (Low, Med, High)" and "add clear 1, 2, 3 numeric ticks; the current dots are too vague".
- Consider replacing the slider with three buttons. Nobody actually slides it; they pick a position.
- Make the icons unambiguous or drop them. An icon that half the room reads backwards is worse than no icon.

> **Note the tension with expert advice.** Our expert advised labelling only the two ends and letting users infer the middle. Students want all three labelled. Students are not our users, so this does not overturn the expert's view — but it is worth putting to him, because the underlying problem he was solving (too much text on a small control) and the problem students hit (no idea what the positions mean) are both real.

---

## Finding 2 — "Auto" is not understood, and its dependency on the slider annoys people

Six of fifteen participants could not say what Auto does, including two who still could not after using it. Wrong guesses included "read aloud" and "auto-correct".

The sharper problem is how it behaves. One participant moved the slider, nothing happened, and had to discover that Auto must be on first:

> "I didn't like the auto at all." / "it was just kind of silly to have a toggle when I had a slider, like I have to click 2 different buttons." / "you change the slide and you have to have the auto activated to change it."

**Recommendation**

- Moving the slider should re-simplify the page immediately, without requiring Auto. Right now a user can change the setting and see nothing happen, which reads as the tool being broken.
- Rename Auto to state what it automates, for example "Simplify every page".
- Add hover text explaining it. A participant specifically asked for "a little question mark icon next to Auto so it tells me what exactly it's automating on hover."

> This last point lines up directly with the hover-label task already planned for this week. The student data gives that task a concrete target: Auto and the Save pages toggle are the two controls that need it most.

---

## Finding 3 — "Save pages" sounds like something it is not

Five participants guessed wrong, and the wrong guesses were consistent: bookmark, download, save as PDF, save for offline. Two more simply did not know.

> "It sounds like a download function rather than a history/caching function."
> "ambiguous and easily confused with bookmarks"

**Recommendation**

Rename it. A participant suggested "Save history". Anything that signals *reuse the simplified version next time* rather than *download this page* would work. This is a one-line change with a clear payoff.

---

## Finding 4 — The simplified page is too long and has too many boxes

Four participants raised this independently.

> "12 buttons that currently require about 12 rows could be arranged across about 3 rows."
> "way too simplified and way too many boxes" / "that's just so many boxes and there's nothing else"
> "the text is still very long"

**Recommendation**

- Put related short items on the same row instead of one per row. Vertical length is being spent on things that do not need it.
- Use boxes only for information that is genuinely key. This matches a problem already identified in our prompt testing, where the glossary was being boxed as if it were critical information.

One participant also asked for more visual separation between sections rather than a single uniform colour, which is compatible with using fewer boxes — fewer boxes, more clearly differentiated.

---

## Finding 5 — The most important result: people cannot tell when information has been lost

Almost every participant said nothing important was missing. Six were then asked two comprehension questions about the page, and the answers did not match the self-reports.

Of the six asked the harder question — what the security risk is when user input is used as a format string:

- Two could not answer at all from the simplified page.
- At least one answered correctly but volunteered that they knew it already, not from the text.
- The rest answered correctly.

Two more participants raised the same worry unprompted without being tested:

> "It probably doesn't give me enough information in terms of how to use printf in my assignment."
> "afraid of missing crucial parameter explanations"

**Why this matters more than anything else in this report.** We have been treating "users said nothing was missing" as evidence that simplification is safe. It is not evidence of anything. A reader cannot notice the absence of information they never saw. Our Checkpoint 1 report records our mitigation for information loss as making sure the lost information is unimportant — this finding shows we cannot verify that by asking.

**Recommendation**

- Comprehension questions must be asked in every future evaluation session. They were asked in only 6 of 15, which is why this finding is suggestive rather than conclusive.
- Keep the automated fact-preservation check in the prompt test harness. It is the only check in the whole project that catches silent information loss, and it does not depend on anyone noticing.
- When the expert session happens, this is the question to put first: which categories of information must never be dropped. We still do not have a rule for it.

---

## Finding 6 — Level 2 wins, but which level people want depends on how much they already know

Eleven participants stated a preference.

| Preferred level | Count |
|---|---|
| Level 2 (Standard) | 7 |
| Level 1 (Simple) | 3 |
| Level 3 (Complex) | 1 |

The pattern underneath the numbers is more useful than the numbers:

- A third-year computer science student who already knew the material chose **Level 3** — "keeps the full technical context intact".
- An electrical engineering student judging the page against a real assignment chose **Level 2** and rejected Level 1 as too thin.
- A marketing student with no technical background chose **Level 1** — it "at least helped her understand it was explaining a code command".

**The less a reader already knows, the more simplification helps them.** That is a good sign for the product, because our users are at the far end of that scale. It also means student preference for Level 2 should not be read as "Level 2 is the right default for people with aphasia".

**Recommendation**

- Keep all three levels. The spread in preferences is real and tracks a real difference in readers.
- Do not set the default from student preference. Ask the expert panel what the default should be.
- Several participants described Level 1 as "childish" or "for kids". Our expert already warned about tone — "use a respectful adult tone, do not write it for children" is in the Simple prompt and it is not being followed strongly enough. Worth a prompt revision.

---

## Finding 7 — Level 2 and Level 3 are too similar

All three of Chengming's participants said Level 2 and Level 3 were hard to tell apart. One of Michael's said Level 3 "doesn't seem that different to the original".

This confirms a concern raised during prompt design: the three levels control reading difficulty but do not clearly differ in **how much content they keep**. If Level 3 keeps almost everything and Level 2 keeps almost everything, the only difference left is sentence length, which is not enough to be noticeable.

**Recommendation**

Make content retention an explicit, separate dial in the prompts rather than a side effect of reading level. Level 3 should visibly keep more than Level 2, not just phrase it differently.

---

## Where students confirmed the expert's advice

Three pieces of expert advice were independently validated:

**Large, high-contrast primary button.** The expert asked for large square buttons because aphasia often follows stroke, which can also affect movement control. A participant singled this out without being prompted:

> "The 'Make easy' button is massive and has a high-contrast dark background. This is excellent accessibility design for users with motor or cognitive difficulties."

Another listed it as the most useful part of the whole tool: "very large and visible at first glance."

**Plain wording on the main action.** The expert chose "Make easier" over "Simplify". "Make easy" was the single most frequently named useful feature, and almost everyone guessed its function correctly before clicking.

**Boxes only for key information.** The expert's layout advice and the students' complaint about too many boxes point the same way.

## Where students disagreed with the expert

**Slider labels.** The expert advised labelling only the two ends. Students want all three positions labelled. Both are responses to real problems. This should go to the expert panel rather than being settled internally.

---

## What this round did not cover

Listing these honestly matters more than padding the findings.

- **No participant had aphasia.** Nothing here tells us how the tool performs for its actual users.
- **Comprehension was tested in only 6 of 15 sessions.** The strongest finding in this report rests on the smallest sample.
- **Task completion times were recorded by only one interviewer.** No comparison across levels is possible.
- **Most sessions used the same test page**, a Linux manual page. It is a hard case and a reasonable choice, but one participant could not engage with it at all — "at first I didn't understand why she was reading a code document to begin with". Findings may not generalise to the government and health pages our users actually need.
- **Question coverage varied between interviewers.** Some sessions skipped Q3, Q5 or the comprehension questions entirely.

---

## Recommended priority order

| # | Change | Why | Size |
|---|---|---|---|
| 1 | Fix the level labelling in our own records | Blocks use of this data in the final report | Small |
| 2 | Slider moves should apply immediately, without Auto | Users change a setting and see nothing happen | Small |
| 3 | Rename "Save pages" | Five participants guessed a different feature | Small |
| 4 | Add text labels to the slider positions | Most confusing control; requested unprompted | Small |
| 5 | Add hover text to Auto and Save pages | Already planned this week; this gives it a target | Small |
| 6 | Compact the simplified page layout | Raised independently by four participants | Medium |
| 7 | Ask comprehension questions in every future session | Only reliable way to detect information loss | Process |
| 8 | Separate content retention from reading level in the prompts | Levels 2 and 3 are not distinguishable | Medium |
| 9 | Review the Simple level for adult tone | Repeatedly described as childish | Medium |
