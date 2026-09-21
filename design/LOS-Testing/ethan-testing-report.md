# Level-of-Simplification Prompt Testing — Pilot Round (Ethan's prompt set)

**Author:** Ethan (EthenP) · **Status:** Pilot round, not the final comparison
**Prompt set:** `design/LOS-Testing/prompts_Ethan.py` (Simple, Standard, Complex)
**Outputs:** `design/LOS-Testing/ethan-outputs/{metrosouth,riverfire}/`

> **Level naming.** This report refers to levels by name (Simple, Standard, Complex), not by number, because the team's slider numbering was changed after this round. The pilot output files are named by the numbering used at the time: `L1.html` = Simple, `L2.html` = Standard, `L3.html` = Complex. The current number-to-level mapping is in `RULES_BY_LEVEL` in `prompts_Ethan.py`.
>
> This round was run **once per condition** on the backend *before* the side-panel / level-selector merge (main @ `a58467b`). It used the old single-rules pipeline and the default model at that time. Results are used to find prompt problems before the main round, not to rank prompt sets. See Section 6.

---

## 1. Purpose

Check whether the three-level prompts (a) hit their target reading grades, (b) produce visual complexity ordered Simple < Standard < Complex, and (c) keep key facts intact, as required by the Week 8 task spec.

## 2. Test pages

| Page | Why it was chosen |
|---|---|
| **Metro South — Specialist outpatient appointments** | Real health task. Multi-step process written as prose. Contains a rule with an exception (professional interpreters only, not family or friends). |
| **Riverfire 2026 (Brisbane Festival)** | Leisure content, since people with aphasia do not only use health and government sites. Dense hard facts (aircraft, dates, times, places). Contains a sponsor section that is useless for the reader's task, which tests what the prompt cuts. Visually complex layout. |

## 3. Method

- **Capture:** simplified HTML copied from the live DOM via DevTools Console (`copy(document.body.innerHTML)`); full-page screenshots via DevTools *Capture full size screenshot*.
- **Reading grade:** Flesch-Kincaid grade (`textstat`) on visible text only (styles and scripts removed; headings and list items treated as sentence boundaries). For the original page, only the `<main>` region was scored.
- **Pass window:** target ± 0.5. For range targets this is read as the range widened by 0.5 on each side: Simple 1.5–3.5, Standard 4.5–5.5, Complex 5.5–8.5.
- **Visual complexity:** `pyaesthetics` 0.0.8. Screenshots differ greatly in height (6,950–16,384 px), so each was split into 1,000 px tiles and the metric averaged per tile. Quadtree decomposition (`minStd=15`, `minSize=20`, leaf count) is the primary measure; mean gradient magnitude is reported as a cross-check.
- **Key facts:** a checklist of facts per page (numbers, dates, times, names, contacts, conditions), checked against each output.

## 4. Results

### 4.1 Reading grade (Flesch-Kincaid)

| Page | Original | Simple (1.5–3.5) | Standard (4.5–5.5) | Complex (5.5–8.5) | Ordered Simple<Standard<Complex |
|---|---|---|---|---|---|
| Metro South | 7.50 | 5.36 ✗ | 6.32 ✗ | 6.46 ✓ | ✓ |
| Riverfire | n/a* | 5.27 ✗ | 7.58 ✗ | 8.63 ✗ (marginal) | ✓ |

\* The Riverfire original HTML capture contains errors and was not used for scoring; key facts were checked against the original screenshot instead.

| Page | Words (orig / Simple / Standard / Complex) | Words per sentence (Simple / Standard / Complex) |
|---|---|---|
| Metro South | 670 / 294 / 605 / 650 | 5.5 / 10.6 / 10.3 |
| Riverfire | – / 395 / 513 / 941 | 5.1 / 10.5 / 11.6 |

### 4.2 Visual complexity (per 1,000 px tile)

| Page | Original | Simple | Standard | Complex | Ordered Simple<Standard<Complex |
|---|---|---|---|---|---|
| Metro South — quadtree leaves | 851 | 1130 | 638 | 883 | ✗ |
| Metro South — gradient | 43.5 | 56.0 | 38.2 | 51.9 | ✗ |
| Riverfire — quadtree leaves | 644 | 746 | 850 | 658 | ✗ |
| Riverfire — gradient | 35.0 | 39.3 | 47.2 | 42.7 | ✗ |

### 4.3 Key facts

| Fact | Simple | Standard | Complex |
|---|---|---|---|
| **Metro South** | | | |
| Free for public patients with Medicare Card | ✓ | ✓ | ✓ |
| Category number in referral letter | ✗ lost | ✓ | ✓ |
| Wait time shown in letter | ✓ | ✓ | ✓ |
| Allow at least 2 hours | ✓ | ✓ | ✓ |
| Arrive 15 minutes early | ✓ | ✓ | ✓ |
| Tell us if you cannot attend (call number on letter) | ✗ number kept, reason lost | ✓ | ✓ |
| Interpreter must be professional, not family or friends | ✓ ("professional" dropped, restriction kept) | ✓ | ✓ |
| Ask for interpreter as soon as possible | ✓ | ✓ | ✓ |
| **Riverfire** | | | |
| Saturday 5 September 2026, free | ✓ | ✓ | ✓ |
| Flyovers 4.45–5.30pm, fireworks 7pm | ✓ | ✓ | ✓ |
| C-17A ~4:52pm, F/A-18F ~5:20pm | ✓ | ✓ | ✓ |
| Rehearsal: C-17 Thu 3 Sep ~12:30pm, Victoria Bridge precinct | ✓ | ✓ | ✓ |
| Rehearsal: F/A-18F Fri 4 Sep ~12:30pm, 20–30 min apart | ✓ | ✓ | ✓ |
| Drone ban St Lucia–New Farm on 3, 4, 5 Sep | ✓ | ✓ | ✓ |
| All phone numbers and emails | ✓ | ✓ | ✓ |
| 2027 date (Saturday 4 September) | ✓ | ✓ | ✓ |

### 4.4 Content that should have been removed

| Page | Simple | Standard | Complex |
|---|---|---|---|
| Riverfire sponsor section | Kept (1 line + link) | Kept (2 lines + link) | Kept in full, incl. marketing figures |
| Riverfire related-event promotions (11) | Removed | Removed | **All kept** |
| Riverfire footer quick links / social media | Removed ("Log In" link kept) | Removed | Kept |

## 5. Findings

1. **Fact preservation improved clearly over the baseline.** The baseline prompt dropped all rehearsal flight details from Riverfire. With the protected-facts rules, all three levels kept every Riverfire key fact, including the rehearsals and the drone ban dates. Losses were limited to Metro South Simple (category number; the reason for calling).
2. **Simple and Standard miss their reading-grade targets, and Simple may be structurally unable to hit it.** Simple sentences already average ~5 words, which is what the spec asks. The excess comes from word length: 1.60–1.63 syllables per word, driven by words the prompt forbids changing (*Australian, September, Retirement, Medicare, Globemaster*, email addresses) or cannot avoid (*appointment, interpreter*). Simple also expanded "GP" to "General Practitioner" (no-acronym rule), which raises the score. With protected names in place, FK grade 2–3 is likely unreachable on fact-dense pages. This should be discussed before the main round: adjust the target, or score FK on non-protected text only.
3. **Visual complexity ordering failed on both pages, and the metric may reward the wrong thing.** Metro South Simple scored the *highest* complexity. The Simple layout rules (bordered cards, two-column grid, larger bold text) add edges and detail per tile, which pyaesthetics counts as complexity, even though the page is easier to read. The team should agree on how this metric is computed (whole page vs. per tile) and whether it reflects what we mean by "simpler" for this user group.
4. **The icon rule did not make icons consistent.** The prompt lists icon *categories* but not the icon for each, so the model chooses per run. Time appears as 📅, ⏰ and 🕒 across Metro South Simple/Standard/Complex; transport as 🚆 (Riverfire Standard) and 🚇 (Complex). Headings also received decorative icons (💡, ✈️) against the rule. This does not meet R9 (same icon for the same information across sites). Fix: name the exact icon for each category.
5. **The "what may be removed" rule was applied unevenly.** Complex removed nothing from Riverfire; "change the least" seems to override "remove clear advertising". The sponsor section survived at every level.
6. **Standard and Complex are too similar on Metro South** (605 vs 650 words; FK 6.32 vs 6.46). The Standard level is not simplifying enough to be distinct.
7. **Minor:** Metro South Simple labelled the "no referral needed" section "Easy care", which misdescribes it. Simple kept one sentence of 11 words, above the 8-word maximum.

## 6. Limitations

- One run per condition (spec requires at least 3).
- Run on the pre-merge pipeline; the default model and prompt template have since changed (`llm/gemini.py`, `prompts.py` @ `a58467b`). Not directly comparable with main-round results.
- `riverfire/original.html` is empty, so the Riverfire original has no FK score; facts were checked against the original screenshot.
- The Riverfire screenshot shows "Best places to watch" and "Road, Bridge, and River Closures" only as link cards. Whether the page DOM contains the ten viewing locations and closure times (possibly in collapsed sections) must be checked against a fresh HTML capture before judging whether outputs lost them.
- Riverfire Complex screenshot is 16,384 px tall, which is Chrome's capture limit; the bottom may be cut off.
- Key-fact list was written by the tester; it has not been reviewed by another team member.

## 7. Changes proposed before the main round

1. Name one exact icon per category in `OUTPUT_AND_CONSISTENCY`.
2. Make sponsor and partner sections an explicit removal case at every level, including Complex.
3. Strengthen the difference between Standard and Complex.
4. Agree with the team on the FK target handling for protected terms and on the pyaesthetics computation.
5. Freeze both prompt sets (Ethan, Michael) and record the commit before running the main round: 2 sets × 4 pages × 3 levels × 3 runs, same model, Save pages off.

## 8. AI use statement

[To be completed by the author: state which parts used AI assistance, e.g. metric scripts and drafting, and confirm all results were checked manually.]