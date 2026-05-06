'''
隐式等待  设置一个时间等待页面加载完成

显式等待 设定的是等待时间与等待条件
    在指定的时候中 查看页面是否有满足指定条件的信息展示 如果有结束等待 获取数据
    否则就会报错：等待超时
'''
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

browser = webdriver.Chrome()
browser.get('https://pvp.qq.com/web201605/herolist.shtml')

# 设置等待时长  隐式等待
browser.implicitly_wait(10)


# 获取页面元素
hero_list = browser.find_elements(by=By.CSS_SELECTOR, value='.herolist > li')
for li in hero_list:
    li.click()  # 点击英雄  进入到详情页
    # 切换窗口
    browser.switch_to.window(browser.window_handles[-1])
    # 设置等待时长 显式等待
    #  创建显式等待对象
    wait = WebDriverWait(browser, 10)
    #  设定等待条件
    wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, '.skill-u1 > li > img')))
    # 获取技能图标的地址
    img_urls = [img.get_attribute('src') for img in browser.find_elements(by=By.CSS_SELECTOR, value='.skill-u1 > li > img')]
    print(img_urls)

    # 关闭详情页
    browser.close()
    # 切换回第一页
    browser.switch_to.window(browser.window_handles[0])

browser.close()