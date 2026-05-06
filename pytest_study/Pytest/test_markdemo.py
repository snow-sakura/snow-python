## @pytest.mark 自定义标签
## 通过标签名运行主函数

import pytest

@pytest.mark.login
class TestLogin():

    @pytest.mark.smoke
    @pytest.mark.success
    def test_login_success(self):
        '''登录成功'''
        print("----用例1：登录成功")

    @pytest.mark.failed
    def test_login_failed(self):
        '''登录失败'''
        print("----用例2：登录失败")

@pytest.mark.logout
class TestLogout():

    @pytest.mark.smoke
    @pytest.mark.success
    def test_logout_success(self):
         '''退出成功'''
         print("----用例3：退出成功")

    @pytest.mark.failed
    def test_logout_failed(self):
         '''退出失败'''
         print("----用例4：退出失败")

## pytest -m 'login and not failed' .\test_markdemo.py 命令行运行成功且不失败的用例
## pytest -m 'login and not success' .\test_markdemo.py 命令行运行成功且不失败的用例

## pytest -v -m 'login and not failed' .\test_markdemo.py 命令行运行成功且不失败的用例
## pytest -v -m 'login and not success' .\test_markdemo.py 命令行运行成功且不失败的用例
