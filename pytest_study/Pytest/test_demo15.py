import pytest


@pytest.mark.xfail(condition=2>3,reason='123',strict=True)
def test_01():
    print('---用例1执行---')


class TestCase():

    @pytest.mark.xfail(condition=3 > 2, reason='123')
    def test_02(self):
        print('---用例2执行---')
        assert False

    @pytest.mark.xfail(condition=3 > 2, reason='123')
    def test_03(self):
        print('---用例3执行---')