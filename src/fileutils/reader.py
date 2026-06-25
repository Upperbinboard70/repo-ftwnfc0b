"""File reading utilities."""

import csv
import json
import os


def read_json(filepath):
    """Read and parse a JSON file. Raises FileNotFoundError or json.JSONDecodeError."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def read_csv_to_dicts(filepath):
    """Read a CSV file and return a list of dictionaries."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def read_lines(filepath, strip=True):
    """Read a file and return a list of lines."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()
    if strip:
        return [line.strip() for line in lines]
    return lines


def count_lines(filepath):
    """Count the number of lines in a file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return sum(1 for _ in f)
