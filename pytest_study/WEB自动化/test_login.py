import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import time
import os


class LoginPage:
    """
    登录页面对象类
    """

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # 页面元素定位器
        self.username_input = (By.ID, "account")
        self.password_input = (By.NAME, "password")
        self.login_button = (By.ID, "submit")

    def enter_username(self, username):
        """输入用户名"""
        username_field = self.wait.until(
            EC.presence_of_element_located(self.username_input)
        )
        username_field.clear()
        username_field.send_keys(username)

    def enter_password(self, password):
        """输入密码"""
        password_field = self.wait.until(
            EC.presence_of_element_located(self.password_input)
        )
        password_field.clear()
        password_field.send_keys(password)

    def click_login_button(self):
        """点击登录按钮"""
        login_btn = self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        )
        login_btn.click()

    def login(self, username, password):
        """执行登录操作"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()


@pytest.fixture
def driver():
    """创建 WebDriver 实例的 fixture"""
    chrome_options = Options()
    # 可选：无头模式运行
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # 查找 chromedriver.exe
    driver_path = None
    possible_paths = [
        r"D:\DevOps\BrowserDriver\chrome\chromedriver.exe"
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            driver_path = path
            print(f"✓ 找到 ChromeDriver: {driver_path}")
            break
    
    # 初始化 WebDriver
    if driver_path:
        driver = webdriver.Chrome(executable_path=driver_path, options=chrome_options)
    else:
        print("✗ 未找到 ChromeDriver")
        print("请按以下步骤操作:")
        print("1. 打开 Chrome 浏览器，访问 chrome://version/ 查看版本号")
        print("2. 下载对应版本的 chromedriver.exe")
        print("   下载地址：https://registry.npmmirror.com/LibreOffice/online/viewer/download/chromedriver")
        print("3. 将 chromedriver.exe 放在以下位置之一:")
        print("   - D:\\DevOps\\BrowserDriver\\chrome\\chromedriver.exe")
        print("   - D:\\sakura-project\\chromedriver.exe")
        print("4. 或者将 chromedriver.exe 所在目录添加到 PATH 环境变量")
        raise Exception("请先下载并配置 ChromeDriver 后再运行脚本")
    
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver):
    """创建LoginPage实例的fixture"""
    return LoginPage(driver)


class TestLogin:
    """登录测试类"""

    def test_valid_login(self, driver, login_page):
        """测试有效凭据登录"""
        # 访问登录页面
        driver.get("http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html")

        # 执行登录操作
        login_page.login("admin", "Wxh123456")

        # 等待页面跳转
        time.sleep(3)

        # 验证登录成功（检查URL是否跳转到预期页面）
        current_url = driver.current_url
        expected_url = "http://8.141.14.188:8080/zentao/my.html"

        assert current_url == expected_url, f"登录失败，期望URL: {expected_url}，实际URL: {current_url}"
        print(f"登录成功，当前页面URL: {current_url}")

    def test_login_with_invalid_credentials(self, driver, login_page):
        """测试无效凭据登录（负向测试）"""
        # 访问登录页面
        driver.get("http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html")

        # 尝试使用错误的凭据登录
        login_page.login("invalid_user", "wrong_password")

        # 等待页面响应
        time.sleep(3)

        # 验证登录失败（URL不应跳转到my.html）
        current_url = driver.current_url
        expected_failure_url = "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html"

        # 检查是否仍在登录页面或显示错误信息
        assert current_url != "http://8.141.14.188:8080/zentao/my.html", "登录不应成功"
        print(f"登录失败测试通过，当前页面URL: {current_url}")

    def test_login_elements_exist(self, driver, login_page):
        """测试登录页面元素是否存在"""
        # 访问登录页面
        driver.get("http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html")

        # 检查用户名输入框存在
        username_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "account"))
        )
        assert username_field.is_displayed(), "用户名输入框不存在或不可见"

        # 检查密码输入框存在
        password_field = driver.find_element(By.NAME, "password")
        assert password_field.is_displayed(), "密码输入框不存在或不可见"

        # 检查登录按钮存在
        login_button = driver.find_element(By.ID, "submit")
        assert login_button.is_displayed(), "登录按钮不存在或不可见"

        print("所有登录页面元素均存在且可见")


if __name__ == "__main__":
    # 运行pytest测试
    pytest.main([__file__, "-v"])