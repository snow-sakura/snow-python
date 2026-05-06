import pytest

@pytest.mark.run(order=3)
def test_01():
    print('case-one run')

class TestCase():

    @pytest.mark.run(order=1)
    def test_02(self):
        print('case-two run')

    @pytest.mark.run(order=2)
    def test_03(self):
        print('case-three run')