# 1文件的读取
# -*- coding: utf-8 -*-
# 打开文件，读取内容，关闭文件
# f = open('../Python基础/test.txt', mode='r', encoding='utf-8')  # 打开文件，返回一个文件对象
# content1 = f.read()  # 读取文件内容，返回一个字符串

# 按行读取文件
# content2 = f.readline(5)  # 读取文件的一行，返回一个字符串

# 全部按行读取
# content3 = f.readlines()  # 读取文件的所有行，返回一个列表，每行作为一个元素

# print(content1)
# print(content2)
# print(content3)
# f.close()  # 关闭文件

# 2with读取文件
# with open('../Python基础/test.txt', mode='r', encoding='utf-8') as f:
#     content = f.readline()
#     print(content)
#3循环读取文件
# with open('../Python基础/test.txt', mode='r', encoding='utf-8') as f:
#     for line in f:
#         print(line.strip())  # strip()方法去掉字符串两端的空白字符