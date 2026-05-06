import allure
import pytest

## allure装饰器

@allure.step("输入用户名")
def input_username(username):
    print("请输入用户名：{}".format(username))
@allure.step("输入密码")
def input_password(password):
    print("请输入用户名：{}".format(password))

@allure.feature("登录功能模块")
class TestCase():

    @allure.link("http://www.baidu.com",name="link")
    @allure.issue("http://www.baidu.com",name="缺陷链接")
    @allure.testcase("http://www.baidu.com",name="用例链接")
    @allure.story("正确的用户名，正确密码登录")
    def test_login_case01(self):
        '''正确的用户名，正确密码登录'''
        input_username("admin")
        input_password("123456")
        print("点击登录按钮")

    @allure.story("错误的用户名，正确密码登录")
    @allure.description("这是测试用例2的描述")
    def test_login_case02(self):
        '''错误的用户名，正确密码登录'''
        with allure.step("请输入用户名"):
            print("请输入用户名：admin1")
        with allure.step("请输入密码"):
            print("请输入密码：123456")
        print("点击登录按钮")

    @allure.story("正确的用户名，错误密码登录")
    @allure.severity(allure.severity_level.TRIVIAL)
    def test_login_case03(self):
        '''正确的用户名，错误密码登录'''
        print("请输入用户名：admin")
        print("请输入密码：1234567")
        print("点击登录按钮")
        allure.attach(body="这是文本",name="文本展示",attachment_type=allure.attachment_type.TEXT)
        allure.attach.file(source="./pic.png",name="图片展示",attachment_type=allure.attachment_type.PNG)
        allure.attach(body="<html><body><h1>这是HTML</h1></body></html>",name="HTML展示",attachment_type=allure.attachment_type.HTML)

if __name__ == '__main__':
    pytest.main(['-s','-v','test_demo02.py'])