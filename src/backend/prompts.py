"""
Aphasia Helper — tiered simplification prompts (Ethan's set)

Level numbering matches the side-panel slider and RULES_BY_LEVEL:
    1 = Simple   (strongest simplification, target grade 2-3)
    2 = Standard (moderate simplification, target grade 5)
    3 = Complex  (lightest simplification, target grade 6-8)

Targets follow the Week 8 level-of-simplification task spec.
Language rules are derived from the UK Stroke Association guidance
recorded in design/research.md.

The level is selected in the extension UI, so no code change is needed
to switch levels. HTML_USER_PROMPT_TEMPLATE is kept identical to the
team version so that comparisons between prompt sets differ only in
the rules themselves.
"""

# ---------------------------------------------------------------------------
# Baseline — the original prompt, kept for reference only.
# Not wired to the UI; RULES_BY_LEVEL below does not use it.
# ---------------------------------------------------------------------------

BASELINE_RULES = (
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
    '(e.g., "The council has funding" instead of "We have funding"). '
    "Feel free to add images and icons wherever reasonable. "
    "Generally try to keep the design of the new page consistent with the previous design "
    "but don't be afraid to make changes. "
    "Make sure that links are preserved and functional."
)


# ---------------------------------------------------------------------------
# Shared rules — identical for all three levels
# ---------------------------------------------------------------------------

PROTECTED_FACTS = (
    "PROTECTED INFORMATION. "
    "Copy the following exactly as written in the source. Never reword, round, "
    "approximate or remove them: dates, times, durations, deadlines, phone numbers, "
    "email addresses, street addresses, venue names, place names, prices, amounts of "
    "money, percentages, eligibility conditions, and the proper names of people, "
    "organisations and documents. "
    "Where several protected facts describe the same thing, keep them together as one "
    "block. If a date, a time and a place belong to the same event, all three must "
    "appear together or none of them. Never keep one and drop the others. "
    "Keep every exclusion and every condition. If the source says something must be "
    "done by one kind of person and not another, or before a certain time, that "
    "restriction must survive in the output. Simplifying the sentence must not remove "
    "the restriction inside it. "
    "Never invent a fact that is not in the source. "
)

NO_GENERALISING = (
    "NO GENERALISING. "
    "Simplify how something is said, not what is said. "
    "A list of specific items must stay a list of specific items. Do not replace it "
    "with a summary. For example, ten named viewing locations must not become "
    "\"you can watch from the river\", and a list of road closures with times must not "
    "become \"some roads will close\". "
    "If specific information is too long for one sentence, split it across several "
    "short sentences. Do not compress it into a general statement. "
)

WHAT_MAY_BE_CUT = (
    "WHAT MAY BE REMOVED. "
    "First work out the main reason a reader opens this page — the task they are "
    "trying to complete or the question they are trying to answer. "
    "Content that helps the reader complete that task must be kept. "
    "Content that does not serve that task may be removed. This includes advertising, "
    "sponsor descriptions, promotion of unrelated products or events, marketing "
    "language about an organisation's size or achievements, social media prompts, and "
    "decorative filler. "
    "Removing content is never a reason to remove protected information. "
)

NO_NEW_INFORMATION = (
    "NO NEW INFORMATION. "
    "Do not add any new information, external facts, or commentary that is not "
    "present in the original source page. "
)

ORIGINAL_LANGUAGE = (
    "ORIGINAL LANGUAGE. "
    "You must maintain the exact original language of the source text. If the "
    "original page is in Chinese, the output must be in Chinese. If the original "
    "page is in English, the output must be in English. Never translate the content. "
)

OUTPUT_AND_CONSISTENCY = (
    "CONSISTENCY. "
    "Follow these rules exactly. Do not add creative changes of your own. "
    "The same source page must produce the same structure every time. "
    "LINKS AND ICONS. Keep every link and its destination unchanged. Do not remove links. "
    "You must add more icons. Replace pure text links with clear icons or pictures to aid "
    "understanding for users with aphasia. If text must be kept for a link, place a highly "
    "visible icon before the link text. "
    "Use this fixed set and no others for categories: "
    "phone number and calls, email, street address and places, dates, times and "
    "opening hours, money and prices, warnings and things not allowed, transport, "
    "and links. Use one icon per category, always the same one. Do not add decorative "
    "icons to headings or to content that does not fall into these categories. "
    "OUTPUT. Return only HTML. No commentary, no explanation, no markdown fences. "
)

SHARED_RULES = (
    PROTECTED_FACTS
    + NO_GENERALISING
    + WHAT_MAY_BE_CUT
    + NO_NEW_INFORMATION
    + ORIGINAL_LANGUAGE
    + OUTPUT_AND_CONSISTENCY
)


# ---------------------------------------------------------------------------
# Level 1 — Simple (strongest simplification, target grade 2-3)
# ---------------------------------------------------------------------------

HTML_RULES_1 = SHARED_RULES + (
    "LEVEL: SIMPLE. "
    "Write at a United States grade 2 to grade 3 reading level. "
    "LANGUAGE. Use about five words per sentence. Never write a sentence longer than "
    "eight words. Express one idea per sentence only. Use the most common everyday "
    "words available. Replace every difficult word with a simpler one. No jargon, no "
    "acronyms, no metaphors, no idioms. Spell out whole words; no slang, no "
    "abbreviations. Name the actor instead of using a pronoun whenever the pronoun "
    "could be unclear. Write all numbers as numerals, never as words. "
    "If a difficult term cannot be avoided, keep it and explain it in a short glossary "
    "at the top of the page. Only include a term in the glossary if that term still "
    "appears in the page. "
    "CONTENT. Keep everything protected above, and keep everything the reader needs to "
    "complete their task. Remove everything else, including background explanation, "
    "history, and any detail that is interesting but not needed to act. "
    "LAYOUT. You may reorganise the page substantially. Use a single-column (one-column) layout. "
    "Do not place content densely side-by-side. Place elements in the middle of the page with "
    "ample white space around them to create an 'island' effect, reducing visual pressure. "
    "Significantly increase the line spacing and the margin/padding between different sections. "
    "Put each separate piece of information in its own visible card or box. Give every card "
    "a short heading of three words or fewer. Group related information together. Put contact "
    "details, opening hours and key links in one clearly marked section. "
    "VISUAL HINTS. If the page contains foldable or hidden sections, you must design clear "
    "visual signals or hints so the user knows important information is hidden there. "
    "Use the largest body text of the three levels. Make buttons and links large and square "
    "rather than long and thin, so they are easy to press on a touch screen. "
)


# ---------------------------------------------------------------------------
# Level 2 — Standard (moderate simplification, target grade 5)
# ---------------------------------------------------------------------------

HTML_RULES_2 = SHARED_RULES + (
    "LEVEL: STANDARD. "
    "Write at a United States grade 5 reading level. "
    "LANGUAGE. Use short sentences with one idea each. Break long or compound "
    "sentences into separate sentences. Use everyday vocabulary. Remove technical "
    "detail that the reader does not need in order to act, but keep any term whose "
    "removal would change the meaning. Reduce jargon and spell out acronyms on first "
    "use. Clarify unclear pronouns by naming the actor. "
    "If a difficult term must be kept, explain it in a short glossary at the top of "
    "the page. "
    "CONTENT. Keep most of the detail from the source page. Simplify how it is "
    "written rather than reducing how much is there. Remove only content that does "
    "not serve the reader's task. "
    "LAYOUT. You may reorganise moderately where this makes information easier to find. "
    "Keep the general structure of the source page, but enforce a single-column layout "
    "to reduce visual clutter. Place distinct pieces of information in separated 'islands' "
    "with ample white space, increased line spacing, and wide margins between sections. "
    "VISUAL HINTS. Provide clear visual hints/signals for any foldable or hidden content. "
    "Separate distinct pieces of information visibly. Use body text larger than the source "
    "page. Make buttons and links large enough to press easily on a touch screen. "
)


# ---------------------------------------------------------------------------
# Level 3 — Complex (lightest simplification, target grade 6-8)
# ---------------------------------------------------------------------------

HTML_RULES_3 = SHARED_RULES + (
    "LEVEL: COMPLEX. "
    "Write at a United States grade 6 to grade 8 reading level. "
    "LANGUAGE. Keep most of the original wording. Change a sentence only when its "
    "structure makes it unnecessarily hard to follow, and then split it rather than "
    "rewrite it. Replace clearly difficult or unusual words with simpler ones, but "
    "keep professional or technical terms that carry meaning. Spell out acronyms on "
    "first use. Clarify obvious ambiguity. Do not rewrite sentences that are already "
    "clear. "
    "If a technical term is kept, explain it in a short glossary at the top of the "
    "page. "
    "CONTENT. Keep almost all of the information from the source page. This level "
    "loses the least content of the three. Remove only clear advertising and "
    "promotion of unrelated products or events. "
    "LAYOUT. Keep the structure of the source page wherever possible, but transition "
    "dense side-by-side content into a cleaner single-column layout. Provide ample "
    "white space around elements, increase line spacing, and add clear margins between "
    "sections to reduce a crammed appearance. "
    "VISUAL HINTS. Include explicit visual hints or signals for any foldable or hidden information. "
    "Use body text larger than the source page and a cleaner, less crowded layout, even "
    "though the wording changes least at this level. Make buttons and links large enough "
    "to press easily on a touch screen. "
)


# ---------------------------------------------------------------------------
# Level lookup — imported by llm/gemini.py; keys match the UI slider values
# ---------------------------------------------------------------------------

RULES_BY_LEVEL = {
    1: HTML_RULES_1,
    2: HTML_RULES_2,
    3: HTML_RULES_3,
}


# ---------------------------------------------------------------------------
# Template — identical to the team version on main (commit a58467b)
# ---------------------------------------------------------------------------

HTML_USER_PROMPT_TEMPLATE = (
    "Given the attached HTML, convert it to an aphasia-friendly form using these rules. "
    "Your response should be only HTML, with no commentary or preamble. "
    "{rules}\n\n{content}"
)