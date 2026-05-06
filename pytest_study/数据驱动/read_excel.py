import xlrd
import os

## 拿表格
def dict_data(excel_path,sheet_name):
    # 获取当前脚本所在目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # 构建相对于脚本的完整路径
    full_path = os.path.join(current_dir, excel_path)
    print(f"读取 Excel 文件：{full_path}")
    data = xlrd.open_workbook(full_path)
    sheet = data.sheet_by_name(sheet_name)
    ## 获取表头
    header = sheet.row_values(0)
    # print(header)
    ## 获取所有行数和列数
    rows = sheet.nrows
    cols = sheet.ncols
    # print(rows,cols) ## 行数和列数
    if rows <= 1:
        print("没有数据")
    else:
        r = []
        j = 1
        for i in range(rows - 1):
            s = {}
            values = sheet.row_values(j)
            # print(values)
            j = j + 1
            for x in range(cols):
                s[header[x]] = values[x]
            r.append(s)
        return  r