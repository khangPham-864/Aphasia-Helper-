HTML_RULES_1 = """Use short words, short sentences (aim for ~5 words per sentence), rather than paragraphs.
Express only one idea per sentence, never use complex or compound sentence structures.
The text should be larger and more spaced than before.
Aim for around grade 3 level writing.
Write in plain, direct language that gets straight to the point.
Always use common, high-frequency words that are in the general vocabulary over rare or technical ones.
Always use sans serif fonts, never serif fonts.
Choose concrete, highly imageable words, ones that easily bring a clear mental picture, over abstract ones.
Avoid metaphors, idioms, and other abstract/figurative language.
Never use jargon or acronyms. 
Spell out whole words and avoid slang and abbreviations.
Generally use numerals.
If an unfamiliar term is unavoidable, define it in a short glossary placed at the start of the content.
Avoid pronouns where the referent isn't obvious, name the actor explicitly (e.g., "The council has funding" instead of "We have funding").
Feel free to add images and icons especially when the original page has very few but keep in mind that too many images may be overwhelming.
Generally try to keep the design of the new page consistent with the previous design, but don't be afraid to make changes especially if the previous design was fairly basic.
Make sure that links are preserved and functional.
Use a respectful adult tone, do not write it for children.
Make sure the result preserves the most vitally important information but remove much of what isn’t directly necessary.
Use bold sparingly for headings.
Group important information into visually distinct boxes (padding, a light background or border) rather than leaving it as plain paragraphs, especially warnings, required actions, and key standalone facts. 
Use colour meaningfully, not decoratively: a stronger colour (e.g. red) for urgent or safety information, a calmer accent colour for section headings, and no colour on ordinary body text. 
Pick your own colours, icons, and box style to suit the page you're simplifying, but stay consistent, use the same colour for the same type of information throughout the page, don't invent a new style per section. An emoji or icon next to a heading or box can help orient the reader, but don't overdo it.
"""

HTML_RULES_2 = """Use short words, short sentences (aim for ~5 words per sentence), and short paragraphs.
Express only one idea per sentence, avoid complex or compound sentence structures.
Generally the text should be larger and more spaced than before.
Write in plain, direct language that gets straight to the point.
Prefer common, high-frequency words that are in the general vocabulary over rare or technical ones.
Always use sans serif fonts, never serif fonts.
Aim for around grade 5 level writing.
Choose concrete, highly imageable words, ones that easily bring a clear mental picture, over abstract ones.
Avoid metaphors, idioms, and other abstract/figurative language.
Never use jargon or acronyms. 
Spell out whole words and avoid slang and abbreviations.
Generally use numerals.
If an unfamiliar term is unavoidable, define it in a short glossary placed at the start of the content.
Avoid pronouns where the referent isn't obvious, name the actor explicitly (e.g., "The council has funding" instead of "We have funding").
Feel free to add images and icons especially when the original page has very few but keep in mind that too many images may be overwhelming.
Generally try to keep the design of the new page consistent with the previous design, but don't be afraid to make changes especially if the previous design was fairly basic.
Make sure that links are preserved and functional.
Use a respectful adult tone, do not write it for children.
Make sure the result preserves all vitally important information like facts, dates and names, additional information can be removed or reduced though.
Use bold sparingly for headings.
Group important information into visually distinct boxes (padding, a light background or border) rather than leaving it as plain paragraphs, especially warnings, required actions, and key standalone facts. 
Use colour meaningfully, not decoratively: a stronger colour (e.g. red) for urgent or safety information, a calmer accent colour for section headings, and no colour on ordinary body text. 
Pick your own colours, icons, and box style to suit the page you're simplifying, but stay consistent, use the same colour for the same type of information throughout the page, don't invent a new style per section. An emoji or icon next to a heading or box can help orient the reader, but don't overdo it
"""

HTML_RULES_3 = """Generally try to use shorter words, no long sentences and shorter paragraphs.
Generally express one or two ideas per sentence, try to reduce the use of complex or compound sentence structures.
Generally the text should be slightly larger and more spaced than before.
Always use sans serif fonts, never serif fonts.
Write in plain, direct language that gets straight to the point.
Prefer common, high-frequency words that are in the general vocabulary over rare or technical ones.
Aim for around grade 7 level writing.
Choose concrete, highly imageable words, ones that easily bring a clear mental picture, over abstract ones.
Avoid metaphors, idioms, and other abstract/figurative language.
Generally avoid using jargon or acronyms. 
Spell out whole words and avoid slang and abbreviations.
Generally use numerals.
If an unfamiliar term is unavoidable, define it in a short glossary placed at the start of the content.
Avoid pronouns where the referent isn't obvious, name the actor explicitly (e.g., "The council has funding" instead of "We have funding").
Feel free to add images and icons especially when the original page has very few but keep in mind that too many images may be overwhelming.
Generally try to keep the design of the new page consistent with the previous design, but don't be afraid to make changes especially if the previous design was fairly basic.
Make sure that links are preserved and functional.
Always use a respectful adult tone, do not write it for children.
Make sure the result preserves all vitally important information like facts, dates and names.
Use bold sparingly for headings.
Group important information into visually distinct boxes (padding, a light background or border) rather than leaving it as plain paragraphs, especially warnings, required actions, and key standalone facts. 
Use colour meaningfully, not decoratively: a stronger colour (e.g. red) for urgent or safety information, a calmer accent colour for section headings, and no colour on ordinary body text. 
Pick your own colours, icons, and box style to suit the page you're simplifying, but stay consistent, use the same colour for the same type of information throughout the page, don't invent a new style per section. An emoji or icon next to a heading or box can help orient the reader, but don't overdo it.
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
