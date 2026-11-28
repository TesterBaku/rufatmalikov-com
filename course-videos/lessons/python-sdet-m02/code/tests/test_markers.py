import pytest


@pytest.mark.skip(reason="endpoint not implemented yet")
def test_future_feature():
    ...


@pytest.mark.xfail(reason="known bug: returns 200 instead of 404")
def test_known_bug():
    assert 1 == 2   # expected to fail; won't break the suite
