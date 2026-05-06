import pytest

class TestCase():

    @pytest.mark.flaky(reruns=3,reruns_delay=1)
    def test_01(self):
        print('----case one start----')
        assert False