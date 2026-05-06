"""
快速启动脚本 - 一键运行所有测试
"""
import os
import sys

def main():
    """主函数"""
    print("=" * 60)
    print("WEB自动化测试框架 - 快速启动")
    print("=" * 60)
    
    # 检查依赖
    print("\n[1/4] 检查依赖包...")
    try:
        import openpyxl
        print("✓ openpyxl 已安装")
    except ImportError:
        print("✗ openpyxl 未安装，正在安装...")
        os.system("pip install openpyxl")
    
    try:
        import allure
        print("✓ allure-pytest 已安装")
    except ImportError:
        print("✗ allure-pytest 未安装，正在安装...")
        os.system("pip install allure-pytest")
    
    # 生成测试数据
    print("\n[2/4] 生成测试数据...")
    test_data_script = os.path.join(os.path.dirname(__file__), "test_data", "login_test_data.py")
    
    if os.path.exists(test_data_script):
        # 临时添加路径
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "test_data"))
        try:
            from login_test_data import create_test_data_excel  # type: ignore
            
            create_test_data_excel()
        except ImportError as e:
            print(f"⚠ 导入测试数据模块失败：{e}")
            print("将继续执行测试...")
        except Exception as e:
            print(f"⚠ 生成测试数据失败：{e}")
            print("将继续执行测试...")
    else:
        print("⚠ 测试数据生成脚本不存在")
    
    # 运行测试
    print("\n[3/4] 运行自动化测试...")
    test_script = os.path.join(os.path.dirname(__file__), "test_scripts", "test_login_data_driven.py")
    
    if os.path.exists(test_script):
        print(f"执行测试脚本：{test_script}")
        os.system(f'python "{test_script}"')
    else:
        print(f"✗ 测试脚本不存在：{test_script}")
        return 1
    
    # 完成
    print("\n[4/4] 测试完成！")
    print("=" * 60)
    print("查看测试结果:")
    print("  - 日志文件：logs/ 目录")
    print("  - 测试报告：reports/ 目录")
    print("=" * 60)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
