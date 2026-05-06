import pytest

def test_01():
    pytest.xfail(reason='123')
    print('---用例1执行---')

class TestCase():

    def test_02(self):
        pytest.xfail(reason='123')
        print('---用例2执行---')
        assert False


    def test_03(self):
        print('---用例3执行---')