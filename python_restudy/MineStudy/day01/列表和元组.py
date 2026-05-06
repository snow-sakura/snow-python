# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/7 21:50
# @Author   :  snow-sakura
# @File     :  列表和元组.py
# @Software :  PyCharm

## 1.创建一个元组,分别进行索引,添加,长度计算,切片操作
tup1 = (1, "awewe", 3, ["22",22], {"22":"22"}, 6, {90,"22"}, (22,333), [2321,{2212,"232"}], "2131")
print(tup1[0])
print(tup1[-1])
print(tup1[1:3])
print(len(tup1))
tup1 = tup1 + (100,)
print(tup1)
print(len(tup1))
## 2.创建两个元组,进行连接操作
tup2 = (1, "awewe", 3, ["22",22], {"22":"22"}, 6)
tup3 = ({90,"22"}, (22,333), [2321,{2212,"232"}], "2131")
tup4 = tup2 + tup3
print(tup4)
## 3.创建 一个列表和元组,将其连接后打印出来
list1 = [1, "awewe", 3, ["22",22], {"22":"22"}, 6]
tup5 = (90,"22"), (22,333), [2321,{2212,"232"}], "2131"
list1 = list1 + list(tup5)
print(list1) # 这个打印出来的是列表
print(tuple(list1)) # 这个打印出来是元组
print("==============")
tup1 = tuple(list1)
print(tup1) # 这个打印出来是元组
print(list(tup1)) # 这个打印出来是列表