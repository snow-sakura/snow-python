# 把库先导入
from selenium import webdriver
import random, time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import openpyxl

# 创建工作簿对象
workbook = openpyxl.Workbook()
# 获取工作表
worksheet = workbook['Sheet']  # type: openpyxl.workbook.workbook.Worksheet
# 添加标题
worksheet.append(('标题', '价格', '店铺名称', '评论人数', '商品标签'))

# 利用驱动器 启动浏览器
browser = webdriver.Chrome()
# 最大化
browser.maximize_window()
# 打开网址
browser.get('https://www.jd.com')
# 时间休眠
time.sleep(random.randint(2, 4))
# 定位到输入框
search_input = browser.find_element(by=By.ID, value='key')
# 输入数据
search_input.send_keys('苹果笔记本')
# 传递回车键
search_input.send_keys(Keys.RETURN)

# 时间休眠 等待加载商品信息
time.sleep(random.randint(2, 4))
# 定位到京东物流标签
# jd_shop = browser.find_element(by=By.CSS_SELECTOR, value='a[data-field="shop"]')
js_shop = browser.find_element(by=By.XPATH, value='//a[@data-field="shop"]')
js_shop.click()

# 加载时间
time.sleep(random.randint(2, 4))

while True:
    # 定位到下一页
    next_btn = browser.find_element(by=By.CSS_SELECTOR, value='.pn-next')
    # print(next_btn.rect)  {'height': 38, 'width': 85, 'x': 673.421875, 'y': 5591}
    # 滚动
    action = ActionChains(browser)
    action.scroll_by_amount(0, next_btn.rect.get('y')).perform()
    # 滚动加载数据的时间
    time.sleep(random.randint(2, 4))
    # 用代码刷新页面
    browser.refresh()
    # 滚动加载数据的时间
    time.sleep(random.randint(2, 4))
    # 获取商品列表
    goods_list = browser.find_elements(by=By.CSS_SELECTOR, value='.gl-warp > li')
    print(len(goods_list))
    # 获取每个商品的信息
    for i, li in enumerate(goods_list):
        print(f'第{i+1}个商品')
        # 先检查是不是广告  在li中获取 类为p-promo-flag的标签  获取不到 要报错 做一个异常处理
        try:
            cd = li.find_element(by=By.CSS_SELECTOR, value='.p-promo-flag')
        except Exception as e:
            # print('--------', e)
            # 不是广告的商品了 获取相应的数据
            # 商品标题
            goods_name = li.find_element(by=By.CSS_SELECTOR, value='.p-name-type-2 > a > em').text
            print(goods_name)
            # 商品价格
            goods_price = li.find_element(by=By.CSS_SELECTOR, value='.gl-i-wrap > .p-price > strong >i').text
            print(goods_price)
            # 店铺名称
            shop_name = li.find_element(by=By.CSS_SELECTOR, value='.hd-shopname').text
            print(shop_name)
            # 评论人数
            comment_num = li.find_element(by=By.CSS_SELECTOR, value='.p-commit > strong > a').text
            print(comment_num)
            # 商品标签icon 一个商品是有多个标签的  把标签使用/分割  自营/优惠400-100/
            icons = li.find_elements(by=By.CSS_SELECTOR, value='.p-icons > i')
            goods_icon = '/'.join([icon.text for icon in icons])
            print(goods_icon)
            worksheet.append((goods_name, goods_price, shop_name, comment_num, goods_icon))
            workbook.save('./jd.xlsx')
            # print(goods_name, goods_price, shop_name, goods_icon)
    # 点击下一页
    # 获取class属性  查看里面有没有disabled
    next_btn = browser.find_element(by=By.CSS_SELECTOR, value='.pn-next')
    class_name = next_btn.get_attribute('class')
    if 'disabled' in class_name:
        break # 结束整个循环
    else:
        next_btn.click()
        # 给下一页一个加载时间
        time.sleep(random.randint(2, 4))

