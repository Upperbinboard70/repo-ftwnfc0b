"""Type validation utilities."""


def is_integer(value):
    """Check if a value is an integer (not a boolean)."""
    return isinstance(value, int) and not isinstance(value, bool)


def is_float(value):
    """Check if a value is a float."""
    return isinstance(value, float)


def is_number(value):
    """Check if a value is a number (int or float, not bool)."""
    return is_integer(value) or is_float(value)


def is_boolean(value):
    """Check if a value is a boolean."""
    return isinstance(value, bool)


def is_none_or_empty(value):
    """Check if a value is None or empty (empty string, list, dict, etc.)."""
    if value is None:
        return True
    if isinstance(value, (str, list, dict, tuple, set)):
        return len(value) == 0
    return False
