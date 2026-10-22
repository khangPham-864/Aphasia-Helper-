# Risk Register — Aphasia Helper (Project 15, Team 04)

This register tracks project risks from the Statement of Work through to final submission. Each entry follows the format in `docs/risks/README.md`.

> Compiled from the Statement of Work risk matrix, the Checkpoint 1 and 2 risk sections, the stress-testing, caching and auto-switching reports, meeting notes, Michael's weekly contribution reviews (Weeks 5 and 7–11), and a review of the current codebase (20 Oct 2026).
>
> - **Owners** are assigned from each person's role and recent work.
> - **Status values:** Open (not yet controlled), Monitoring (mitigated, still watched), Resolved (no longer applies), Occurred (the risk happened, and the contingency was used).
> - R1–R6 from the Statement of Work covered three candidate projects. Only the Project 15 risks and the general risks are carried forward here.

## Summary

| ID | Risk | Category | Likelihood | Impact | Status | Owner |
|---|---|---|---|---|---|---|
| R-01 | LLM changes or invents critical facts (medical, legal, financial) | Technical / Ethical | Medium | High | Monitoring | Ethan, Chengming |
| R-02 | Important information is lost when the whole page is rewritten | Technical | High | Medium | Monitoring (accepted) | Ethan, Chengming |
| R-03 | Page content sent to a third-party LLM (free tier may use it for training) | Privacy | High | High | Open (accepted for prototype) | Michael, Khang |
| R-04 | Slow LLM responses (about a minute) make the tool frustrating | Technical / UX | High | Medium | Monitoring | Michael |
| R-05 | Free API quota runs out, or the provider is overloaded (503) | Technical / Deployment | High | High | Occurred → Monitoring | Khang |
| R-06 | Very large pages exceed the context window or time out | Technical | Medium | Medium | Monitoring | Michael |
| R-07 | Simplifying dynamic web apps breaks them | Technical | Medium | High | Monitoring | Michael |
| R-08 | Unsanitised model HTML injected into the page (script via event attributes) | Security | Low | High | Open | Khang, Michael |
| R-09 | Cached pages show out-of-date information | Ethical / Technical | Medium | Medium | Monitoring | Michael |
| R-10 | Local cache exposes browsing history on a shared device | Privacy | Low | Medium | Monitoring | Michael |
| R-11 | Auto mode reduces reading practice or hides information loss | Ethical | Medium | Medium | Monitoring | Michael |
| R-12 | API keys leaked through the repository or the Docker image | Security | Low | High | Open | Khang |
| R-13 | Cannot test with people who have aphasia | Evaluation | High | High | Occurred | All |
| R-14 | Simplification levels too similar; reading-grade targets missed | Design / Evaluation | High | Medium | Open | Ethan, Chengming |
| R-15 | Missing provider key returns a generic 500 error; no working fallback | Technical | Medium | Medium | Open | Khang |
| R-16 | Handover package incomplete at final submission | Scope / Schedule | High | High | Monitoring | Michael, Khang |
| R-17 | Poor communication leads to misalignment and delays | Team | Medium | High | Monitoring | All |
| R-18 | Key evaluation sessions delayed | Schedule | High | Medium | Occurred → Resolved | Ethan, Chengming |

---

# Risk R-01: LLM changes or invents critical facts

## Description

The model may misstate phone numbers, dates, prices, eligibility conditions or medical and legal details, or add information that isn't on the page. Because users with aphasia may find it hard to check the original, a wrong fact could cause real harm. This is the Checkpoint 2 ethical limitation, and SoW R5 for the testing side.

## Likelihood

Medium

## Impact

High

## Mitigation Plan

- Every level shares a "protected facts" rule: dates, times, prices, contact details, names and conditions are copied exactly, and no new information may be added (D-07, D-14).
- LOS testing checks key facts on each test page against the output.
- "Show original" is always one click away.
- Use current models, which hallucinate less often.

## Contingency Plan

If fact errors are found, tighten the prompt and add the page to the regression set. For a real deployment, add an automated post-check that compares numbers, emails and URLs between the input and the output, and blocks or flags the result if they differ.

## Owner

Ethan, Chengming (prompt testing)

## Status

Monitoring. Guardrails are prompt-only; there is no automated output check yet.

---

# Risk R-02: Important information is lost when the whole page is rewritten

## Description

Rewriting the whole `<body>` in one LLM call (D-02) inevitably drops some content, such as navigation, secondary sections and some links.

## Likelihood

High

## Impact

Medium

## Mitigation Plan

- Prompts tell the model to keep the important information and drop only the unimportant parts.
- Specific lists must not be generalised.
- LOS and stress testing found that links and dates were kept (for example, on the printf man page and the CERN page).

## Contingency Plan

Users can use "Show original" or Refresh. Future work: main-content extraction or a return to block-based processing.

## Owner

Ethan, Chengming

## Status

Monitoring. The risk was accepted at Checkpoint 1 (key decision 2).

---

# Risk R-03: Page content sent to a third-party LLM

## Description

Every simplification sends page HTML, which may include personal information, to Google or OpenAI. On the free Gemini tier, this data may be used for model training. This conflicts with the brief's privacy goal and was SoW R3.

## Likelihood

High (it happens on every request)

## Impact

High

## Mitigation Plan

- The backend is stateless, with no database, and nginx access logs are off (D-03, D-04).
- No user profiles exist.
- The block list keeps email, document and chat apps out entirely (D-11).
- Auto mode is off by default and waits 1.5 seconds before sending (D-10).
- Request bodies and responses are never logged.

## Contingency Plan

For any real deployment, use a paid API tier that guarantees data is not used for training (Australian Privacy Principle 8), and disclose the processing to users (APP 6). Longer term: on-device pre-filtering, or a local model once quality allows.

## Owner

Michael, Khang

## Status

Open. Accepted for the prototype; must be stated as a known limitation in the final report.

---

# Risk R-04: Slow LLM responses

## Description

Whole-page simplification takes about a minute, and sometimes longer (the provider timeout is 240 seconds). This was flagged in Week 5 and in Checkpoint 1 (Risk 3).

## Likelihood

High

## Impact

Medium

## Mitigation Plan

- The local IndexedDB cache makes repeat visits instant (D-09).
- The panel shows a "Processing..." status.
- The size limit avoids the slowest requests (D-12).
- Timeouts are set so that FastAPI returns a clean 504 before nginx's 300-second limit.

## Contingency Plan

Use faster models or a paid tier; send less content through main-content extraction.

## Owner

Michael

## Status

Monitoring. The first visit to a page is still slow.

---

# Risk R-05: Free API quota runs out, or the provider is overloaded

## Description

The free Gemini tier returned 503 errors at peak times (Week 9 meeting), and one Wikipedia page used up the quota immediately (stress test, 5 October).

## Likelihood

High

## Impact

High (the demo can fail)

## Mitigation Plan

- The page size limit (D-12).
- Plain-language error messages (D-13).
- OpenAI as an alternative provider (D-06).
- Caching reduces repeated calls.

## Contingency Plan

For the final demo, use a paid key or a pre-cached set of demo pages, and have a fallback demonstration video ready.

## Owner

Khang

## Status

Occurred; now Monitoring.

---

# Risk R-06: Very large pages exceed the context window or time out

## Description

Passing the entire `innerHTML` can exceed the model's limits or time out (a Checkpoint 2 technical limitation).

## Likelihood

Medium

## Impact

Medium

## Mitigation Plan

- A 250,000-character limit, with the message "This page is too big." (D-12).
- nginx accepts request bodies up to 16 MB.

## Contingency Plan

Users can enable "Allow big pages". Future work: chunking or main-content extraction.

## Owner

Michael

## Status

Monitoring.

---

# Risk R-07: Simplifying dynamic web apps breaks them

## Description

Replacing the body of a script-driven app breaks it. In Google Docs, documents could not be opened and leftover UI remained (stress test, 5 October).

## Likelihood

Medium

## Impact

High

## Mitigation Plan

A block list (Gmail, Google Docs, Teams and similar) is checked before any request, with the message "This app cannot be made easy." (D-11).

## Contingency Plan

Add newly found apps to the list. Future work: automatic detection of dynamic pages.

## Owner

Michael

## Status

Monitoring. Apps not on the list can still break.

---

# Risk R-08: Unsanitised model HTML injected into the page

## Description

`content.js` puts the model's response straight into `document.body.innerHTML`. `<script>` tags inserted this way don't run, but event-handler attributes (for example, `<img onerror=...>`) do. A prompt-injection attack hidden in a web page could make the model output active content that runs in the context of that page.

## Likelihood

Low

## Impact

High

## Mitigation Plan

Sanitise the response before injecting it, for example with DOMPurify, by stripping `on*` attributes, `<script>`, `<iframe>` and `javascript:` URLs, or by using a strict allow-list of tags.

## Contingency Plan

If this isn't fixed before submission, record it as a known security limitation in the final report and decision log.

## Owner

Khang, Michael

## Status

Open. Found during the codebase review on 20 October 2026.

---

# Risk R-09: Cached pages show out-of-date information

## Description

A cached simplified page may show expired appointments, prices or medical information (from the caching report).

## Likelihood

Medium

## Impact

Medium

## Mitigation Plan

- Entries expire after 14 days, and at most 100 are kept.
- The Refresh button forces a fresh simplification.
- The "Save pages" toggle lets users switch caching off.

## Contingency Plan

Shorten the expiry (the Week 9 meeting suggested 7 days) or show the date each page was cached.

## Owner

Michael

## Status

Monitoring. The code uses a 14-day expiry; the 7 days discussed in Week 9 was not adopted.

---

# Risk R-10: Local cache exposes browsing history on a shared device

## Description

Simplified copies of visited pages stored locally can reveal more than browser history does (from the caching report).

## Likelihood

Low

## Impact

Medium

## Mitigation Plan

- The cache is stored under the extension's own origin, so websites cannot read it.
- The size cap and expiry limit how much builds up.
- Users can switch caching off.
- Nothing is sent to the server.

## Contingency Plan

Add a "Clear saved pages" button (`CACHE_CLEAR` already exists in `background.js`, but nothing in the UI calls it yet). Encrypting the cache is future work.

## Owner

Michael

## Status

Monitoring.

---

# Risk R-11: Auto mode reduces reading practice or hides information loss

## Description

Simplifying every page automatically could reduce the reading practice that helps recovery. Users may also not notice that the simplified page is missing something (from the automatic switching report).

## Likelihood

Medium

## Impact

Medium

## Mitigation Plan

- Auto is optional, off by default and visible in the main panel.
- Users can adjust the level and use "Show original".
- Dr Worthy supported the feature with these controls.

## Contingency Plan

Revisit the default once there is evidence from users with aphasia.

## Owner

Michael

## Status

Monitoring.

---

# Risk R-12: API keys leaked through the repository or the Docker image

## Description

Provider keys are kept in `.env` files. The root `.env` and `src/backend/.env` are both gitignored. However:

- The backend `Dockerfile` uses `COPY . .`, and there is no `src/backend/.dockerignore`, so a local `src/backend/.env` would be copied into the image.
- An earlier key was pasted into chat during prototyping.

## Likelihood

Low

## Impact

High

## Mitigation Plan

- Keys stay server-side only and are never in extension code (D-04).
- `.env` files are gitignored.
- Add `src/backend/.dockerignore` excluding `.env`.
- Add a `.env.example` with placeholder values.
- Check the git history for committed keys before zipping the submission.

## Contingency Plan

Rotate any key that has been exposed.

## Owner

Khang

## Status

Open. `.env.example` was added on 22 October; `src/backend/.dockerignore` is still missing.

---

# Risk R-13: Cannot test with people who have aphasia

## Description

Recruiting people with aphasia is difficult because of ethics requirements and how rare the condition is (Week 5 review; SoW R4). Without them, the team cannot show that the transformations ease language processing, which is the brief's first success criterion.

## Likelihood

High

## Impact

High

## Mitigation Plan

- Two expert reviews with Dr Worthy.
- Published aphasia guidelines.
- Proxy users: think-aloud evaluations with 16 student participants (D-19).

## Contingency Plan

State this as a limitation in the final report and frame target-user testing as the main future work. Ask the tutor how to proceed (agreed at the 11 October meeting).

## Owner

All

## Status

Occurred; the contingency is in use.

---

# Risk R-14: Simplification levels too similar; reading-grade targets missed

## Description

LOS testing found that the Standard and Complex outputs were too similar. The Simple and Standard levels missed their Flesch-Kincaid targets, because protected names and dates push the reading grade up. The pyaesthetics visual-complexity ordering also failed, because the bordered card layout at the Simple level added visual edges.

## Likelihood

High

## Impact

Medium

## Mitigation Plan

- Iterate on the prompts (the Week 10 prompt test report).
- Use the same visual style at every level (Week 9 expert review), so layout doesn't distort the metric.
- Document that meaning was deliberately prioritised over readability.

## Contingency Plan

Report the gap honestly with the metrics; widening the difference between levels is future work.

## Owner

Ethan, Chengming

## Status

Open. In the final output-quality round, the levels came out in order in 8 of 9 cases, but only 4 of 31 outputs reached their target reading grade (`tests/output-quality/ethan-test-result/prompt-version-comparison.md`).

---

# Risk R-15: Missing provider key returns a generic 500 error; no working fallback

## Description

Checkpoint 2 says a mock provider is used as a fallback when keys are missing. In the current code, a missing key raises `RuntimeError`, which `map_exception()` turns into a generic 500 error. The user sees "Cannot make words easier. Try later." with no hint of the cause, and the README's backend section still describes the old behaviour, where startup fails.

## Likelihood

Medium (it happens on any fresh setup without both keys)

## Impact

Medium (markers may not be able to run the system)

## Mitigation Plan

- Map a missing key to a clear 503 with a specific detail message, or implement the fallback that was described.
- Make sure the README states exactly which key is needed for the default (Gemini) setting.

## Contingency Plan

Provide a demonstration video and a pre-configured setup note in the submission.

## Owner

Khang

## Status

Open. Found during the codebase review on 20 October 2026.

---

# Risk R-16: Handover package incomplete at final submission

## Description

The final submission requires a full handover package. At the 20 October review, most of it was missing or empty in the repository:

- a C4 architecture diagram
- a dependency and licence inventory
- automated tests with coverage reports
- decision records and a risk register
- the spec documents
- an export of the GitHub Projects board
- prompt logs
- weekly contribution logs
- a signed cover sheet and AI declaration

## Likelihood

High

## Impact

High (Criterion 2 of the final submission, worth 10%, and Criterion 3, worth 5%)

## Mitigation Plan

- Split the gap list across all members by 22 October.
- Add a small backend pytest suite with coverage.
- Move existing evidence into the `evidence/` and `spec/` folders.
- Bring the backend README in line with the code.

## Contingency Plan

Prioritise Criterion 3 items that are quick to gather (board export, decision records, risk register, AI declaration) over new tests if time runs short.

## Owner

Michael, Khang (documentation owners from the Checkpoint 2 plan)

## Status

Monitoring. By 23 October the C4 diagram (`design/C4SystemDiagram.png`), dependency and licence inventory, automated tests with coverage (`tests/`), decision log, risk register, spec documents, weekly contribution logs and AI-use declaration were all in the repository. The board export, prompt logs and signed cover sheet were still being gathered.

---

# Risk R-17: Poor communication leads to misalignment and delays

## Description

Team members working in separate streams without a shared goal (SoW R6; Week 7 and Week 9 reviews).

## Likelihood

Medium

## Impact

High

## Mitigation Plan

- One team goal at a time.
- Epic → feature → task board with owners and dates.
- Meeting agendas and a written weekly plan.
- Contribution reviews due by 6pm Monday (D-18).

## Contingency Plan

Follow the Team Charter escalation process (section 1.9).

## Owner

All (Michael coordinates the board)

## Status

Monitoring. Meetings improved from Week 9.

---

# Risk R-18: Key evaluation sessions delayed

## Description

The expert interviews were delayed in Week 8, which stalled feature decisions that needed evidence. The student interviews also ran late around Checkpoint 2.

## Likelihood

High

## Impact

Medium

## Mitigation Plan

- Switch to student evaluations (D-19).
- Analysis of the interviews moved to after Checkpoint 2.

## Contingency Plan

Base decisions on existing expert feedback and published guidelines.

## Owner

Ethan, Chengming

## Status

Occurred → Resolved. The Week 9 expert review and student evaluations were both completed.
