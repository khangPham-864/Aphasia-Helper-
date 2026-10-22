# AI Use Declaration — Aphasia Helper (Project 15, Team 04)

This declaration covers every use of generative AI in the Aphasia Helper project: AI built into the product, and AI used to help produce code, documents, diagrams and tests. It follows the UQ Library guidance on [acknowledging and referencing generative AI](https://guides.library.uq.edu.au/referencing/acknowledging-and-referencing-ai).

All AI output used in this project was reviewed, edited and tested by team members. Each member can explain the work submitted under their name, including any part produced with AI help.

Prompt logs for AI-assisted work are stored in [`evidence/ai-prompt-logs/`](evidence/ai-prompt-logs/).

---

## 1. Generative AI inside the product

Simplifying web pages is the product's core function, and it is done by a large language model.

| Tool | Provider | How the product uses it | Where in the code |
|---|---|---|---|
| Gemini API (default model `gemini-3.5-flash`) | Google | Rewrites the page HTML into aphasia-friendly HTML at the chosen level. The default provider. | `src/backend/llm/gemini.py` |
| OpenAI API (default model `gpt-4o-mini`) | OpenAI | The same task, used when the user picks ChatGPT in Settings. | `src/backend/llm/openai.py` |

The prompts that control the model are original team work, written and refined through testing (`src/backend/prompts.py`, decision D-07). Page content is sent to the selected provider for each simplification. The backend stores no page content, prompts or responses, and nginx access logging is off. On the free Gemini tier, Google may use submitted content to improve its models. A real deployment should use a paid tier that excludes training use. This limitation is recorded in decision D-05 and risk R-03.

---

## 2. Generative AI used in testing

| Tool | Used by | How it was used |
|---|---|---|
| Google Gemini and ChatGPT | Zixuan, Chengming, Ethan, Michael | The tiered prompts were run through the models to produce the simplified pages measured in Level-of-Simplification (LOS) and output-quality testing (`tests/output-quality/`, `tests/archive/`). These outputs are the test subjects; the metrics, fact checks and analysis were done by the team. |

---

## 3. Generative AI used to help produce project work

### Team documents

| Tool | Work | How it was used |
|---|---|---|
| Google Gemini | Statement of Work | Brainstorming, formatting and structuring the first drafts of the problem space definitions and risk matrices. |
| ChatGPT (OpenAI) | Statement of Work | Helping create the system diagram from the project breakdown. |

### By team member

| Member | Tool(s) | What it was used for                                                                                                                                                                                     | Prompt log |
|---|---|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---|
| Michael Bull | Claude (Anthropic, claude.ai) | Reviewing the codebase against the final task sheet. Writing `.env.example`. Drafting this declaration and the README architecture section. | `evidence/ai-prompt-logs/michael/` |
| Le Nguyen Khang Pham | _To be completed by Khang_ |                                                                                                                                                                                                          | |
| Zixuan Cheng | _To be completed by Zixuan_ |                                                                                                                                                                                                          | |
| Chengming Zhang | _To be completed by Chengming_ |                                                                                                                                                                                                          | |
| Yiwen Pan (Ethan) | _To be completed by Ethan_ |                                                                                                                                                                                                          | |

Each member should list every tool they used for code, tests, documents or diagrams (for example ChatGPT, Gemini, Claude, GitHub Copilot or Cursor), what it produced, and how they checked it. Members who did not use AI should write "None".

---

## 4. How AI output was checked

- Code produced with AI help was reviewed in pull requests before merging, as the Team Charter requires (section 1.7), and is covered by the automated tests in `tests/`.
- AI-drafted documents were checked against the team's own sources (checkpoint reports, meeting notes, test results and git history) and corrected where they did not match.
- Facts and figures in the reports come from the team's own testing and research, not from AI output.
