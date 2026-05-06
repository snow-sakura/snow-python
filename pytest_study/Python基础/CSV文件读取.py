import csv
with open('../Python基础/file.csv') as f: #打开CSV文件
    csv_reader = csv.reader(f)#获取CSV读取器
    headers = next(csv_reader)#获取表头
    print(headers)
    for row in csv_reader:
        print(row)