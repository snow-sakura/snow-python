## 数据驱动的 excel 自动化测试用例
from read_excel import dict_data
import pytest
##1、读取数据
case_data = dict_data("./data.xlsx","Sheet1")
print(case_data)

class TestCase():

    @pytest.mark.parametrize("data",case_data)
    def test_login_case(self,data):
        print("输入用户名：{}".format(data["用户名"]))
        print("输入密码：{}".format(data["密码"]))
        print("点击登录按钮")
        assert 1 == 1

