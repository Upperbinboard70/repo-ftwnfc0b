"""Tests for stringutils.transforms module - partial coverage."""

from src.stringutils.transforms import reverse, capitalize_words


def test_reverse():
    assert reverse("hello") == "olleh"
    assert reverse("") == ""


def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("python is great") == "Python Is Great"
