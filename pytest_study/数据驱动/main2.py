## [{'ID':1,'用户名':'user01','密码':'psw01'},{'ID':2,'用户名':'user02','密码':'psw02'},
# {'ID':3,'用户名':'user03','密码':'psw03'},{'ID':4,'用户名':'user04','密码':'psw04'},{'ID':5,'用户名':'user05','密码':'psw05'}]

import xlrd

## 拿表格
def dict_data():
    data = xlrd.open_workbook("./data.xlsx")
    sheet = data.sheet_by_name("Sheet1")
    ## 获取表头
    header = sheet.row_values(0)
    # print(header)
    ## 获取所有行数和列数
    rows = sheet.nrows
    cols = sheet.ncols
    # print(rows,cols) ## 行数和列数
    # if rows > 1: ## 跳过表头
    #     result = [] ## 存放数据
    #     for i in range(1,rows): ## 循环行数
    #         row_data = sheet.row_values(i)
    #         print(row_data)
    #         result.append(dict(zip(header,row_data)))
    #     print(result)
    # else:
    #     print("没有数据")
    # if rows < 1:
    #     print("没有数据")
    # elif rows == 1:
    #     print("只有表头")
    # else:
    #     result = []
    #     for i in range(1,rows):
    #         row_data = sheet.row_values(i)
    #         print(row_data)
    #         result.append(dict(zip(header,row_data)))
    #     print(result)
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

res = dict_data()
print(res)
## 列表[]
## 元祖()
## 字典{}
## 集合{}