# 无重复父类继承
class E():
    age = 16
    #pass
class D ():
    #ge = 17
    pass
class C(E):
    #age = 18
    pass
class B(D):
    #age = 19
    pass
class A(B,C):
    #age = 20
    pass
# 查找关系  自底向上查找，单链向上找找，先在A类中查找age属性，如果没有就去B类中查找，如果没有就去D类中查找，如果没有就去C类中查找，如果没有就去E类中查找
print(A.age)