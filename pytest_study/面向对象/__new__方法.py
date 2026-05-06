class A():
    def __new__(cls, *args, **kwargs):
        print("这是A类的__new__方法")
        return super().__new__(cls) # 通过父类调用__new__方法创建对象
    def __init__(self):
        print("这是一个A类的__init__方法")

    def hello(self):
        print("大家好啊")
d = A()
print(d)