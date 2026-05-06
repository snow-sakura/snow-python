# 有重复父类继承
class D():
    #age = 17
    pass
class C(D):
    #age = 18
    pass
class B(D):
    age = 19
    #pass
class A(B,C):
    #age = 20
    pass
# 查找关系  自底向上查找，资源优先找，先在A类中查找age属性，如果没有就去B类中查找，如果没有就去C类中查找，如果没有就去D类中
print(A.age)