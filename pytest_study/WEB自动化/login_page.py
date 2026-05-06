from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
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
        self.page_title = (By.CSS_SELECTOR, "title")
        self.error_message_locator = (By.CSS_SELECTOR, ".alert.alert-danger, .error-message, .message-error")

    def open(self, url):
        """打开页面"""
        self.driver.get(url)
        # 等待页面完全加载
        try:
            WebDriverWait(self.driver, 10).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
        except:
            pass
        time.sleep(3)  # 页面加载后停留 3 秒

    def enter_username(self, username):
        """输入用户名"""
        username_field = self.wait.until(
            EC.presence_of_element_located(self.username_input)
        )
        username_field.clear()
        # 处理 None 值，转换为空字符串
        if username is not None:
            username_field.send_keys(str(username))

    def enter_password(self, password):
        """输入密码"""
        password_field = self.wait.until(
            EC.presence_of_element_located(self.password_input)
        )
        password_field.clear()
        # 处理 None 值，转换为空字符串
        if password is not None:
            password_field.send_keys(str(password))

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
        time.sleep(3)  # 登录后停留 3 秒等待跳转

    def get_current_url(self):
        """获取当前 URL"""
        return self.driver.current_url

    def get_page_title(self):
        """获取页面标题"""
        return self.driver.title

    def is_logged_in(self, expected_url=None):
        """检查是否已登录成功"""
        current_url = self.get_current_url()
        if expected_url:
            return current_url == expected_url
        return "zentao" in current_url and "login" not in current_url

    def get_error_message(self):
        """获取错误提示信息"""
        try:
            error_element = self.driver.find_element(*self.error_message_locator)
            return error_element.text
        except:
            return None

    def quit(self):
        """关闭浏览器"""
        time.sleep(3)  # 退出前停留 3 秒
        if self.driver:
            self.driver.quit()


def create_driver():
    """创建 WebDriver 实例"""
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # 查找 chromedriver.exe
    driver_path = None
    possible_paths = [
        r"D:\DevOps\BrowserDriver\chrome\chromedriver.exe",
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
    return driver


if __name__ == "__main__":
    # 示例：直接运行测试
    driver = create_driver()
    try:
        login_page = LoginPage(driver)
        login_page.open("http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html")
        login_page.login("admin", "Wxh123456")
        
        if login_page.is_logged_in():
            print(f"登录成功！当前 URL: {login_page.get_current_url()}")
        else:
            error_msg = login_page.get_error_message()
            if error_msg:
                print(f"登录失败，错误信息：{error_msg}")
            else:
                print("登录失败")
    finally:
        login_page.quit()