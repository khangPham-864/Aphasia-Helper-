# Interview Transcript with Dr Peter Worthy

**Topic:** Web accessibility for people with aphasia
**Interviewee:** Dr Peter Worthy

---

**Interviewer:** Can you tell us about the difficulties that people with aphasia commonly experience when reading content on webpages?

**Dr Peter Worthy:** Yeah, sure. The main issue is that the part of the brain that decodes letters and words into understanding is not working correctly.

In web content, this generally means that the way people write content for the web is sometimes too complex, and there are too many words for people to understand.

When they look at a webpage, there can be so many words that they do not even know where to start on the page.

Webpages can also be very complex visually. For example, if we open the UQ website, some pages contain a lot of information. Sometimes the information is positioned very close together, which makes it difficult to understand how different pieces of content relate to each other.

For example, does this piece of information continue into the next one, or are they completely separate?

We may be able to see those relationships, but when someone’s brain is trying to decode everything, it becomes difficult to understand all the content on the page.

A course profile is another example. There are a lot of words, and they are positioned relatively close together. It becomes difficult for people to turn the content into something that makes sense and that they can decode and understand.

Some of the sentences are also very complex. There may be one very long sentence followed by an even longer one. Breaking those sentences down into simple concepts becomes difficult.

The density of the information is another issue. The content can continue for a long distance down the page, which makes it harder to process.

There are some tools that already help with this type of problem. Safari, for example, has something called **Reader Mode**.

Reader Mode simplifies the page and rearranges the content. However, the problem is that it may only detect certain parts of the page.

When Reader Mode is turned off, we can see all the information available on the original page. When it is turned on, it may focus on only one part of the page, causing other information to disappear.

Therefore, accessibility tools exist, but they do not work particularly well for someone living with aphasia.

The biggest issue is that the content is too complex. It needs to be broken down into much simpler words and shorter sentences so that it is easier to perceive and understand.

Does that make sense?

**Interviewer:** Yeah.

---

**Interviewer:** What kind of webpage design or structure would be easier for people with aphasia to read?

**Dr Peter Worthy:** Let me bring up a paper that we wrote relatively recently. It is still waiting to be published. The paper breaks down many of the issues experienced by people with aphasia.

We can look at the **Web Content Accessibility Guidelines**, but one problem is that many webpages are not structured in the way they should be.

In addition to standard accessibility requirements, we examined what people living with aphasia specifically need.

One important requirement is making sure that the **information and relationships** on a page are very clear.

For example, putting content into separate cards makes it clear that this is one piece of information and that this is a different piece of information.

Not every website does that well. A course profile is a good example because it contains a large amount of text, making it difficult to identify the separate pieces of information.

The next important requirement is **meaningful sequence**.

On one part of a page, we may see a clear sequence between pieces of content. Further down the page, the layout may change into a different format.

For example:

* one section may have a picture above the text;
* another section may have a picture to the left of the text;
* another section may have a picture to the right of the text.

The sequence keeps changing across the page.

Re-rendering the page so that its structure is consistent would make it easier for someone to understand.

The relationships between information are also important. When related information is placed inside a box, we know that it belongs together. When no box or boundary is present, it can become unclear whether the content should be read horizontally or vertically.

Organisation is therefore important. The structure should remain consistent from the top of the page to the bottom.

Breaking the content down is also important.

For example, if a heading and its related text are placed inside a visible box, we can clearly see that they are connected. If there is no division between different sections, it becomes difficult to understand what is happening.

A link may also appear by itself, and some people living with aphasia may not necessarily notice it. The page therefore needs to be cleaned up and organised clearly.

Some relevant standard web requirements include:

* providing good contrast between the text and background;
* allowing users to increase the text size;
* supporting reflow;
* improving text spacing.

**Reflow** refers to what happens when the page is displayed on a smaller screen. The content should reflow in a way that remains understandable.

However, the organisation of the content on a smaller screen may be different from its organisation on the original page. This can create inconsistency when users move between the two layouts.

Text spacing can also help. Some text-spacing problems can be adjusted through browser settings, although these settings do not always work particularly well.

The most important issues relate to the **language of the page** and the **language of individual parts**.

This includes:

* unusual words;
* abbreviations;
* reading level;
* pronunciation.

Understanding the language and meaning is the hardest part.

For example, a university course profile may include a sentence such as:

> Progressively move from an understanding of a problem to evaluating a possible intervention.

The reading level of that sentence is very high because it is written for university students.

However, if someone with aphasia is trying to read it, the language may need to be simplified to approximately a **Year 5 reading level**.

That is probably where the biggest opportunity exists.

There are two main areas to consider.

First, a webpage could be re-rendered so that it is consistently formatted.

In HTML, the content will be organised into blocks. The system should be able to recognise those blocks and display them consistently.

For example, every content block could use:

* an image on top;
* the related words underneath.

Alternatively, the image could always appear on one side and the text on the other side.

The exact arrangement is less important than ensuring that it is consistent.

Second, the words could be simplified. This is where language models could be helpful. A language model could paraphrase complex content into much simpler language at a more appropriate reading level.

If the page does not already follow the selected arrangement, it could be re-rendered so that it does.

Does that make sense?

**Interviewer:** Yes.

---

**Interviewer:** Previously, we talked about links. If a webpage contains links, how should we organise them?

**Dr Peter Worthy:** Links can be complex because the underline beneath a link can make it difficult for people to distinguish the letters.

They may become confused about what the letters are because the underline causes a problem.

One possible transformation would be to remove the underline from links and add an icon that clearly indicates that the text is a link.

That would make links easier to recognise, especially when users know what to expect.

Sometimes it is also useful to extract important links and place them somewhere easier to see.

For example, some pages contain a large number of links. People may want certain information to be much more visible.

A common need is finding:

* contact information;
* phone numbers;
* help options.

This information could be extracted and placed somewhere easy to find so that users can quickly answer questions such as:

* How do I get help?
* How do I contact someone?

This is a consistent need.

Australia Post is a good example. People may be looking for their nearest post office or for a way to contact someone.

However, they may need to search repeatedly before finding that information.

They may open the **Contact Us** page and still struggle to find the phone number because it is not clearly visible.

It takes substantial effort to search through all the information and find what they need.

If someone visits a website such as Australia Post or tries to book a medical appointment, the system could search through the website and extract:

* phone numbers;
* contact details;
* email addresses;
* opening hours;
* other important information.

All of that information could then be presented in one central location.

Many people currently use Google Maps when they want to find contact information for an organisation such as Australia Post because Google Maps already extracts that information.

However, this is frustrating because users have to leave the original website and visit a completely different website to find the information.

The biggest opportunity is to search through a webpage, extract its key information, and present that information using simple language.

---

**Interviewer:** Many UQ webpages contain paragraphs with links embedded inside them. For most people, it is convenient to read the paragraph, select the link, and navigate to the information they need. However, this may be challenging for people with aphasia.

Where should those links be placed?

**Dr Peter Worthy:** It would be helpful to identify the key links on the current page or the key links across the entire website.

For example, if someone is using the Australia Post website to find information about posting something, the website could have a sidebar that searches through the entire site and identifies the key links and information.

The Australia Post website already tries to make information accessible by placing options such as the following at the top:

* track a delivery;
* postage costs;
* locations;
* opening hours.

However, it may be easier if this information is removed from the main page content and presented separately in a sidebar.

The key things that people are trying to find could be identified and placed on the side so that users can access them easily instead of searching through everything on the page.

Does that make sense?

**Interviewer:** What about placing the links at the top or bottom instead of placing them on the side?

**Dr Peter Worthy:** They could be placed anywhere, as long as the placement is consistent.

People should know where they can go to find that information.

If they move from the Australia Post website to another website, such as a bank website, the information should appear in the same location and be clearly visible.

Icons can also be very helpful for people with aphasia.

There is a concept called **dual coding theory**. Under dual coding theory, seeing words together with a meaningful icon can help someone recognise the purpose of the information.

For example, if contact details, phone numbers, addresses, and opening hours are displayed at the top or on the side, using a consistent icon for each type of information would make the content easier to understand.

The problem with current websites is that the same concept may use different icons.

For example:

* one page may use a calculator icon;
* another page may use a dollar symbol;
* another page may use a completely different icon.

The same type of information should use a **consistent and meaningful icon** across different websites.

Does that make sense?

**Interviewer:** Yes. Thank you so much for your time.

**Dr Peter Worthy:** That’s okay. No worries.

---

**Dr Peter Worthy:** There is some additional information in the paper. We examined the **Web Content Accessibility Guidelines** and identified the areas that create the biggest issues.

Perception is one issue, but many perception-related problems can already be addressed using browser plugins.

The hardest problems are those related to understanding meaning.

The most important improvements include:

* using simpler language;
* providing consistent organisation;
* adding an icon next to an embedded link;
* avoiding reliance on underlining alone.

There is currently no complete solution for those problems.

There are a couple of possible ways to implement this type of system.

One option is to build a **browser extension** that displays information in a side panel.

Browser extensions can read information from the current webpage. They can also actively change aspects of the page, such as its colours.

A browser extension could take difficult content and provide a simpler version.

For example, a user could identify a section that is difficult to understand, highlight it, and view a simplified version in the side panel.

Another option is to build a separate tool where the user enters a web address.

The tool could retrieve the entire content of the website and represent it again in a format that is easier to understand.

These are two possible ways that the system could work.

Is that okay?

**Interviewer:** Yeah, cool. Thank you so much for your time.

**Dr Peter Worthy:** That’s all right. No worries. I hope that was helpful.

**Interviewer:** Yeah.
