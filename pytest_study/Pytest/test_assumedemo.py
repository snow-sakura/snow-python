# 原生 assert 和pytest.assume比较
import pytest


class TestCase():

    def test_01(self):
        print('---case one run---')
        assert False,'case one第一次断言失败'
        assert False,'case one第二次断言失败'

    def test_02(self):
        print('---case two run---')
        pytest.assume(1>2,'case two第一次断言失败')
        pytest.assume(False,'case two第二次断言失败')
        print('123')