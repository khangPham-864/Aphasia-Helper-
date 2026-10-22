from prompts import HTML_USER_PROMPT_TEMPLATE, RULES_BY_LEVEL, SHARED_RULES


# BE-35. RULES_BY_LEVEL is exactly levels 1, 2, and 3. The three texts differ. Each contains SHARED_RULES. The template has slots for the rules and the page.
def test_be_35_prompt_wiring():
    assert set(RULES_BY_LEVEL) == {1, 2, 3}
    texts = [RULES_BY_LEVEL[1], RULES_BY_LEVEL[2], RULES_BY_LEVEL[3]]
    assert len(set(texts)) == 3
    for text in texts:
        assert SHARED_RULES in text
    assert "{rules}" in HTML_USER_PROMPT_TEMPLATE
    assert "{content}" in HTML_USER_PROMPT_TEMPLATE
