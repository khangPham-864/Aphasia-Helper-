# Aphasia Helper – Student Evaluation Protocol (v2)

Sep 25, 2026 · @Someone

## Overview

This session tests two things: whether a new user can work out the Aphasia Helper popup without help, and whether the simplified page is easier to read without losing key information. **Total time: about 10 minutes per participant.**

| Section | Time |
| --- | --- |
| Intro, consent and background | 1.5 min |
| Part 1 – First impression (no clicking) | 1.5 min |
| Part 2 – Tasks | 3 min |
| Part 3 – Compare the three levels | 3 min |
| Part 4 – Wrap-up | 1 min |

**Limitation:** participants are not people with aphasia. This session tests discoverability and general readability only; it cannot confirm the tool helps its target users. Testing with people with aphasia, or review by a speech pathologist, is future work.

**Test page setup**

| Item | Detail |
| --- | --- |
| Test page | [printf(3) – Linux manual page](https://man7.org/linux/man-pages/man3/printf.3.html) (man7.org) |
| Comprehension Q-A | "Where does printf() send its output by default?" — **Answer:** standard output (stdout). |
| Comprehension Q-B | "The page warns about writing printf(foo). Why is that risky?" — **Answer:** if foo comes from user input it may contain % (e.g. %n), which can write to memory and create a security hole. |
| Task 5 target | The **snprintf(3)** link in the *See Also* section. |

Q-A checks that the main purpose survives simplification. Q-B checks that a warning buried near the bottom (the *Bugs* section) isn't cut. Because participants study software, note if they answer from prior knowledge rather than the page ("I already knew that").

| Your interview (each team member does 3–5) | Level order |
| --- | --- |
| 1st and 4th | 1 → 2 → 3 |
| 2nd and 5th | 2 → 3 → 1 |
| 3rd | 3 → 1 → 2 |

Throughout: record what the participant **says and does**. Don't explain or hint unless they are stuck for more than 30 seconds, and note it if you do.

## Intro and consent (read aloud)

> "Thanks for helping. We're testing a browser extension called Aphasia Helper for our DECO3801 project. We're testing the tool, so there are no wrong answers. It takes about 10 minutes.
>
> I'd like to record the screen and audio as evidence for our course. The recording is only seen by our team and course staff, your name isn't used, and it's only used for this project. You can skip any question or stop at any time, and ask us to delete the recording.
>
> As you go, please think aloud: say what you're looking at and what you expect to happen. Are you happy to continue?"

Record: **Consent to take part: Y / N** · **Consent to be recorded: Y / N**. Start recording, then ask them to say "yes" again on the recording so consent is captured as evidence. Record only the screen and voice, not their face. If they agree to take part but not to recording, run the session with notes only and mark the note sheet "notes only".

## Participant background

1. What do you study or do for work?
2. How often do you use browser extensions? *(Never / Sometimes / Often)*
3. Have you used any tool that simplifies or reads out web pages before? *(Y / N – which?)*
4. Do you have any experience with aphasia or accessibility? *(optional)*

## Part 1 – First impression, no clicking (1.5 min)

Open the popup only. Say: *"Please don't click anything yet. Just look."*

**Q1.** What do you think this tool does?

**Q2.** What do you notice about the slider? What do you think it does?

**Q3.** What do you think the icons next to the slider mean?

**Q4.** *(Point to each in turn)* What do you think this button does? — Auto · Save pages · Make easy

For each control, mark on the note sheet: **✓ correct · \~ partly · ✗ wrong**.

## Part 2 – Tasks (3 min)

Open the test page. Say: *"Take about 30 seconds to skim this page."* Then give each task one at a time. Don't explain how.

| # | Task (read aloud) |
| --- | --- |
| T1 | "Make this page easier to read." |
| T2 | "Now make it as simple as it can go." |
| T3 | "Go back to the original page." |
| T4 | "Make the extension stop saving the pages you visit." |
| T5 | "Make the page simple again, then find the link to snprintf(3)." |

For each task record: **✓ done alone · H done with a hint · ✗ not done**, the rough time in seconds, and anything they said or tried.

After the tasks, ask:

**Q5.** What do you think 'Auto' does now? *(Skip if they already used it.)*

**Q6.** Was anything in the popup confusing or surprising?

## Part 3 – Compare the three levels (3 min)

Show the levels in this participant's order (see *Before the session*). Give about 20 seconds per level, then ask:

**Q7.** On a scale of 1 to 5, how easy is this version to read? *(1 = very hard, 5 = very easy)*

**Q8.** Is anything missing or harder to understand than the original?

On the **most simplified level (Level 3)** only, ask your two prepared comprehension questions. Record whether each answer is correct.

After all three levels:

**Q9.** Could you tell the three levels apart? *(If not: which ones seemed the same?)*

**Q10.** Which level would you choose for yourself, and why?

## Part 4 – Wrap-up (1 min)

**Q11.** What was the most confusing part of Aphasia Helper?

**Q12.** What was the most useful part?

**Q13.** If you could change one thing, in the popup or the simplified page, what would it be?

**Debrief:** thank the participant, answer any questions they have, and explain any control they didn't work out.

## Note sheet (one per participant)

Participant ID (initials + number, e.g. MB2): \_\_\_\_ · Date: \_\_\_\_ · Interviewer: \_\_\_\_ · Level order: \_\_\_\_ · Consent: Y / N · Recording: Y / N

**Part 1 – First impression** (✓ / \~ / ✗)

| Control | Result | What they said |
| --- | --- | --- |
| Tool purpose |  |  |
| Slider |  |  |
| Slider icons |  |  |
| Auto |  |  |
| Save pages |  |  |
| Make easy |  |  |

**Part 2 – Tasks** (✓ / H / ✗)

| Task | Result | Time (s) | Notes |
| --- | --- | --- | --- |
| T1 Easier |  |  |  |
| T2 Simplest |  |  |  |
| T3 Original |  |  |  |
| T4 Stop saving |  |  |  |
| T5 Find link |  |  |  |

**Part 3 – Levels**

| Level | Ease (1–5) | Missing or harder? |
| --- | --- | --- |
| Level 1 |  |  |
| Level 2 |  |  |
| Level 3 |  |  |

Comprehension on Level 3: Q-A ✓ / ✗ · Q-B ✓ / ✗ · Levels distinguishable: Y / N · Preferred level: \_\_\_\_

**Other observations and quotes:**
