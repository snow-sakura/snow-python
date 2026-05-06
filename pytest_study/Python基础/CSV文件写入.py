import csv

list1 = [[1, 2, 3], [2, 3, 4], [3, 4, 5], [4, 5, 6], [5, 6, 7]]
with open('../Python基础/list.csv', mode='w', encoding='utf-8', newline='') as f: # 打开或者创建csv文件
    csv_writer = csv.writer(f, delimiter='*') # 获取csv写入器
    for i in list1:
        csv_writer.writerow(i)