## pytest在类中的前置和后置运行


class TestCase():
    def setup(self):
        # 在类中的用例前置方法
        print("这是在类中的前置方法：setup")
        print("setup")

    def teardown(self):
        # 在类中的用例后置方法
        print("这是在类中的后置方法：teardown")
        print("teardown")

    def test_case01(self):
        '''验证1+1=2'''
        num = 1 + 1
        assert num == 2, "断言失败：1+1不等于2"

    def test_case02(self):
        '''验证1+2=3'''
        num = 1 + 2
        assert num == 3, "断言失败：1+2不等于3"