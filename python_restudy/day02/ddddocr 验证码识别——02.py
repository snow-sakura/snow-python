import time

import ddddocr

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()
browser.get('http://stu.1000phone.net/login')

time.sleep(2)
code_img = browser.find_element(by=By.CSS_SELECTOR, value='.code')
# 可以把标签存储成本地图片
code_img.screenshot('./code.png')

# 把标签设置为图片后 获取图片的字节数据
img_data = code_img.screenshot_as_png
# print(img_data)

# 字节数据对应的base64编码的结果
'''
base64编码方式  针对于字节数据进行编码的  网络上传递图片等字节数据时 一般会对数据进行编码 便于传递
'''
# img_b64data = code_img.screenshot_as_base64
# # print(img_b64data)
# # 解码
# import base64
# with open('./code1.png', 'wb') as file:
#     file.write(base64.b64decode(img_b64data))


# 创建ddddocr解析对象
ocr = ddddocr.DdddOcr(show_ad=False)
# 识别图片数据
res = ocr.classification(img_data)
print(res)
