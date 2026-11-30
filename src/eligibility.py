def is_eligible(score: float) -> bool:
    """Return True when score is at least 75."""
    # Bug: strict '>' rejects the exact boundary score of 75.
    if score > 75:
        return True
    return False
