"""Comprehensive tests for validators.collection_validators module."""

import pytest

from src.validators.collection_validators import (
    has_required_keys,
    is_non_empty_list,
    is_unique_list,
)


class TestIsUniqueList:
    def test_unique_integers(self):
        assert is_unique_list([1, 2, 3, 4]) is True

    def test_unique_strings(self):
        assert is_unique_list(["a", "b", "c"]) is True

    def test_duplicate_integers(self):
        assert is_unique_list([1, 2, 2, 3]) is False

    def test_duplicate_strings(self):
        assert is_unique_list(["a", "b", "a"]) is False

    def test_empty_list(self):
        assert is_unique_list([]) is True

    def test_single_element(self):
        assert is_unique_list([1]) is True

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_unique_list("not a list")

    def test_tuple_raises(self):
        with pytest.raises(TypeError):
            is_unique_list((1, 2, 3))


class TestHasRequiredKeys:
    def test_all_keys_present(self):
        d = {"name": "Alice", "age": 30, "city": "NYC"}
        assert has_required_keys(d, ["name", "age"]) is True

    def test_missing_key(self):
        d = {"name": "Alice"}
        assert has_required_keys(d, ["name", "age"]) is False

    def test_empty_required_keys(self):
        d = {"name": "Alice"}
        assert has_required_keys(d, []) is True

    def test_empty_dict_with_required(self):
        assert has_required_keys({}, ["name"]) is False

    def test_empty_dict_no_required(self):
        assert has_required_keys({}, []) is True

    def test_required_as_tuple(self):
        d = {"a": 1, "b": 2}
        assert has_required_keys(d, ("a", "b")) is True

    def test_required_as_set(self):
        d = {"a": 1, "b": 2}
        assert has_required_keys(d, {"a", "b"}) is True

    def test_invalid_dict_type(self):
        with pytest.raises(TypeError):
            has_required_keys("not a dict", ["key"])

    def test_invalid_keys_type(self):
        with pytest.raises(TypeError):
            has_required_keys({"a": 1}, "a")


class TestIsNonEmptyList:
    def test_non_empty_list(self):
        assert is_non_empty_list([1, 2, 3]) is True

    def test_single_item_list(self):
        assert is_non_empty_list(["a"]) is True

    def test_empty_list(self):
        assert is_non_empty_list([]) is False

    def test_none(self):
        assert is_non_empty_list(None) is False

    def test_string_is_not_list(self):
        assert is_non_empty_list("hello") is False

    def test_tuple_is_not_list(self):
        assert is_non_empty_list((1, 2)) is False

    def test_dict_is_not_list(self):
        assert is_non_empty_list({"a": 1}) is False
