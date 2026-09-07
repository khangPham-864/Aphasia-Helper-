# Expert Evaluation Protocol — Round 2

**Project:** Project 15 — Say It Differently: Real-Time Web Translation
**Team:** 04 — Fantastic 4
**Expert:** Dr Peter Worthy
**Planned session:** Week 8
**Protocol owner:** Ethan
**Status:** Draft v0.1 — for review by Michael before scheduling

---

## 1. Purpose and Relationship to Prior Sessions

This is the **third** contact with Dr Worthy and the **first structured evaluation**. It is not a repeat of earlier sessions.

| Round | Format | Purpose | Artefact |
|---|---|---|---|
| 1 | Formal interview | Requirements discovery — what people with aphasia need from web content | `design/interviewTranscript.md`, `design/interviewFinding.md` |
| 2 | Informal, during class | First reaction to a static mockup | `design/prototypeFeedback.md` (6 notes) |
| **3 (this)** | **Structured expert review** | **Evaluate the working system against the requirements established in Round 1** | This protocol + findings report |

Round 1 established the requirements. Round 3 tests whether the built system meets them, and resolves the open questions that Round 1 did not cover.

This aligns with the course's core process stage 4 (*Evaluate designs against requirements*) and with the Week 8 activity *"begin conducting evaluation activities such as user testing, technical testing, or expert review."*

Dr Worthy proposed this activity himself in Round 2: he suggested the team could conduct an expert evaluation on the simplified webpages.

---

## 2. Requirements Traceability Matrix

Every question below traces to a Round 1 requirement. This table is the spine of the protocol — it is also the team's own evaluation checklist, independent of the interview.

| # | Requirement (Round 1) | Implementation status | Evidence | Module |
|---|---|---|---|---|
| R1 | Simplify language to ~Year 5 reading level | Implemented in prompt (~5 words/sentence, plain words, no jargon) | `src/backend/prompts.py` | B |
| R2 | One idea per sentence, no metaphor, no acronyms | Implemented in prompt | `src/backend/prompts.py` | B |
| R3 | Preserve important information when simplifying | **Partially — known information loss, accepted as Risk 1** | Checkpoint 1 report §6 | B |
| R4 | Separate content into clear cards or blocks | **Not implemented** | — | C |
| R5 | Consistent layout and meaningful sequence *across* websites | **Contradicted** — prompt instructs the model to stay consistent with the *original* page | `src/backend/prompts.py` | C |
| R6 | Extract phone, contact, email, opening hours into one findable place | **Not implemented** | — | C |
| R7 | Extract key links into a consistently positioned area | **Not implemented** | — | C |
| R8 | Remove hyperlink underline, replace with an indicative icon | **Not implemented** | — | C |
| R9 | Consistent, meaningful icons alongside words (dual coding) | **Partial** — prompt says only "add images and icons wherever reasonable" | `src/backend/prompts.py` | C |
| R10 | Sans-serif throughout | Design decision recorded | `design/UI-Mockup/MichaelMockupDesign.md` | A |
| R11 | Test on a wide variety of pages, including complex ones | In progress | Sample set §4 | B |

**Note on R5:** this is the sharpest gap. Round 1 asked for consistency *between different websites* so users always know where to look. The current prompt asks for consistency *with the original page*. These pull in opposite directions and the team has not yet decided which wins. Module C, Q3 puts this to the expert directly.

---

## 3. Session Logistics

- **Duration:** 45 minutes (hard stop at 50)
- **Format:** in person if possible; screen share otherwise
- **Present:** Michael, Ethan
- **Recording:** audio only, with verbal consent recorded at the start
- **Setup check 24h before:** backend running, extension loaded, all sample pages pre-captured as screenshots in case the live system fails

**Fallback:** if the live demo fails, run the entire session from the pre-captured before/after screenshots. The protocol is designed to work either way — never let a technical failure consume the expert's time.

---

## 4. Materials Required

The session depends on having concrete artefacts in front of the expert. Without them, Module B collapses into the same general principles already covered in Round 1.

- A working end-to-end system running a real LLM provider rather than the `mock` provider
- Before/after captures of **auspost.com.au** — Dr Worthy's own example from Round 1
- Before/after captures of a **UQ course profile** — his second example from Round 1
- Before/after captures of one high-density page not previously discussed
- Flesch-Kincaid scores, before and after, for each sample
- At least one sample where information loss is clearly visible
- The current interface the expert will be shown — this needs to be confirmed, as the built popup and the design mockup are not the same artefact

**Deliberate choice of samples:** two of the three pages are ones Dr Worthy raised unprompted in Round 1. Using his own examples means his comments are directly comparable to what he said before.

---

## 5. Session Structure

### Opening (3 min)
- Consent to record; note the session is for course evaluation purposes.
- Frame the session: *"In our first conversation you set out what people with aphasia need from web content. We've built a system. Today we'd like you to judge whether it meets those requirements, and help us settle three decisions we can't make on our own."*
- State the three decisions up front so he can think about them throughout.

---

### Module A — Interface and Entry Point (8 min)
*Targets R10. Keep short — the popup is low priority on the backlog.*

- **A1.** Walk through triggering the tool on a live page. *What is your first impression of the interaction — clicking an icon, then a button, then the page changes underneath you?*
- **A2.** The page transforms in place rather than opening a side panel. In Round 1 you described both a side-panel extension and a separate URL-based tool. *Does in-place replacement create any problems you'd anticipate for someone with aphasia?*
- **A3.** *Should the user be able to switch back to the original page, and how prominent should that control be?*

> Ask A2 verbatim if possible — it revisits a design fork the team took without consulting him.

---

### Module B — Simplification Level and Information Loss (18 min — **core module**)
*Targets R1, R2, R3, R11. This is the module with the highest value: it addresses a question the team is currently answering by intuition.*

Show the auspost.com.au before/after pair.

- **B1.** *Reading this transformed page as it stands — is the reading level roughly where you'd want it, too simple, or still too hard?*
- **B2.** [point to a specific element that disappeared] *This information is no longer on the page. Is that an acceptable loss?*
- **B3. (the decision question)** *We know some information will always be lost. We need a rule for what may be dropped. If you had to rank categories — contact details, prices and numbers, images, navigation links, explanatory prose, legal or fine print — which must never be lost, and which can go first?*
- **B4.** *If we must choose between preserving all the information and reaching a Year 5 reading level, which should win?*
- **B5.** Show the Flesch-Kincaid scores. *Does this number match your own judgement of the page? Where would you set our target?*
- **B6.** Show the course-profile sample. *You raised course profiles in our first conversation as a hard case. How did we do on this one?*

**Why B3 matters:** Checkpoint 1 records the team's mitigation for Risk 1 as ensuring that the information lost is the unimportant part. Nothing currently defines "unimportant". B3 turns that into a rule the whole team can implement and test against.

---

### Module C — Structural Transformations Not Yet Built (12 min)
*Targets R4–R9. Purpose: get a prioritisation from the expert, since the team cannot build all of these before Week 11.*

- **C1.** *In Round 1 you described removing link underlines and adding an indicative icon. We haven't built this yet. How much does it matter relative to the language work?*
- **C2.** *You also described extracting phone numbers, contact details and opening hours into one findable place — the Google Maps workaround problem. We haven't built this either. Where does it sit against everything else?*
- **C3. (the decision question)** *Our system currently tries to keep the transformed page looking like the original site. But you asked for consistency across different sites, so users always know where to look. These conflict. Which should we optimise for?*
- **C4.** *On icons — how do we choose an icon set that is consistent and meaningful, given the model generates them per page?*
- **C5.** *If we can build exactly two of these before the end of semester, which two?*

---

### Closing (4 min)
- *Is there anything we should be evaluating that we haven't asked about?*
- **Recruitment question:** *We plan to gather feedback from people with aphasia in Week 10. Can you advise on what is realistic in that timeframe, and whether it needs formal ethics approval?*
- Thanks; offer to share the findings summary.

---

## 6. Recording and Documentation Plan

| Output | Destination | Deadline |
|---|---|---|
| Audio recording | Team channel (not the public repo) | Day of session |
| Transcript | `design/expertEvaluationTranscript.md` | +2 days |
| Findings, structured against the §2 matrix | `design/expertEvaluationFindings.md` | +3 days |
| Prompt changes arising from findings | GitHub issues assigned to Zixuan | +3 days |
| Scheduling emails and confirmations | Contribution evidence folder | Ongoing |

Round 1 produced both a transcript and a separate findings document. Round 3 follows the same convention so the two rounds can be read side by side.
