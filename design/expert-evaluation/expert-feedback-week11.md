# Expert Feedback — Dr Peter Worthy (Week 11)

**Project:** Project 15 — Say It Differently: Real-Time Web Translation
**Team:** 04 — Fantastic 4
**Session:** In person, during studio, Week 11
**Present:** Dr Peter Worthy, Ethan and other Team 04 members
**Source:** Audio recording

---

## 1. What Was Shown

- Simplified pages produced by the updated (v2) prompt, including the Riverfire page
- The accessibility audit of our simplified output against WCAG
- The summary of the 15 student evaluation sessions

---

## 2. Feedback

### 2.1 Images

Do not try to keep every photo. Keep **one main image at the top of the page**, fairly small. Its job is to give visual context — what the page is about. For Riverfire, one picture of the fireworks is enough. No other images.

### 2.2 Icons and simplified text

Adding icons is very helpful, because people recognise them. Dr Worthy described the simplification as very accessible.

Presenting the content as short, simple sentences one after another is "really, really helpful". Grouping key information — such as date and time with icons, or important information in a coloured block — works well.

### 2.3 Layout

Dr Worthy agreed with the layout change made after the Week 9 expert review. People struggle when two things compete on the same page, so separating the content makes it simpler.

### 2.4 WCAG and links

**Overall result.** Full WCAG compliance is very difficult. In Dr Worthy's own research, every site checked had issues — including the tax office, Services Australia and Centrelink. Home pages had fewer issues; deeper pages had many more. He said our project achieved a good outcome. He will share the paper.

**The remaining issue: link underlines.** With the v2 prompt, one WCAG issue was left: links shown by colour only, with no underline.

- Underlines make text harder to read for people with a communication impairment, so removing them is the right choice for our users.
- But colour alone is not enough, because people with colour blindness may not be able to tell the colours apart.
- **Recommendation:** no underline, but use **colour and an icon** in front of every link — a chain icon is common. This meets both needs.
- Automated tools such as axe cannot detect the icon. So when the icon is present, this is a limit of automated testing, not a real problem.

Dr Worthy confirmed that the link style on one of our v2 pages — no underline, colour and an icon at the start — is exactly what he recommends.

### 2.5 Student suggestions

| Student suggestion | Dr Worthy's view | Decision |
|---|---|---|
| The Auto toggle is unclear | The on/off switch with an image and text is recognisable to everyone. What we have is good | Keep |
| The slider is confusing | Sliders are hard. Use **three buttons** for the three levels instead | Change to three buttons |
| "Save pages" is unclear | Use just **"Save"** | Rename |
| Keep important information | Simplifying the words while marking information as important — as we do with a coloured block — is fine | Keep |
| Make pages shorter, reduce scrolling | Understanding the content matters more than scrolling. People with aphasia will scroll as long as they can understand the page | Keep the current length |

On the scrolling point, Dr Worthy noted that people living with a communication impairment need different things from typical users, and that student feedback should be read with this in mind.

### 2.6 Overall view of the project

Compared with other projects that add many features, our project is interesting because it focuses on **visual complexity**. It does two things: it **reduces visual complexity**, and it **reduces the language level** needed to understand the page.

Interfaces designed for people with aphasia often go against usual web design. They may not look impressive, but they work much better for people with communication difficulties.

### 2.7 API for the final demo

The team is using the free Gemini tier, which keeps running out of tokens. Dr Worthy offered to provide a Claude API key for the final demo, and the team agreed to switch from the free model to a paid one.

---

## 3. What This Confirms

- The core approach is right: reducing visual complexity and language level together.
- Keep the Auto toggle as it is.
- Keep the current page length; understanding matters more than scrolling.
- Keep marking important information with a coloured block.
- Removing link underlines is the right choice for our users, as long as links also have an icon.

## 4. Recommendations for Future Work

The project is in its final stage, so these are recorded as recommendations rather than changes for this release:

1. Keep one main image at the top of each simplified page, fairly small.
2. Make the prompt require an icon in front of every link, so every page follows the recommended link style.
3. Replace the level slider with three buttons.
4. Rename "Save pages" to "Save".

For the final demo, the team will switch from the free Gemini tier to a paid model, using the key offered by Dr Worthy.

---

## 5. Effect on Our Evaluation

- **Accessibility audit.** The one WCAG issue left with v2 is links without an underline. Dr Worthy confirmed this is the right choice for people with aphasia when links also have colour and an icon. axe cannot detect the icon, so this is reported as a limit of automated testing.
- **Images.** The prompt comparison found that every version removed all images. The expert view is that one main image at the top is enough.
- **Student feedback.** Two student suggestions (three buttons, "Save") are supported and recorded for future work. One (shorter pages) is not adopted, because for people with aphasia understanding matters more than scrolling.
