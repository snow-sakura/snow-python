import pytest

def test_case01():
    print("----用例一执行----")

# @pytest.mark.skip(reason="class skip")
# class TestCase():
#
#     def test_case02(self):
#         print("----用例二执行----")
#
#     def test_case03(self):
#         print("----用例三执行----")

@pytest.mark.skipif(condition=1>2,reason="class skip")
class TestCase():

    def test_case02(self):
        print("----用例二执行----")

    def test_case03(self):
        print("----用例三执行----")