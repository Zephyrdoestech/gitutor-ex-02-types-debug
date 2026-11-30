from src.score_total import total_and_average


def test_adds_numeric_strings():
    total, _ = total_and_average("40", "35")
    assert total == 75


def test_returns_float_average():
    total, average = total_and_average("40", "35")
    assert total == 75
    assert average == 37.5
