##WEB自动化的基础封装

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys

class WebBase():

    ## 需要驱动
    def __init__(self, driver):
        self.driver = driver

    ## 打开 URL
    def get_url(self, url):
        '''打开浏览器地址'''
        self.driver.get(url)
        self.driver.maximize_window() ## 浏览器最大化
        self.driver.implicitly_wait(15)  # 增加隐式等待时间到 15 秒

    ## 元素定位
    def find_elememnt(self,loc):
        '''定位元素方法'''
        try:
            if isinstance(loc,list):
                loc = tuple(loc)
            if not isinstance(loc, tuple):
                print("loc参数类型错误，必须是元组或列表类型！")
            print("正在定位元素信息：定位方式->%s,value值->%s" % (loc[0],loc[1]))
            ele = WebDriverWait(self.driver,10,0.5).until(EC.presence_of_element_located(loc))
            print("定位元素{}成功！".format(loc))
            return ele
        except TimeoutException as e:
            print("定位元素{}失败！", loc)
            raise  e

    ## 元素操作
    def send_keys(self,loc,text,):
        '''输入内容方法'''
        try :
            ele = self.find_elememnt(loc)
            ele.send_keys(text)
            print("send keys {} 成功！".format(text))
        except Exception as e:
            print("send keys {} 失败！".format(text))
            raise e

    def click(self,loc):
        '''点击方法'''
        try :
            ele = self.find_elememnt(loc)
            ele.click()
            print("click {} 成功！".format(loc))
        except Exception as e:
            print("click {} 失败！".format(loc))
            raise e
    
    def send_keys_and_enter(self, loc, text):
        '''输入内容并按 Enter 键的方法'''
        try:
            ele = self.find_elememnt(loc)
            ele.send_keys(text)
            ele.send_keys(Keys.ENTER)  # 模拟按 Enter 键
            print("send keys {} 并按 Enter 键成功！".format(text))
        except Exception as e:
            print("send keys {} 并按 Enter 键失败！".format(text))
            raise e