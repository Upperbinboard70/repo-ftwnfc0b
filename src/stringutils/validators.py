"""String validation utilities."""

import re


def is_palindrome(s):
    """Check if a string is a palindrome (ignoring case and non-alphanumeric)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def is_anagram(s1, s2):
    """Check if two strings are anagrams of each other."""
    if not isinstance(s1, str) or not isinstance(s2, str):
        raise TypeError("Both inputs must be strings")
    cleaned1 = re.sub(r"[^a-zA-Z]", "", s1).lower()
    cleaned2 = re.sub(r"[^a-zA-Z]", "", s2).lower()
    return sorted(cleaned1) == sorted(cleaned2)


def is_valid_email(email):
    """Check if a string is a valid email format."""
    if not isinstance(email, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url):
    """Check if a string is a valid URL format."""
    if not isinstance(url, str):
        raise TypeError("Input must be a string")
    pattern = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?$"
    return bool(re.match(pattern, url))
