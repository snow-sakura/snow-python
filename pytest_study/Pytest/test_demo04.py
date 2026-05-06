
import pytest
# 单参数传值
class TestCase():

    @pytest.mark.parametrize('arg',[1])
    def test_case01(self, arg):
        print("传入的值是:{}".format(arg))

# 单参数多值传值

    @pytest.mark.parametrize('arg',[1,"abc",{"a":1,"b":2},(1,2,3)])
    def test_case02(self, arg):
        print("传入的值是:{}".format(arg))

# 多参数多值传值

    @pytest.mark.parametrize('arg1,arg2',[(5+3,8),(4-2,2),(3-0,1)])
    def test_case03(self, arg1, arg2):
        print("预期:{},结果:{}".format(arg1,arg2))
        assert arg1 == arg2, "断言失败：{}不等于{}".format(arg1,arg2)
        print("断言成功：{}等于{}".format(arg1,arg2))

# parametrize叠加使用组合

    @pytest.mark.parametrize('arg1',['a','b','c'])
    @pytest.mark.parametrize('arg2',['4','5','6'])
    def test_case04(self, arg1, arg2):
        all = arg1 + arg2
        print("这是组合参数：{}和{}组合的结果是{}".format(arg1,arg2,all))