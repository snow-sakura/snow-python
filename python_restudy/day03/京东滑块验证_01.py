import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import base64
import ddddocr
from PIL import Image
import cv2
import numpy as np


# 启动浏览器
browser = webdriver.Chrome()
# 输入网址
browser.get('https://www.jd.com')

time.sleep(3)

# 找到 你好 请登录
link_login = browser.find_element(by=By.CSS_SELECTOR, value='.link-login')
link_login.click()

time.sleep(2)

# 账户登录
user_login = browser.find_element(by=By.CSS_SELECTOR, value='.login-tab-r')
user_login.click()

username_input = browser.find_element(by=By.ID, value='loginname')
username_input.send_keys('234567')

password_input = browser.find_element(by=By.ID, value='nloginpwd')
password_input.send_keys('12345678')

# 登录按钮
login_btn = browser.find_element(by=By.ID, value='loginsubmit')
login_btn.click()

time.sleep(3)

# 背景图
background_image = browser.find_element(by=By.CSS_SELECTOR, value='.JDJRV-img-wrap')
# 保存到本地
background_image.screenshot('./jd_backimage.png')

# 背景图的字节数据
background_image_data = background_image.screenshot_as_png

# 滑动的小图
small_image = browser.find_element(by=By.CSS_SELECTOR, value='.JDJRV-smallimg > img')
# 获取图片资源
# small_image_src = small_image.get_attribute('src').split(',')[-1]
# 因为数据资源是base64编码的  需要解码  图片的字节数据
# small_image_data = base64.b64decode(small_image_src)

# 截图保存字节数据
small_image_data = small_image.screenshot_as_png
small_image.screenshot('./jd_smallimage.png')


# 查看小图在背景图上的位置
docr = ddddocr.DdddOcr(show_ad=False)
# 获取位置
pos_result = docr.slide_match(small_image_data, background_image_data, simple_target=True)
print(pos_result)  # {'target_y': 0, 'target': [0, 53, 39, 92]}

# 将这个位置的图片切割一下 看一下定位是否准确
# big_image = Image.open('./jd_backimage.png')
# # 在大图上进行切割
# crop_image = big_image.crop(box=pos_result.get('target'))
# # 保存到本地
# crop_image.save('./cropimage.png')

# 使用opencv 将定位到位置处的图形打乱 --- 方便找缺口
big_image = cv2.imread('./jd_backimage.png')
# 切割： 切片： 先找竖向y的值  再找横向x的值 xy区域交叉的地方就是提取的地方
# ddddocr 中target 定位到时左上角和右下角 (x1, y1)   (x2, y2)
# 对列表解包
x1, y1, x2, y2 = pos_result.get('target')

area = big_image[y1:y2+1, x1:x2+1]
print(area.shape)  # (40, 40, 3)
# 对这块区域打乱
wrong_area = area[::4, ::4]
print(wrong_area.shape)  # (10, 10, 3)
# 对这个错乱的区域重复  重复到要和打乱的区域形状一样
# axis=0 y轴方向
wrong_area = np.repeat(wrong_area, 4, axis=0)
wrong_area = np.repeat(wrong_area, 4, axis=1)
print(wrong_area.shape)

# 把打乱的区域给赋值回去
big_image[y1:y2+1, x1:x2+1] = wrong_area
# cv2.imshow('aaa', big_image)
# cv2.waitKey(0)  # 等待关闭窗口

# 识别图片的边缘  cv2.Canny 边缘检测   100和200是边缘阈值  可以自己测验  值越小边缘检测到的越多
# bg_border = cv2.Canny(big_image, 100, 100)
# fb_border = cv2.Canny(cv2.imread('./jd_smallimage.png'), 100, 300)

# 把图片转化为灰色系
# bg_pic = cv2.cvtColor(bg_border, cv2.COLOR_GRAY2RGB)
# fb_pic = cv2.cvtColor(fb_border, cv2.COLOR_GRAY2RGB)
# cv2.imshow('aaa', bg_pic)
# cv2.imshow('bbbb', fb_pic)
# cv2.waitKey(0)

# 在背景图上找前景图的缺口  cv2.TM_CCOEFF_NORMED 计算归一化相关系数，得出的值越接近1，越相关  也就越接近
# result = cv2.matchTemplate(bg_pic, fb_pic, cv2.TM_CCOEFF_NORMED)
# # 寻找最优的匹配项  返回相关性最小值 相关性最大值 最小值位置 与最大值位置
# min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
# print(min_val, max_val,min_loc, max_loc)



# 使用ddddocr检测
# 把打乱的数据保存到本地
cv2.imwrite('./jd_wrong_backimage.png', big_image)

# 读取打乱的图片的字节数据  使用ddddocr识别
with open('./jd_wrong_backimage.png', 'rb') as file:
    wrong_backimage_data = file.read()

last_pos_result = docr.slide_match(small_image_data, wrong_backimage_data, simple_target=True)
print(last_pos_result)  # {'target_y': 0, 'target': [112, 36, 151, 75]}

# 检验找到的是不是缺口
# big_image = Image.open('./jd_wrong_backimage.png')
# # # 在大图上进行切割
# wrong_crop_image = big_image.crop(box=last_pos_result.get('target'))
# # # 保存到本地
# wrong_crop_image.save('./wrong_cropimage.png')

slider_btn = browser.find_element(by=By.CSS_SELECTOR, value='.JDJRV-slide-btn')
action = ActionChains(browser)
distanse = last_pos_result.get('target')[0] - pos_result.get('target')[0]
# action.drag_and_drop_by_offset(slider_btn, distanse, 0).perform()

# 模拟人为操作
# 按住滑块
action.click_and_hold(slider_btn)
action.move_by_offset(distanse - 10, 0)
# 停0.2秒
action.pause(0.2)
action.move_by_offset(5, 0)
# 停0.2秒
action.pause(0.2)
action.move_by_offset(3, 0)
# 停0.2秒
action.pause(0.2)
action.move_by_offset(1, 0)
# 停0.2秒
action.pause(0.2)
action.move_by_offset(1, 0)
# 释放鼠标
action.release(slider_btn)
action.perform()

time.sleep(30)
