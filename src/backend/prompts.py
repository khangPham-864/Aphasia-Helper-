HTML_RULES = (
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

HTML_USER_PROMPT_TEMPLATE = (
    "Given the attached HTML, convert it to an aphasia-friendly form using these rules. "
    "Your response should be only HTML, with no commentary or preamble. "
    "{rules}.\n\n{content}"
)
