import pytest

selenium = pytest.importorskip("selenium", reason="没有安装selenium",minversion='0.3')

def test_case01():
    print("----用例一执行----")

class TestCase():

    def test_case02(self):
        print("----用例二执行----")

    def test_case03(self):
        print("----用例三执行----")