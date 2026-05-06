# 字典的新增
dict1 = {"name": "张三", "age": 20, "gender": "男"}
dict2 = {"name": "张三", "job": 'teacher'}

# # 方式一：直接赋值
# dict["address"] = "北京市"
# print(dict)
#
# # 方式二：使用setdefault 方法
# dict.setdefault("job", "teacher")
# print(dict)
#
# # 方式三：使用update 方法
# dict.update({"job": "teacher"})
# print(dict)

# 字典的删除
# 方式一：使用del 关键字 del dict["name"]
# del dict["age"]
# print(dict)
# 方式二：使用pop 方法 dict.pop("name")
# dict.pop("gender")
# print(dict)
# dict.pop("job",'没有')# 没有这个键时，返回默认值
# print(dict)
# 方式三：使用clear 方法 dict.clear()# 清空字典
# dict.clear()
# print(dict)
# 方式四：使用popitem 方法 dict.popitem()# 删除字典中最后一个键值对
# dict.popitem()
# print(dict)

# 字典的修改
# 方式一：直接赋值 dict["name"] = "李四"
# dict["name"] = "李四"
# print(dict)
# # 方式二：使用update 方法 dict.update({"name": "王五"})
# dict.update({"name": "王五"})
# print(dict)
# # 删除字典中键为"name"的键值对
# dict.pop("name")
# print(dict)

# 字典的查询
# 获取字典中所有键组成的列表
# print(dict.keys())
# # 获取字典中所有值组成的列表
# print(dict.values())
# # 获取字典中所有键值对组成的列表
# print(dict.items())
# # 获取字典中键为"name"的值
# print(dict["name"])
# # 获取字典中键为"name"的值，如果键不存在，则返回默认值
# print(dict.get("name", "没有"))
# # 获取字典中键为"name"的值，如果键不存在，则返回None
# print(dict.get("job"))

# 字典常用的函数
# 获取字典的长度，字典的键值对数
print(len(dict1))
# 字典的更新
dict1.update(dict2)
print(dict1)
# 获取字典中所有的键
print(dict1.keys())
# 获取字典中所有的值
print(dict1.values())
# 获取字典中所有的键值对
print(dict1.items())