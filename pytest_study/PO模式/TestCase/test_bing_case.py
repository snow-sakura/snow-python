## 业务层
from PO模式.PageObject.homePage import HomePage

class TestCase():

    def setup_method(self, method):
        '''每个测试方法执行前调用'''
        self.driver = HomePage.setup_driver()

    def teardown_method(self, method):
        '''每个测试方法执行后调用'''
        # HomePage.teardown_driver()  # 临时注释，方便查看测试结果
        pass


    def test_bing_case01(self):
        '''测试用例-bing 查询功能'''
        home = HomePage(self.driver)
        home.search_info("selenium")
    
    def test_bing_case02(self):
        '''测试用例 - 必应上的热点'''
        home = HomePage(self.driver)
        home.goto_tob_head_title()
    
    def test_bing_case03(self):
        '''测试用例 - 必应上的图片'''
        home = HomePage(self.driver)
        home.goto_image()
