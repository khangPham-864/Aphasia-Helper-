# Interview Findings for Aphasia HCI

## 1. Difficulties People with Aphasia Commonly Experience When Reading Web Content

### Difficulty Decoding Written Language

* The part of the brain that **decodes letters and words into meaning** may not work correctly.
* Written words and sentences can therefore be difficult to understand.

### Too Many Words

* Webpages often contain **too much text**.
* A large amount of text can make it difficult to:

  * understand the content;
  * determine **where to start reading**.

### Complex Sentences

* **Long and complex sentences** are difficult to process.
* University course profiles often contain particularly long sentences.
* Breaking these sentences into understandable concepts can be difficult.

### High Reading Level

* Some webpages use language with a **high reading level**.

* For example:

  > Progressively move from an understanding of a problem to evaluating a possible intervention.

* Although this language may be appropriate for university students generally, it can still be difficult for someone with aphasia to decode.

### Difficulty Understanding Information Relationships

It may be difficult to determine:

* whether one piece of content continues into another;
* whether two pieces of content are separate;
* which image belongs to which text;
* the correct order in which information should be read.

### Difficulty Finding Important Information

Searching through a complicated website requires substantial effort, especially when looking for:

* phone numbers;
* contact information;
* email addresses;
* opening hours;
* the nearest Australia Post office;
* help or support options.

### Difficulty Recognising and Reading Links

* Underlined hyperlinks may make letters more difficult to distinguish.
* The underline can create confusion about the actual letters or words being displayed.

---

## 2. Aspects of Current Web Content That Create the Greatest Barriers

### Dense Amounts of Information

* Webpages can contain **large amounts of information packed together**.
* Content may continue for a long distance down the page.
* This creates a high **information density**.

### Content Placed Too Close Together

* Different pieces of information may appear very close together.
* This can make the relationships between them unclear.

### Lack of Clear Visual Separation

Content presented inside cards or boxes makes it clear that:

* **this is one piece of information**;
* **this is a separate piece of information**.

Pages containing large amounts of text with little visual separation make these distinctions harder to recognise.

### Inconsistent Layout and Sequencing

The relationship between images and text may repeatedly change:

* image above the text;
* image to the left of the text;
* image to the right of the text.

This changing sequence makes the page less predictable and more difficult to understand.

### Unclear Information Relationships

For example:

* some information may be grouped inside a box;
* other information may not be grouped;
* the reading direction may be unclear;
* it may be difficult to determine whether content should be read horizontally, vertically, or separately.

### Long Sentences

* **Long sentences** increase the complexity of understanding a webpage.

### Difficult or Unusual Language

Important language-related barriers include:

* unusual words;
* abbreviations;
* high reading levels;
* unclear pronunciation.

**Understanding language and meaning is the hardest problem.**

### Embedded Links

* Links embedded inside paragraphs can be difficult to identify and process.
* Underlining may interfere with recognising individual letters.

### Important Information Hidden Inside the Website

Finding important information may require users to:

* search through the homepage;
* open another page;
* continue searching through the website;
* still struggle to find a phone number or help information.

### Accessibility Tools May Not Preserve All Content

**Safari Reader Mode** can simplify and rearrange a webpage, but it may:

* focus on only one section;
* remove some information from the original page;
* fail to present **all originally available information**.

---

## 3. Transformations That Could Make Information Easier to Process

### A. Simplify the Language

Useful language transformations include:

* using **simpler words**;
* writing **shorter sentences**;
* breaking complex information into **simpler concepts**;
* paraphrasing content in easier language;
* targeting approximately a **Year 5 reading level**.

**Language models** could support these transformations.

### B. Re-render the Webpage Using a Consistent Structure

Webpage content could be re-rendered using a predictable layout.

Instead of using:

* image above text in one section;
* image to the left of text in another;
* image to the right of text elsewhere;

the transformed page could consistently use:

* image on top;
* related text underneath.

The exact position is less important than maintaining a **consistent arrangement**.

### C. Separate Information into Clear Blocks or Cards

Information can be divided into visually distinguishable units.

Cards or boxes can communicate:

> This is one piece of information.

and:

> This is a separate piece of information.

### D. Make Information Relationships Explicit

The transformed interface should clearly show:

* what information belongs together;
* what information is separate;
* what follows what.

This supports **information and relationships** and **meaningful sequence**.

### E. Extract Important Information

Frequently needed information should be automatically extracted, including:

* phone numbers;
* contact details;
* email addresses;
* opening hours;
* help information.

This information could be collected into **one easy-to-find location**, removing the need to search through the entire website.

A major opportunity is to:

* examine the webpage;
* identify its key information;
* extract that information;
* present it using simple language.

### F. Extract Important Links

Useful links should be extracted instead of remaining scattered across paragraphs and pages.

The system could identify:

* important links on the current page;
* important links across the website.

These links could be presented together in a:

* sidebar;
* top section;
* bottom section;
* consistently positioned navigation area.

The exact location can vary, but users should always know **where to find important links**.

### G. Change How Hyperlinks Are Represented

Hyperlinks could be improved by:

* removing the underline;
* adding a meaningful link icon;
* avoiding reliance on underlining alone.

### H. Use Meaningful Icons Together with Words

Based on **dual coding theory**, combining text with meaningful icons can make information easier to recognise.

Examples include:

* phone icon + phone number;
* contact icon + contact details;
* location icon + address;
* clock icon + opening hours.

### I. Use the Same Icons Consistently

The same type of information should use the **same meaningful icon across websites**.

For example, a single concept should not be represented by:

* a calculator icon on one page;
* a dollar sign on another page;
* a different icon elsewhere.

Consistent icons make the meaning more predictable and recognisable.

### J. Improve Text Presentation

Useful visual improvements include:

* increased text spacing;
* strong contrast between text and background;
* adjustable text size;
* responsive text reflow on smaller screens.

Some of these **perception-related issues** can already be addressed through existing browser settings and plugins.

---

## 4. Existing Accessibility Approaches

### Web Content Accessibility Guidelines — WCAG

Relevant **WCAG** concepts include:

* information and relationships;
* meaningful sequence;
* contrast;
* text resizing;
* reflow;
* text spacing;
* language of the page;
* language of individual parts;
* unusual words;
* abbreviations;
* reading level;
* pronunciation.

However:

* many webpages are not structured according to these guidelines;
* standard accessibility guidance does not address every need of people with aphasia;
* aphasia-specific requirements are needed in addition to standard accessibility practices.

### Safari Reader Mode

#### What It Does

* Simplifies the webpage.
* Rearranges the content.

#### Limitations

* It may detect only part of the webpage.
* Information from the original page may disappear.
* It may not work effectively for people with aphasia.

### Browser Accessibility Settings and Plugins

Browser settings and plugins can address some perception-related issues, including:

* text spacing;
* text size;
* visual and perceptual adjustments.

However, they do not solve the major challenge of **understanding language and meaning**.

### Google Maps as an Unintended Workaround

People may use **Google Maps** to find contact information instead of navigating the organisation’s website.

For example, Google Maps may already extract:

* phone numbers;
* addresses;
* opening hours;
* other useful details.

However, this requires users to:

* leave the original website;
* open a different service;
* search for the information again.

This demonstrates the value of **automatically extracting important information** directly from the original website.

### Browser Extensions

A browser extension could:

* open a side panel;
* read information from the current webpage;
* modify parts of the webpage;
* provide a simpler version of selected content.

One possible interaction flow is:

1. The user encounters difficult content.
2. The user highlights the content.
3. The extension displays a simpler version in a side panel.

### Separate Webpage Transformation Tool

Another possible approach is:

1. The user enters a webpage URL.
2. The system retrieves the website content.
3. The content is re-rendered in an easier-to-understand format.

This provides an alternative to directly modifying the original webpage.

---

## 5. Relevant Design Principles and Research

### 1. Web Content Accessibility Guidelines

Particularly relevant **WCAG** areas include:

* **Information and Relationships**
* **Meaningful Sequence**
* **Contrast**
* **Resize Text**
* **Reflow**
* **Text Spacing**
* **Language of Page**
* **Language of Parts**
* **Unusual Words**
* **Abbreviations**
* **Reading Level**
* **Pronunciation**

### 2. Dual Coding Theory

**Dual coding theory** involves combining:

* words;
* meaningful icons.

This combination can help users recognise what information represents.

For example:

* **phone icon + phone number**;
* **location icon + address**;
* **clock icon + opening hours**.

### 3. Consistency

Consistency should apply across the interface.

#### Layout

For example:

* images always appear above their related text;
* image and text relationships follow a predictable arrangement.

#### Placement of Important Information

For example:

* key links always appear in a sidebar;
* key information always appears at the top;
* contact details always appear at the bottom.

The exact location matters less than keeping it **consistent**.

#### Icons

The same concept should always use the same meaningful icon.

This includes:

* contact information;
* phone numbers;
* addresses;
* opening hours.

### 4. Clear Information Relationships

The interface should make it visually clear:

* what information belongs together;
* where one piece of information ends;
* where another piece begins.

Cards and boxes can help make these relationships clear.

### 5. Meaningful Sequence

Content should be ordered in a way that is:

* understandable;
* predictable;
* consistent.

Repeatedly changing the relationship between images and text should be avoided.

### 6. Reading Level

Content should be simplified toward approximately a **Year 5 reading level** to make it easier for people with aphasia to decode.

### 7. Preserve Access to Important Information

Simplifying a webpage should not cause important content to disappear.

The transformation should:

* preserve all important information;
* simplify how the information is presented;
* avoid capturing only one part of the original webpage.

---

## Core Findings for Project 15

1. **Language and meaning are the hardest problems.**

   * Too many words.
   * Complex words.
   * Long sentences.
   * High reading levels.

2. **Language should be simplified.**

   * Use shorter sentences.
   * Use simpler words and concepts.
   * Target approximately a **Year 5 reading level**.
   * Use language models to support transformation.

3. **Webpage structure should be consistent.**

   * Use clear information blocks.
   * Show clear relationships.
   * Maintain a meaningful sequence.
   * Use consistent image and text arrangements.

4. **Key information should be extracted instead of requiring users to search for it.**

   * Contact information.
   * Phone numbers.
   * Email addresses.
   * Opening hours.
   * Help information.
   * Important links.

5. **Meaningful icons should be used consistently alongside words.**

   * Apply **dual coding theory**.
   * Use the same icon for the same type of information across websites.

6. **Existing tools address some perceptual problems but not the meaning problem.**

   * Reader Mode can simplify the layout but may remove content.
   * Browser tools can support visual and perceptual accessibility.
   * Understanding language remains the larger unsolved problem.

7. **A browser extension is one possible implementation.**

   * Open a side panel.
   * Read webpage content.
   * Transform the page or selected content.
   * Allow difficult text to be highlighted and simplified.

8. **An entire webpage could also be re-rendered from its URL.**

   * Retrieve the website content.
   * Preserve important information.
   * Represent the content in an easier-to-understand format.
