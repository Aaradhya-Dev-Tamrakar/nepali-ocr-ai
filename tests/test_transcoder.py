"""
Unit tests for Devanagari Unicode <-> Preeti Transcoder and Grammar Checker.
"""

from nepali_ocr_ai.transcoder import unicode_to_preeti, preeti_to_unicode
from nepali_ocr_ai.grammar import check_nepali_grammar


def test_unicode_to_preeti_basic():
    # 'नेपाली' in Unicode -> 'g]kfnL' in Preeti
    text = "नेपाली"
    res = unicode_to_preeti(text)
    assert res == "g]kfnL"


def test_preeti_to_unicode_basic():
    # 'g]kfnL' in Preeti -> 'नेपाली' in Unicode
    text = "g]kfnL"
    res = preeti_to_unicode(text)
    assert res == "नेपाली"


def test_grammar_padayoga():
    text = "राम ले काम गरि सके पछि जानु भयो ।"
    res = check_nepali_grammar(text)
    assert "रामले" in res["corrected_text"]
    assert "गरिसकेपछि" in res["corrected_text"]
    assert "जानुभयो" in res["corrected_text"]
    assert res["issue_count"] == 3
