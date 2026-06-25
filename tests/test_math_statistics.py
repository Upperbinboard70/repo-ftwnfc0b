"""Comprehensive tests for mathutils.statistics module."""

import pytest

from src.mathutils.statistics import mean, median, mode, standard_deviation, variance


class TestMean:
    def test_basic_mean(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert mean([42]) == 42.0

    def test_negative_numbers(self):
        assert mean([-2, -1, 0, 1, 2]) == 0.0

    def test_floats(self):
        result = mean([1.5, 2.5, 3.5])
        assert abs(result - 2.5) < 1e-10

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert median([7]) == 7

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3

    def test_negative_numbers(self):
        assert median([-5, -1, -3]) == -3

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3, 3, 3]) == 3

    def test_first_mode_on_tie(self):
        result = mode([1, 1, 2, 2])
        assert result in (1, 2)

    def test_all_same(self):
        assert mode([5, 5, 5]) == 5

    def test_single_element(self):
        assert mode([42]) == 42

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mode([])


class TestVariance:
    def test_basic_variance(self):
        result = variance([1, 2, 3, 4, 5])
        assert abs(result - 2.0) < 1e-10

    def test_all_same(self):
        assert variance([5, 5, 5, 5]) == 0.0

    def test_single_element(self):
        assert variance([42]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            variance([])


class TestStandardDeviation:
    def test_basic_std(self):
        result = standard_deviation([1, 2, 3, 4, 5])
        expected = 2.0 ** 0.5
        assert abs(result - expected) < 1e-10

    def test_all_same(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_known_values(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 1e-10
