from read_yaml_demo import read_my_yaml
import pytest

case_data = read_my_yaml("./yaml_demo.yaml")
print(case_data)

class TestCase():

    @pytest.mark.parametrize("data",case_data)
    def test_login_case(self,data):
        '''登录用例'''
        '''伪代码'''
        print("输入用户名:{}".format(data["用户名"]))
        print("输入密码:{}".format(data["密码"]))
        print("点击登录按钮")
        assert 1 == 1