# 在类中的自动化测试用例

class TestCase():

    def test_case01(self):
        '''验证1+1'''
        num = 1 + 1
        assert num == 2,"断言失败：1+1不等于2"
        print("断言成功：1+1等于2")