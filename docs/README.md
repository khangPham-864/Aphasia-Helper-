# Documentation

Use this folder for project process documentation.

This folder should help teaching staff understand how the team worked, what decisions were made, what risks were managed, and how the project changed over time.

## Structure

```text
docs/
├── meeting-notes/
├── decisions/
└── risks/
```

## Meeting Notes Summary

### Source Documents

- [Interview Findings](./docs/meeting-notes/interviewFinding.md)
- [Interview Transcript](./docs/meeting-notes/interviewTranscript.md)

### Overview

The interview with **Dr Peter Worthy** explored the web accessibility challenges experienced by people with aphasia. The main challenge is understanding **language and meaning**, particularly when webpages contain too many words, complex sentences, unusual terminology, or unclear relationships between pieces of content.

### Key Findings

- Simplify content using **shorter sentences** and **common words**, targeting approximately a **Year 5 reading level**.
- Organise related information into clearly separated **cards or blocks**.
- Maintain consistent layouts, reading sequences, and image–text relationships.
- Extract contact details, opening hours, help information, and important links into an easy-to-find location.
- Combine words with **meaningful and consistent icons**.
- Avoid relying only on underlining to identify hyperlinks.
- Preserve all important information when simplifying or restructuring a webpage.
- Existing browser accessibility tools can improve visual presentation but do not adequately address **language comprehension**.

### Proposed Solutions

Two potential implementations were identified:

1. **Browser extension**
  - Simplify selected content in a side panel.
  - Transform parts of the current webpage.
  - Potentially re-render the entire page using a more accessible structure.
2. **Separate webpage transformation tool**
  - Retrieve webpage content from a URL.
  - Simplify the language.
  - Re-render the content using a consistent and accessible structure.

