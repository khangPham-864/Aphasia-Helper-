"""Prompt structure (prompts.py).

These check that the prompts are wired correctly. Whether the model
follows them is measured separately in tests/tests-Ethan/LOS-Testing.
"""

from prompts import HTML_USER_PROMPT_TEMPLATE, RULES_BY_LEVEL, SHARED_RULES


def test_there_is_one_rule_set_per_level():
    assert set(RULES_BY_LEVEL) == {1, 2, 3}


def test_each_level_has_its_own_rules():
    rules = [RULES_BY_LEVEL[level] for level in (1, 2, 3)]
    assert all(r.strip() for r in rules)
    assert len(set(rules)) == 3


def test_every_level_includes_the_shared_rules():
    # Protected facts and "no generalising" must apply at every level.
    for level in (1, 2, 3):
        assert SHARED_RULES in RULES_BY_LEVEL[level]


def test_template_has_rules_and_content_slots():
    prompt = HTML_USER_PROMPT_TEMPLATE.format(rules="RULES-HERE", content="PAGE-HERE")
    assert "RULES-HERE" in prompt
    assert "PAGE-HERE" in prompt
