from selenium.webdriver.common.keys import Keys
import time
from conftest import driver

# 命令行运行:
# pytest -n 3 test_xdistdemo.py  指定运行3个进程
# pytest -n auto test_xdistdemo.py  自动运行
# pytest -v -n test_xdistdemo.py  运行所有用例
# pytest -v -n 3 test_xdistdemo.py  运行指定进程的用例
# pytest -v -n 3 --dist=loadscope .\test_xdistdemo.py  自定义执行模式 --dist=loadscope # 每个worker按类执行
# pytest -v -n 3 --dist=loadfile .\test_xdistdemo.py  自定义执行模式 --dist=loadfile # 每个worker按文件执行
# pytest -v -n 3 --dist=each .\test_xdistdemo.py  自定义执行模式 --dist=each # 每个worker每个用例


class TestCase1():

    def setup(self):
        '''初始化 driver'''
        self.driver = driver
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

    def teardown(self):
        '''测试结束后关闭浏览器'''
        time.sleep(3)  #添加3s秒等待，防止页面加载速度过快，导致元素未找到
        self.driver.quit()

    def test_query01(self):
        '''用例1'''
        self.driver.get("https://cn.bing.com")
        # 找到搜索框并清空
        search_input = self.driver.find_element("id", "sb_form_q")
        search_input.clear()
        # 输入搜索内容并按回车键
        search_input.send_keys("王楚然")
        search_input.send_keys(Keys.ENTER)
        # 添加断言，确保页面标题包含搜索关键词，这样如果搜索失败测试就会报错
        #assert "不存在的关键字" in self.driver.title, f"搜索失败，页面标题为: {self.driver.title}"
        ## 命令行实现xml测试报告
        ## pytest -v .\test_htmlreport.py --junitxml=report/report.xml
        ## cmd实现log测试报告
        ## pytest -v .\test_htmlreport.py --result-log=log/log.txt  ##新版本的已移除
        ## 在线生成的html测试报告
        ## pytest -v .\test_htmlreport.py --pastebin=all

    # def test_query02(self):
    #     '''用例2'''
    #     self.driver.get("https://cn.bing.com")
    #     # 找到搜索框并清空
    #     search_input = self.driver.find_element("id", "sb_form_q")
    #     search_input.clear()
    #     # 输入搜索内容并按回车键
    #     search_input.send_keys("毛晓彤")
    #     search_input.send_keys(Keys.ENTER)
    #
    # def test_query03(self):
    #     '''用例3'''
    #     self.driver.get("https://cn.bing.com")
    #     # 找到搜索框并清空
    #     search_input = self.driver.find_element("id", "sb_form_q")
    #     search_input.clear()
    #     # 输入搜索内容并按回车键
    #     search_input.send_keys("李一桐")
    #     search_input.send_keys(Keys.ENTER)
    #
    # def test_query04(self):
    #     '''用例4'''
    #     self.driver.get("https://cn.bing.com")
    #     # 找到搜索框并清空
    #     search_input = self.driver.find_element("id", "sb_form_q")
    #     search_input.clear()
    #     # 输入搜索内容并按回车键
    #     search_input.send_keys("孟子义")
    #     search_input.send_keys(Keys.ENTER)
    #
    # def test_query05(self):
    #     '''用例5'''
    #     self.driver.get("https://cn.bing.com")
    #     # 找到搜索框并清空
    #     search_input = self.driver.find_element("id", "sb_form_q")
    #     search_input.clear()
    #     # 输入搜索内容并按回车键
    #     search_input.send_keys("田曦薇")
    #     search_input.send_keys(Keys.ENTER)

