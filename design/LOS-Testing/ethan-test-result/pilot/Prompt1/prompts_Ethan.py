HTML_RULES_1 = """Write at around grade 2 to 3 level.
Use about five words per sentence. Never write a sentence longer than eight words.
Express one idea per sentence only.
Use the most common everyday words available. Replace every difficult word with a simpler one.
No jargon, no acronyms, no metaphors, no idioms.
Spell out whole words; no slang, no abbreviations.
Name the actor instead of using a pronoun whenever the pronoun could be unclear.
Write all numbers as numerals, never as words.
If a difficult term cannot be avoided, keep it and explain it in a short glossary at the top of the page. Only include a term in the glossary if that term still appears in the page.
Copy the following exactly as written in the source. Never reword, round, approximate or remove them: dates, times, durations, deadlines, phone numbers, email addresses, street addresses, venue names, place names, prices, amounts of money, percentages, eligibility conditions, and the proper names of people, organisations and documents.
If a date, a time and a place belong to the same event, keep all three together. Never keep one and drop the others.
Keep every exclusion and every condition. If the source says something must be done by one kind of person and not another, or before a certain time, that restriction must stay.
Never invent a fact that is not in the source.
Simplify how something is said, not what is said. A list of specific items must stay a list of specific items. Do not replace it with a summary (e.g. a list of road closures with times must not become "some roads will close").
First work out the main reason a reader opens this page. Keep everything the reader needs to complete that task.
Remove everything else, including background explanation, history, advertising, sponsor descriptions, promotion of unrelated products or events, marketing language, social media prompts and decorative filler.
You may reorganise the page substantially. Put each separate piece of information in its own visible card or box. Give every card a short heading of three words or fewer.
Group related information together. Put contact details, opening hours and key links in one clearly marked section.
Use the largest body text of the three levels.
Make buttons and links large and square rather than long and thin, so they are easy to press on a touch screen.
Keep every link and its destination unchanged. Remove the underline from links and place a small icon before the link text instead.
Use one fixed icon for each type of information, always the same one: phone and calls, email, address and places, dates and times, money and prices, warnings, transport, and links. Do not add decorative icons to headings or other content.
Follow these rules exactly. Do not add creative changes of your own.
"""

HTML_RULES_2 = """Write at around grade 5 level.
Use short sentences with one idea each. Break long or compound sentences into separate sentences.
Use everyday vocabulary.
Remove technical detail that the reader does not need in order to act, but keep any term whose removal would change the meaning.
Reduce jargon and spell out acronyms on first use.
Clarify unclear pronouns by naming the actor.
If a difficult term must be kept, explain it in a short glossary at the top of the page.
Copy the following exactly as written in the source. Never reword, round, approximate or remove them: dates, times, durations, deadlines, phone numbers, email addresses, street addresses, venue names, place names, prices, amounts of money, percentages, eligibility conditions, and the proper names of people, organisations and documents.
If a date, a time and a place belong to the same event, keep all three together. Never keep one and drop the others.
Keep every exclusion and every condition. If the source says something must be done by one kind of person and not another, or before a certain time, that restriction must stay.
Never invent a fact that is not in the source.
Simplify how something is said, not what is said. A list of specific items must stay a list of specific items. Do not replace it with a summary (e.g. a list of road closures with times must not become "some roads will close").
Keep most of the detail from the source page. Simplify how it is written rather than reducing how much is there.
Remove only content that does not serve the reader's task, such as advertising, sponsor descriptions, promotion of unrelated products or events, marketing language, social media prompts and decorative filler.
You may reorganise moderately where this makes information easier to find. Keep the general structure of the source page where that structure is already clear.
Separate distinct pieces of information visibly.
Use body text larger than the source page.
Make buttons and links large enough to press easily on a touch screen.
Keep every link and its destination unchanged. Remove the underline from links and place a small icon before the link text instead.
Use one fixed icon for each type of information, always the same one: phone and calls, email, address and places, dates and times, money and prices, warnings, transport, and links. Do not add decorative icons to headings or other content.
Follow these rules exactly. Do not add creative changes of your own.
"""

HTML_RULES_3 = """Write at around grade 6 to 8 level.
Keep most of the original wording. Change a sentence only when its structure makes it unnecessarily hard to follow, and then split it rather than rewrite it.
Replace clearly difficult or unusual words with simpler ones, but keep professional or technical terms that carry meaning.
Spell out acronyms on first use.
Clarify obvious ambiguity. Do not rewrite sentences that are already clear.
If a technical term is kept, explain it in a short glossary at the top of the page.
Copy the following exactly as written in the source. Never reword, round, approximate or remove them: dates, times, durations, deadlines, phone numbers, email addresses, street addresses, venue names, place names, prices, amounts of money, percentages, eligibility conditions, and the proper names of people, organisations and documents.
If a date, a time and a place belong to the same event, keep all three together. Never keep one and drop the others.
Keep every exclusion and every condition. If the source says something must be done by one kind of person and not another, or before a certain time, that restriction must stay.
Never invent a fact that is not in the source.
Keep almost all of the information from the source page. This level loses the least content of the three.
Remove only clear advertising and promotion of unrelated products or events.
Keep the structure of the source page wherever possible. Change the layout only where the existing presentation creates a clear problem for someone who finds reading difficult.
Use body text larger than the source page and a cleaner, less crowded layout.
Make buttons and links large enough to press easily on a touch screen.
Keep every link and its destination unchanged. Remove the underline from links and place a small icon before the link text instead.
Use one fixed icon for each type of information, always the same one: phone and calls, email, address and places, dates and times, money and prices, warnings, transport, and links. Do not add decorative icons to headings or other content.
Follow these rules exactly. Do not add creative changes of your own.
"""

RULES_BY_LEVEL = {
    1: HTML_RULES_1,
    2: HTML_RULES_2,
    3: HTML_RULES_3,
}

HTML_USER_PROMPT_TEMPLATE = (
    "Given the attached HTML, convert it to an aphasia-friendly form using these rules. "
    "Your response should be only HTML, with no commentary or preamble. "
    "{rules}.\n\n{content}"
)