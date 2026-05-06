# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/16 13:09
# @Author   :  snow-sakura
# @File     :  软件测试-UI 测试.py
# @Software :  PyCharm

# 1.Selenium 中隐式等待 (Implicit Wait) 和显式等待 (Explicit Wait) 的区别？
# 隐式等待: 设置一个全局等待时间，当元素不存在时，selenium会每隔一段时间去查找元素，直到找到元素或者超过设置的时间，selenium会抛出异常。
# 显式等待: 显式等待是设置一个等待时间，当元素不存在时，selenium会每隔一段时间去查找元素，直到找到元素或者超过设置的时间，selenium会返回元素。
# （如 presence_of_element_located, element_to_be_clickable）进行等待。它更灵活、更智能，推荐使用 WebDriverWait 配合 ExpectedConditions

# 2.自动化测试中遇到元素定位不到（NoSuchElementException）通常有哪些原因？如何解决？
#   1. 元素可能没有加载完成，需要等待元素加载完成。可进行添加显示等待时间  WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'element_id')))
#   2. 元素可能被其他元素遮挡，需要调整定位方式或坐标。
#   3. 元素可能在页面加载完成后才可见，需要调整定位方式或坐标。
#   4. 比如页面有 iframe，需要切换到 iframe 中。
#   5. 元素可能在一些弹窗中,比如 alert
#   6. 元素定位写错,然后元素属性是动态的比如一些 id
# 使用显式等待代替强制等待。
# 使用 driver.switch_to.frame() 切换上下文。
# 使用绝对路径或包含文本的相对路径定位。多重定位方式组合
# 尝试使用 JavaScript 执行点击：driver.execute_script("arguments[0].click();", element)

# 3.请简述 Page Object Model (POM) 设计模式的核心思想及其优势。
# POM 的核心思想是把页面元素封装成对象，对象中包含元素定位方式、元素属性、元素操作方法。测试脚本只调用这些方法，不直接操作底层驱动。
# 优势：
# 代码复用：多个测试用例可以共用一个页面类。
# 易维护：如果页面元素发生变化，只需修改对应的页面类，无需修改所有测试脚本。
# 可读性高：测试脚本逻辑清晰，像业务语言一样（如 login_page.login(user, pwd)）。