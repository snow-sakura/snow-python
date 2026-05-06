"""
测试数据加载器 - 从 Excel/CSV读取测试数据
"""
import openpyxl
import os
import json

class TestDataLoader:
    """测试数据加载器"""
    
    def __init__(self, data_dir=None):
        """初始化数据加载器
        
        Args:
            data_dir: 测试数据目录，默认为当前文件的 test_data 目录
        """
        if data_dir is None:
            data_dir = os.path.dirname(__file__)
        self.data_dir = data_dir
    
    def load_from_excel(self, filename, sheet_name=0):
        """从 Excel 文件加载测试数据
        
        Args:
            filename: Excel 文件名
            sheet_name: 工作表名称或索引
            
        Returns:
            list: 测试数据列表，每个元素为字典
        """
        filepath = os.path.join(self.data_dir, filename)
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"测试数据文件不存在：{filepath}")
        
        wb = openpyxl.load_workbook(filepath)
        
        # 获取工作表
        if isinstance(sheet_name, int):
            ws = wb.worksheets[sheet_name]
        else:
            ws = wb[sheet_name]
        
        # 读取数据
        test_cases = []
        headers = None
        
        for row_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
            if row_idx == 1:
                # 第一行作为表头
                headers = row
                continue
            
            # 跳过空行
            if not any(row):
                continue
            
            # 转换为字典
            test_case = {}
            for col_idx, value in enumerate(row):
                if col_idx < len(headers):
                    test_case[headers[col_idx]] = value
            
            test_cases.append(test_case)
        
        print(f"✓ 从 Excel 加载 {len(test_cases)} 条测试用例：{filename}")
        return test_cases
    
    def load_from_json(self, filename):
        """从 JSON 文件加载测试数据
        
        Args:
            filename: JSON 文件名
            
        Returns:
            list: 测试数据列表
        """
        filepath = os.path.join(self.data_dir, filename)
        
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"测试数据文件不存在：{filepath}")
        
        with open(filepath, 'r', encoding='utf-8') as f:
            test_cases = json.load(f)
        
        print(f"✓ 从 JSON 加载 {len(test_cases)} 条测试用例：{filename}")
        return test_cases

# 快捷函数
def get_login_test_data():
    """获取登录测试数据"""
    loader = TestDataLoader()
    try:
        return loader.load_from_excel("login_test_cases.xlsx")
    except FileNotFoundError:
        # 如果 Excel 文件不存在，使用默认数据
        print("⚠ Excel 文件不存在，使用默认测试数据")
        return [
            {
                "username": "admin",
                "password": "Wxh123456",
                "expected_url": "http://8.141.14.188:8080/zentao/my.html",
                "test_case_name": "正常登录",
                "expected_result": True
            }
        ]
