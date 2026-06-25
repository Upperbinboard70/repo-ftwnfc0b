"""Comprehensive tests for validators.range_validators module."""

import pytest

from src.validators.range_validators import (
    is_in_range,
    is_negative,
    is_percentage,
    is_positive,
)


class TestIsInRange:
    def test_value_in_range(self):
        assert is_in_range(5, 1, 10) is True

    def test_value_at_min_boundary(self):
        assert is_in_range(1, 1, 10) is True

    def test_value_at_max_boundary(self):
        assert is_in_range(10, 1, 10) is True

    def test_value_below_range(self):
        assert is_in_range(0, 1, 10) is False

    def test_value_above_range(self):
        assert is_in_range(11, 1, 10) is False

    def test_float_in_range(self):
        assert is_in_range(3.5, 1.0, 5.0) is True

    def test_negative_range(self):
        assert is_in_range(-5, -10, -1) is True

    def test_invalid_value_type(self):
        with pytest.raises(TypeError):
            is_in_range("5", 1, 10)

    def test_boolean_value_raises(self):
        with pytest.raises(TypeError):
            is_in_range(True, 0, 10)

    def test_invalid_bounds_type(self):
        with pytest.raises(TypeError):
            is_in_range(5, "1", 10)

    def test_min_greater_than_max(self):
        with pytest.raises(ValueError):
            is_in_range(5, 10, 1)


class TestIsPositive:
    def test_positive_integer(self):
        assert is_positive(5) is True

    def test_positive_float(self):
        assert is_positive(0.001) is True

    def test_zero_is_not_positive(self):
        assert is_positive(0) is False

    def test_negative_is_not_positive(self):
        assert is_positive(-1) is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_positive("5")

    def test_boolean_raises(self):
        with pytest.raises(TypeError):
            is_positive(True)


class TestIsNegative:
    def test_negative_integer(self):
        assert is_negative(-5) is True

    def test_negative_float(self):
        assert is_negative(-0.001) is True

    def test_zero_is_not_negative(self):
        assert is_negative(0) is False

    def test_positive_is_not_negative(self):
        assert is_negative(1) is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_negative("5")

    def test_boolean_raises(self):
        with pytest.raises(TypeError):
            is_negative(False)


class TestIsPercentage:
    def test_valid_percentage(self):
        assert is_percentage(50) is True

    def test_zero_percentage(self):
        assert is_percentage(0) is True

    def test_hundred_percentage(self):
        assert is_percentage(100) is True

    def test_float_percentage(self):
        assert is_percentage(33.33) is True

    def test_below_zero(self):
        assert is_percentage(-1) is False

    def test_above_hundred(self):
        assert is_percentage(101) is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_percentage("50")

    def test_boolean_raises(self):
        with pytest.raises(TypeError):
            is_percentage(True)
