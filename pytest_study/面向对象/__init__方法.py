# 子类调用父类的构造方法
class Animals(object):
    def __init__(self):
        self.eyes = 2
        self.ears = 2

class Cat(Animals):
    def __init__(self, kind,name,age):
        super().__init__()# 调用父类的构造方法 --即父类Animals的构造方法
        self.kind = kind
        self.name = name
        self.age = age
        # print("=================================")

    def miao(self):
        print("我的眼睛有{}个,我的耳朵有{}个".format(self.eyes, self.ears))
        print("我是{}猫,我的名字是{},我今年{}岁了".format(self.kind, self.name, self.age))

c = Cat('布偶','毛毛',3)
c.miao()