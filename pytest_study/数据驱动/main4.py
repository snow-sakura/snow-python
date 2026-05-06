import xlwt

list_data = [
    {"ID":1,"用户名":"user01","密码":"psw01"},
    {"ID":2,"用户名":"user02","密码":"psw02"},
    {"ID":3,"用户名":"user03","密码":"psw03"},
    {"ID":4,"用户名":"user04","密码":"psw04"},
    {"ID":5,"用户名":"user05","密码":"psw05"}
]

## 封装一个文件写入的函数
def write_excel(list_data,excel_path):
    if not isinstance(list_data,list):
        raise Exception("list_data参数必须是列表")
##1、创建一个workbook对象
    workbook = xlwt.Workbook(encoding='utf-8')
##2、创建一个worksheet对象
    worksheet = workbook.add_sheet('工作表')
##3、写入数据
    ## 写入表头
    header = list(list_data[0].keys())
    print(header)
    # worksheet.write(0,0,header[0])
    nums = len(header)
    for i in range(nums):
        worksheet.write(0,i,header[i])
    ## 写入内容
    row_nums = len(list_data)
    for j in range(row_nums):
        print(j)
        values = list(list_data[j].values())
        print( values)
        ## 获取列数
        cols_nums = len(values)
        for x in range(cols_nums):
            worksheet.write(j+1,x,values[x])

##4、保存数据
    workbook.save(excel_path)
write_excel(list_data,'./new_demo.xlsx')