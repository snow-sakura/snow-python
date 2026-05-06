import time
import json
from selenium import webdriver

browser = webdriver.Chrome()
browser.get('https://www.jd.com')

time.sleep(2)

# 读取存储的cookie数据  传递给浏览器
with open('./jd_cookie.json', 'r', encoding='utf-8') as file:
    # 将json数据从文件中加载出来转化成Python数据
    cookies = json.load(file)

# 遍历cookies 获取每一个cookie字典
for cd in cookies:
    browser.add_cookie(cd)

# 刷新页面
browser.get('https://www.jd.com')
time.sleep(10)

