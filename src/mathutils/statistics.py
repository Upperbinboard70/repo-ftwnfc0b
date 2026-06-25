"""Statistical functions module."""

from collections import Counter


def mean(data):
    """Calculate the arithmetic mean of a list of numbers."""
    if not data:
        raise ValueError("Cannot calculate mean of empty dataset")
    return sum(data) / len(data)


def median(data):
    """Calculate the median of a list of numbers."""
    if not data:
        raise ValueError("Cannot calculate median of empty dataset")
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    return sorted_data[mid]


def mode(data):
    """Return the most common value in the dataset. Returns first mode if tie."""
    if not data:
        raise ValueError("Cannot calculate mode of empty dataset")
    counter = Counter(data)
    max_count = max(counter.values())
    modes = [k for k, v in counter.items() if v == max_count]
    return modes[0]


def variance(data):
    """Calculate the population variance of a list of numbers."""
    if not data:
        raise ValueError("Cannot calculate variance of empty dataset")
    if len(data) == 1:
        return 0.0
    avg = mean(data)
    return sum((x - avg) ** 2 for x in data) / len(data)


def standard_deviation(data):
    """Calculate the population standard deviation of a list of numbers."""
    return variance(data) ** 0.5
