"""Comprehensive tests for stringutils.validators module."""

import pytest

from src.stringutils.validators import (
    is_anagram,
    is_palindrome,
    is_valid_email,
    is_valid_url,
)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_palindrome_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_palindrome_with_punctuation(self):
        assert is_palindrome("Was it a car or a cat I saw?") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_single_character(self):
        assert is_palindrome("a") is True

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_palindrome(123)


class TestIsAnagram:
    def test_simple_anagram(self):
        assert is_anagram("listen", "silent") is True

    def test_anagram_different_case(self):
        assert is_anagram("Triangle", "Integral") is True

    def test_not_anagram(self):
        assert is_anagram("hello", "world") is False

    def test_anagram_with_spaces(self):
        assert is_anagram("dormitory", "dirty room") is True

    def test_different_lengths(self):
        assert is_anagram("abc", "abcd") is False

    def test_invalid_first_type(self):
        with pytest.raises(TypeError):
            is_anagram(123, "abc")

    def test_invalid_second_type(self):
        with pytest.raises(TypeError):
            is_anagram("abc", 123)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_valid_email("first.last@domain.org") is True

    def test_valid_email_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_missing_at_symbol(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_missing_tld(self):
        assert is_valid_email("user@domain") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_missing_protocol(self):
        assert is_valid_url("example.com") is False

    def test_ftp_not_valid(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty_string(self):
        assert is_valid_url("") is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_valid_url(123)
