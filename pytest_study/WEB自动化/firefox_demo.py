## 火狐浏览器操作

from selenium import webdriver

# 创建一个火狐浏览器实例
driver = webdriver.Firefox(executable_path=r'D:\DevOps\BrowserDriver\firefox\geckodriver.exe')

# 打开一个网页
driver.get('https://www.baidu.com/')

# 关闭浏览器
driver.quit()