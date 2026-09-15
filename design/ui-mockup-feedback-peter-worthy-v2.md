# UI Mockup Feedback — Dr Peter Worthy

**Project:** Project 15 — Say It Differently: Real-Time Web Translation
**Team:** 04 — Fantastic 4
**Session:** In person, during studio, Week 7
**Present:** Dr Peter Worthy, Ethan, Zixuan
**Source:** Audio recording, transcript in `design/`

---

## 1. What Was Shown

Two popup designs were presented alongside the original basic interface.

**Design A** — sans-serif throughout, one large blue **Simplify** button, clicking again restores the original page, plus a slider for level of simplification, and reserved space for status and error messages.

**Design B** — an **auto-simplify** toggle the user can activate, with two separate levels rather than a slider.

---

## 2. Feedback

### 2.1 Auto-simplify and user autonomy

The team raised an ethical concern: if every page a person with aphasia visits is simplified immediately, does that hold back their reading recovery? Would it be better to require a deliberate action to simplify?

Dr Worthy said his own project struggled with the same question, and that they had built always-on auto-simplification into their pages.

His position: the feature is worth proposing. Some users will simply want it on all the time. The real question is not whether to auto-simplify, but **autonomy** — is the feature giving people the freedom to choose, or removing it by deciding for them?

He concluded that **it does give people autonomy, provided they know it is on and it is easy to change**. A design where the control sits visibly in the panel rather than buried elsewhere satisfies that. He expects different people will have different views, which makes it a good question for the expert panel; what matters is making the choice easy.

> Design implication: keep auto-simplify, but the on/off control must be visible in the main panel, not in a settings screen.

### 2.2 Which design is stronger

Asked directly to compare the two-control design against the single-button approach, Dr Worthy preferred the **two-control design** — it makes things a bit easier — but added that a **very simple primary button must be retained**. The extra control should not come at the cost of the one obvious action.

### 2.3 Popup versus side panel — the main structural point

Dr Worthy said people with aphasia often find it difficult to distinguish a popup from the page behind it. His own team's approach was to place controls inside a panel rather than a popup.

He noted the popup cannot be moved by the user, and pointed to Safari Reader as a comparable pattern that works acceptably.

His overall view: **a side panel that slides out is likely to be a little easier than a popup**, and the panel width can be defined.

The team raised a concern that a narrow side panel might not leave enough room for the simplified page content. Dr Worthy acknowledged this as a real question and said it depends on the user, and that panel width is controllable.

The team proposed that only the panel slides out from the side rather than the whole page shifting. Dr Worthy said if it is just that portion coming out a little, that should be acceptable.

### 2.4 Making the panel visually distinct

Whichever approach is taken, the panel must stand out clearly from the page behind it so the user can see where it is. Dr Worthy noted this is genuinely hard because every website uses different colours and layouts.

His concrete suggestion: **start with a fairly thick white border** and see whether that provides enough separation. He flagged this explicitly as something to put to the expert panel rather than settle now.

### 2.5 Button shape and motor control

This was the most specific and least expected piece of feedback.

Dr Worthy recommended making the buttons **square rather than long and thin**.

His reasoning: many users will be on a touchscreen computer, and **aphasia frequently results from stroke, which often also causes loss of movement control**. Small or narrow targets are hard to hit accurately. A large square button is much easier to touch.

A square button also lets the label wrap onto two lines, which means the panel does not need to be as wide to fit the text. Stacking the buttons vertically achieves the same saving.

> This requirement did not appear in Round 1 at all. It is a new accessibility requirement arising from the motor consequences of stroke, not from language processing.

### 2.6 Button wording

Asked to choose between "Make this page easier" and "Simplify", Dr Worthy chose **easier** without hesitation.

He then proposed shortening further, to:

- **Make easier**
- **Show original**

His reason was that these are short and plain. He noted the final wording should still be confirmed with the speech pathologists.

### 2.7 Slider for simplification level

Dr Worthy suggested a keyline or tick-mark style slider, labelling **only the two ends** — for example *Simple* and *Standard*. Users will infer that the intermediate positions fall between the two. Labelling every step is unnecessary.

### 2.8 Icons

The team noted the mockups contain few icons and that it was unclear which to use. Dr Worthy agreed this is a good question for the speech pathologists, who can advise what would make sense to their clients. He said starting from simple, standard icons is a reasonable starting point.

---

## 3. Mapping to Nielsen's Heuristics

Dr Worthy confirmed the expert panel session will evaluate the system against Nielsen's ten usability heuristics from the perspective of a person living with aphasia. The feedback above already maps onto several of them, which gives the team a head start:

| Heuristic | Related feedback |
|---|---|
| Visibility of system status | Reserved space for status and error messages while the page is being transformed |
| Match between system and the real world | "Make easier" preferred over "Simplify" |
| User control and freedom | Auto-simplify must be visible and easy to turn off; "Show original" must always be available |
| Consistency and standards | Panel appears in a predictable, fixed position |
| Recognition rather than recall | Slider ends labelled; simple standard icons paired with words |
| Aesthetic and minimalist design | One obvious primary action retained alongside the extra controls |

---

## 4. Decisions Arising

1. Keep the auto-simplify feature, with the control visible in the main panel.
2. Adopt the two-control design, while retaining one simple primary button.
3. Change button labels to **Make easier** and **Show original**, subject to confirmation by the speech pathologists.
4. Make buttons square rather than long and thin, and consider stacking them vertically.
5. Label only the two ends of the simplification slider.
6. Investigate a slide-out side panel as an alternative to the current popup.
7. Add a thick white border to the panel as a first attempt at visual separation from the page behind.

---

## 5. Questions Deferred to the Expert Panel

Dr Worthy explicitly declined to settle these alone, saying they depend on the individual user:

- Popup versus slide-out side panel — which is easier for someone with aphasia?
- Is a narrow side panel wide enough to read the simplified content, or does it create a new problem?
- Does a thick white border give enough visual separation across differently coloured websites?
- Which icons are meaningful to people with aphasia?
- Is "Make easier" / "Show original" the clearest wording?
- Should auto-simplify be on by default?

---

## 6. Participants for the Expert Panel Session

Dr Worthy will contact speech pathologists based at Herston hospital and propose times. Because they are hospital-based, the session will run on **Zoom**, which also captures audio from all participants automatically.

He will also try to bring **Phil**, a person living with aphasia who has worked on accessibility resources. Dr Worthy noted that Phil's speech does not come easily and that following the content may be difficult for him, so the session should be paced accordingly.

---

## 7. Note on the Transcript

The automated transcript contains recognition errors that should be corrected before it is committed. Known instances include *aphasia* transcribed as "affection", *speech pathologist* as "spiritualologist", *Show original* as "show religion", *Herston* as "Hurston", *Safari Reader* as "Reboot", and *HCI* as "ACI".
