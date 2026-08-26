# DECO3801 / DECO7381 Team Project Repository

This repository is the working space for your DECO3801 / DECO7381 team project.

Your team should use this repository to store your prototype code, design artefacts, documentation, project evidence, testing materials, deployment notes, and other relevant project work.

This repository is also part of your project evidence. Teaching staff will use it to review team progress, project quality, decision-making, and individual contributions throughout the semester.

Teams must keep the major folders for specification, design, documentation, evidence, source code, testing, and deployment. Teams may adapt the internal source-code structure to suit their project architecture.

---

## Repository Structure

```text
project/
├── deployment/
│   └── README.md
├── design/
│   └── README.md
├── docs/
│   ├── meeting-notes/
│   ├── decisions/
│   └── risks/
├── evidence/
│   ├── weekly-contribution/
│   ├── user-testing/
│   └── screenshots/
├── spec/
│   ├── requirements.md
│   ├── statement-of-work.md
│   └── user-stories.md
├── src/
│   ├── frontend/
│   ├── backend/
│   └── database/
│       ├── schema/
│       ├── migrations/
│       └── seed-data/
└── tests/
    ├── frontend/
    ├── backend/
    └── integration/
```

---

## Getting Started

This repository has already been created for your team, with all team members and teaching staff added.

Use this repository for all of your team's project work. Update this `README.md` to match your project, and start using issues, branches, commits, pull requests, and GitHub Projects from the beginning of the semester.

Your repository is part of your project evidence. It should show regular progress, not only final submission files.

---

## How to run the extension and check results

Keep **both** of these running before testing Simplify.

### 1. Start backend + DemoProgram

**Backend gateway on port 8080:**

```bash
docker compose up --build
```

**DemoProgram on port 8765** (from the repo root):

```bash
python src/frontend/DemoProgram.py
```

Should see: `Frontend API client on http://localhost:8765/transform`

If DemoProgram is not running, Simplify will show **“DemoProgram could not transform”**.

If either process was stopped or aborted earlier, restart both before testing:

```bash
docker compose up --build
python src/frontend/DemoProgram.py
```

### 2. Load the extension

The extension is Manifest V3 and works the same in Edge or Chrome:

1. Open `edge://extensions` (or `chrome://extensions`)
2. Turn on **Developer mode**
3. Click **Load unpacked**
4. Select folder:
   `d:\KHANG\UQ\SEM 2- 2026\Studio\sourcecode\src\frontend\ChromeExtension`
5. Pin **Aphasia Helper!** so the icon is easy to click

### 3. Test on Australia Post

1. Open https://auspost.com.au
2. **Refresh the page once** after loading the extension (so `content.js` injects)
3. Click the extension icon → popup appears
4. Click **Simplify**
5. Look at the page (top-right): you should get a white panel with headlines + icon + bullet text

With `LLM_PROVIDER=mock` (default), expect:

- **Headline:** Integration Test
- **Icon:** `[INFO]`
- **Bullet text:** the extracted page text

That is correct for mock mode. Live OpenAI icons like `[TIME]` only appear when the backend is on `openai`.

### 4. If nothing happens

| Symptom | Likely cause |
| --- | --- |
| Popup says DemoProgram could not transform | DemoProgram not running, or gateway not on 8080 |
| Same error, or no panel | Page not refreshed after loading extension; content script never injected |
| Popup opens but Simplify fails on some pages | Restricted pages (`edge://`, Chrome Web Store, etc.) — auspost.com.au should be fine |
| Works but looks “dumb” / all Integration Test | Mock LLM — expected until you switch provider |

### 5. Quick mental picture

```text
Click extension icon  →  small popup (Simplify)
Click Simplify        →  extract text from auspost.com.au
                          →  POST localhost:8765 (DemoProgram)
                          →  POST localhost:8080 (gateway)
                          →  aphasia panel drawn on the webpage
```

Pin the extension, refresh AusPost, open the popup, click **Simplify**, then look at the **page overlay**, not only the tiny popup.
