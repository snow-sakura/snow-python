# -*- coding: utf-8 -*-

# 简单的while语句

#需求：输出1-10的数字
# i = 1
# while i <= 10:
#     print(i)
#     i += 1

#需求：输出1-10的偶数
# i = 2
# while i <= 10:
#     print(i)
#     i += 2
#需求：输出1-10的奇数
# i = 1
# while i <= 10:
#    print(i)
#    i += 2
#需求：输出1-10的数字，但是要求每行输出3个数字
# i = 1
# while i <= 10:
#     print(i, end=" ")
#     i += 1
#     if i % 3 == 0:
#         print()
#需求：输出1-10的数字，但是要求每行输出3个数字，并且每行数字之间用逗号隔开
# i = 1
# while i <= 10:
#     print(i, end=",")
#     i += 1
#     if i % 3 == 0:
#         print()
#需求：输出1-100的数字，但是要求每行输出5个数字，并且每行数字之间用逗号隔开
# i = 1
# while i <= 100:
#     print(i, end=",")
#     i += 1
#     if i % 5 == 0:
#         print()
#需求：输出九九乘法表，按照固定格式
i = 1
while i <= 9:
    j = 1
    while j <= i:
        print(j, "*", i, "=", i * j, end="\t")
        j += 1
    print()
    i += 1
#需求：输出九九乘法表，按照固定格式，并且每行数字之间用逗号隔开,格式要求为左低右高
# i = 1
# while i <= 9:
#     j = 1
#     while j <= i:
#         print(i, "*", j, "=", i * j, end=",")
#         j += 1
#     print()
#     i += 1

# while循环使用else语句
#需求：打印1-10，大于10的时候，打印"数字太大了"并跳出循环
# number = 10
# while number <= 10:
#     print(number)
#     number += 1
# else:
#     print("数字太大了")

#while循环使用break语句
#需求：打印1-10，但打印到5的时候退出循环，即只打印出1-4
# number = 1
# while number <= 10:
#     print(number)
#     number += 1
#     if number == 5:
#         break
# number = 1
# while number <= 10:
#     if number == 5:
#         break
#     print(number)
#     number += 1
# while循环使用continue语句
#需求：打印1-10，但打印到5的时候，跳过5，继续打印下一个数字，即只打印出1-4和6-10
number = 1
while number <= 10:
    if number == 5:
        number += 1
        continue
    else:
        print(number)
        number += 1