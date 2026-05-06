#  父类和子类 继承

# class Animals(object):
#     def eat(self):
#         print("吃吃吃")
#
# class Cat(Animals):
#      def miao(self):
#          print("喵喵喵")
#
# c = Cat() # 创建对象 实例化
# c.eat()
# c.miao()
#单继承的继承关系例子
class C():
    age = 18
class B(C):
    #age = 19
    pass
class A(B):
    #age = 20
    pass
# 查找关系自底向上查找，先在A类中查找age属性，如果没有就去B类中查找，如果没有就去C类中查找
print(A.age)