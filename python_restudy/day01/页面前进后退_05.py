import random
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()

browser.get('https://lol.qq.com/main.shtml')
time.sleep(random.randint(2, 4))

# 定位到英雄资料
hero_info = browser.find_element(by=By.CSS_SELECTOR, value='#J_headNav > li > a')
# 点击
hero_info.click()
# 窗口切换
browser.switch_to.window(browser.window_handles[-1])
# 时间休眠 加载英雄信息
time.sleep(random.randint(2, 4))

# 获取英雄资料
# 定位英雄的时候 一个一个定位 先去获取有多少个英雄
hero_num = len(browser.find_elements(by=By.CSS_SELECTOR, value='.hero-list > li'))
print(hero_num)
# 根据第几个进行定位
for i in range(45, hero_num + 1):
    hero_li = browser.find_element(by=By.CSS_SELECTOR, value=f'.hero-list > li:nth-child({i})')
    # 对其点击
    hero_li.click()
    time.sleep(random.randint(2, 3))
    try:
        # 获取英雄名称
        hero_name = browser.find_element(by=By.CSS_SELECTOR, value='.hero-name').text
        print(hero_name)
        # 胜率
        win_text = browser.find_element(by=By.CSS_SELECTOR, value='.info-list > li:nth-child(3) > .win-text').text
        print(win_text)
        # 返回到上一页
        browser.back()  # 回退一页   forward() 前进一页
    except Exception as e:
        # 定位到返回按钮
        back_btn = browser.find_element(by=By.CSS_SELECTOR, value='.solid-s')
        back_btn.click()
    # 休眠一下
    time.sleep(random.randint(2, 3))

browser.close()

