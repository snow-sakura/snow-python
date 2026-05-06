"""
测试数据文件 - Excel/CSV格式存储登录测试用例
"""
import openpyxl
import os

# 创建测试数据 - 确保包含所有 8 个测试用例
test_data = [
    ["username", "password", "expected_url", "test_case_name", "expected_result"],
    ["admin", "Wxh123456", "http://8.141.14.188:8080/zentao/my.html", "正常登录", True],
    ["admin", "", "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html", "空密码登录", False],
    ["", "Wxh123456", "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html", "空用户名登录", False],
    ["", "", "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html", "空用户名密码登录", False],
    ["invalid_user", "wrong_password", "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html", "错误凭据登录", False],
    ["Admin", "Wxh123456", "http://8.141.14.188:8080/zentao/my.html", "用户名大小写敏感测试", True],
    ["admin", "Wxh123457", "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html", "错误密码登录", False],
    ["administrator", "Wxh123456", "http://8.141.14.188:8080/zentao/user-login-L3plbnRhby8=.html", "不存在的用户名", False],
]

def create_test_data_excel():
    """创建 Excel 格式的测试数据文件"""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "登录测试用例"
    
    for row in test_data:
        ws.append(row)
    
    # 调整列宽
    ws.column_dimensions['A'].width = 15
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 50
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 15
    
    filepath = os.path.join(os.path.dirname(__file__), "login_test_cases.xlsx")
    wb.save(filepath)
    print(f"✓ 测试数据文件已创建：{filepath}")
    return filepath

if __name__ == "__main__":
    create_test_data_excel()
