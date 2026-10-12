# Prompt Test Report – Updated Prompts

**Status:** In progress. This report covers **2 of the 4 test pages** (Metro South and Riverfire), one run per level. Results for the Linux man page and Services Australia, and the repeat runs for Metro South, will be added when they finish.

**Protocol:** `ethan-test-plan/ethan-test-protocol.md`
**Prompts tested:** `prompts_Ethan_v2.py` (updated after the Week 9 expert feedback)
**Model:** gemini-3.6-flash · **Date run:** 6 October 2026
**Outputs:** `ethan-test-result/main-round/{metrosouth,riverfire}/html` and `/screenshot`

Levels: **1 = Simple** (most simplified), **2 = Standard**, **3 = Complex** (closest to the original).

---

## 1. Purpose

In the Week 9 studio, an expert reviewed our extension and the results of my first round of testing. I changed my prompts based on their advice. This round checks whether the updated prompts actually produce what the expert asked for, and whether the text still meets our reading level targets.

---

## 2. Summary

| Check | Result |
|---|---|
| E1 Single column | **Met** (6 of 6) |
| E2 Narrow column with space | **Met** (6 of 6) |
| E3 Boxes only for key information | **Partly met** (3 of 6) |
| E4 Same style at every level | **Partly met** (colours and fonts the same; box use varies) |
| E5 Levels clearly different | **Met** (both pages) |
| E6 Icons used correctly | **Met** (6 of 6) |
| B1 Reading grade | **Not met** (2 of 6) |

The layout advice from the expert was followed well: every page is a single, narrow column with clear space, the same colours at every level, and clearly different levels. The main problems are reading grade, too many boxes in some outputs, and some facts being lost or changed at the Simple level (Section 4).

---

## 3. Results by check

### 3.1 Expert advice checks

| Output | E1 Single column | E2 Narrow + space | E3 Boxes only for key info | E6 Icons |
|---|---|---|---|---|
| Metro South L1 | ✓ | ✓ | ✗ glossary in a box | ✓ |
| Metro South L2 | ✓ | ✓ | ✗ glossary in a box | ✓ |
| Metro South L3 | ✓ | ✓ | ✓ | ✓ |
| Riverfire L1 | ✓ | ✓ | ✓ | ✓ |
| Riverfire L2 | ✓ | ✓ | ✗ glossary in a box | ✓ |
| Riverfire L3 | ✓ | ✓ | ✓ | ✓ |

- **E1 and E2:** every output uses one centred column, maximum width 720px, with 40px between sections. No sections sit side by side.
- **E3:** three outputs put the **glossary** inside a key information box. The glossary is helpful but is not key information. All other boxes held contact details, times, warnings or required actions.
- **E6:** only the fixed icons were used (📞 ✉️ 📍 📅 🕒 💲 ⚠️ 🚆 🔗), always next to words, and none on headings. One small exception: Metro South L1 put 🕒 next to the box label "Key Facts".

### 3.2 E4 – Same style at every level

| Page | Same colours and font | Same use of boxes |
|---|---|---|
| Metro South | ✓ | ✗ L1 shows links as boxed buttons, L2 and L3 as plain links. L1 and L2 put "tell us if you can't come" in a warning box; L3 leaves it as plain text. |
| Riverfire | ✓ | ✗ L2 boxes the glossary. L3 does not box the flying times or rehearsal details, while L1 and L2 do. Corner rounding differs slightly (0 / 4 / 8px). |

The colours, heading colour and font are now identical at every level. The way boxes are used still changes from level to level.

### 3.3 E5 – Levels clearly different

| Page | Words: Simple / Standard / Complex | Gap Simple→Standard | Gap Standard→Complex | Pass (≥15%) |
|---|---|---|---|---|
| Metro South | 311 / 505 / 687 | 62% | 36% | ✓ |
| Riverfire | 339 / 527 / 750 | 55% | 42% | ✓ |

Average words per sentence also step up clearly: Metro South 5.4 / 8.0 / 10.1, Riverfire 5.7 / 6.9 / 11.0.

### 3.4 B1 – Reading grade (Flesch-Kincaid)

| Page | Simple (pass 1.5–3.5) | Standard (pass 4.5–5.5) | Complex (pass 5.5–8.5) |
|---|---|---|---|
| Metro South | 4.2 ✗ | 5.2 ✓ | 7.2 ✓ |
| Riverfire | 5.5 ✗ | 6.0 ✗ | 8.8 ✗ (just over) |

**Sentence length limits** (8 / 15 / 20 words):

| Output | Sentences over the limit |
|---|---|
| Metro South L1 | 4 of 59 – all are list items copied unchanged (e.g. "any test results, reports and medical scans such as x-rays, bone scans or ultrasounds") |
| Metro South L2 | 0 of 56 |
| Metro South L3 | 2 of 61 (21 and 23 words) |
| Riverfire L1 | 3 of 64 – a warning title, an address and a rehearsal time, all protected facts |
| Riverfire L2 | 0 of 71 |
| Riverfire L3 | 4 of 68 – including two Acknowledgement of Country sentences (38–39 words) and the drone rule (27 words) |

The Simple level keeps sentences short (about 5–6 words), but still reads at grade 4–5. As in the first round, the reason is long words that the prompt is not allowed to change: names, dates and places (*Australian Retirement Trust, Globemaster, Medicare, Fortitude Valley*), plus list items copied word for word.

---

## 4. Other findings

These are not part of the protocol checks, but they matter for whether the pages are safe to use.

**Facts lost or changed at the Simple level**

| Page | What happened | Why it matters |
|---|---|---|
| Riverfire L1 | The drone rule "along the Brisbane River **from St Lucia to New Farm**" became "No drones near St Lucia. No drones near New Farm." | Splitting the sentence changed a stretch of river into two points. The rule now means something different. |
| Riverfire L1 | The viewing places (Verso Projects, Festival Village, South Bank) became "You can watch from land." | The prompt says specific lists must not be turned into a summary. |
| Riverfire L1 | The 2027 date and the links to viewing guides and closures were removed. | Less serious, but a reader planning a visit may need them. |
| Metro South L1 | "Free for **public patients** with a Medicare Card" became "Care is free with Medicare." | An eligibility condition was lost. A private patient could be misled. |
| Metro South L1 | The category number on the referral letter was removed. | Same loss as in the first round. |

**Content that should have been removed**

- Riverfire L3 kept marketing language ("set to erupt in colour", "one of Australia's most electrifying", "not to be missed"). The prompt says to always remove it.
- Riverfire L2 kept "Image credit goes to JD Lin", which is filler.
- The sponsor section about Australian Retirement Trust was removed at **all three levels**, and so were the promotions for other events.

**Standard level performed best.** Metro South L2 kept every key fact (category number, public patient condition, interpreter rule) and was the only output on either page to pass both the reading grade and the sentence length checks.

---

## 5. Compared with the first round

The first round used my earlier prompts, a different version of the extension and a different model, so this comparison is a guide only.

| Problem in the first round | Now |
|---|---|
| Simple level used two columns of cards | Single column at every level |
| Colours changed between levels; Riverfire used the site's pink | Same fixed colours at every level |
| Same information got different icons (📅 ⏰ 🕒 for time) | One fixed icon per type |
| Standard and Complex almost the same on Metro South (605 vs 650 words) | Clearly different (505 vs 687 words) |
| Sponsor section kept at every level | Removed at every level |
| Metro South Standard reading grade 6.3 | 5.2 – now within the target |

---

## 6. What to change next

1. **Keep the glossary out of boxes.** Add to the prompt: "Do not put the glossary in a box."
2. **Make box use the same at every level.** Add: "Use boxes for the same kinds of information at every level, including times, dates and warnings."
3. **Protect ranges and conditions when splitting sentences.** Add: "When splitting a sentence, keep ranges ('from X to Y') and conditions ('for public patients') in the same sentence."
4. **Apply the marketing rule at the Complex level.** Restate it in the Complex rules, since that level otherwise keeps the original wording.
5. **Discuss the Simple reading grade target with the team.** Grade 2–3 may not be reachable while names and dates must stay exactly as written.

---

## 7. Limitations

- Only 2 of 4 pages tested so far, one run per level. The repeat runs for Metro South are still to come, so I can't yet say how much results vary between runs.
- The outputs were made with a script that sends pages to the model in the same way as the extension, and the screenshots show each output as a separate page. Inside the extension they may look slightly different.
- Reading grade was calculated with `textstat` (0.7.4) on the visible text of each page.
- The fact checks in Section 4 were done by reading each output against the original page; they were not part of the protocol and have not been checked by a second person.
- These checks show whether the prompts follow the expert's advice. They don't show whether people with aphasia find the pages easier to read.

---

## 8. AI use

[To be completed by the author: e.g. AI was used to write the test script, calculate the scores and draft this report; all results were checked against the outputs and screenshots.]
