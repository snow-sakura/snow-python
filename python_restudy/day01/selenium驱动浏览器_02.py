# 导入驱动器
import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
# 根据设置的驱动 驱动打开浏览器
# Selenium 4.0+ 版本中不需要设置驱动器环境的   4.0的时候是需要配置chromedriver


browser = webdriver.Chrome()
# 加载网址
browser.get('https://pvp.qq.com/web201605/herolist.shtml')

# 数据解析的方式： 正则表达式  CSS选择器[beautifulsoup4]  xpath[lxml]
# 还是使用之前的解析方式 获取数据资源
# 获取页面数据
page_data = browser.page_source  # 等价于requests中响应结果中的  text
# print(page_data)

# selenium自己也封装了获取数据的方式
'''
find_element(by, vlaue)  获取满足指定方式的第一个元素
find_elements(by, value) 获取满足指定方式的所有元素
by就是获取元素的方式，方式是被封装在一个By类中的
        ID 根据ID属性值获取
        CLASS_NAME 根据类名来获取
        CSS_SELECTOR 根据选择器获取
        XPATH 根据xpath路径来获取
value就是该方式的值
'''
# 获取所有的英雄
# 万能键 alt+回车
# hero_list = browser.find_elements(by=By.CSS_SELECTOR, value='.herolist > li')
# print(len(hero_list))  # 114
time.sleep(2)  # 静等页面加载完成

# 获取所有的英雄
hero_list = browser.find_elements(by=By.XPATH, value='//ul[@class="herolist clearfix"]/li')
print(len(hero_list))
print(browser.window_handles)

# 获取鼠标对象
action = ActionChains(browser)

# 交互操作
for li in hero_list:
    # 在li标签上获取英雄名称
    # .// 在li这个当前标签的基础上进行查找   如果没有这个点的话  就表示参照基础是浏览器的整个页面
    hero_name = li.find_element(by=By.XPATH, value='.//img').get_attribute('alt')
    print(hero_name)

    # li.click()  # 进行鼠标点击操作
    action.click(li).perform()
    # 打开一个新的窗口 展示新的页面
    print(browser.window_handles)  # 存放当前所有的窗口标识符  是一个列表类型的数据 新打开一个窗口在末尾追加一个标识
    # 窗口的切换
    browser.switch_to.window(browser.window_handles[-1])
    # 休眠一下 等待加载数据
    time.sleep(2)
    # 获取所有的技能  selenium  不能获取隐藏的数据  display:none
    # skill_bs = browser.find_elements(by=By.CSS_SELECTOR, value='.skill-name > b')
    # 获取标签的内容  标签.text
    # skill_names = [b.text for b in skill_bs]
    # print(skill_names)  # ['稍微摸鱼一下', '', '', '', '']
    # action.scroll()
    # 获取技能图标
    skill_ul = browser.find_element(by=By.CSS_SELECTOR, value='.skill-u1')
    print(skill_ul.rect)  # 获取标签的坐标信息
    # 控制鼠标向下偏移  因为滚轮上下滚动 横向不用偏移  只管纵向
    action.scroll_by_amount(0, int(skill_ul.rect.get('y'))).perform()

    # time.sleep(10)

    # 获取所有的技能图片标签
    skill_imgs = browser.find_elements(by=By.CSS_SELECTOR, value='.skill-u1 > li')
    # 遍历
    for i, li in enumerate(skill_imgs):
        # action.move_to_element(li) 添加了一个行为  通知操作 通知有一个移动行为
        # perform() 执行操作
        try:
            action.move_to_element(li).perform()
            # 获取这个技能图表对应的技能名称
            skill_name = browser.find_element(by=By.CSS_SELECTOR, value=f'.skill-show > .show-list:nth-child({i+1}) > .skill-name > b').text
            print(skill_name)
        except Exception as e:
            pass

    # 关闭窗口
    browser.close()
    # 切换回第一页
    browser.switch_to.window(browser.window_handles[0])


time.sleep(10)

# 操作完毕 关闭浏览器
browser.close()

