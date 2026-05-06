# 实例方法
# class Dog():
#
#     def zaji(self): # 实例方法
#         print("这是一个实例方法！",self) # self 代表当前对象
#
# dog1 = Dog() # 创建对象 实例化
# print(dog1)
# dog1.zaji()

# 类方法
# class Dog():
#     @classmethod
#     def eat(cls): # 类方法
#         print("这是一个类方法！",cls)
# Dog.eat() # 通过类调用类方法
# print(Dog)
# dog1 = Dog() # 创建对象 实例化
# dog1.eat() # 通过实例对象调用类方法

# 静态方法
class Dog():
    @staticmethod
    def sleep(): # 静态方法
        print("这是一个静态方法！")
Dog.sleep() #     通过类调用静态方法
print(Dog)
dog1 = Dog() # 创建对象 实例化
dog1.sleep() # 通过实例对象调用静态方法