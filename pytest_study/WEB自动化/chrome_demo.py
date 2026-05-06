## 谷歌浏览器操作
from selenium import webdriver

## 创建一个谷歌浏览器实例
driver = webdriver.Chrome(executable_path=r"D:\DevOps\BrowserDriver\chrome\chromedriver.exe")

## 访问百度首页
driver.get('https://www.baidu.com/')

## 关闭浏览器
driver.quit()