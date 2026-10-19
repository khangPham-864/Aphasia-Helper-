# Expert Feedback Session — Week 9 Summary

**Date:** Tuesday, 22 September 2026 (Week 9 studio)
**Team present:** Ethan, CHENGMING, Zixuan

---

## Top 5 takeaways

1. **Explain the buttons.** The reviewer couldn't tell for sure what **Auto** and **Save pages** do. Every control needs a short description.
2. **One column, not two.** Cards side by side look crowded. Show one block at a time, top to bottom, in a clear order.
3. **More space.** Add space between sections. Content doesn't need to fill the full page width.
4. **Keep the style the same across levels.** Boxes and heading colours changed from level to level, and the reviewer asked if that was intentional.
5. **Test with real users, and prepare well.** Have a clear protocol, clear tasks and questions, and a prototype that works reliably.

---

## 1. Side panel (for frontend)

| What the reviewer said | What we could change | Priority |
|---|---|---|
| Could guess what the buttons do, but "can't say with any certainty". Asked "What does Save pages do?" | Add a short line of text under each control, e.g. *"Auto: simplify every page you open"*, *"Save pages: open simplified pages faster next time"*. | High |
| The levels have no description. Users won't know what each level means. | Label the slider ends or each level, e.g. *"Easiest to read"* / *"Closest to original"*. | High |
| A "show more" section (like Chrome's small expand icon) is a good idea, but only if it's clearly signalled that more information is there. The reviewer was unsure users would understand a small minus/arrow icon. | If we add expandable sections, pair the icon with words such as *"Show more"*. | Medium |

---

## 2. Layout of the simplified page (for prompts)

| What the reviewer said | What we could change | Priority |
|---|---|---|
| The two-column card layout felt "dense" and "harder to read", with no clear flow when looking for information. | Put cards in **one column**, one after another, in reading order. | High |
| Cards themselves are fine. Not everything needs a box — just group the important things together. | Box only key information (e.g. contact details, warnings). Leave ordinary text unboxed. | Medium |
| Blocks are still too close together. Content doesn't need the full width; a slightly narrower column in the middle with space around it is easier to focus on (like "islands"). | Add more space between sections and use a narrower, centred column. | High |
| More important things can be bigger. | Make key information more prominent than supporting text. | Medium |
| A long page is fine, as long as it's readable. | We don't need to shorten pages just to fit on one screen. | — |

---

## 3. Consistency

| What the reviewer said | What we could change | Priority |
|---|---|---|
| Styles differ across levels: main text is in a white box at one level, has no box at another; heading colours also change. Asked "Is this intentional?" | Use the **same layout style at every level**. Only the wording and amount of content should change between levels. | High |
| Asked why the colours differ between pages. (Our answer: the colours follow the original site, e.g. Riverfire is pink.) | Decide as a team: follow each site's colours, or use one fixed style for all sites. This links to our requirement for consistency across websites. | Medium |
| Some icons may be misread *(unclear: the reviewer seemed to mistake a train icon for something else)*. | Check that each icon is obvious on its own, and pair icons with words. | Low |

---

## 4. The three levels

| What the reviewer said | What we could change | Priority |
|---|---|---|
| Couldn't say with certainty whether the levels are clearly different, or which one is better. | Make the differences between levels bigger and easier to see. Test this with users rather than relying on our own view. | Medium |
| A single-column list could help for the level that currently packs content into the same area *(level number unclear in the recording)*. | Covered by the one-column change in Section 2. | — |
| Asked whether three levels are really needed: "If you have levels that you want to keep, then sure." | No change needed, but we should be able to explain why each level exists. | Low |

---

## 5. Testing advice

- Testing with users is recommended. Testing with students for functionality feedback is fine.
- Be very prepared: a clear protocol, clear tasks, the questions we'll ask, and a working prototype.

**Also from this session:** the live demo failed once and a normal simplification takes around a minute. For future demos and tests, pre-run pages with **Save pages** on, and keep screenshots as a backup.

---

## Suggested GitHub issues

| Issue | Area |
|---|---|
| Add short descriptions to Auto and Save pages | Frontend |
| Add text labels to the level slider | Frontend |
| Change simplified layout to a single column | Prompt |
| Add more spacing between sections and use a narrower column | Prompt |
| Keep the same box and heading style at every level | Prompt |
| Team decision: follow each site's colours or use one fixed style | Team |
| Make level differences clearer, then test with users | Prompt + Testing |
