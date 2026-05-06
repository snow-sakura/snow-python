# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/8 09:43
# @Author   :  snow-sakura
# @File     :  布尔表达式和条件判断.py
# @Software :  PyCharm


# 1.英制单位英寸和公制单位厘米互换
# inch = float(input("请输入英制单位英寸："))
# cm = inch * 2.54
# print("%.2f英寸 = %.2f厘米" % (inch, cm))
print("-----------------------------------------------------------------------------------------------------------------")
# 2．分段函数求值
# 3x−5 (x>1)
# f(x) = < x + 2 (-1 ≤ x ≤1)
# (5x+3 (x<-1)
# x = float(input("请输入x："))
# if x > 1:
#     f = 3 * x - 5
#     print("%.0f" % f)
# elif x <= 1 and x >= -1:
#     f = x + 2
#     print("%.0f" % f)
# else :
#     f = 5 * x + 3
#     print("%.0f" % f)

# 3.用户身份验证：用户名输入admin，密码输入123456，验证成功
# name = input("请输入用户名：")
# password = input("请输入密码：")
# if name == "admin" and password == "123456":
#     print("验证成功")
# else:
#     print("验证失败")

# for 循环遍历
# list0 = [1, 2, 3, 4, 5]
# for i in list0:
#     print(i)
# for s in "Python":
#     print(s,end="")
# list1 = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
# for sz in list1:
#     print(sz)
# tuple1 = (1, 2, 3, 4, 5)
# for i in tuple1:
#     print(i)
# tuple2 = ("Python", "Java", "C++")
# for sz in tuple2:
#     print(sz)
# for i in range(10):
#     print(i)
# print("================")
# for i in range(1, 10):
#     print(i)
# print("================")
# for i in range(1, 10, 2):
#     print(i)
# print("================")
# for i in range(10, 0, -1):
#     print(i)
# print("================")

## 判断10到20之间的质数
# for i in range(10, 20): # 遍历数值
#     for j in range(2, i): # 定义j为因子,也就是能不能被某一个整除
#         if i % j == 0:
#             print("{}是合数,不是质数".format( i))
#             print(i, "=", j, "*", i//j)
#             break
#     else:
#         print("{}是质数,不是合数".format( i))
#         print(i)
## 统计1到100之间质数的个数
# count = 0
# for i in range(2, 100):
#     for j in range(2, i):
#         if i % j == 0:
#             # print("{}是合数,不是质数".format( i))
#             # print(i, "=", j, "*", i//j)
#             break
#     else:
#         count += 1
#         print("{}是质数,不是合数".format( i))
#         print(i)
# print("质数的个数是：", count)
#
#
# def sieve_of_eratosthenes(n):
#     """埃拉托斯特尼筛法"""
#     is_prime = [True] * (n + 1)
#     is_prime[0] = is_prime[1] = False
#
#     for i in range(2, int(n ** 0.5) + 1):
#         if is_prime[i]:
#             # 将i的所有倍数标记为非质数
#             for j in range(i * i, n + 1, i):
#                 is_prime[j] = False
#     # 统计质数
#     primes = [i for i in range(2, n + 1) if is_prime[i]]
#     return primes
# primes = sieve_of_eratosthenes(100)
# print("100以内的质数：", primes)
# print("质数的个数是：", len(primes))
#
# print("================")
# ## 打印左下角对齐的99乘法表
# for i in range(1, 10): # 外层循环控制行数
#     for j in range(1, i + 1):
#         print("{}x{}={}".format(j, i, i * j), end="\t")
#     print()
# print("================")
# ## 打印左上角对齐的99乘法表
# for i in range(1, 10):
#     for j in range(i, 10):
#         print("{}x{}={}".format(i, j, i * j), end="\t")
#     print()  # 换行
#
# ## 打印右上角对齐的99乘法表
# for i in range(1, 10):
#     # 先打印前面的空格（每个式子占8个字符宽度）
#     for k in range(1, i):
#         print("        ", end="")  # 8个空格
#     # 再打印乘法式子
#     for j in range(i, 10):
#         print("{:1d}x{:2d}={:2d} ".format(i, j, i * j), end="")
#     print()
# ## 打印右下角对齐的99乘法表
# for i in range(1, 10):
#     # 先打印前面的空格
#     for k in range(1, 10 - i):
#         print("        ", end="")  # 8个空格
#     # 再打印乘法式子
#     for j in range(1, i + 1):
#         print("{:1d}x{:2d}={:2d} ".format(j, i, i * j), end="")
#     print()
# 输出1~100的自然数
# i = 1
# while i < 100:
#     print(i)
#     i += 1

