# Design

This folder shows how we understood our users, which designs we tried, and how expert and user feedback changed the prototype.

We could not work directly with people with aphasia during the course. Most design decisions were therefore based on research, expert reviews with Dr Peter Worthy, and usability sessions with university students.

---

## What is in here

| Folder or file | What it holds |
|---|---|
| [`research.md`](research.md) | Background research: sources, first prompt ideas, competitors and early testing ideas |
| [`SystemDiagram.png`](SystemDiagram.png) | Overview of how the extension, backend and language model connect |
| [`UI-Mockup/`](UI-Mockup/) | First popup mockups (Khang and Michael) and Dr Worthy's Week 7 feedback on them |
| [`potential-changes/`](potential-changes/) | Feature proposals (automatic simplification, levels of simplification, page caching, side panel and border designs), each with its ethics and privacy considerations |
| [`expert-evaluation/`](expert-evaluation/) | Every expert session, from the first requirements interview to the Week 11 review. Start with its [`README.md`](expert-evaluation/README.md) |
| [`student-evaluation/`](student-evaluation/) | Analysis of the student usability sessions and the recommendations that came out of them. The raw session notes are in [`evidence/user-testing/student-evaluation/`](../evidence/user-testing/student-evaluation/) |

Testing of the prototype is in [`tests/`](../tests/).

---

## How the design changed

| Stage | Input | What changed |
|---|---|---|
| Requirements | First interview with Dr Worthy | Short sentences and common words (about Year 5 reading level), information in separate blocks, consistent icons, links not marked by underline alone, and no important information lost |
| First mockups | Khang's and Michael's popup designs | One main action per screen, sans-serif text, a slider for the level of simplification |
| Week 7 | Dr Worthy reviewed the mockups | Popup replaced by a side panel with a clear border, large square buttons, plain labels ("Make easy", "Show original"), Auto toggle kept visible on the main panel |
| Week 9 | Second expert reviewed simplified pages | One-column layout instead of cards side by side, more space, the same style across levels |
| Weeks 10–11 | Student usability sessions | Tooltips on every control. The slider and "Save pages" were confusing |
| Week 11 | Dr Worthy reviewed test results and student findings | The core approach was confirmed. Recorded as future work: three buttons instead of the slider, "Save" instead of "Save pages", one main image per page, and an icon in front of every link |

When students and the expert disagreed, we followed the expert, because the students did not have aphasia. For example, students asked for shorter pages, but Dr Worthy advised that understanding matters more than scrolling, so we kept the page length.

---

## Key requirements from the first expert interview

- Use **shorter sentences** and **common words**, at about a **Year 5 reading level**.
- Put related information into clearly separated **cards or blocks**.
- Keep layouts, reading order and image–text pairs consistent.
- Put contact details, opening hours, help information and important links where they are easy to find.
- Pair words with **meaningful, consistent icons**.
- Do not rely only on underlining to show links.
- Keep all important information when simplifying a page.
- Existing browser tools change how a page looks, but do not help with **understanding the language**.

Full transcript and findings: [`expert-evaluation/interviewTranscript.md`](expert-evaluation/interviewTranscript.md) and [`expert-evaluation/interviewFinding.md`](expert-evaluation/interviewFinding.md).
