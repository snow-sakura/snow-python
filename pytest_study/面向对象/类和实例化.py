# # 定义一个类
# class Dog():
#     pass #占位符
# #实例化
# dog1 = Dog() # 创建对象
# print(dog1)
# print(type(dog1))
# print(Dog)

class Dog():
    eyes = 2 # 类属性
    legs = 4 # 类属性

dog1 = Dog()
dog1.color = "白色" # 实例属性
print(dog1.color) # 访问实例属性
print(dog1.eyes) # 访问类属性
print(Dog.eyes) # 访问类属性
print(dog1.legs) # 访问类属性
