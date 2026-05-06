import pytest


class TestCase():

    def test_case01(self, init_function01):
        '''验证1+1=2'''
        num = 1 + 1
        assert num == 2, "断言失败：1+1不等于2"
        print("断言成功：1+1等于2")

    @pytest.mark.usefixtures("init_function02")
    def test_case02(self):
        '''验证1+2=3'''
        num = 1 + 2
        assert num == 3, "断言失败：1+2不等于3"
        print("断言成功：1+2等于3")

    @pytest.mark.usefixtures("init_function03")
    def test_case03(self, init_function03):
        '''验证前置传参'''
        num = init_function03 + 3
        assert num == 5, "断言失败：nun+3不等于5"
        print("断言成功：num+3等于5")