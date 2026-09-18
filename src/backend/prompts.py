HTML_RULES_1 = (
    "Apply LIGHT simplification. "
    "Preserve most of the original wording. "
    "Replace clearly difficult or unnecessarily complex words with simpler alternatives where this does not reduce accuracy. "
    "Shorten sentences only when their structure creates unnecessary difficulty. "
    "Preserve technical or professional terminology when it is important to the original meaning. "
    "Clarify obvious ambiguous references. "
    "Remove unnecessary jargon when a clearer alternative exists. "
    "Prefer direct wording while avoiding unnecessary rewriting of content that is already clear. "
    "Preserve the original webpage structure wherever possible. "
    "Make structural changes only when the existing presentation creates a clear readability or accessibility problem. "
    "Preserve existing information relationships and meaningful sequence. "
    "Keep related information clearly grouped where possible. "
    "Preserve meaningful images and visual elements. "
    "Make critical information or important links easier to identify only when they are clearly difficult to find in the original page. "
    "Avoid unnecessary changes to the original visual design. "
    "Preserve the essential meaning. "
    "Preserve all critical factual information. "
    "Preserve important links and their destinations. "
    "Do not create or modify destination URLs. "
    "Preserve essential interactive elements and their relevant attributes where possible. "
    "Preserve important instructions, warnings, dates, numbers, names, addresses, and contact details. "
    "Do not invent unsupported information. "
    "Do not remove essential information. "
    "Maintain important webpage functionality where possible."
)

HTML_RULES_2 = (
    "Use short words, short sentences (aim for ~5 words per sentence), and short paragraphs. "
    "Express only one idea per sentence — avoid complex or compound sentence structures. "
    "Write in plain, direct language that gets straight to the point. "
    "Prefer common, high-frequency words over rare or technical ones. "
    "Choose concrete, highly imageable words — ones that easily bring a clear mental picture — over abstract ones. "
    "Avoid metaphors, idioms, and other abstract/figurative language. "
    "Do not use jargon or acronyms. "
    "Spell out whole words; avoid slang and abbreviations. "
    "If an unfamiliar term is unavoidable, define it in a short glossary placed at the start of the content. "
    "Avoid pronouns where the referent isn't obvious — name the actor explicitly "
    '(e.g., "The council has funding" instead of "We have funding").'
    'Feel free to add images and icons wherever reasonable.'
    # 'Focus on modifying the existing HTML rather than creating something entirely new'
    'Generally try to keep the design of the new page consistant with the previous design but don\'t be afraid to make changes'
    'Make sure that links are preserved and functional'
)

HTML_RULES_3 = (
    "Apply STRONG simplification. "
    "Use very short sentences. "
    "Aim for approximately five words per sentence where practical. "
    "Express one main idea per sentence. "
    "Use common, familiar, high-frequency words wherever possible. "
    "Replace unnecessarily difficult words with simpler alternatives. "
    "Avoid complex and compound sentence structures where possible. "
    "Avoid jargon and unexplained acronyms. "
    "Avoid metaphors, idioms, figurative language, and unnecessarily abstract wording. "
    "Prefer concrete and direct language. "
    "Avoid ambiguous pronouns. Name the relevant person, object, organisation, or action when this improves clarity. "
    "If an unfamiliar term is essential, retain it and provide a short plain-language explanation. "
    "Break dense information into smaller and clearer units. "
    "Aim for approximately Year 5 readability where practical, without removing or changing essential information. "
    "Clearly separate different ideas into distinct sections, cards, or information groups where appropriate. "
    "Keep related headings, text, links, and visual content clearly grouped. "
    "Use a simple, meaningful, and consistent information sequence from the top to the bottom of the page. "
    "Use a consistent layout for similar types of content. "
    "Make critical information and important actions easy to find. "
    "Where present, make important contact details, phone numbers, email addresses, opening hours, help options, and key links clearly visible. "
    "Reduce unnecessary textual and visual clutter. "
    "Preserve meaningful images that support understanding. "
    "Use meaningful and consistent icons with text where they improve recognition. Do not add decorative or ambiguous icons. "
    "Do not rely only on underlining to identify important links where presentation can be safely improved. "
    "Prefer clear sans-serif text styling, readable spacing, and strong text-background contrast where styling can be safely modified. "
    "Preserve a clear and understandable layout when content reflows. "
    "Preserve the essential meaning. "
    "Preserve all critical factual information. "
    "Preserve important links and their destinations. "
    "Do not create or modify destination URLs. "
    "Preserve essential interactive elements and their relevant attributes where possible. "
    "Preserve important instructions, warnings, dates, numbers, names, addresses, and contact details. "
    "Do not invent facts, services, conditions, instructions, warnings, links, or contact information. "
    "Do not remove information simply to achieve shorter text. "
    "Maintain important webpage functionality where possible."
)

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
