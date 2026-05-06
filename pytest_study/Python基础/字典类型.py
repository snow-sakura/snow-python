# Dictionary 字典类型
dict1 = {} # 空字典 空集合则为set()
print(dict1)
print(type(dict1))

dict2 = {"name": "张三", "age": 20, "gender": "男"}
print(dict2)
print(type(dict2))
print("========================================")

dict2["name"] = "李四" # 修改字典中键为"name"的值为"李四"
print(dict2)
dict2.update({"address": "北京市", "age": 18}) # 向字典中添加键为"address"值为"北京市"的键值对
print(dict2)
dict2.update({"name": "王五"}) # 修改字典中键为"name"的值为"王五"
print(dict2)
dict2.pop("age") # 从字典中删除键为"age"的键值对
print(dict2)
dict2.clear() # 清空字典中的所有键值对
print(dict2)