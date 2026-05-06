##写入表格文件

import xlwt

## 创建一个workbook对象 设置编码
workbook = xlwt.Workbook(encoding='utf-8')
print(workbook)

## 创建一个worksheet对象
worksheet = workbook.add_sheet('sheet1')
print(worksheet)

## 写入数据
worksheet.write(0,0,'hello')

## 保存文件
workbook.save('./new1_demo.xlsx')