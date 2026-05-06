# 封装的多态只关注对象的行为和属性
class Animals():
    def talk(self):
        pass
class Dog(Animals):
    def talk(self):
        print("汪汪汪")
class Cat(Animals):
    def talk(self):
        print("喵喵喵")
def animal_talk(obj):
    obj.talk()

c = Cat()
d = Dog()
animal_talk(c)
animal_talk(d)