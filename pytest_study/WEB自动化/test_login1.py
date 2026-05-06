import pytest
from login_page import LoginPage, create_driver


@pytest.fixture
def driver():
    """创建 WebDriver 实例"""
    return create_driver()


@pytest.fixture
def login_page(driver):
    """创建 LoginPage 实例"""
    return LoginPage(driver)


class TestLoginParametrized:
    """参数化登录测试类"""

    LOGIN_URL = "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html"
    SUCCESS_URL = "http://8.141.14.188:8080/zentao/my.html"

    @pytest.mark.parametrize("username, password, expected_url, test_case_name", [
        ("admin", "Wxh123456", SUCCESS_URL, "正常登录"),
        ("admin", "", LOGIN_URL, "空密码登录"),
        ("", "Wxh123456", LOGIN_URL, "空用户名登录"),
        ("", "", LOGIN_URL, "空用户名密码登录"),
        ("invalid_user", "wrong_password", LOGIN_URL, "错误凭据登录"),
        ("Admin", "Wxh123456", SUCCESS_URL, "用户名大小写敏感测试"),
        ("admin", "Wxh123457", LOGIN_URL, "错误密码登录"),
        ("administrator", "Wxh123456", LOGIN_URL, "不存在的用户名"),
    ])
    def test_login_scenarios(self, login_page, username, password, expected_url, test_case_name):
        """参数化登录测试场景"""
        # 访问登录页面
        login_page.open(self.LOGIN_URL)

        # 执行登录操作
        login_page.login(username, password)

        # 验证结果
        current_url = login_page.get_current_url()
        
        if expected_url == self.SUCCESS_URL:
            # 验证登录成功
            assert login_page.is_logged_in(expected_url), f"{test_case_name}: 登录失败，期望 URL: {expected_url}，实际 URL: {current_url}"
            print(f"{test_case_name}: 登录成功，当前页面 URL: {current_url}")
        else:
            # 验证登录失败
            assert not login_page.is_logged_in(self.SUCCESS_URL), f"{test_case_name}: 登录不应成功"
            print(f"{test_case_name}: 登录失败测试通过，当前页面 URL: {current_url}")

    @pytest.mark.parametrize("username, password, expected_result, error_message_contains", [
        ("admin", "Wxh123456", True, ""),
        ("admin", "", False, "密码不能为空"),
        ("", "Wxh123456", False, "账号不能为空"),
        ("invalid_user", "wrong_password", False, "账号或密码错误"),
    ])
    def test_login_with_error_message_validation(self, login_page, username, password, expected_result, error_message_contains):
        """带错误消息验证的登录测试"""
        # 访问登录页面
        login_page.open(self.LOGIN_URL)

        # 执行登录操作
        login_page.login(username, password)

        # 验证结果
        current_url = login_page.get_current_url()

        if expected_result:
            # 验证登录成功
            assert login_page.is_logged_in(self.SUCCESS_URL), f"登录应成功，但失败了"
            print(f"登录成功，当前页面 URL: {current_url}")
        else:
            # 验证登录失败
            assert not login_page.is_logged_in(self.SUCCESS_URL), f"登录不应成功"

            # 检查错误消息
            error_msg = login_page.get_error_message()
            if error_msg and error_message_contains:
                assert error_message_contains.lower() in error_msg.lower(), f"错误消息不包含预期文本：{error_message_contains}, 实际：{error_msg}"
                print(f"错误消息验证通过：{error_msg}")

            print(f"登录失败测试通过，当前页面 URL: {current_url}")


if __name__ == "__main__":
    # 运行 pytest 测试
    pytest.main([
        __file__,
        "-v",  # 显示详细信息
        "--tb=short"  # 简洁的 traceback 格式
    ])
