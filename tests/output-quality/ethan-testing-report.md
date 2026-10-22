# Level-of-Simplification Testing Report (Ethan's prompts)

> **Pilot round.** This report covers the first, smaller round (2 pages, one run each). The main round, with all four pages and three prompt versions, is in `ethan-test-result/prompt-version-comparison.md`.
>
> **Level numbers in this report are reversed.** Here L1 = Complex and L3 = Simple. The team later agreed the opposite order, which the extension and all later reports use: **level 1 = Simple, level 3 = Complex**.

## 1. Purpose

Our extension offers three levels of simplification. This round tested whether my three prompts do what each level promises, before we take the extension to the expert review.

Levels in this report follow the team numbering:

| Level | Name | Target reading grade | What it should do |
|---|---|---|---|
| 1 | Complex | 6–8 | Least change. Removes jargon but keeps almost all information. |
| 2 | Standard | 5 | Simplifies a lot but keeps most detail. |
| 3 | Simple | 2–3 | Most change. Very short sentences, common words, cuts anything not needed. |

Output files use the same numbering: `L1` = Complex, `L2` = Standard, `L3` = Simple.

I tested two web pages:

- **Metro South specialist outpatient appointments.** A real health task with several steps and one important rule: interpreters must be professionals, not family or friends.
- **Riverfire 2026 (Brisbane Festival).** A leisure page full of hard facts (aircraft, dates, times, places). It also has a sponsor section that a reader doesn't need, which tests whether the prompt removes the right things.

Each result was checked in three ways: reading grade, visual complexity, and whether key facts survived.

The goal is not only to score the prompts. It is to find problems early, so the expert review can spend its time on real design questions instead of finding basic mistakes.

## 2. How the results were measured

### 2.1 Reading grade: Flesch-Kincaid

Flesch-Kincaid gives a text a school grade level (US grades). It only looks at two things:

- **Sentence length:** how many words per sentence on average.
- **Word length:** how many syllables per word on average.

Longer sentences and longer words give a higher grade. The formula is:

`Grade = 0.39 × (words ÷ sentences) + 11.8 × (syllables ÷ words) − 15.59`

Our task set a target grade for each level, and a result passes if it is within 0.5 of the target. For a range, I widened it by 0.5 on each side:

| Level | Target | Pass range |
|---|---|---|
| 1 Complex | 6–8 | 5.5–8.5 |
| 2 Standard | 5 | 4.5–5.5 |
| 3 Simple | 2–3 | 1.5–3.5 |

The scores were calculated with the Python library `textstat`, on the visible text of each page.

### 2.2 Visual complexity: pyaesthetics

pyaesthetics measures how visually "busy" a screenshot is. It splits the image into smaller and smaller squares wherever the colour changes, such as around text, borders, images and buttons. More squares means a busier page.

Our task requires the order **Simple < Standard < Complex**: the Simple page should look the least busy.

The pages were very different lengths, so a long page would score higher just for being long. To keep the comparison fair, each full-page screenshot was cut into equal 1,000-pixel sections and the average score per section was used.

This measure compares pixels, so it can't be done by eye. It was calculated with a script using the pyaesthetics library.

### 2.3 Key facts

Before looking at the outputs, I listed the facts a reader must not lose on each page (numbers, dates, times, names, contact details, conditions), then checked each output against that list.

## 3. Results

### 3.1 Reading grade

| Page | Original | Complex (5.5–8.5) | Standard (4.5–5.5) | Simple (1.5–3.5) |
|---|---|---|---|---|
| Metro South | 7.5 | 6.5 ✓ | 6.3 ✗ | 5.4 ✗ |
| Riverfire | – | 8.6 ✗ (just over) | 7.6 ✗ | 5.3 ✗ |

| Page | Words (Complex / Standard / Simple) | Words per sentence (Complex / Standard / Simple) |
|---|---|---|
| Metro South | 650 / 605 / 294 | 10.3 / 10.6 / 5.5 |
| Riverfire | 941 / 513 / 395 | 11.6 / 10.5 / 5.1 |

**What this shows:**

- The levels are in the right order on both pages: Simple has the lowest grade and Complex the highest.
- Simple did what was asked for sentence length (about 5 words), but still scored around grade 5, not 2–3. The reason is long words: *Australian, September, Retirement, Medicare, Globemaster*, email addresses. Our prompt protects names and dates, so they can't be shortened. On pages full of names and dates, grade 2–3 may not be reachable at all.
- Standard and Complex are almost the same on Metro South (605 vs 650 words, grade 6.3 vs 6.5). Standard is not different enough from Complex.

### 3.2 Visual complexity

Average score per 1,000-pixel section (lower = less busy):

| Page | Original | Complex | Standard | Simple | Simple < Standard < Complex? |
|---|---|---|---|---|---|
| Metro South | 851 | 883 | 638 | 1130 | ✗ |
| Riverfire | 644 | 658 | 850 | 746 | ✗ |

**What this shows:**

- The required order failed on both pages. On Metro South, the Simple page scored as the *busiest*.
- Looking at the screenshots, the reason is the Simple layout itself: every piece of information sits in its own card with a thick border, in two columns, with large bold text. The tool counts every border and every large letter as more detail.
- So the tool measures how busy the pixels are, not how easy the page is to read. A page that is easier to read can still score as more complex.

### 3.3 Key facts

**Riverfire:** all levels kept every key fact: event date and times, flyover times for each aircraft, both rehearsal flights (dates, times, place), the drone ban (area and all three dates), all phone numbers and emails, and the 2027 date. The original prompt used before this round removed all rehearsal details, so this is a clear improvement.

**Metro South:** Complex and Standard kept every key fact. Simple lost two:

- the **category number** given in the referral letter;
- the **reason to call**: it kept "call the number on your letter", but not "if you can't come to your appointment".

The interpreter rule (professional, not family or friends) was kept at every level.

**Content that should have been removed:**

| Riverfire | Complex | Standard | Simple |
|---|---|---|---|
| Sponsor section | Kept in full | Kept (short) | Kept (1 line) |
| Promotions for 11 other events | All kept | Removed | Removed |

### 3.4 Other things I noticed

- **Icons were not consistent.** The same kind of information got different icons. For example, time appeared as 📅, ⏰ and 🕒 on Metro South, one at each level. My prompt names the icon *categories* but not the exact icon, so the AI picks a different one each time. This goes against our requirement that the same information should look the same on every website (R9).
- **The Simple layout follows R4 (cards) and R12 (large buttons).** Each piece of information is in its own box, and the link buttons are large blocks.

## 4. What this means for the expert review

These results turn into specific questions for the expert, instead of asking "is this good?":

1. **Reading grade target.** Simple can't reach grade 2–3 while keeping names and dates exactly. Is that acceptable, or should we measure the grade only on the text we are allowed to change?
2. **Cards and borders.** The Simple layout scores as visually busy because of its bordered cards. For people with aphasia, do clear boxes help, or do they add clutter?
3. **What Simple may drop.** Simple dropped the category number and the reason to call. Is it acceptable for the Simple level to drop details like these, or must they always stay?
4. **Advertising.** The sponsor section survived every level. Is sponsor content harmful to this group, or just unnecessary?
5. **Icons.** Should we fix one exact icon for each type of information across all websites?

## 5. Limitations

- Each prompt was run once per page. The task asks for at least 3 runs.
- This round was run on an earlier version of the extension, before the team changed the model and connected the level slider. The results can't be compared directly with the next round.
- The Riverfire original page HTML had errors, so it has no reading score. Its facts were checked against the original screenshot.
- The key fact list was written by me and hasn't been checked by another team member.

## 6. Next steps

1. Fix the prompt problems found here: name one exact icon per category, make sponsor sections something to remove at every level, and make Standard clearly different from Complex.
2. Agree with the team on how to handle the reading grade target and the visual complexity measure.
3. Run the main round on the current extension: both prompt sets (mine and Michael's), all four pages, three levels, three runs each.
