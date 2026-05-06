# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/7 18:08
# @Author   :  snow-sakura
# @File     :  数字和字符串.py
# @Software :  PyCharm

# 列表
list1 = [1, 2, 3, 4, 5]
list2 = list(range(1, 6))
print(list1)
print(list2)

a = 15 // 2
print(a)

k = int(3.54)
print(k)

m = float(4)
print(m)

n = complex(5.4)
print(n)

str1 = 'hello world'
print(str1.upper())
print(str1.lower())


# 找出朋友(friends)中的魔鬼(fiend）
s = "friends"
print(s[::-1])
print(s.replace('r',''))
# 简单方法：直接替换字符
print(s.replace('r', '').replace('s', ''))
# 输入一个字符串，用一条语句将其输出顺序进行调换
s = "sweiwifdsif"
print(s[::-1])
print(len(s))
s = list(s)

# 输入一个字符串str，输出其长度;返回 str1 在 str 里面出现的次数;以 str1 为分隔符截取字符串
str = "abcdabkrajb"
print(len(str))
print(str.count('a'))
print(str.split('a'))

# 输入一个字符串'abcdabkrajb'，分别求出'ab'出现的次数和'e’出现的次数。
str = "abcdabkrajb"
print(str.count('ab'))
print(str.count('e'))
# 直接定义一个字符串'adckdnlad'，分别打印出以d分割的字符串的第二部分和第三部分。
str = "adckdnlad"
print(str.split('d')[1])
# 任意定义一个字符串，截取其第3到第5个字符，判断其中是否只包含数字，输出true和false，然后将其和'hello’字符串连接起来打印输出。
str = "1g2fda3ad45d6sad789ss"
print(str[2:5].isdigit())
print(str + 'hello')

# 建一个列表还有数字和字符串,打印三到五元素,和倒数第三元素
list = ["asd132","23234",{"121.3444","1111"},["nihao",7239462934],[{123,"2183asdda"}],True]
print(list[2:5])
print(list[-3])
print(list[::-1])
print(list[::-2])
print(list[::-3])
# 删除分数低于60
scores = [70, 90, 65, 78, 23, 82, 48, 60, 20, 60, 36, 64, 56]
# for i in range(len(scores)):
#     if scores[i] < 60:
#         scores.pop(i)
#     print(scores)
print(scores.pop(4))
print(scores)
print(scores.pop(5))
print(scores)
print(scores.pop(6))
print(scores)
print(scores.pop(7))
print(scores)
print(scores.pop(8))
print(scores)
