"""
示例脚本 - 演示如何使用数据驱动测试框架
"""
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from test_data.data_loader import TestDataLoader
from config.log_config import init_logger

def demo_data_loading():
    """演示数据加载"""
    print("\n" + "="*60)
    print("示例 1: 从 Excel 加载测试数据")
    print("="*60)
    
    loader = TestDataLoader()
    
    # 尝试加载 Excel 数据
    try:
        test_cases = loader.load_from_excel("login_test_cases.xlsx")
        print(f"\n成功加载 {len(test_cases)} 条测试用例:\n")
        
        for i, case in enumerate(test_cases[:3], 1):  # 只显示前 3 条
            print(f"{i}. 测试用例：{case['test_case_name']}")
            print(f"   用户名：{case['username']}")
            print(f"   密码：{'*' * len(str(case['password']))}")
            print(f"   预期结果：{'✓ 成功' if case['expected_result'] else '✗ 失败'}")
            print()
        
        return test_cases
    except FileNotFoundError as e:
        print(f"⚠ Excel 文件不存在，请先运行：python test_data/login_test_data.py")
        return []

def demo_logging():
    """演示日志功能"""
    print("\n" + "="*60)
    print("示例 2: 日志系统演示")
    print("="*60)
    
    logger = init_logger("Demo", level=20)
    
    logger.info("这是一条 INFO 级别的日志")
    logger.debug("这是一条 DEBUG 级别的日志（默认不显示）")
    logger.warning("这是一条 WARNING 级别的日志")
    logger.error("这是一条 ERROR 级别的日志")
    
    print(f"\n日志已保存到：{logger.handlers[1].baseFilename}")
    print("可以在 logs/ 目录下查看完整的日志文件")

def demo_quick_start():
    """演示快速启动"""
    print("\n" + "="*60)
    print("示例 3: 快速启动测试")
    print("="*60)
    
    print("""
运行以下命令即可执行所有测试:

方式 1 - 使用快速启动脚本:
    python run_all_tests.py

方式 2 - 直接运行测试脚本:
    python test_scripts/test_login_data_driven.py

方式 3 - 使用 pytest 命令:
    pytest test_scripts/test_login_data_driven.py -v

测试完成后:
- 日志文件在：logs/ 目录
- 测试报告在：reports/ 目录
- HTML 报告会自动在浏览器中打开
    """)

def main():
    """主函数"""
    print("\n" + "="*60)
    print("WEB自动化测试框架 - 功能演示")
    print("="*60)
    
    while True:
        print("\n请选择要演示的功能:")
        print("1. 数据加载演示")
        print("2. 日志系统演示")
        print("3. 快速启动说明")
        print("4. 运行完整测试")
        print("0. 退出")
        
        choice = input("\n请输入选项 (0-4): ").strip()
        
        if choice == "1":
            demo_data_loading()
        elif choice == "2":
            demo_logging()
        elif choice == "3":
            demo_quick_start()
        elif choice == "4":
            print("\n正在运行完整测试...")
            from test_scripts.test_login_data_driven import run_tests
            run_tests()
        elif choice == "0":
            print("\n再见！")
            break
        else:
            print("无效的选项，请重新选择")

if __name__ == "__main__":
    main()
