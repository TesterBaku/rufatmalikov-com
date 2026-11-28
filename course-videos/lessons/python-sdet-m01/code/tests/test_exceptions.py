import pytest


def test_bad_int_conversion_raises():
    with pytest.raises(ValueError):
        int("not a number")


def test_can_inspect_the_error_message():
    with pytest.raises(ValueError) as exc_info:
        int("nope")
    assert "invalid literal" in str(exc_info.value)
