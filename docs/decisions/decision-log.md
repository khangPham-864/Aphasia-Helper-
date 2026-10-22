# Decision Log — Aphasia Helper (Project 15, Team 04)

This log records the major design, technical, scope and evaluation decisions made during the project. Each record follows the format in `docs/decisions/README.md`.

## Index

| ID | Decision | Date | Status |
|---|---|---|---|
| D-01 | Build a Manifest V3 browser extension, not a proxy or URL fetcher | Aug 2026 (Week 5) | Accepted |
| D-02 | Send the whole page body HTML to the LLM instead of a client-side DOM extractor | 28 Aug 2026 | Accepted |
| D-03 | Stateless backend with no database and no user profiles | Aug 2026 (Checkpoint 1) | Accepted |
| D-04 | nginx gateway as the only public entry point; API keys stay server-side | 21 Aug 2026 | Accepted |
| D-05 | Use a cloud LLM; reject on-device LLM processing | Sep–Oct 2026 | Accepted |
| D-06 | Interchangeable LLM provider (Gemini / OpenAI), chosen by the user in Settings | Sep–Oct 2026 | Accepted |
| D-07 | Three simplification levels with shared "protected facts" rules | 18 Sep 2026 | Accepted |
| D-08 | Side panel instead of a popup; large square buttons; plain labels | Week 7 (Sep 2026) | Accepted |
| D-09 | Cache simplified pages locally in the extension's IndexedDB | Sep 2026 (PR #94) | Accepted |
| D-10 | Optional Auto mode with a 1.5-second dwell delay | Sep 2026 | Accepted |
| D-11 | Block list for dynamic web apps instead of dynamic-page detection | 10 Oct 2026 | Accepted |
| D-12 | 250,000-character page size limit with a user override | 10 Oct 2026 | Accepted |
| D-13 | Show failures as short plain-language sentences | Sep–Oct 2026 (PR #144) | Accepted |
| D-14 | Prompt changes after stress testing: keep original language, add nothing new | Oct 2026 | Accepted |
| D-15 | Token top-up as a frontend-only mock; drop the payment backend and database | 11 Oct 2026 | Accepted |
| D-16 | Reject "hover to see original" | Oct 2026 (Checkpoint 2) | Rejected feature |
| D-17 | Feature freeze ahead of final submission | Proposed 21 Sep (Week 9); confirmed 5–6 Oct 2026 | Accepted |
| D-18 | Restructure team process: one team goal at a time; epic → feature → task board | 7 Sep 2026 (Week 7) | Accepted |
| D-19 | Use student evaluations in place of delayed expert or target-user interviews | 21 Sep 2026 (Week 9) | Accepted |

---

# Decision D-01: Build a Manifest V3 browser extension

## Date

August 2026 (Week 5, after project allocation; first extension commit `d0dda98` on 25 August)

## Context

The brief allows a browser extension, a proxy gateway or a sandboxed application. Our first interview with Dr Peter Worthy suggested two directions: an extension that changes the page in place, or a separate tool that fetches a URL and re-renders it.

## Decision

Build a Manifest V3 extension for Chrome and Edge that reads and replaces the page the user is already viewing.

## Rationale

- It meets the brief's requirement to intercept a live page in the user's own browser.
- It can see content behind a login, which a URL fetcher cannot.
- The team already had a working solo probe of the grab → transform → replace loop.

## Alternatives Considered

- **Proxy gateway:** rejected. It would require TLS interception of all of the user's traffic, which conflicts with the brief's privacy requirements before any code is written.
- **Separate URL-fetching app:** rejected. It cannot reach logged-in content and takes the user out of their normal browsing.

## Consequences

- The extension only works in Chromium browsers. Mobile support was investigated as a low priority and not built.
- The extension needs `<all_urls>` content-script access. That makes it powerful, which means the privacy controls (D-03, D-09, D-11) carry more weight.

---

# Decision D-02: Send the whole page body HTML instead of a client-side DOM extractor

## Date

28 August 2026 (backend redesign commit, reported in Checkpoint 1)

## Context

The Statement of Work proposed a DOM extractor that split the page into blocks with `blockId` values. A backend `POST /transform` endpoint would take a structured `blocks` array, and a DOM reconstructor would rebuild the page from predefined aphasia-friendly templates. In early prototyping, the extractor added a lot of frontend complexity: identifying meaningful elements, keeping relationships between them, and mapping results back. Each of these was another place the pipeline could fail.

## Decision

`content.js` sends `document.body.innerHTML` as one string to `POST /simplify`. The LLM returns a complete replacement body, and the extension injects it directly.

## Rationale

- It removes a whole layer (extraction and reconstruction) and its failure points.
- The functional test in Checkpoint 1 showed the simplified pipeline worked end to end and was stable.
- It let the team spend its remaining time on output quality (prompts, levels, evaluation) rather than on parsing infrastructure.

## Alternatives Considered

- **Structured `blocks` contract with template reconstruction** (the original SoW design): more control over layout and easier output validation, but much more frontend work.
- **Main-content extraction (reader-mode style) before sending:** would cut tokens and noise, but was deferred as future work.

## Consequences

- This is the largest deviation from the brief, which describes parsing messy HTML into a clean semantic structure. It must be justified in the final presentation and report.
- More tokens are sent, which means slower responses (around a minute) and faster quota use. Mitigated by D-09, D-11 and D-12.
- More page content goes to a third-party provider (see D-05).
- Some information is lost. The team accepted that the model will not be perfectly accurate and focused on making sure the lost information is the unimportant part (Checkpoint 1, key decision 2).
- The output cannot be checked against a fixed template, so the guardrails rely mainly on prompts (D-07).

---

# Decision D-03: Stateless backend with no database and no user profiles

## Date

August 2026 (recorded as key decisions 3 and 4 in Checkpoint 1)

## Context

The brief requires that no telemetry about what someone reads is leaked or logged, and that any inferred cognitive profile is protected. Early ideas included storing user preferences and profiles on a server.

## Decision

- The FastAPI backend keeps no state: there is no database, no stored requests and no user accounts.
- No user or cognitive profiles exist anywhere. Preferences (level, Auto, caching, provider) are kept only in `chrome.storage.local` on the user's device.
- `src/database/` holds a README forbidding storage of page content, URLs, prompts or responses.

## Rationale

The privacy risk from stored data is removed entirely rather than managed. It also fits the commitment to local-first processing in the Team Charter (section 1.12).

## Alternatives Considered

Server-side preference storage and adaptive per-user profiles were rejected, because they would create the sensitive profile the brief warns against.

## Consequences

- No cross-device sync of preferences.
- Personalisation is limited to explicit user choices (level, Auto) rather than learned behaviour.
- Caching has to happen on the client (D-09).

---

# Decision D-04: nginx gateway as the only public entry point; API keys stay server-side

## Date

21 August 2026 (gateway and containerised backend first added in commits `f3c7413` and `97d1ad5`)

## Context

The extension needs a backend to call the LLM, and LLM API keys must not be shipped inside the extension, where anyone could extract them.

## Decision

- Docker Compose runs the FastAPI backend (port 8000, not published to the host) behind an nginx gateway published on host port 8080.
- The extension only calls `http://localhost:8080/simplify` from `background.js`.
- API keys live in the server-side `.env` file only.
- nginx turns off access logging, allows request bodies up to 16 MB for whole pages, and has a 300-second read timeout so FastAPI can return a clean 504 before nginx cuts off the request.

## Rationale

- There's one place to enforce request size limits, timeouts and logging policy.
- No secrets live in client code.
- The background service worker is the only component that makes network calls, so failure handling is centralised.

## Alternatives Considered

- **Extension calls the LLM directly with an embedded key:** rejected for security reasons.
- **Extension calls FastAPI on port 8000 directly:** kept only as a local development mode, run on port 8080 so the extension doesn't need changing.

## Consequences

- Running locally requires Docker or a local Python environment.
- The prototype runs only on localhost. A real deployment would need HTTPS and a hosted gateway.

---

# Decision D-05: Use a cloud LLM; reject on-device LLM processing

## Date

September–October 2026 (listed under rejected work in Checkpoint 2)

## Context

The brief and the Team Charter favour on-device processing for privacy. Whole-page simplification needs a capable model with a large context window.

## Decision

Use hosted LLM APIs (Google Gemini, OpenAI) through the stateless backend. Don't run an LLM on the user's device.

## Rationale

A model small enough to run on an average laptop would likely be slow and give poor results on whole-page HTML. Output quality was judged essential, given the user group.

## Alternatives Considered

- **Small local model (on-device or self-hosted):** rejected on speed and quality grounds.
- **Hybrid approach (local pre-filtering plus cloud simplification):** not pursued in the time available.

## Consequences

- Page content leaves the device and goes to a third-party provider. On the free Gemini tier, this data may be used for model training.
- The team's position is that any real deployment must use a paid tier that guarantees data is not used for training, to meet Australian Privacy Principle 8 (see `design/potential-changes/automaticSwitching.md`).
- This is a known privacy limitation and must be stated in the final report. Related controls: D-10, D-11.

---

# Decision D-06: Interchangeable LLM provider, chosen by the user in Settings

## Date

September–October 2026 (reported in Checkpoint 2; Settings feature in PR #147)

## Context

The Multiple AI Model Report compared providers. The free Gemini tier returned 503 errors at peak times and ran out of quota during testing. The team wanted to compare models and have an alternative available.

## Decision

- The backend defines a common provider interface, `simplify(html, level)`, implemented by Gemini, OpenAI and mock providers.
- `get_llm_provider()` is a factory wrapped in `@lru_cache`, so each provider client is built once and reused.
- The extension sends a `provider` field with each request. Users choose Gemini (the default) or ChatGPT in a separate Settings view.

## Rationale

- A provider can be switched without changing the service layer.
- The choice is made per request, so no state is stored on the server.
- The model choice is kept out of the main panel to avoid cognitive overload (Checkpoint 2, section 3.4).

## Alternatives Considered

- **Single hard-coded provider:** simpler, but the system would have a single point of failure.
- **Server-only provider selection through `LLM_PROVIDER`:** this remains the server default, but the client's choice overrides it.

## Consequences

- The backend needs a key for every provider users can select.
- The mock provider is only reachable by sending `"provider": "mock"` directly. Checkpoint 2 described it as a fallback for missing keys, but that was not implemented: a missing key returns an error instead (see risk R-15).

---

# Decision D-07: Three simplification levels with shared "protected facts" rules

## Date

18 September 2026 (level of simplification implemented); prompts refined through Level-of-Simplification (LOS) testing into October

## Context

Users differ in how much simplification they need. Checkpoint 1 research (the expert interview and the Aphasia guide) targeted roughly a Year 5 reading level. Early outputs sometimes changed or dropped critical details.

## Decision

- Offer three levels (least to most simplified), stored as `simplifyLevel` with a default of 2.
- All levels share the same rules:
  - Dates, times, prices, contact details, names and eligibility conditions are copied exactly.
  - Specific lists are not generalised.
  - No new information is added.
  - The original language is kept.
  - Icons come from a fixed set.
- Each level then sets its own reading-grade target and its own limits on how much may be cut or reorganised. The targets set in the work plan ("3801 Plan") were:
  - **Simple:** Flesch-Kincaid grade 2–3, one idea per sentence, common words only.
  - **Standard:** grade 5, everyday vocabulary, no technical detail.
  - **Complex:** grades 6–8, reduces jargon but keeps most of the information.
- Each prompt was to be run at least three times per test site. A level passed if it landed within 0.5 of its grade target and the pyaesthetics visual-complexity scores were ordered Simple < Standard < Complex.
- Michael and Ethan each chose two test sites and wrote candidate prompt sets (PR #99, PR #123).

## Rationale

- LOS testing showed the protected-facts rule kept phone numbers, dates and medical conditions intact at all three levels.
- The student evaluation (16 participants) showed most people preferred the middle level, but preferences varied. That variation is the evidence for keeping adjustable levels.

## Alternatives Considered

- **One fixed output:** rejected because preferences varied.
- **More than three levels:** not pursued, since even three levels were hard to tell apart.

## Consequences

- **Meaning is prioritised over readability:** pages full of protected names and dates cannot reach the lowest reading-grade targets.
- LOS testing found the Standard and Complex levels too similar. In the final output-quality round, the three levels came out in the right order in 8 of 9 cases, but only 4 of 31 outputs reached their target reading grade (`tests/output-quality/ethan-test-result/prompt-version-comparison.md`). Widening the gap between levels remains future work.
- Guardrails are prompt-based only. There is no automated compliance check on the output (see the risk register).

---

# Decision D-08: Side panel instead of a popup; large square buttons; plain labels

## Date

Week 7 (September 2026), following Dr Worthy's UI mock-up review; refined after the Week 9 expert review

## Context

The first mock-ups used a popup with a "Simplify" button, a level slider and an Auto toggle. Dr Worthy noted that people with aphasia can struggle to tell a floating popup apart from the page behind it, and that many have motor-control impairments after a stroke.

## Decision

- Move the controls to a fixed Chrome side panel with a strong visual border.
- Use large square buttons.
- Rename the actions to "Make easy" and "Show original".
- Label the level slider only at its two ends.
- Keep the model choice in a separate Settings view.
- Following the Week 9 review, render simplified pages as a single centred column with more white space and the same style at every level.
- Add tooltips for "Auto" and "Save pages" after the student evaluation found them unclear.

## Rationale

These changes come directly from expert evaluation (`design/ui-mockup-feedback-peter-worthy-v2.md`, `design/expert-feedback-week9.md`) and the student evaluation findings.

## Alternatives Considered

- **Floating popup:** rejected after expert advice.
- **Buttons instead of a slider** (some students preferred clicking explicit options): not adopted. The slider was kept, labelled only at its ends, with hover tooltips ("Most simplified" / "Least simplified") added in commit `d1fd743`.

## Consequences

The panel stays open across tab switches. The file names still say `popup.*` for historical reasons.

---

# Decision D-09: Cache simplified pages locally in the extension's IndexedDB

## Date

September 2026 (caching report in PR #74, Week 8; implementation and Refresh button in Week 9, PR #94 and PR #98, both merged 18 September)

## Context

An LLM response takes about a minute, and repeated visits cost tokens. The caching report noted the privacy risks: a cache can be more revealing than browser history, and cached pages can hold out-of-date information such as appointments or medical details.

## Decision

- Cache simplified results per URL and per level in IndexedDB, opened from the background service worker so the data belongs to the extension's own origin.
- Store at most 100 entries and expire them after 14 days.
- Turn caching on by default, with a "Save pages" toggle to switch it off.
- Add a "Refresh" button to force a fresh simplification.

## Rationale

- Previously simplified pages load instantly, which addresses the latency risk.
- Storing the cache under the extension's origin, not the page's, means websites cannot read it and it can't be used for cross-site tracking.
- The entry cap and expiry limit how much browsing history builds up (Australian Privacy Principles 6 and 11, as discussed in the caching report).

## Alternatives Considered

- **Cache in the page's localStorage or IndexedDB:** rejected, because it would be readable by each site.
- **No cache:** rejected on latency and cost grounds.
- **Encrypting the cache at rest:** left as future work.
- **Caching only in Auto mode** (the original plan in "3801 Plan", so the manual button would always re-simplify): replaced by caching in both modes plus an explicit Refresh button, which gives users the same control more clearly.

## Consequences

- Cached copies can be out of date. Mitigated by the 14-day expiry and the Refresh button.
- The Week 9 meeting discussed a 7-day cache lifetime. The final code uses 14 days.

---

# Decision D-10: Optional Auto mode with a 1.5-second dwell delay

## Date

September 2026 (`design/potential-changes/automaticSwitching.md`, discussed with Dr Worthy)

## Context

An automatic mode is convenient but raises ethical and privacy concerns:

- Reading practice can help recovery, so simplifying everything could get in the way.
- With Auto on, every page visited is sent to the LLM.

## Decision

- Provide an "Auto" toggle that simplifies pages as they load.
- Make it off by default and visible in the main panel.
- Wait 1.5 seconds before sending a page, so pages the user only glanced at are never transmitted.

## Rationale

Dr Worthy supported the feature and argued it respects autonomy when users can see it is on and can easily turn it off. Combined with level control and "Show original", users stay in control.

## Alternatives Considered

- **No Auto mode:** safer for privacy, but less useful for daily browsing.
- **Auto on by default:** deferred until there is evidence from users with aphasia.

## Consequences

When Auto is on, much more browsing data is sent. The block list (D-11) and the dwell delay reduce this exposure. The default setting remains an open question for future testing with people who have aphasia.

---

# Decision D-11: Block list for dynamic web apps instead of dynamic-page detection

## Date

10 October 2026 (implemented in PR #172); finding from stress testing on 5 October 2026 (PR #149, issue #150)

## Context

Stress testing showed that simplifying Google Docs broke the app: documents could not be opened and leftover UI remained on the page. Apps that rebuild their own page with scripts (email, live documents, chat, maps) also hold the most private content.

## Decision

- Keep a fixed block list in `background.js` (Gmail, Google Docs, Microsoft Teams and similar).
- Check the block list before the cache and before any network call.
- For blocked sites, the panel shows "This app cannot be made easy."

## Rationale

It's simple, reliable, and protects privacy as well: the most sensitive apps never send content.

## Alternatives Considered

A general detector for dynamic pages was deferred as too difficult to build in the time remaining (Checkpoint 2, deferred work).

## Consequences

Dynamic sites that aren't on the list can still break. The list has to be maintained by hand.

---

# Decision D-12: 250,000-character page size limit with a user override

## Date

10 October 2026 (implemented in PR #171, commit 03bfee8); finding from stress testing on 5 October 2026

## Context

Long pages (for example, the Wikipedia article on Australia) used up the free Gemini quota immediately, and whole-page requests risked going over the model's context window or timing out.

## Decision

- Refuse pages whose body is over 250,000 characters, with the message "This page is too big."
- Users can enable "Allow big pages" in Settings to override the limit.

## Rationale

This stops a single page from using up all of a user's tokens, avoids long timeouts, and tells the user clearly what happened instead of failing silently. The override is for users who have their own paid plan.

## Alternatives Considered

- **Splitting pages into chunks:** not compatible with the whole-body approach (D-02) in the time available.
- **Main-content extraction:** future work.
- **Larger limits for "Pro" users:** discussed on 11 October, not implemented.

## Consequences

Some long pages cannot be simplified by default.

---

# Decision D-13: Show failures as short plain-language sentences

## Date

September–October 2026 (raised at the Week 9 meeting; PR #144)

## Context

Early versions printed raw error text. The free Gemini tier returned 503 errors at peak times, which made the error state common.

## Decision

- The backend returns stable HTTP status codes: 400, 422, 503, 504 and 500.
- The side panel maps these to one of five short sentences, for example "Cannot connect. Try later." and "Cannot make words easier. Try later.", shown with icons and colour (an orange warning, a green tick).
- Backend error details are never shown to the user.

## Rationale

This follows the aphasia-friendly guidance in the competitor analysis and expert feedback: short everyday language, and status shown through icons and colour.

## Alternatives Considered

Detailed technical error messages were rejected as confusing for the target users.

## Consequences

Debugging relies on the backend logs, which record only the exception type and message, never page HTML.

---

# Decision D-14: Prompt changes after stress testing — keep original language, add nothing new

## Date

October 2026 (actions from the 5 October stress test, scheduled for completion by 9 October)

## Context

Stress testing found two problems: a French news site was translated into English, and very short pages came back longer than the original because the model added explanations.

## Decision

Add rules to every level's prompt: keep the original language of the page, and do not add new information.

## Rationale

- Keeping the original language means the tool works for non-English speakers.
- Forbidding additions reduces hallucination and stops pages growing longer.

## Alternatives Considered

None recorded.

## Consequences

Later prompt versions were measured in the output-quality round (`tests/output-quality/`). That round used four English-language pages, so the original-language rule was not re-tested on a non-English page.

---

# Decision D-15: Token top-up as a frontend-only mock; drop the payment backend and database

## Date

11 October 2026 (Week 10 meeting); implemented 12–13 October

## Context

To address quota and cost, the team proposed letting users buy API tokens. The full design involved Stripe Checkout, webhooks, a user database and a balance check on every request. That would contradict D-03 (no database) and needed time the team did not have.

## Decision

Build the token balance, "Add" button, plan picker and checkout as a frontend-only mock in the Settings view, with no real payments and no backend data. See `docs/User AI Token Support Research Report/`.

## Rationale

The flow can be shown and evaluated for accessibility without adding a payment system or user database in the final two weeks. It also keeps the backend stateless.

## Alternatives Considered

- **Full Stripe integration with a database:** rejected because of the time it would take and its conflict with D-03.
- **Users supplying their own API key:** proposed in Checkpoint 1 but not implemented.

## Consequences

- The token balance has no effect on requests. This must be clearly labelled as a mock in the demo and in the README, so markers don't treat it as broken functionality.
- A real version would need accounts, which conflicts with the stateless privacy design.

---

# Decision D-16: Reject "hover to see original"

## Date

October 2026 (listed under rejected work in Checkpoint 2)

## Context

The competitor analysis suggested letting users hover over simplified text to see the original.

## Decision

Not implemented. Users switch the whole page with "Show original" instead.

## Rationale

Because the whole body is replaced (D-02), there is no mapping between the original and simplified text, so the feature could not be built accurately with the current system.

## Alternatives Considered

The whole-page "Show original" toggle (adopted).

## Consequences

Comparing the two versions is coarse-grained. This feature would become possible if a block-based design (the original SoW approach) is revisited.

---

# Decision D-17: Feature freeze ahead of final submission

## Date

First agreed on 21 September 2026 (Week 9: "wind down work on new features and focus on stability and evaluation"). Confirmed as a full freeze on 5 October (Week 10) and in the Checkpoint 2 final work plan (6 October).

## Context

With about two and a half weeks left, the team needed to finish evaluation and documentation and fix the issues those found.

## Decision

- No new features after Checkpoint 2.
- Remaining work is limited to:
  - stress-test actions (D-11, D-12, D-14)
  - changes from the evaluations
  - UI fixes from the Week 9 expert review
  - documentation
  - the final report

## Rationale

This reduces integration risk and protects time for evaluation and handover.

## Alternatives Considered

None recorded.

## Consequences

Main-content extraction, an automated output compliance check, dynamic-page detection and mobile support are recorded as future work.

The token top-up mock (D-15) was added after the freeze as a UI-only addition, agreed at the 11 October meeting. It has no backend logic.

---

# Decision D-18: Restructure team process — one team goal at a time; epic → feature → task board

## Date

7 September 2026 (Week 7)

## Context

By Week 7 the team had a working prototype and was ahead of schedule, but members were drifting into separate streams of work. The GitHub Projects board did not show clearly how individual tasks related to team goals.

## Decision

- Archive most of the old board items and reorganise the board into three levels:
  - **Epic:** the team's current goal.
  - **Feature:** a major piece of work involving several people.
  - **Task:** an individual's piece of work within a feature.
- Every task gets a start date, a target date, and links to PRs or commits as evidence.
- The team works towards one shared goal at a time, even when members work separately.
- From Week 9, every team meeting has a written agenda and stricter work requirements. There is a written weekly work plan ("3801 Plan"), and contribution reviews are due by 6pm Monday.

## Rationale

Cohesion and traceability mattered more than speed at that point. The team accepted slowing down temporarily, because the prototype was already working. This mitigates the team communication risk from the Statement of Work (R6).

## Alternatives Considered

Continuing with independent streams of work and a flat task list.

## Consequences

- There was a short slowdown in feature work during Weeks 7–8.
- Week 9 meetings were noticeably more productive.
- The board now provides the contribution evidence needed for reviews and the final handover.

---

# Decision D-19: Use student evaluations in place of delayed expert or target-user interviews

## Date

21 September 2026 (Week 9)

## Context

Interviewing people with aphasia was difficult from the start, because of ethical concerns and how rare the condition is (Week 5 review; SoW risk R4). Dr Worthy offered to arrange interviews with speech pathologists, but by Week 8 these had been delayed, which stalled feature decisions that needed supporting evidence.

## Decision

- Run think-aloud student evaluations of the side panel and the simplified pages: three to five per team member, using a shared protocol (PR #145). Results are recorded in `design/student-evaluation/` (for example, PR #148 and PR #146).
- Continue to use Dr Worthy's expert reviews and published aphasia guidelines for domain-specific judgements.
- Defer questions only target users can answer, such as whether Auto should be on by default and which icons are meaningful.

## Rationale

Students can't speak to the experience of aphasia, but they can test whether people understand the interface without instructions. The usability problems they found (unclear "Auto" and "Save pages" labels, the confusing slider) were real and fixable.

## Alternatives Considered

- **Waiting for the expert interviews:** too risky for the schedule.
- **Recruiting people with aphasia directly:** not feasible within the course's ethics constraints and timeframe.

## Consequences

- The evidence base is weaker for the brief's first success criterion: that the transformations actually ease language processing for people with aphasia. This must be stated as a limitation.
- Testing with users who have aphasia is listed as the main future work. At the 11 October meeting the team agreed to ask the tutor how to proceed if no patients could be sourced. No testing with people who have aphasia took place before submission.
