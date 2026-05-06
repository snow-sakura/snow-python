import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

import chaojiying

browser = webdriver.Chrome()
browser.get('https://www.bilibili.com/')

time.sleep(2)
# 获取登录按钮
login_btn = browser.find_element(by=By.CSS_SELECTOR, value='.header-login-entry')
login_btn.click()
time.sleep(2)

# 短信登录
message = browser.find_elements(by=By.CSS_SELECTOR, value='.login-tab-item')[-1]
message.click()
time.sleep(2)

# 手机号的输入框
phone_input = browser.find_element(by=By.CSS_SELECTOR, value='.tab__form > div > input')
phone_input.send_keys('15647839872')

# 点击获取验证码
send_sms = browser.find_element(by=By.CSS_SELECTOR, value='.login-sms-send')
send_sms.click()

time.sleep(5)
# 获取图片： 点击顺序及其图片都要截取
code_img = browser.find_element(by=By.XPATH, value='//div[@class="geetest_widget"]')
# 获取字节数据 给超级鹰发送过去
img_data = code_img.screenshot_as_png

# 构造超级鹰对象
cjy = chaojiying.Chaojiying_Client('xiaomu0217', 'xiaomu0217', '942661')
# 发送图片
result = cjy.PostPic(img_data, '9009')


if result.get('err_no') == 0:
    # 获取坐标
    coor_str = result.get('pic_str')
    coors = coor_str.split('|')  # ['233,85', '192,201', ...]
    coors = [eval(c) for c in coors]  # [(233, 85), (), (), ()]
    print(coors)
    # 构造事件对象
    action = ActionChains(browser)
    for x, y in coors:
        # selenium的版本是4.9   移动的时候的参照点为中心点  4.0参照点是左上角[降版本 pip install selenium==4.0.0]
        # action.move_to_element_with_offset(code_img, x, y).click().perform()

        # 版本为4.9的解决方案  移动的位移减去中心点的坐标
        action.move_to_element_with_offset(code_img, x - code_img.rect.get('width') / 2, y - code_img.rect.get('height') / 2).click().perform()
        time.sleep(0.5)

time.sleep(20)



