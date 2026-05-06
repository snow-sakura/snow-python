'''
1. 出现了新的页面
        browser.window_handles 会打开的新的页面窗口的标识名存储于列表中
        browser.switch_to.window(窗口标识名)
2. 有一种窗口叫做内嵌窗口
    标签:iframe  内嵌窗口
    browser.switch_to.frame(窗口元素)

3. 前进后退
     使用英雄联盟

'''
import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

browser = webdriver.Chrome()
browser.get('https://mail.qq.com/')
# 隐式等待
browser.implicitly_wait(10)

# 获取内嵌窗口
frame = browser.find_element(by=By.CLASS_NAME, value='QQMailSdkTool_login_loginBox_qq_iframe')
# 切换
browser.switch_to.frame(frame)

login_frame = browser.find_element(by=By.ID, value='ptlogin_iframe')
# 切换到这个窗口上
browser.switch_to.frame(login_frame)


switch_btn = browser.find_element(by=By.ID, value='switcher_plogin')
switch_btn.click()  # 点击的操作

# 获取邮箱账号输入框
username_input = browser.find_element(by=By.ID, value='u')
username_input.send_keys('123456789')

# send_keys  传递其他的键盘的按键  from selenium.webdriver.common.keys import Keys
# username_input.send_keys(Keys.RETURN)  # 传递的回车键

# 组合键
username_input.send_keys(Keys.CONTROL, 'A')

# 使用事件操作： 包含鼠标操作  还有键盘的操作
# action = ActionChains(browser)
# action.key_down(Keys.CONTROL, username_input).send_keys('A').perform()


time.sleep(10)

browser.close()


