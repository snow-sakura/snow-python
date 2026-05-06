## 只能在类的内部使用的前置后置函数

class TestCase():

    def setup_class(self):
        print("setup_class：执行了")

    def teardown_class(self):
        print("teardown_class：执行了")

    def setup_method(self):
        print("setup_method：执行了")

    def teardown_method(self):
        print("teardown_method：执行了")

    def test_case01(self):
        '''验证1+1=2'''
        num = 1 + 1
        assert num == 2, "断言失败：1+1不等于2"

    def test_case02(self):
        '''验证1+2=3'''
        num = 1 + 2
        assert num == 3, "断言失败：1+2不等于3"