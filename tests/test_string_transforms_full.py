"""Additional tests for stringutils.transforms - covering snake_to_camel and camel_to_snake."""

import pytest

from src.stringutils.transforms import (
    camel_to_snake,
    capitalize_words,
    reverse,
    snake_to_camel,
)


class TestSnakeToCamel:
    def test_basic_conversion(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert snake_to_camel("my_variable_name") == "myVariableName"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_empty_string(self):
        assert snake_to_camel("") == ""

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


class TestCamelToSnake:
    def test_basic_conversion(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_starts_with_capital(self):
        assert camel_to_snake("HelloWorld") == "hello_world"

    def test_empty_string(self):
        assert camel_to_snake("") == ""

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            camel_to_snake(123)


class TestReverseEdgeCases:
    def test_invalid_type(self):
        with pytest.raises(TypeError):
            reverse(123)

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"


class TestCapitalizeWordsEdgeCases:
    def test_invalid_type(self):
        with pytest.raises(TypeError):
            capitalize_words(123)

    def test_empty_string(self):
        assert capitalize_words("") == ""

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"
