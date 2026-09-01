---

## `design/README.md`

```markdown
# Design

Use this folder for design artefacts and design rationale.

This folder should show how the team understood users, explored possible solutions, made design decisions, and improved the prototype over time.

## What to Include

- sketches
- wireframes
- mockups
- user flows
- interface designs
- interaction designs
- design iteration notes
- design rationale
- links to external design tools such as Figma, Miro, Canva, or similar platforms

## Design Evidence

This folder should not only contain final polished designs. It should also show how the design changed over time and why changes were made.

Useful evidence may include:

- early sketches
- alternative design options
- feedback from users, mentors, or stakeholders
- before-and-after design changes
- explanations of major design decisions

## External Design Tools

If design work is stored outside GitHub, include clear links here.

For each external link, briefly explain:

- what the link contains
- who contributed to it
- how it relates to the project
- whether it is an early draft, current design, or final version
```



## Meeting Notes Summary



### Source Documents

- [Interview Findings](./design/interviewFinding.md)
- [Interview Transcript](./design/interviewTranscript.md)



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

