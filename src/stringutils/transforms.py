"""String transformation utilities."""

import re


def reverse(s):
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def capitalize_words(s):
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in s.split())


def snake_to_camel(s):
    """Convert snake_case to camelCase."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    components = s.split("_")
    return components[0] + "".join(x.title() for x in components[1:])


def camel_to_snake(s):
    """Convert camelCase to snake_case."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    result = re.sub(r"([A-Z])", r"_\1", s)
    return result.lower().lstrip("_")
