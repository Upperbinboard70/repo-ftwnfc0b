"""String search and comparison utilities."""


def find_all_occurrences(text, pattern):
    """Find all starting indices of pattern in text."""
    if not isinstance(text, str) or not isinstance(pattern, str):
        raise TypeError("Both inputs must be strings")
    if not pattern:
        return []
    indices = []
    start = 0
    while True:
        index = text.find(pattern, start)
        if index == -1:
            break
        indices.append(index)
        start = index + 1
    return indices


def longest_common_substring(s1, s2):
    """Find the longest common substring between two strings."""
    if not isinstance(s1, str) or not isinstance(s2, str):
        raise TypeError("Both inputs must be strings")
    if not s1 or not s2:
        return ""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_len = 0
    end_idx = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                if dp[i][j] > max_len:
                    max_len = dp[i][j]
                    end_idx = i
    return s1[end_idx - max_len:end_idx]


def levenshtein_distance(s1, s2):
    """Calculate the Levenshtein (edit) distance between two strings."""
    if not isinstance(s1, str) or not isinstance(s2, str):
        raise TypeError("Both inputs must be strings")
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]
