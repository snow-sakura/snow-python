# class A():
#
#     def hello(self):
#         print("大家好啊")
#
# a1 = A()
# a1.age = 8
# print(a1)
# a2 = A()
# print(a2)
# print(a2.age) # 通过a1对象访问age属性

#单例模式：多次实例化，只创建一个对象实例
class A():
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance: # 判断是否已经创建过对象实例
            obj = super().__new__(cls,*args,**kwargs) # 通过父类调用__new__方法创建对象实例
            cls._instance = obj
        return cls._instance
    def hello(self):
        print("大家好啊")

a1 = A()
a1.age = 8
a2 = A()
print(a1)
print(a2)
print(a2.age)