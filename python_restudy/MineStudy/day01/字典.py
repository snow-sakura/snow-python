# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/7 22:18
# @Author   :  snow-sakura
# @File     :  字典.py
# @Software :  PyCharm


# 1、逐一显示指定字典中的所有键，并在显示结束之后输出总键数
dict1 = {"name": "snow", "age": 18, "sex": "male"}
print(dict1.keys())
for i in dict1.keys():
    print(i)
print(len(dict1.keys()))
print(list(dict1.keys())[0], list(dict1.keys())[1], list(dict1.keys())[2])
print(*dict1.keys())
list(map(print, dict1.keys()))
# 2、list1 = [1,2,3,4,5,6,7]   list2 =["Sun","Mon","Tue","Wed","Thu","Fri","Sat"]。以list1中的元素作为key，以list2中的元素作为value生成一个新的字典dict2。
list1 = [1, 2, 3, 4, 5, 6, 7]
list2 = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
dict2 = dict(zip(list1, list2))
print(dict2)
dict2 = {list1[i]: list2[i] for i in range(len(list1))}
print(dict2)
dict2 = {i: list2[i] for i in range(len(list1))}
print(dict2)
dict2 = {i: list2[i] for i in range(len(list1)) if i < len(list2)}
print(dict2)
