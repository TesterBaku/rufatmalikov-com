def test_this_runs():        # discovered: starts with test_
    assert True

def helper_not_a_test():     # ignored: no test_ prefix
    return 42

class TestProducts:          # discovered: class starts with Test
    def test_inside_a_class(self):
        assert helper_not_a_test() == 42
