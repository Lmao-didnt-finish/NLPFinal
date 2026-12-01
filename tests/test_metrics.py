"""Pure-Python metric tests: no NLTK data needed."""
import math
import nltk_part as n


def test_is_word_keeps_hyphenated_and_drops_punct():
    assert n.is_word("fellow-citizens") and n.is_word("don't")
    assert not n.is_word("n't") and not n.is_word("'s") and not n.is_word("1789") and not n.is_word(",")


def test_mattr_short_text_is_plain_ttr():
    assert n.mattr(["a", "a", "b"]) == 2 / 3


def test_mattr_windowed():
    words = ["a", "b", "a", "b", "a", "b"]
    assert n.mattr(words, window=2) == 1.0            # every 2-window has 2 types
    assert math.isclose(n.mattr(["a"] * 6, window=3), 1 / 3)


def test_mattr_empty():
    assert n.mattr([]) == 0.0


def test_section_bounds_cover_everything_deterministically():
    b = n.section_bounds(23, 5)
    assert b[0][0] == 0 and b[-1][1] == 23
    assert all(b[i][1] == b[i + 1][0] for i in range(len(b) - 1))
    assert [e - s for s, e in b] == [5, 5, 5, 4, 4]
    assert n.section_bounds(3, 10) == [(0, 1), (1, 2), (2, 3)]


def test_default_n_sections():
    assert n.default_n_sections(3) == 1 and n.default_n_sections(100) == 10 and n.default_n_sections(23) == 4
