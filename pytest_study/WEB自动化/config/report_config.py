"""
Allure 测试报告配置
"""
import os
import subprocess
from datetime import datetime

class ReportConfig:
    """测试报告配置类"""
    
    def __init__(self, report_dir=None):
        """初始化报告配置
        
        Args:
            report_dir: 报告目录，默认为当前文件的 reports 目录
        """
        if report_dir is None:
            report_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
        
        # 确保报告目录存在
        os.makedirs(report_dir, exist_ok=True)
        
        self.report_dir = report_dir
        self.results_dir = None
        self.html_report_dir = None
    
    def create_results_dir(self, test_name="test"):
        """创建测试结果目录（Allure 结果）
        
        Args:
            test_name: 测试名称
            
        Returns:
            str: 结果目录路径
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.results_dir = os.path.join(self.report_dir, f"{test_name}_results_{timestamp}")
        os.makedirs(self.results_dir, exist_ok=True)
        return self.results_dir
    
    def generate_html_report(self, results_dir=None, report_name="report"):
        """生成 HTML 格式的测试报告
        
        Args:
            results_dir: Allure 结果目录，如果为 None 则使用最近的结果目录
            report_name: 报告名称
            
        Returns:
            str: HTML 报告目录路径
        """
        if results_dir is None:
            # 查找最近的结果目录
            results_dir = self._get_latest_results_dir()
        
        if results_dir is None or not os.path.exists(results_dir):
            print("⚠ 未找到 Allure 结果目录，无法生成报告")
            return None
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.html_report_dir = os.path.join(self.report_dir, f"{report_name}_{timestamp}")
        
        try:
            # 使用 allure 命令生成报告
            # 直接使用已知的 allure 路径
            allure_cmd = r"D:\DevOps\Apache\allure-2.38.1\bin\allure.bat"
            
            if not os.path.exists(allure_cmd):
                # 如果路径不存在，尝试从 PATH 查找
                import shutil
                allure_cmd = shutil.which("allure")
            
            if not allure_cmd:
                print("✗ 未找到 allure 命令")
                return None
            
            cmd = [allure_cmd, "generate", results_dir, "-o", self.html_report_dir, "--clean"]
            print(f"正在执行命令：{' '.join(cmd)}")
            result = subprocess.run(cmd, check=True)
            print(f"✓ HTML 报告已生成：{self.html_report_dir}")
            return self.html_report_dir
        except subprocess.CalledProcessError as e:
            print(f"✗ 生成 HTML 报告失败：{e}")
            return None
        except Exception as e:
            print(f"✗ 生成 HTML 报告时发生未知错误：{e}")
            return None
    
    def _get_latest_results_dir(self):
        """获取最新的结果目录"""
        if not os.path.exists(self.report_dir):
            return None
        
        # 查找所有 results_或*_results_开头的目录
        results_dirs = []
        for name in os.listdir(self.report_dir):
            full_path = os.path.join(self.report_dir, name)
            if os.path.isdir(full_path):
                # 匹配 test_results_ 或 *_results_ 模式
                if "_results_" in name or name.startswith("test_results_"):
                    results_dirs.append(full_path)
        
        if not results_dirs:
            return None
        
        # 返回最新的目录（按修改时间排序）
        latest_dir = max(results_dirs, key=os.path.getmtime)
        return latest_dir
    
    def open_report_in_browser(self, report_dir=None):
        """在浏览器中打开测试报告
        
        Args:
            report_dir: 报告目录，如果为 None 则使用最近的 HTML 报告
        """
        import webbrowser
        
        if report_dir is None:
            report_dir = self.html_report_dir
        
        if report_dir is None:
            report_dir = self._get_latest_results_dir()
        
        if report_dir and os.path.exists(report_dir):
            index_html = os.path.join(report_dir, "index.html")
            if os.path.exists(index_html):
                webbrowser.open(f"file:///{index_html}")
                print(f"✓ 已在浏览器中打开报告：{index_html}")
                return True
        
        print("⚠ 未找到可打开的报告文件")
        return False

# 全局报告配置
_global_config = None

def init_report():
    """初始化全局报告配置"""
    global _global_config
    _global_config = ReportConfig()
    return _global_config

def get_report_config():
    """获取全局报告配置"""
    global _global_config
    if _global_config is None:
        return init_report()
    return _global_config
