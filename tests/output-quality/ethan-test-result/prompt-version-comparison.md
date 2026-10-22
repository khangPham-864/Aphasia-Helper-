# Prompt Version Comparison — v1, Michael's, v2

**Project 15 · Say It Differently (Aphasia Helper)**
**Team 04 — Fantastic 4**
**Written by:** Ethan (Yiwen Pan)
**Date:** 12 October 2026
**Updated:** 22 October 2026 — added section 9, what the Week 11 expert review said about these findings
**Closes:** [Task] Compare the three prompt versions
**Pass criteria taken from:** #85

---

## What this is

We have written three different sets of prompts. Each set has been run over
the same four web pages. Until now we had never put the results side by side,
so we could not say whether our changes made the tool better or worse.

This report does that comparison.

| Set | Prompt file | Who wrote it |
|---|---|---|
| **v1** | `prompts_Ethan.py` | Ethan, first attempt |
| **Michael** | `prompts-michael.md` | Michael |
| **v2** | `prompts_Ethan_v2.py` | Ethan, rewritten after Peter's Week 7 advice and the Week 9 expert review |

v2 is the set the tool uses now.

### How we measure "simpler"

**Reading grade** is a number that estimates how hard a text is to read. It
comes from sentence length and word length. Grade 5 means a typical
ten-year-old can read it. Grade 12 means final-year high school. Lower is
simpler. The exact measure is Flesch-Kincaid, which is the standard one.

We also count what is actually in the page: how many headings, how many
bullet points, how many links, how many images.

### What counts as a pass

These targets are not invented here. They come from issue #85, which the team
agreed on earlier.

| Level | Target reading grade | Counts as a pass |
|---|---|---|
| L1 Simple | 2–3 | between 1.5 and 3.5 |
| L2 Standard | 5 | between 4.5 and 5.5 |
| L3 Complex | 6–8 | between 5.5 and 8.5 |

The three levels also have to come out in the right order: Simple must be
easier than Standard, which must be easier than Complex.

---

## The short version

**Only 4 of our 31 outputs hit the reading grade we said we were aiming for.**

The interesting part is that all three prompt sets fail in the same way. So
the question "which version is best?" turned out to be less important than two
problems that affect all of them:

1. **L1 and L2 never hit their target.** Not once. Not on any page. Not with
   any prompt set. Only L3 ever passes, and only sometimes.
2. **The tool deletes every image and almost every link** — even though the
   prompt tells it to keep links.

Nobody had spotted either of these, because nobody had looked across the sets.

---

## 1. Reading grade against target

**Bold** means it passed.

| Page | Level | v1 | Michael | v2 | Target |
|---|---|---|---|---|---|
| metrosouth | L1 | 4.5 | 4.1 | 5.2 | 2–3 |
| metrosouth | L2 | 7.2 | 5.7 | 6.6 | 5 |
| metrosouth | L3 | **7.9** | **8.0** | 9.1 | 6–8 |
| riverfire | L1 | 4.6 | 3.7 | 6.9 | 2–3 |
| riverfire | L2 | 7.8 | 4.1 | 8.6 | 5 |
| riverfire | L3 | 11.6 | 9.9 | 12.6 | 6–8 |
| linux-man | L1 | 4.2 | — | *not run* | 2–3 |
| linux-man | L2 | 5.7 | — | *not run* | 5 |
| linux-man | L3 | 8.8 | — | **7.5** | 6–8 |
| servicesaustralia | L1 | 7.3 | 5.1 | 4.9 | 2–3 |
| servicesaustralia | L2 | 8.6 | 7.6 | *not run* | 5 |
| servicesaustralia | L3 | **8.5** | *not run* | *not run* | 6–8 |

*Michael's linux-man results are left out. See section 6.*

| Version | Outputs | Passed |
|---|---|---|
| v1 | 12 | 2 |
| Michael | 8 usable | 1 |
| v2 | 8 | 1 |

### What this means

The closest we ever got to the L1 target was 3.7, and that still missed.

Grade 2–3 is very simple writing. Roughly five-word sentences, almost all
one-syllable words. Nothing we produced came close. The prompt's own
instruction to "aim for about 5 words per sentence" was never followed either
— our shortest average was 6.3 words, our longest 10.

Here is the part worth thinking about. **Three people wrote three different
prompt sets, independently, and all three landed in the same wrong place.**
When that happens, the most likely explanation is not that all three prompts
are badly written. It is that the target cannot be reached by wording the
prompt differently.

So this is a question for the expert review, not a bug for us to fix:
**is grade 2–3 the right target for Simple, or does the target need to move?**

---

## 2. Do the three levels come out in order?

Mostly yes. This is the one thing that works. The order holds in **8 of the 9
cases** we can check.

The one failure is **v1 on servicesaustralia**, where L2 scored 8.6 and L3
scored 8.5. L3 came out slightly *easier* than L2, which is backwards. A gap
of 0.1 means they are the same.

This matches what students told us. Three of Chengming's participants said
Level 2 and Level 3 were hard to tell apart, and one of Michael's said Level 3
"doesn't seem that different to the original". The numbers say the same thing.

The gap between L2 and L3 ranges from **−0.1 to 5.8 grades** depending on the
page. In other words, the distance between our levels is not something the
prompt controls. It is whatever the source page happens to allow.

There is a clearer example. On the Linux page, **v1's L3 output kept 3,789 of
the original 3,791 words.** At Level 3 the tool gave back the whole page with
the sentences reworded. That is not a third level of simplification.

---

## 3. Did v2 actually improve on v1?

This is the point of the v2 rewrite, so it deserves a straight answer.
Eight page-and-level combinations exist in both sets.

| Page | Level | v1 | v2 | Result |
|---|---|---|---|---|
| servicesaustralia | L1 | 7.3 | 4.9 | **much better** |
| linux-man | L3 | 8.8 | 7.5 | **better** |
| metrosouth | L2 | 7.2 | 6.6 | **better** |
| metrosouth | L1 | 4.5 | 5.2 | worse |
| riverfire | L2 | 7.8 | 8.6 | worse |
| riverfire | L3 | 11.6 | 12.6 | worse |
| metrosouth | L3 | 7.9 | 9.1 | worse |
| riverfire | L1 | 4.6 | 6.9 | worse |

**v2 is better in 3 and worse in 5.** The rewrite did not improve things
across the board.

But the pattern is not random, and that matters. v2 made its biggest gains
exactly where v1 was worst — servicesaustralia L1 went from the worst L1 in
the whole study to the best. And **almost all of its losses are on one page,
riverfire**, where it got worse at all three levels.

So v2 is not simply worse. It is better at the hard cases and worse at one
particular page. Section 4 suggests why.

One uncomfortable comparison: against Michael's prompts, **v2 is worse in 6 of
8**, and on riverfire it is worse by 2.7, 3.2 and 4.5 grades. Michael's
prompts give the lowest reading grades of the three sets. They get there by
cutting the most, which is not automatically a good thing — see below.

---

## 4. What the page counts show

The reading grade hides three problems. Counting what is actually in the HTML
makes them obvious.

### Every image is deleted, by every version

| Page | Images in the original | Images in our output |
|---|---|---|
| riverfire | 26 | **0** — every level, every version |
| metrosouth | 1 | 0 |
| linux-man | 1 | 0 |

Our output contains no images at all. Not fewer images. None.

This goes against the whole design. Peter's advice is built on pairing words
with meaningful pictures, and students complained that Level 1 was "just so
many boxes and there's nothing else". The boxes are all that is left, because
the pictures were removed.

### Most links are deleted, even though the prompt says not to

The prompt contains this line: *"Make sure that links are preserved and
functional."*

| Page | Links in the original | v1 L1 | Michael L1 | v2 L1 |
|---|---|---|---|---|
| metrosouth | 122 | 8 | 7 | 7 |
| riverfire | 93 | 13 | 4 | **2** |
| servicesaustralia | 121 | 28 | 16 | 30 |
| linux-man | 135 | 76 | — | 23 (L3) |

On riverfire, v2 gives back **2 links out of 93**. A page whose job is telling
you where to go and when has lost its navigation.

This is the most useful finding in the report, because the rule already
exists. It is written in plain English in the prompt and the model ignores it
every single time. Whatever is going wrong, it is not that we forgot to ask.

### v2 turned riverfire into solid paragraphs

| riverfire | Bullet points in the output |
|---|---|
| original | 44 |
| v1 | 12 / 6 / 31 across the three levels |
| Michael | 0 / 6 / 27 |
| **v2** | **0 / 0 / 0** |

v2 gave back riverfire as continuous paragraphs at all three levels, with no
lists at all. Riverfire is the page made of dates, times, venues and road
closures. It is the page that most needs a list.

This is probably the same cause as v2's bad reading grades on riverfire.
Turning a list of facts into sentences makes the sentences longer, which
pushes the reading grade up. **One fix probably solves both.**

---

## 5. Does the same prompt give the same answer twice?

Issue #85 asks for three runs of each combination, to see how much the model
varies. We only managed one run for most of them. But metrosouth under v1 was
run twice at L1 and L2, which is enough to show something.

| | First run | Second run |
|---|---|---|
| L1 reading grade | 4.5 | 4.5 |
| L1 word count | 310 | 359 |
| **L1 headings** | **2** | **14** |
| L1 bullet points | 3 | 9 |
| L2 reading grade | 6.7 | 7.2 |

**The reading grade is stable. The layout is not.** The same prompt on the
same page gave 2 headings one time and 14 the next.

Two things follow from this. Repeat runs are not very useful for checking
readability, but they are necessary for checking layout. And **any screenshot
we put in the final report is one sample of something that varies**, not a
fixed picture of what the prompt does. Worth saying out loud before we start
choosing screenshots.

---

## 6. A problem with the stored data

`pilot/Prompt2/linux-man/html/L2.html` is **exactly the same file** as
`pilot/Prompt1/linux-man/html/L2.html` — identical byte for byte. The L1 and
L3 files for that page differ by only a handful of words, while every other
page differs a lot between the two sets.

The likely explanation is that the Prompt1 linux-man outputs were copied into
the Prompt2 folder instead of being generated.

**All of Michael's linux-man results are excluded from this report.** They
need to be regenerated before anyone uses them.

This is the sort of mistake only a side-by-side comparison catches, which is
part of why it was worth doing.

---

## 7. What is missing, and what this cannot tell us

| Set | Complete | Missing |
|---|---|---|
| v1 | 12 / 12 | — |
| Michael | 11 / 12 (8 usable) | servicesaustralia L3; linux-man excluded |
| v2 | 8 / 12 | linux-man L1 and L2, servicesaustralia L2 and L3 |

**v2, the version we are actually using, has the least evidence behind it.**
Generation stopped when the free API quota ran out for the day.

Other limits worth stating:

- **Only one run per combination**, apart from the two above. So the finding
  in section 5 rests on a sample of two.
- **Reading grade is only a rough guide.** It measures how long words and
  sentences are. It does not measure whether a person with aphasia understands
  the result. A page can score well by deleting the information the reader
  came for.
- **This report does not check whether the important facts survived.** That is
  done by hand, page by page, in `ethan-testing-report.md`. The word counts
  here are a rough stand-in and should not be read as meaning.
- **Two of the four pages are deliberately extreme.** A Linux manual page and
  a festival programme bracket the range on purpose. None of our test pages is
  short and easy, so these numbers describe hard cases.

---

## 8. What we should do

**Keep v2. Do not go back to v1, and do not switch to Michael's prompts.**

v2 produced the single best result in the study — linux-man L3 at 7.5, the
only L3 from any version that hit the target — and it fixed v1's worst
failure.

Michael's prompts score better on reading grade, but they get there by cutting
harder: 15% of riverfire kept at L1, and 4 links out of 93. We have no
evidence that what was cut was safe to cut. Picking the version with the
lowest grade would mean picking the version that deletes the most, which is
exactly the trap Finding 5 of the student evaluation warns about — people
cannot notice information that was removed before they saw it.

Four changes, best value first:

| # | Change | Why | Effort |
|---|---|---|---|
| 1 | Make keeping links a hard rule, not a suggestion | 85–95% of links deleted even though the rule is already there | Small |
| 2 | Keep one main image at the top of each page, with alt text | 100% of images deleted; Dr Worthy's Week 11 advice is that one main image is enough | Small |
| 3 | Require lists for dates, times, locations and steps | v2 turned riverfire into prose and got worse at all three levels | Small |
| 4 | Take the reading grade targets to the expert review | No version got below 3.7 at L1; the target may be the thing that is wrong | Discussion |

Then re-run, in this order: riverfire on v2 to check fixes 1–3 worked; the
four missing v2 combinations; Michael's linux-man outputs, which are currently
unusable.

**One warning.** The level ordering works in 8 of 9 cases. It is the only
criterion currently passing. Whatever we change, check the ordering still
holds afterwards.

---

## 9. Update after the Week 11 expert review

We showed these findings to Dr Worthy in Week 11. What he said about each one:

- **Images.** We do not need to keep every image. Keep **one main image at the
  top**, fairly small, that shows what the page is about. Change 2 above was
  updated to match.
- **Links.** Removing underlines is right for people with aphasia, but colour
  alone is not enough. Use colour **and** an icon (such as a chain) in front of
  every link. This adds to change 1: keep the links, and mark each one with an
  icon.
- **Short sentences and grouped facts.** Short, simple sentences one after
  another are "really, really helpful", and grouping key details such as dates
  and times with icons works well. This supports change 3.
- **Overall.** Dr Worthy said the approach suits people with aphasia, because
  it reduces both visual complexity and the language level of the page.

We did not get an answer on the reading grade target (change 4), so it is
still an open question.

These changes are recorded as future work, because the project is in its final
stage.

---

## Where the evidence is

| File | What is in it |
|---|---|
| `metrics.csv` | Every number in this report |
| `../ethan-testing-report.md` | Pilot round: page-by-page analysis and the key-fact checking |
| `../ethan-test-plan/ethan-test-protocol.md` | The method and the pass criteria |
| `pilot/` and `main-round/` | The outputs themselves |
| `../accessibility/audit-results.md` | The accessibility audit of the same outputs |
