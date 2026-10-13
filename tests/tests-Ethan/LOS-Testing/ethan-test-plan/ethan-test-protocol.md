# Prompt Test Protocol

## 1. Purpose

In the Week 9 studio, an expert reviewed our extension and the results of my first round of prompt testing. I have updated my prompts based on their advice.

This test checks whether the updated prompts actually do what the expert suggested.

This protocol was written **before** testing, so the checks and pass criteria are fixed in advance.

**Levels**

| Level | Name | Target reading grade |
|---|---|---|
| 1 | Simple (most simplified) | 2–3 |
| 2 | Standard | 5 |
| 3 | Complex (closest to original) | 6–8 |

---

## 2. Expert advice and how the prompts were changed

| Expert advice | Change in the prompts |
|---|---|
| Cards side by side look crowded; show one thing at a time | Content in a single column, one section after another |
| Add more space; content doesn't need the full page width | Narrow, centred column (max 720px), at least 40px between sections |
| Not everything needs a box, only important things | Boxes only around key information: contact details, opening hours, warnings, required actions, key facts |
| Box style and heading colours changed between levels | Same colours, box style and font at every level |
| Important things can be bigger | Key information in bold or slightly larger text |
| An icon was misread | Icons always shown next to words |
| Hard to tell the levels apart | Different sentence length limits per level (8 / 15 / 20 words); Standard removes background detail, Complex keeps it |

---

## 3. Test setup

**Pages**

| Page | Folder name |
|---|---|
| Metro South specialist outpatient appointments | `metrosouth` |
| Riverfire 2026 (Brisbane Festival) | `riverfire` |
| Linux man page | `linux-man` |
| Services Australia school years | `services-australia` |

**Number of runs: 18**

- 4 pages × 3 levels × 1 run = 12 runs.
- Metro South is run 2 more times at each level (6 runs), to check whether results stay the same between runs.

**Settings for every run**

- Save pages: **Off**. Auto: **Off**.
- Browser window **1440px wide** for every screenshot, so the layout checks are fair.
- Wait about one minute between runs. If a run fails, try again and write it in the notes.

---

## 4. Before testing

1. Save each original page (HTML and screenshot) in `originals/{page}/`.

---

## 5. Steps for each run

1. Refresh the page.
2. Choose the level and press **Make easy**.
3. Save the simplified HTML from the Console with `copy(document.body.innerHTML)`, as `L{level}-run{n}.html`.
4. Take a full-size screenshot, saved as `L{level}-run{n}.png`.
5. Put both files in `ethan-test-result/main-round/{page}/`.
6. Fill in one row of `results.csv`.

---

## 6. Checks and pass criteria

### 6.1 Expert advice

| # | Check | How | Pass |
|---|---|---|---|
| E1 | Single column | Look at the screenshot | No two sections side by side |
| E2 | Narrow column with space | Screenshot and page width in the HTML | Content no wider than 720px; clear gaps between sections |
| E3 | Boxes only for key information | Look at every box | Every box holds contact details, hours, a warning, an action or a key fact |
| E4 | Same style at every level | Compare levels 1, 2 and 3 of the same page | Same background, heading colour and box style |
| E5 | Levels clearly different | Word count of each level | Simple < Standard < Complex, at least 15% apart |
| E6 | Icons next to words | Look at every icon | No icon on its own; no icons on headings |

### 6.2 Reading grade

| # | Check | Pass |
|---|---|---|
| B1 | Reading grade (Flesch-Kincaid) | Simple 1.5–3.5, Standard 4.5–5.5, Complex 5.5–8.5 |

This makes sure the layout changes don't make the text harder to read.

### 6.3 Summary of results

For each check:

- **Met:** passes in every output.
- **Partly met:** passes in at least half of the outputs.
- **Not met:** passes in fewer than half.

---

## 7. Recording

One row per run in `ethan-test-result/main-round/results.csv`:

```
page,level,run,words,fk_grade,E1_single_column,E2_space,E3_boxes,E4_same_style,E6_icons,notes
```

E5 is checked by comparing the word counts of the three levels for each page.

---

## 8. Limitations

- These checks show whether the prompts follow the expert's advice. They don't show whether people with aphasia find the pages easier to read.
- Most pages are run only once per level; only Metro South is repeated.
- The expert's advice came from one short session.
