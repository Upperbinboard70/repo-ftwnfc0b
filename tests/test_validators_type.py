"""Comprehensive tests for validators.type_validators module."""

from src.validators.type_validators import (
    is_boolean,
    is_float,
    is_integer,
    is_none_or_empty,
    is_number,
)


class TestIsInteger:
    def test_positive_integer(self):
        assert is_integer(42) is True

    def test_negative_integer(self):
        assert is_integer(-5) is True

    def test_zero(self):
        assert is_integer(0) is True

    def test_float_is_not_integer(self):
        assert is_integer(3.14) is False

    def test_boolean_is_not_integer(self):
        assert is_integer(True) is False
        assert is_integer(False) is False

    def test_string_is_not_integer(self):
        assert is_integer("42") is False

    def test_none_is_not_integer(self):
        assert is_integer(None) is False


class TestIsFloat:
    def test_positive_float(self):
        assert is_float(3.14) is True

    def test_negative_float(self):
        assert is_float(-2.5) is True

    def test_zero_float(self):
        assert is_float(0.0) is True

    def test_integer_is_not_float(self):
        assert is_float(42) is False

    def test_string_is_not_float(self):
        assert is_float("3.14") is False


class TestIsNumber:
    def test_integer_is_number(self):
        assert is_number(42) is True

    def test_float_is_number(self):
        assert is_number(3.14) is True

    def test_boolean_is_not_number(self):
        assert is_number(True) is False

    def test_string_is_not_number(self):
        assert is_number("42") is False

    def test_none_is_not_number(self):
        assert is_number(None) is False


class TestIsBoolean:
    def test_true(self):
        assert is_boolean(True) is True

    def test_false(self):
        assert is_boolean(False) is True

    def test_integer_is_not_boolean(self):
        assert is_boolean(1) is False
        assert is_boolean(0) is False

    def test_string_is_not_boolean(self):
        assert is_boolean("True") is False


class TestIsNoneOrEmpty:
    def test_none(self):
        assert is_none_or_empty(None) is True

    def test_empty_string(self):
        assert is_none_or_empty("") is True

    def test_empty_list(self):
        assert is_none_or_empty([]) is True

    def test_empty_dict(self):
        assert is_none_or_empty({}) is True

    def test_empty_tuple(self):
        assert is_none_or_empty(()) is True

    def test_empty_set(self):
        assert is_none_or_empty(set()) is True

    def test_non_empty_string(self):
        assert is_none_or_empty("hello") is False

    def test_non_empty_list(self):
        assert is_none_or_empty([1]) is False

    def test_non_empty_dict(self):
        assert is_none_or_empty({"a": 1}) is False

    def test_number_is_not_none_or_empty(self):
        assert is_none_or_empty(0) is False
        assert is_none_or_empty(42) is False
