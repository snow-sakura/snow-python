# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/7 18:02
# @Author   :  snow-sakura
# @File     :  python 练习.py
# @Software :  PyCharm
#
# 1.用python查看所有的关键字，并默写出10个关键字。import keyword
# keyword.kwlist
import keyword
keyword.kwlist
print(keyword.kwlist)

# 2.分别定义变量a、b、as、As，给其赋值100并打印。
a = 100
b = 100
As = 100
print(a, b, As)
print(type(a), type(b), type(As))
# 3.定义一个变量x，连续赋值3次并打印。
x = 100
x = x
x = x
print(x)
print(type(x))
# 4.用自己的话讲出变量的概念和标识符规则。
# 变量概念：用于存储数据的命名容器
# 标识符规则：由字母、数字、下划线组成，不能以数字开头，不能使用关键字