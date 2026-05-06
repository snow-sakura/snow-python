# Tuple 元组 元祖元素不可变
tuple1 = (1, 2, 3, 4, 5)
print(tuple1)
print(type(tuple1))
tuple2 = ("hello", "world", "!")
print(tuple2)
print(type(tuple2))
tuple3 = (1, "hello", 3.14, [1, 2, 3])
print(tuple3)
print(type(tuple3))

print(tuple1[0]) # 返回元组中下标索引为0的元素
print(tuple1[0:3]) # 返回元组中下标索引为0-2的元素
print(tuple1[0:]) # 返回元组中下标索引为0-最后的元素
print(tuple1[:3]) # 返回元组中下标索引为0-2的元素
print(tuple1[:]) # 返回元组中所有元素
print(tuple1[-1]) # 返回元组中下标索引为-1的元素
print(tuple1[-3:-1]) # 返回元组中下标索引为-3到-2的元素
print(tuple1[-3:]) # 返回元组中下标索引为-3到最后的元素
print(tuple1[:-3]) # 返回元组中下标索引为0到-4的元素
print(tuple1.index(3)) # 返回元组中数值为3的下标索引
print(tuple1.count(3)) # 返回元组中数值为3的个数