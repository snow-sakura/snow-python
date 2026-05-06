#函数的参数
def add_number(a,b):
    print("结果输出:{}".format(a+b))

# 位置参数 参数的位置和顺序必须对应一致
def say_hello1(name, age, home):
    print("大家好，我是{}，我今年{}岁了，来自{}".format(name, age, home))

# 关键字参数
def say_hell2(name, age, home):
    print("大家好，我是{}，我今年{}岁了，来自{}".format(name, age, home))

# 默认参数
def say_hello3(name, age, home="北京"):
    print("大家好，我是{}，我今年{}岁了，来自{}".format(name, age, home))

# 可变参数
def kebaincanshu1(my, *name):
    print("大家好，我是{}，下面是我的朋友:".format(my))
    for i in name:
        print(i)
def kebaincanshu2(my, **name):
    print("大家好，我是{}，下面是我的朋友:".format(my))
    for value in name.values():
        print(value)

# 调用函数
add_number(1,2)
say_hello1("张三", 18, "北京")
say_hell2(name="张三", age=18, home="北京")
say_hello3("张三", 18, "济南")
kebaincanshu1("张三", "王五", "赵六", "李四")
kebaincanshu2("张三", name1="王五", name2="赵六", name3="李四")