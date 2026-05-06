import time
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

chrome_path = os.path.join(os.path.dirname(__file__), 'chromedriver')
print(chrome_path)

# browser = webdriver.Chrome()
service = Service(executable_path=chrome_path)
browser = webdriver.Chrome(service=service)
# 设置隐式等待，全局生效，最多等待10秒
browser.implicitly_wait(10)
browser.get('https://www.jd.com')

# 检查是否已经登录
try:
    wait = WebDriverWait(browser, 5)
    # 查找用户昵称元素，如果存在说明已登录
    nickname = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '#ttbar-login-2024 .nickname')))
    print(f"检测到已登录状态，用户: {nickname.text}")
except:
    # 如果未登录，尝试点击登录按钮
    print("未检测到登录状态，尝试查找登录按钮...")
    try:
        wait = WebDriverWait(browser, 15)
        link_login = wait.until(EC.element_to_be_clickable(
            (By.XPATH, '//a[contains(text(), "请登录")]')
        ))
        link_login.click()
        print("请点击弹出的登录窗口完成登录...")
        time.sleep(30)  # 等待用户手动登录
    except:
        print("警告: 无法找到登录按钮，但将继续尝试获取Cookie")
        time.sleep(5)

# 可以获取登录者的cookie信息
# cookie的信息是key=value的格式  映射python就是字典类型的
cookies = browser.get_cookies()  # 这个结果是列表嵌套者字典
# json  把拿到的cookie数据当做json存储于本地文件中
with open('./jd_cookie.json', 'w', encoding='utf-8') as file:
    # 利用json库 把数据转化为json格式之后 转存到文件中
    json.dump(cookies, file)
