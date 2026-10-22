# Accessibility Audit of the Simplified Output

**Project 15 · Say It Differently (Aphasia Helper)**
**Team 04 — Fantastic 4**
**Written by:** Ethan (Yiwen Pan)
**Date:** 12 October 2026
**Updated:** 22 October 2026 — Linux page baseline added; link and image advice updated after Dr Worthy's Week 11 review
**Closes:** [Task] Audit the simplified output against WCAG

---

## What this is, and why we did it

We are building an accessibility tool. The page the user actually reads is
written by a language model. Nothing in our pipeline checks that what comes
out is itself accessible.

So we have been assuming it is. Nobody had checked.

Peter suggested this. His own published project includes an accessibility
audit done by the Centre for Accessibility Australia, and the same question
applies to us: **if our tool takes an accessible page and makes it less
accessible, we have made things worse, not better.**

### What WCAG is

WCAG is the international standard for making web content usable by people
with disabilities. It is a list of specific, checkable rules. For example:

- every image needs a text description, so a screen reader can read it aloud
- you cannot use colour alone to show something, because not everyone sees it
- text must contrast enough with its background to be readable
- everything must work with a keyboard, because not everyone can use a mouse
- a link must say where it goes, not just "click here"

There are three levels: A, AA and AAA. **AA is the normal standard**, and it
is legally required for Australian government websites. That means Metro South
and Services Australia were already built to meet it before our tool touched
them.

### What we actually ran

We used a tool called **axe**, which checks a page against the WCAG rules
automatically. It is the same engine behind the axe extension in Chrome. We
ran it over 4 original pages and 33 simplified outputs, 37 files in total.

**Important limit.** Automatic checking only catches about a third of the WCAG
rules. A machine can see that an image has no description. It cannot see that
the description says "image1.jpg" and is therefore useless. The rest needs a
person, and ideally a person who relies on these features. So nothing here
proves our output is accessible. It only says whether it breaks these
particular rules.

---

## The short version

**Our simplified pages score better than the original pages. That result is
misleading, and understanding why is the main point of this report.**

| | Critical | Serious | Moderate |
|---|---|---|---|
| Original pages | **3** | **4** | 4 |
| Prompt v1 | 0 | 3 | 18 |
| Michael's prompts | 0 | 2 | 13 |
| **Prompt v2 (current)** | **0** | **1** | 15 |

Every critical problem disappeared. Looks like a win.

But the critical problems in the original pages were *missing image
descriptions*, *unnamed buttons* and *unclear links*. And our output has no
images, almost no links, and no buttons.

**We did not fix those problems. We deleted the things that had them.**

An image that was removed cannot fail an image rule. A link that was removed
cannot fail a link rule. The score went up because we took away the things
being scored.

This matters for how we write the final report. "We reduced critical
accessibility violations from 3 to 0" is a true sentence that gives a false
impression, and anyone who knows accessibility testing will see straight
through it.

---

## Finding 1 — The critical problems went away by deletion

| Rule | What it checks | In the originals | In our output | Why it vanished |
|---|---|---|---|---|
| `image-alt` | Images have a text description | riverfire, 2 cases | none | All 26 riverfire images removed |
| `button-name` | Buttons have a readable name | metrosouth 1, riverfire 2 | none | Buttons removed |
| `link-name` | Links say where they go | riverfire, 3 cases | none | 93 links cut to 2–13 |
| `svg-img-alt` | Icons have a description | servicesaustralia, 4 cases | none | Icons removed |

This lines up exactly with the separate prompt comparison report, which found
that **every version removes 100% of images and 85–95% of links.** The two
reports were produced by different methods and agree completely.

For a tool whose design rests on Peter's advice about pairing words with
meaningful pictures, producing pages with no pictures at all is a design
failure, whatever the audit score says. In Week 11, Dr Worthy made this more
specific: we do not need every picture back, but each page should keep one main
image at the top that shows what the page is about.

---

## Finding 2 — Every output loses the page's navigation structure

This is the one problem we genuinely introduced ourselves, and it is in
**every output, from every version, on every page**.

| Rule | How often |
|---|---|
| `landmark-one-main` | 7 outputs in v1, 6 in Michael's, 7 in v2 |

Landmarks are the HTML elements that mark out the parts of a page — header,
navigation, main content, footer. A screen reader uses them to jump straight
to the content instead of reading the menu every time.

The original pages have them. We know because they trigger other landmark
rules, which only fire when landmarks exist. **Our output has none at all**,
so there is nothing to jump to.

This is a one-line prompt fix: tell the model to wrap the content in a `<main>`
element. It is the cheapest improvement available to us.

---

## Finding 3 — v2 introduced a new serious problem

**Links that are only distinguishable by colour.** 8 cases, on linux-man L3.
Only in v2. This breaks WCAG 1.4.1.

Inside a paragraph, v2's links are a different colour from the text around
them, with no underline and no other sign. If you do not see that colour
difference, you cannot tell there is a link there.

This matters more for us than for an average website. Aphasia often follows
stroke, which can also affect vision and visual processing. Peter's advice was
built around not making one channel carry all the meaning.

The Linux original does not have this problem (see the baseline under "What
this audit cannot tell us"). It came from our output: v2 styled the links with
`text-decoration: none`.

**Update after Week 11.** We showed this result to Dr Worthy. He agreed that
removing underlines is right for our users, because underlines make text
harder to read for people with a communication impairment. But colour alone is
not enough for people with colour blindness. His advice: no underline, keep the
colour, and put an icon (such as a chain) in front of every link. axe cannot
see the icon, so once it is added this rule will still be reported. At that
point it is a limit of automated testing, not a real barrier.

---

## Finding 4 — Two keyboard problems on the technical page

**A scrollable area that cannot be scrolled with a keyboard.** On linux-man L1
and L2, under both v1 and Michael's prompts. This breaks WCAG 2.1.1.

Someone navigating by keyboard — which includes many people with motor
difficulties, the group Peter raised when he asked for large square buttons —
simply cannot read that content.

Not present in v2. But v2 has no L1 or L2 output for that page at all, so this
is untested rather than fixed.

The Linux original does not have this problem either. It came from our output:
the model put the manual text in a box with `overflow-x: auto`, which creates a
scrolling area that a keyboard cannot reach.

---

## Finding 5 — One contrast problem

Text that is too close in colour to its background, on metrosouth L2 under v1
only. This breaks WCAG 1.4.3.

Only one case across 33 outputs, which is better than we might expect given
that the model picks its own colours with no rules about it. Still worth a
prompt rule, because nothing currently stops it happening again.

---

## What actually holds up

Not all of this is bad news.

- **Michael's prompts produced the only two completely clean outputs** —
  metrosouth L2 and L3, zero problems of any kind.
- **v2 has no heading-order problems.** v1 had three, Michael's had one. The
  v2 rewrite seems to have fixed how headings are nested.
- **No form, table or ARIA problems anywhere** in the simplified output.
- **v2 has the fewest serious problems** of the three sets: 1, against 3 and 2.

---

## A correction to our own method

The audit script threw out one rule — `region`, which checks that all content
sits inside a landmark — from the original pages, on the grounds that we had
saved those pages as partial HTML rather than whole documents.

That was too cautious. `region` fails on the originals too: riverfire has 21
cases and servicesaustralia has 4. So **`region` is not a problem we
introduced.** It was already there.

`landmark-one-main` is different and is genuinely ours. It does not fail on
the originals at all, because the originals have landmark structure and our
output does not.

The script reports 23 excluded findings. Most of those are `region`, and they
should be read as inherited from the source page rather than absent.

---

## What this audit cannot tell us

- **It is automatic only.** About a third of WCAG can be machine-checked.
  Nothing here tells us whether someone using a screen reader could actually
  finish a task on our page.
- **The original pages were saved as partial HTML**, not whole documents, so a
  few whole-document rules could not be compared fairly.
- **The Linux original timed out in the main run**, so it is not in the
  summary table. It was audited separately afterwards, with outside requests
  blocked. It has 1 critical problem (a form field with no label), 13 links
  with no name, and 2 whole-document rules that fail only because the page was
  saved as a fragment. It has **no** colour-only links and **no** unreachable
  scrolling areas, which confirms that Findings 3 and 4 came from our output.
- **v2 only has 8 of 12 outputs**, so part of its low problem count is simply
  having fewer files to check.
- **One run per output.** The prompt comparison showed that layout varies a
  lot between runs of the same prompt, so these counts are one sample, not a
  fixed property.
- **Two of the rules here are recommendations, not law.**
  `landmark-one-main` and `region` are axe's own best-practice advice. The
  actual WCAG failures are the ones named in Findings 3, 4 and 5.

---

## What we should do

| # | Change | Why | Effort |
|---|---|---|---|
| 1 | Tell the model to wrap content in `<main>`, and put link lists in `<nav>` | Affects 100% of our outputs; one line | Small |
| 2 | No underline, but put an icon (such as a chain) in front of every link, as well as the colour | v2 introduced a real WCAG failure; Dr Worthy's Week 11 advice | Small |
| 3 | Keep one main image at the top of each page, with a description | 100% of images are currently deleted; Dr Worthy's Week 11 advice | Small |
| 4 | Require links to be kept with their text | 85–95% deleted; the rule already exists and is ignored | Small |
| 5 | Run this audit again after the prompt changes | Three minutes, no API quota | Small |

Items 2 and 3 were updated after the Week 11 expert review. The first
version of this report recommended underlining links and keeping every image.

Items 3 and 4 are the same two changes the prompt comparison recommends,
reached from completely different evidence. **Two different methods pointing
at the same fix is the strongest argument we have for doing them first.**

**One thing not to do.** Do not report "3 critical violations down to 0" as an
improvement without the explanation in Finding 1 attached to it.

---

## Where the evidence is

| File | What is in it |
|---|---|
| `axe-results.csv` | Every problem found, one row each, with the WCAG rule it breaks |
| `raw/` | The full output for each file, including the exact HTML that failed |
| `accessibility_audit.py` | The script that produced all of it |
