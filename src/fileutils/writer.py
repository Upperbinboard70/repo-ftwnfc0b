"""File writing utilities."""

import csv
import json
import os


def write_json(filepath, data, indent=2):
    """Write data to a JSON file."""
    if not isinstance(data, (dict, list)):
        raise TypeError("Data must be a dict or list")
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def write_csv_from_dicts(filepath, data, fieldnames=None):
    """Write a list of dictionaries to a CSV file."""
    if not isinstance(data, list):
        raise TypeError("Data must be a list of dictionaries")
    if not data:
        raise ValueError("Cannot write empty data to CSV")
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def write_lines(filepath, lines, newline=True):
    """Write a list of lines to a file."""
    if not isinstance(lines, list):
        raise TypeError("Lines must be a list")
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(str(line))
            if newline:
                f.write("\n")
