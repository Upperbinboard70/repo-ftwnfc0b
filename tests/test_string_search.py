"""Comprehensive tests for stringutils.search module."""

import pytest

from src.stringutils.search import (
    find_all_occurrences,
    levenshtein_distance,
    longest_common_substring,
)


class TestFindAllOccurrences:
    def test_multiple_occurrences(self):
        assert find_all_occurrences("abcabcabc", "abc") == [0, 3, 6]

    def test_single_occurrence(self):
        assert find_all_occurrences("hello world", "world") == [6]

    def test_no_occurrences(self):
        assert find_all_occurrences("hello world", "xyz") == []

    def test_overlapping_occurrences(self):
        assert find_all_occurrences("aaa", "aa") == [0, 1]

    def test_empty_pattern(self):
        assert find_all_occurrences("hello", "") == []

    def test_empty_text(self):
        assert find_all_occurrences("", "abc") == []

    def test_single_char_pattern(self):
        assert find_all_occurrences("banana", "a") == [1, 3, 5]

    def test_invalid_text_type(self):
        with pytest.raises(TypeError):
            find_all_occurrences(123, "abc")

    def test_invalid_pattern_type(self):
        with pytest.raises(TypeError):
            find_all_occurrences("abc", 123)


class TestLongestCommonSubstring:
    def test_common_substring(self):
        assert longest_common_substring("abcdef", "xbcdy") == "bcd"

    def test_full_match(self):
        assert longest_common_substring("abc", "abc") == "abc"

    def test_no_common(self):
        assert longest_common_substring("abc", "xyz") == ""

    def test_single_char_common(self):
        assert longest_common_substring("axb", "cyc") == ""

    def test_empty_first_string(self):
        assert longest_common_substring("", "abc") == ""

    def test_empty_second_string(self):
        assert longest_common_substring("abc", "") == ""

    def test_longer_common(self):
        result = longest_common_substring("photograph", "autograph")
        assert "ograph" in result

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            longest_common_substring(123, "abc")


class TestLevenshteinDistance:
    def test_identical_strings(self):
        assert levenshtein_distance("hello", "hello") == 0

    def test_empty_strings(self):
        assert levenshtein_distance("", "") == 0

    def test_one_empty(self):
        assert levenshtein_distance("abc", "") == 3

    def test_other_empty(self):
        assert levenshtein_distance("", "abc") == 3

    def test_single_insertion(self):
        assert levenshtein_distance("cat", "cats") == 1

    def test_single_deletion(self):
        assert levenshtein_distance("cats", "cat") == 1

    def test_single_substitution(self):
        assert levenshtein_distance("cat", "bat") == 1

    def test_multiple_edits(self):
        assert levenshtein_distance("kitten", "sitting") == 3

    def test_completely_different(self):
        assert levenshtein_distance("abc", "xyz") == 3

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            levenshtein_distance(123, "abc")
