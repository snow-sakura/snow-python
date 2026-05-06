import json
import os
import uuid
# from pickle import FALSE

import pytest
from filelock import FileLock
# from 接口自动化实战.爬虫图片_ehentai import session
#

# ## 标题自定义
# def pytest_html_report_title(report):
#     report.title = "snow-test-report"
#
# ## 环境部分自定义
# ## 用例运行前
# def pytest_configure(config):
#     config._metadata["其他环境1"] = "无网环境1"
#     config._metadata["其他环境2"] = "无网环境2"
#
# ## 用例运行后
# @pytest.hookimpl(tryfirst=True)
# def pytest_sessionfinish(session, exitstatus):
#     session.config._metadata["其他环境3"] = "联网环境3"
#     session.config._metadata["其他环境4"] = "联网环境4"
#
# ## 摘要信息
# from py.xml import html
# def pytest_html_results_summary(prefix, summary, postfix):
#     prefix.extend([html.p("自动化测试工程师1：工具人1")])
#     prefix.extend([html.p("自动化测试工程师2：工具人2")])
#
# ## 测试结果
# from datetime import datetime
#
# def pytest_html_results_table_header(cells):
#     cells.insert(1, html.th("description")) # 插入列 1代表列的索引 如0,1,2
#     cells.insert(2, html.th("Time"))
#     cells.pop()
#
# def pytest_html_results_table_row(report, cells):
#    if hasattr(report, "description"):
#        cells.insert(1, html.td(report.description))
#        cells.insert(2, html.td(datetime.utcnow()))
#        cells.pop()
#    else:
#        print("插入测试报告报错：{}".format(report.longreprtext))

# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):  # item是所有的测试用例，call是测试用例的调用结果
#     outcome = yield
#     report = outcome.get_result() # 获取测试用例的测试报告对象，为下面自定义测试报告做铺垫
#     report.description = str(item.function.__doc__) # 修改描述信息，获取测试用例的__doc__，也就是测试函数的注释

from selenium import webdriver

driver = webdriver.Chrome(executable_path=r"D:\DevOps\BrowserDriver\chrome\chromedriver.exe")

## 自定义报告中插入图片截图
def _capture_screenshot():
    """
    截图
    :param base64:
    :return:
    """
    return driver.get_screenshot_as_base64()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    当测试失败的时候，自动截图，展示html
    :param item:
    :param call:
    :return:
    """
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    # 获取调用结果的测试报告，返回一个report对象,report对象的属性包含when(setup,call,teardown三个值)，nodeid(测试用例的名字)，outcome(用例的执行结果,passed.failed)
    extra = getattr(report, "extra", [])
    # when:setup-前置的结果，call-测试用例的调用结果，teardown-后置的结果
    if report.when == "call" or report.when == "setup":
        # always add url to report
        # extra.append(pytest_html.extras.url(""))
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            print(report)
            image_name = report.nodeid.replace("::", "_") + ".png"
            # 开始截图
            screen_img = _capture_screenshot()
            # 测试报告增加失败截图
            if image_name:
                # html = '<div><img src="data:image/png;base64,{}" alt="screenshot" style="width:600" "onclock=window.open(this.src)" align="right"></div>'
                html = ('<div><img src="data:image/png;base64,{}" alt="screenshot" style="width:600px; height:auto; max-height:400px; object-fit:contain; cursor:pointer;" '
                        'onclick="window.open(this.src)" align="right"></div>').format(screen_img)
            # only add addtional html on failure
            extra.append(pytest_html.extras.html(html))
        report.extra = extra








# @pytest.fixture(scope="session")
# def login(tmp_path_factory,worker_id):
#     # print("这是登录方法")
#     # session_id = str(uuid.uuid1())
#     # yield session_id
#     if worker_id == 'master':
#         # 伪代码 获取登录ID
#         uuid_value = str(uuid.uuid1())
#         print("fixture:请求登录接口，获取token", uuid_value)
#         os.environ["token"] = uuid_value
#         return uuid_value
#     root_temp_dir = tmp_path_factory.getbasetemp().parent
#     fn = root_temp_dir / "data.json"
#     with FileLock(str(fn)+".lock"):
#         if fn.is_file():
#             token = json.loads(fn.read_text())
#             print("读取文件的token:{}".format(token))
#         else:
#             # 伪代码 获取登录ID
#             token = str(uuid.uuid1())
#             print("fixture:请求登录接口，获取token", token)
#             fn.write_text(json.dumps(token))
#             print("首次运行，token:{}".format(token))
#             os.environ["token"] = token
#     return token

# @pytest.fixture(scope="function")
# def init_function01():
#     print("这是init_function01方法的前置函数")
#     yield
#     print("这是init_function01方法的后置函数")
#
# @pytest.fixture(scope="function")
# def init_function02():
#     print("这是init_function02方法2的前置函数")
#     yield
#     print("这是init_function02方法2的后置函数")
#
# @pytest.fixture(scope="function")
# def init_function03():
#     print("这是init_function03方法3的前置函数")
#     num = 1 + 1
#     yield num
#     print("这是init_function03方法3的后置函数")

# @pytest.fixture(scope="session",autouse= False)
# def init_session():
#     print("会话前置")
#     yield
#     print("会话后置")
#
#
# @pytest.fixture(scope="module")
# def init_module():
#     print("模块前置")
#     yield
#     print("模块后置")
#
# @pytest.fixture(scope="class")
# def init_class():
#     print("类前置")
#     yield
#     print("类后置")
#
# @pytest.fixture(scope="function",name="fun")
# def init_function():
#    print("方法前置")
#    yield
#    print("方法后置")
#
# @pytest.fixture(params=["a","b",{"name":"user1"},{"name":"user2"}],
#                 ids=["one","two","three","four"])
# def demo(request):
#     res = request.param
#     yield res
#
# @pytest.fixture()
# def indirect_demo01(request):
#     user = request.param
#     print("传入的用户名是：{}".format(user))
#     yield user
#
# @pytest.fixture()
# def indirect_demo02(request):
#     userinfo = request.param
#     print("传入的用户姓名是：{}".format(userinfo['user']))
#     print("传入的用户密码是：{}".format(userinfo['password']))
#     yield userinfo
#
# @pytest.fixture()
# def indirect_demo03(request):
#     user = request.param
#     print("传入的用户姓名是：{}".format(user))
#
# @pytest.fixture()
# def indirect_demo04(request):
#     password = request.param
#     print("传入的用户密码是：{}".format(password))
#
#
# @pytest.fixture(scope='function',name="infun")
# def indirect_demo05(request):
#     users = request.param
#     print("传入的元祖数据是：{}".format(users))

# def pytest_configure(config):
#     config.addinivalue_line("markers","smoke:标记为运行冒烟用例")
#     config.addinivalue_line("markers", "success:标记为运行成功用例")
#     config.addinivalue_line("markers", "failed:标记为运行失败用例")
#     config.addinivalue_line("markers", "login:标记为运行登录用例")
#     config.addinivalue_line("markers", "logout:标记为运行退出用例")





