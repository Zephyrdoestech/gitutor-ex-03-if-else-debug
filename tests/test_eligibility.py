from src.eligibility import is_eligible


def test_exact_boundary_is_eligible():
    assert is_eligible(75) is True


def test_below_boundary_is_rejected():
    assert is_eligible(74) is False
