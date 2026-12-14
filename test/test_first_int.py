"""first_int reads the die counts and faces the intents pass, in several locales.

Expected values come from ovos_number_parser.extract_number 1.0.0a1 on the same input.
"""
import pytest

from skill_randomness import first_int


@pytest.mark.parametrize("text,lang,default,expected", [
    ("twenty", "en-US", 6, 20),
    ("20", "en-US", 6, 20),
    ("six", "en-US", 1, 6),
    ("vinte", "pt-PT", 6, 20),
    ("zwölf", "de-DE", 6, 12),
    ("dieci", "it-IT", 6, 10),
    ("cuarenta y dos", "es-ES", 6, 42),
    ("banana", "en-US", 6, 6),
    ("", "en-US", 1, 1),
    (None, "en-US", 1, 1),
    ("first", "en-US", 6, 6),
    ("zero", "en-US", 6, 6),  # old: int(0 or 6)
])
def test_first_int(text, lang, default, expected):
    assert first_int(text, lang, default) == expected
