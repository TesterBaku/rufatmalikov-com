import pytest


def test_float_math_needs_approx():
    assert 0.1 + 0.2 == pytest.approx(0.3)   # passes
    # assert 0.1 + 0.2 == 0.3                 # would FAIL


def test_order_total():
    # 29.99 + 89.99 + 24.99
    assert 29.99 + 89.99 + 24.99 == pytest.approx(144.97)
