"""The dice handlers read the die count and the faces from the intent slots.

Expected values come from ovos_number_parser.extract_number on the same input.
"""
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from skill_randomness import RandomnessSkill


def _rolls(handler, data, lang):
    skill = MagicMock(lang=lang, die_limit=10)
    with patch("skill_randomness.randint", return_value=1) as randint:
        handler(skill, SimpleNamespace(data=data))
    return [call.args for call in randint.call_args_list]


@pytest.mark.parametrize("faces,lang,expected", [
    ("twenty", "en-US", 20),
    ("20", "en-US", 20),
    ("vinte", "pt-PT", 20),
    ("zwölf", "de-DE", 12),
    ("dieci", "it-IT", 10),
    ("cuarenta y dos", "es-ES", 42),
    ("banana", "en-US", 6),
])
def test_single_die_faces(faces, lang, expected):
    assert _rolls(RandomnessSkill.handle_roll_single_die, {"faces": faces}, lang) == [(1, expected)]


@pytest.mark.parametrize("number,faces,lang,count,expected", [
    ("three", "six", "en-US", 3, 6),
    ("zwei", "zwölf", "de-DE", 2, 12),
    ("dois", "vinte", "pt-PT", 2, 20),
    (None, "twenty", "en-US", 1, 20),
])
def test_multiple_dice(number, faces, lang, count, expected):
    data = {"faces": faces} if number is None else {"number": number, "faces": faces}
    assert _rolls(RandomnessSkill.handle_roll_multiple_dice, data, lang) == [(1, expected)] * count
