"""Additional tests for mathutils.operations - covering power, factorial, fibonacci."""

import pytest

from src.mathutils.operations import divide, factorial, fibonacci, power


class TestDivideEdgeCases:
    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_divide_negative(self):
        assert divide(-10, 2) == -5.0

    def test_divide_result_float(self):
        assert divide(1, 3) == pytest.approx(0.333333, rel=1e-4)


class TestPower:
    def test_positive_exponent(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5

    def test_float_exponent(self):
        assert power(4, 0.5) == pytest.approx(2.0)

    def test_zero_base(self):
        assert power(0, 5) == 0

    def test_invalid_exponent_type(self):
        with pytest.raises(TypeError):
            power(2, "3")


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_small_number(self):
        assert factorial(5) == 120

    def test_larger_number(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_float_raises(self):
        with pytest.raises(TypeError):
            factorial(3.5)

    def test_string_raises(self):
        with pytest.raises(TypeError):
            factorial("5")


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == 0

    def test_one(self):
        assert fibonacci(1) == 1

    def test_small_numbers(self):
        assert fibonacci(2) == 1
        assert fibonacci(3) == 2
        assert fibonacci(4) == 3
        assert fibonacci(5) == 5

    def test_larger_number(self):
        assert fibonacci(10) == 55

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_float_raises(self):
        with pytest.raises(TypeError):
            fibonacci(3.5)

    def test_string_raises(self):
        with pytest.raises(TypeError):
            fibonacci("5")
