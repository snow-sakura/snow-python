import pytest

myskip1 = pytest.mark.skip(reason="不执行此用例")

myskip = pytest.mark.skipif(condition=3>2,reason="不执行此用例")

@myskip
def test_case01():
    print("----用例一执行----")

class TestCase():
    @myskip
    def test_case02(self):
        print("----用例二执行----")

    def test_case03(self):
        print("----用例三执行----")