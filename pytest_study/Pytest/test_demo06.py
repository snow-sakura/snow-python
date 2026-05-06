import pytest

from Pytest.test_demo05 import users

#scope参数的使用

users = [("张三","123"),("李四","456")]

class TestCase():
    @pytest.mark.parametrize('infun', users, indirect=True,scope='class')
    def test_case01(self,infun):
        print("这是第一个测试方法！")

    @pytest.mark.parametrize('infun', users, indirect=True,scope="class")
    def test_case02(self,infun):
        print("这是第二个测试方法！")