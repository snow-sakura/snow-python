#函数变量的作用域

# 局部变量
# def demo1():
#     var = '变量1'
#     print("函数的内部：{}".format(var))
# #函数的调用
# demo1()
# print("函数的外部：{}".format(var))


# 全局变量
# var = '变量2'
# def demo2():
#     print("函数的内部：{}".format(var))
#
# demo2()
# print("函数的外部：{}".format(var))

# global
def demo3():
    global var3
    var3 = '变量3'
    print("函数的内部：{}".format(var3))

demo3()
print("函数的外部：{}".format(var3))