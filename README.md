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

Start the composed gateway before testing Simplify. There is no DemoProgram hop.

### 1. Start backend + nginx gateway

**Public entry on port 8080** (`POST /simplify`):

```bash
docker compose up --build
```

Default `LLM_PROVIDER` is `mock`. Host port `8000` is not published.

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
5. The page body HTML is replaced with the simplified HTML

With `LLM_PROVIDER=mock` (default), the returned HTML equals the input `document.body.innerHTML`. That is the dummy provider, not nginx being a mock.

### 4. If nothing happens

| Symptom | Likely cause |
| --- | --- |
| Popup says simplify failed | Gateway not on 8080, or the page was not refreshed after loading the extension |
| Popup opens but Simplify fails on some pages | Restricted pages (`edge://`, Chrome Web Store, etc.) — auspost.com.au should be fine |
| Works but the page looks unchanged | Mock LLM echoes the input HTML — expected until you switch `LLM_PROVIDER=gemini` |

### 5. Quick mental picture

```text
Click extension icon  →  small popup (Simplify)
Click Simplify        →  content.js reads document.body.innerHTML
                          →  background.js POST localhost:8080/simplify
                          →  nginx → FastAPI
                          →  content.js replaces document.body.innerHTML
```

Pin the extension, refresh AusPost, open the popup, click **Simplify**, then look at the **page**, not only the tiny popup.
