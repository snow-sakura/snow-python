# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/8 11:24
# @Author   :  snow-sakura
# @File     :  while 循环.py
# @Software :  PyCharm


# 使用试了循环输出一个字符串的所有字符
i = 0 # 下标
str_val = "Python"
result_list = []
while i < len(str_val):
    print(str_val[i])
    result_list.append(str_val[i])
    i += 1
print(result_list)


str_val1 = "Python"
result_list1 = list(str_val1)  # 一行代码搞定！
result_tuple = tuple(str_val1)
result_ditct = dict(zip(range(len(str_val1)), str_val1))
print("转换后的列表：", result_list1)
print("转换后的列表：", [char for char in str_val1])
print("转换后的元组：", result_tuple)
print("转换后的元组：", tuple(char for char in str_val1))
print("转换后的元组：", (*str_val,))
print("转换后的字典：", result_ditct)
print("转换后的字典：", {i: char for i, char in enumerate(str_val1)})

# while 实现倒序输出一个字符串的所有字符
str_val2 = "Python"
i= len(str_val2)-1 #下标
while i >= 0:
    print(str_val2[i])
    i -= 1
str_val3 = "Python"
print(str_val3[::-1])  # 一步到位
str_val4 = "Python"
for char in reversed(str_val4):
    print(char)
str_val5 = "Python"
result = list(str_val5)
result.reverse()  # 或 result = result[::-1]
print(result)
def reverse_str(s):
    if len(s) == 0:
        return s
    return reverse_str(s[1:]) + s[0]
print(reverse_str("Python"))
str_val6 = "Python"
char_list = list(str_val6)
while char_list:
    print(char_list.pop())  # pop()从末尾弹出

# 写一个冒泡排序程序
list1 = [5, 4, 3, 2, 1]
for i in range(len(list1)):
    for j in range(len(list1) - i - 1):
        if list1[j] > list1[j + 1]:
            list1[j], list1[j + 1] = list1[j + 1], list1[j]
print("=====",list1)

# 列表的浅拷贝和深拷贝
# 浅拷贝：创建新对象，但内部元素仍为原对象引用。修改原对象内部元素会影响拷贝对象。
# 深拷贝：创建新对象及其所有内部元素的副本，修改原对象不影响拷贝对象。
import copy
a = [1, [2, 3]]
b = copy.copy(a) # 浅拷贝
b[1][0] = 22
print(a)
c = copy.deepcopy(a) # 深拷贝
c[1][0] = 88
print(a)
# print(a, b, c)
# print(id(a), id(b), id(c))
#
# # 请解释Python中的列表推导式。
# squares = [x ** 2 for x in range(10)]
# print(squares)
# # 结果：[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
# # 列表推导式是一种简洁的语法，用于创建列表。它允许你通过迭代一个序列并应用一个表达式来生成一个新的列表。
# evens = [x for x in range(10) if x % 2 == 0]
# # 结果：[0, 2, 4, 6, 8]
# print(evens)
# points = [(x, y) for x in range(2) for y in range(2)]
# # 结果：[(0, 0), (0, 1), (1, 0), (1, 1)]
# print( points)

def outer(x):
    def inner(y):
        return x + y  # 引用了外部变量 x
    return inner      # 返回内部函数

add5 = outer(5)
print(add5(3))  # 输出 8


add = lambda x, y: x + y
print(add(2, 3))  # 输出 5
