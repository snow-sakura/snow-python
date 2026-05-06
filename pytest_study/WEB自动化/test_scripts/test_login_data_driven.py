"""
数据驱动的登录自动化测试脚本
- 从 Excel 自动读取测试数据
- 实时输出日志到控制台和文件
- 生成 Allure 测试报告
- 自动分类存储测试结果
"""
# type: ignore
import pytest
import sys
import os
from datetime import datetime

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# 导入自定义模块
from login_page import LoginPage, create_driver  # noqa: F401
from test_data.data_loader import get_login_test_data  # noqa: F401
from config.log_config import init_logger, get_logger  # noqa: F401
from config.report_config import init_report, get_report_config  # noqa: F401


class TestLoginDataDriven:
    """数据驱动的登录测试类"""
    
    # 测试配置
    LOGIN_URL = "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html"
    SUCCESS_URL = "http://8.141.14.188:8080/zentao/my.html"
    
    @pytest.fixture(scope="class")
    def driver(self):
        """创建 WebDriver 实例（类级别）"""
        logger = get_logger()
        logger.info("正在创建 WebDriver 实例...")
        
        driver = create_driver()
        yield driver
        
        logger.info("正在关闭 WebDriver 实例...")
        if driver:
            driver.quit()
    
    @pytest.fixture(scope="function")
    def login_page(self, driver):
        """创建 LoginPage 实例（函数级别）"""
        # 每个测试前清除 cookie 和缓存
        driver.delete_all_cookies()
        return LoginPage(driver)
    
    @pytest.mark.parametrize("test_data", get_login_test_data())
    def test_login(self, driver, login_page, test_data, request):
        """
        数据驱动的登录测试
        
        Args:
            test_data: 从 Excel 加载的测试数据字典
        """
        logger = get_logger()
        
        # 提取测试数据
        username = test_data.get("username", "")
        password = test_data.get("password", "")
        expected_url = test_data.get("expected_url", "")
        test_case_name = test_data.get("test_case_name", "未命名测试")
        expected_result = test_data.get("expected_result", False)
        
        # 测试开始日志
        logger.info("=" * 60)
        logger.info(f"开始执行测试用例：{test_case_name}")
        logger.info(f"测试数据 - 用户名：{username}, 密码：{'*' * len(str(password)) if password else '(空)'}")
        logger.info(f"预期结果：{'登录成功' if expected_result else '登录失败'}")
        logger.info("=" * 60)
        
        try:
            # 步骤 1: 打开登录页面
            logger.info(f"[步骤 1] 打开登录页面：{self.LOGIN_URL}")
            login_page.open(self.LOGIN_URL)
            logger.info("✓ 页面已打开")
            
            # 步骤 2: 执行登录操作
            logger.info(f"[步骤 2] 执行登录 - 用户名：{username}")
            login_page.login(username, password)
            logger.info("✓ 登录操作已完成")
            
            # 步骤 3: 获取实际结果
            current_url = login_page.get_current_url()
            is_logged_in = login_page.is_logged_in(self.SUCCESS_URL)
            error_message = login_page.get_error_message()
            
            logger.info(f"[步骤 3] 验证结果")
            logger.info(f"  - 当前 URL: {current_url}")
            logger.info(f"  - 是否登录成功：{is_logged_in}")
            if error_message:
                logger.info(f"  - 错误信息：{error_message}")
            
            # 步骤 4: 断言验证
            logger.info(f"[步骤 4] 执行断言验证")
            
            if expected_result:
                # 预期登录成功
                assert is_logged_in, f"{test_case_name}: 登录应成功但失败"
                assert current_url == self.SUCCESS_URL, \
                    f"{test_case_name}: URL 不匹配，期望：{self.SUCCESS_URL}, 实际：{current_url}"
                logger.info("✓ 断言通过 - 登录成功验证通过")
            else:
                # 预期登录失败
                assert not is_logged_in, f"{test_case_name}: 登录不应成功"
                logger.info("✓ 断言通过 - 登录失败验证通过")
            
            # 测试成功
            logger.info("=" * 60)
            logger.info(f"✓ 测试用例执行成功：{test_case_name}")
            logger.info(f"实际结果：{'登录成功' if is_logged_in else '登录失败'}")
            logger.info("=" * 60)
            
            # 打印到控制台
            print(f"\n{'='*60}")
            print(f"✓ 测试通过：{test_case_name}")
            print(f"  用户名：{username}")
            print(f"  结果：{'登录成功' if is_logged_in else '登录失败'}")
            print(f"  URL: {current_url}")
            print(f"{'='*60}\n")
            
        except AssertionError as e:
            # 断言失败
            logger.error("=" * 60)
            logger.error(f"✗ 测试用例执行失败：{test_case_name}")
            logger.error(f"失败原因：{str(e)}")
            logger.error("=" * 60)
            
            print(f"\n{'='*60}")
            print(f"✗ 测试失败：{test_case_name}")
            print(f"  失败原因：{str(e)}")
            print(f"{'='*60}\n")
            
            raise
        
        except Exception as e:
            # 其他异常
            logger.exception("=" * 60)
            logger.exception(f"✗ 测试过程中发生异常：{test_case_name}")
            logger.exception(f"异常类型：{type(e).__name__}")
            logger.exception(f"异常信息：{str(e)}")
            logger.exception("=" * 60)
            
            print(f"\n{'='*60}")
            print(f"✗ 测试异常：{test_case_name}")
            print(f"  异常：{type(e).__name__} - {str(e)}")
            print(f"{'='*60}\n")
            
            raise


def run_tests():
    """运行测试并生成报告"""
    # 初始化日志
    logger = init_logger("LoginTest", level=20)  # INFO level
    logger.info("开始执行数据驱动登录测试...")
    
    # 初始化报告配置
    report_config = init_report()
    results_dir = report_config.create_results_dir("login_test")
    logger.info(f"Allure 结果目录：{results_dir}")
    
    # 构建 pytest 命令
    current_dir = os.path.dirname(os.path.abspath(__file__))
    test_file = os.path.join(current_dir, "test_login_data_driven.py")
    
    # pytest 参数
    args = [
        test_file,
        "-v",  # 详细输出
        "--tb=short",  # 简洁的错误追踪
        f"--alluredir={results_dir}",  # Allure 结果目录
        "-s",  # 不捕获标准输出
        "-o", "log_cli=true",  # 实时日志输出
        "-o", "log_cli_level=INFO",
        "-o", f"log_file={os.path.join(current_dir, 'logs', 'pytest_%Y%m%d_%H%M%S.log')}",
        "-p", "no:warnings",  # 禁用警告
    ]
    
    logger.info(f"执行 pytest 命令：pytest {' '.join(args)}")
    
    # 执行测试
    exit_code = pytest.main(args)
    
    # 生成 HTML 报告
    logger.info("正在生成 HTML 测试报告...")
    html_report_dir = report_config.generate_html_report(results_dir, "login_test_report")
    
    if html_report_dir:
        logger.info(f"✓ HTML 报告已生成：{html_report_dir}")
        logger.info(f"请在浏览器中打开：file:///{os.path.join(html_report_dir, 'index.html')}")
        
        # 尝试自动打开报告
        try:
            report_config.open_report_in_browser(html_report_dir)
        except Exception as e:
            logger.warning(f"无法自动打开报告：{e}")
            logger.info(f"请手动打开：{os.path.join(html_report_dir, 'index.html')}")
    else:
        logger.error("✗ HTML 报告生成失败")
        logger.error("请检查是否安装了 Allure CLI 工具")
        logger.error("下载地址：https://github.com/allure-framework/allure2/releases")
    
    # 总结
    logger.info("=" * 60)
    logger.info("测试执行完成")
    logger.info(f"退出码：{exit_code}")
    logger.info(f"测试报告：{html_report_dir if html_report_dir else '生成失败'}")
    logger.info("=" * 60)
    
    return exit_code


if __name__ == "__main__":
    # 运行测试
    exit_code = run_tests()
    sys.exit(exit_code)
