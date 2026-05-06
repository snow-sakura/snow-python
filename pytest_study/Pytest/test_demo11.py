import pytest



def test_case01():
    pytest.skip(msg="不执行此用例")
    print("----用例一执行----")

class TestCase():

    def test_case02(self):
        pytest.skip(msg="不执行此用例")
        print("----用例二执行----")

    def test_case03(self):
        print("----用例三执行----")