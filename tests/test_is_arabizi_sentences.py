"""Hand-written chat-style sentences with the expected result of ``is_arabizi``.

Cases that the current detector gets wrong are marked ``xfail`` (non-strict)
with the reason. The detection logic itself is not changed by this file.
"""
import pytest
from shamy_arabic import is_arabizi


def _xfail(text, expected, reason):
    return pytest.param(text, expected, marks=pytest.mark.xfail(reason=reason), id=text)


CASES = [
    # Arabizi with digits (expected True)
    ("ana msh 3arf el7al eh", True),
    ("mesh 3ayez a5roog el naharda", True),
    ("ana ta3ban gedan w 3ayez anam", True),
    ("wallahi ma 3reft shu a2ool", True),
    ("sa7bi 2alli ba3d el imti7an", True),
    ("7aga helwa awi", True),
    # Arabizi without digits (expected True)
    ("shokran ya sadeqi 3ala el hadiya", True),
    ("yalla nerooh el cinema", True),
    ("inshallah ba3d bokra", True),
    ("inta feen ya zmeely", True),
    ("tamam ya gamed", True),
    ("lazem nerooh el madrasa bokra", True),
    # Plain English (expected False)
    ("I will call you tomorrow after work", False),
    ("see you at the meeting at 5", False),
    ("the 2nd floor is closed", False),
    ("lol that movie was so good", False),
    ("thanks for the help bro", False),
    ("ok", False),
    ("haha", False),
    # Arabic script and empty input (expected False)
    ("مرحبا يا صديقي", False),
    ("", False),
    # Known wrong results
    _xfail("mafi moshkela", True, "Arabizi without digits or LEXICON words is not detected"),
    _xfail("Use utf8 and base64 encoding", False,
           "English tokens such as utf8 and base64 look like Arabizi (letter next to digit)"),
]


@pytest.mark.parametrize("text,expected", CASES)
def test_is_arabizi_sentence(text, expected):
    assert is_arabizi(text) is expected
