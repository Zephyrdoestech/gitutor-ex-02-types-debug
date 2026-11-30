def total_and_average(first_score_text: str, second_score_text: str) -> tuple[int, float]:
    """Return (total, average) for two numeric score strings."""
    # Bug: string + string concatenates text instead of adding numbers.
    total = first_score_text + second_score_text
    average = total / 2
    return (total, average)
