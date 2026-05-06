## 逻辑层 封装 bing 首页

from PO模式.BasePage.webbase import WebBase
from selenium import webdriver

class HomePage(WebBase):
    
    # 类变量，用于存储 driver 实例
    _driver = None

    @classmethod
    def setup_driver(cls):
        '''初始化 driver（类方法，可在测试类中调用）'''
        if cls._driver is None:
            cls._driver = webdriver.Chrome(executable_path=r"D:\DevOps\BrowserDriver\chrome\chromedriver.exe")
        return cls._driver
    
    @classmethod
    def teardown_driver(cls):
        '''关闭 driver（类方法，可在测试类中调用）'''
        if cls._driver is not None:
            cls._driver.quit()
            cls._driver = None

    loc_input = ("id","sb_form_q")
    loc_button = ("id","sb_form_go")
    # loc_tob_head_title = ("xpath","//*[@id='b_tween']/a[1]")
    loc_tob_head_title = ("xpath",".//a[text()='必应上的热点']")
    loc_image = ("xpath",".//a[text()='图片']")
    loc_video = ("xpath",".//a[text()='视频']")
    loc_language = ("xpath",".//a[text()='翻译']")
    loc_map = ("xpath",".//a[text()='地图']")

    def __init__(self,driver):
        '''首页'''
        super().__init__(driver)
        self.get_url("https://cn.bing.com/")

    def search_info(self,info):
        '''搜索功能'''
        ## 输入文本并回车
        self.send_keys_and_enter(self.loc_input, info)

    def goto_tob_head_title(self):
        '''点击必应上的热点'''
        self.click(self.loc_tob_head_title)

    def goto_image(self):
        '''点击首页图片'''
        self.click(self.loc_image)

    def goto_video(self):
        '''点击首页视频'''
        self.click(self.loc_video)

    def goto_language(self):
        '''点击首页翻译'''
        self.click(self.loc_language)

    def goto_map(self):
        '''点击首页地图'''
        self.click(self.loc_map)

# if __name__ == '__main__':
    # from selenium import webdriver
    # driver = webdriver.Chrome(executable_path=r"D:\DevOps\BrowserDriver\chrome\chromedriver.exe")
    # home = HomePage(driver)
    # home.search_info("selenium")
    # home.goto_tob_head_title()
    # home.goto_image()
    # home.goto_video()
    # home.goto_language()
    # home.goto_map()
