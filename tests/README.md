# Tests

This folder holds the tests of the Aphasia Helper.

User and expert evaluation are kept elsewhere: student sessions are in `evidence/user-testing/`, and expert reviews are in `design/expert-evaluation/`.

---

## Output quality testing

Folder: [`output-quality/`](output-quality/)
Owner: Ethan (Yiwen Pan)

### What it tests

The page the user reads is written by the AI model. The model gives a slightly different page on every run, so there is no single correct answer to check against. Instead, every output is **measured**:

| Check | How | Why |
|---|---|---|
| Reading grade | Flesch-Kincaid (`textstat`) | Each level has a target grade |
| Page content | Counts of headings, lists, links and images | Shows how the layout changes and what was removed |
| Key facts | Manual check against a fact list for each page | A page can score well just by deleting information |
| Accessibility | axe, an automated WCAG checker | An accessibility tool must not create new barriers |

Three prompt versions (v1, Michael's and v2) were run on the same four real pages (health, event, technical and government), at all three levels.

### Results

- Only **4 of 31** outputs reached their target reading grade. The Simple level never did, probably because names and dates must be kept exactly.
- The three levels came out in the right order in **8 of 9** cases.
- Every prompt version removed **all images** and most links. On Riverfire, 93 links became 2.
- Accessibility (37 pages): the current prompt has no critical problems and one serious problem (links shown by colour only). The output looks better than the original mainly because images and links were deleted, not fixed.
- In Week 11, Dr Worthy reviewed these results. He advised keeping one main image at the top, and marking links with colour **and** an icon instead of an underline. These are recorded as future work.

Full results:
- `output-quality/ethan-test-result/prompt-version-comparison.md`
- `output-quality/accessibility/audit-results.md`

### How to run

```bash
cd tests/output-quality
pip install -r requirements.txt
playwright install chromium

python3 measure_metrics.py            # reading grade and page counts, no API needed
python3 accessibility_audit.py run    # WCAG check, no API needed
```

Generating new outputs uses the Gemini API and needs `GEMINI_API_KEY`. Full details are in [`output-quality/README.md`](output-quality/README.md).

### Limitations

- **No testing with people with aphasia.** Reading grade measures word and sentence length, not whether a person with aphasia understands the page.
- **Mostly one run per page and level,** because the free API quota ran out. The layout can change a lot between runs.
- **The current prompt (v2) has 8 of 12 outputs.**
- **Automated accessibility checks cover only part of WCAG.** A full check needs a manual review.
