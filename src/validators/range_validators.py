"""Range and numeric validation utilities."""


def is_in_range(value, min_val, max_val):
    """Check if a numeric value is within a given range (inclusive)."""
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError("Value must be a number")
    if not isinstance(min_val, (int, float)) or not isinstance(max_val, (int, float)):
        raise TypeError("Range bounds must be numbers")
    if min_val > max_val:
        raise ValueError("min_val must be less than or equal to max_val")
    return min_val <= value <= max_val


def is_positive(value):
    """Check if a numeric value is positive (> 0)."""
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError("Value must be a number")
    return value > 0


def is_negative(value):
    """Check if a numeric value is negative (< 0)."""
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError("Value must be a number")
    return value < 0


def is_percentage(value):
    """Check if a value is a valid percentage (between 0 and 100 inclusive)."""
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError("Value must be a number")
    return 0 <= value <= 100
