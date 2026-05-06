## 读取测试数据表格文件

import xlrd

##1、拿到book对象
data = xlrd.open_workbook('./data.xlsx')
print(data)

##2、通过book对象拿到sheet对象  sheet为excel中的一个工作表
## 方式一
sheet = data.sheets()[0] ## 通过sheet的索引拿到sheet对象
print(sheet)
## 方式二
sheet = data.sheet_by_index(0) #索引从0开始，第一个sheet为0
print(sheet)
## 方式三
sheet = data.sheet_by_name('Sheet1') ## 通过sheet的名称拿到sheet对象
print(sheet)

## 获取所有工作表sheet的名称
sheetNames = data.sheet_names()
print(sheetNames)  #我的excel文件中有1个sheet，所以结果为：['Sheet1']

## 查看sheet是否导入成功
state = data.sheet_loaded('Sheet1')
print(state)

##3、获取sheet的行数和列数
nrows = sheet.nrows ## 行数
print(nrows)
row1 = sheet.row(0) #获取第一行数据,也就是表格的第一行表头
print(row1)
row2 = sheet.row(1) #获取第二行数据,也就是表格的第二行，除去表头行的第一行数据
print(row2)
row3 = sheet.row_slice(1) #获取第二行数据，切片方式
print(row3)
## 获取行的长度
lens = sheet.row_len(1) ## 获取第二行数据长度
print(lens)
## 获取单元格类型
types = sheet.row_types(2,start_colx=1,end_colx=3) ##第二行数据，从第1列开始，到第3列结束的单元格类型
print(types)
## 获取单元格的值
values = sheet.row_values(2,start_colx=1,end_colx=3) ##第二行数据，从第1列开始，到第3列结束的列数据
print(values)

##4、获取sheet的列数
cols = sheet.ncols ## 列数
print(cols)

##获取第一列数据，也就是表格第一列
col1 = sheet.col(0)
print(col1)
col2 = sheet.col(1)
print(col2)
col3 = sheet.col(2)
print(col3)
## 获取列的第二列第三行到第五行数据
col1 = sheet.col(1,start_rowx=3,end_rowx=5)
print(col1)
## 获取列的第二列第三行到第五行数据
col2 = sheet.col_slice(1,start_rowx=3,end_rowx=5)
print(col2)
## 获取列的第二列第三行到第五行数据类型
col3_type = sheet.col_types(1,start_rowx=3,end_rowx=5)
print(col3_type)
## 获取列的第二列第三行到第五行数据值
col4_values = sheet.col_values(1,start_rowx=3,end_rowx=5)
print(col4_values)

##5、获取单元格数据
cell = sheet.cell(2,1)
print(cell)
cell_type = sheet.cell_type(2,1)
print(cell_type)
cell_value = sheet.cell_value(2,1)
print(cell_value)