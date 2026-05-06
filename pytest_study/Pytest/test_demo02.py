import pytest

@pytest.mark.usefixtures("fun")
def test_case04():
    '''验证1+1=2'''
    num = 1 + 1
    assert num == 2, "断言失败：1+1不等于2"
    print("断言成功：1+1等于2")


def test_case05(fun):
    '''验证1+1=2'''
    num = 1 + 1
    assert num == 2, "断言失败：1+1不等于2"
    print("断言成功：1+1等于2")


@pytest.mark.usefixtures("init_function")
class TestCase():
    """
    2、在类中的自动化用例
    """
    def test_case01(self):
        '''验证1+1=2'''
        num = 1 + 1
        assert num == 2, "断言失败：1+1不等于2"
        print("断言成功：1+1等于2")

    @pytest.mark.usefixtures("init_module","init_class")
    def test_case02(self):
        '''验证1+2=3'''
        num = 1 + 2
        assert num == 3, "断言失败：1+2不等于3"
        print("断言成功：1+2等于3")

    @pytest.mark.usefixtures("demo")
    def test_case03(self,demo):
        '''验证前置传参'''
        print("获取的params参数为：{}".format(demo))
