"""Collection validation utilities."""


def is_unique_list(lst):
    """Check if all elements in a list are unique."""
    if not isinstance(lst, list):
        raise TypeError("Input must be a list")
    return len(lst) == len(set(lst))


def has_required_keys(d, required_keys):
    """Check if a dictionary has all required keys."""
    if not isinstance(d, dict):
        raise TypeError("First argument must be a dictionary")
    if not isinstance(required_keys, (list, tuple, set)):
        raise TypeError("Required keys must be a list, tuple, or set")
    return all(key in d for key in required_keys)


def is_non_empty_list(lst):
    """Check if a value is a non-empty list."""
    return isinstance(lst, list) and len(lst) > 0
