# 构造方法
# class Dog():
#     def bark(self):
#         print("我是{}犬,我的名字是{},我今年{}岁了".format(self.kind, self.name, self.age))
#
# d = Dog()
# d.kind = '哈士奇'
# d.name = '小哈'
# d.age = 2
# d.bark()

# 通过__init__()方法初始化属性和方法
class Dog():
    # def __init__(self):
    #     self.kind = '哈士奇'
    #     self.name = '小哈'
    #     self.age = 2
    def __init__(self, kind, name, age):
        self.kind = kind
        self.name = name
        self.age = age
        self.hello()

    def bark(self):
        print("我是{}犬,我的名字是{},我今年{}岁了".format(self.kind, self.name, self.age))
    def hello(self):
        print("大家好啊")

d = Dog('哈士奇', '小哈', 0)
d.bark()