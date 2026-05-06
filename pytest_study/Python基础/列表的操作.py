# 列表的新增
# list1 = [1, 2, 3, 'a', 'b', 'c']
# list1.append(4)  # 在列表末尾添加一个元素
# print(list1)  # [1, 2, 3, 'a', 'b', 'c', 4]
#

# 列表的删除 del,remove, pop
# del+list[index]
# list2 = [1, 2, 3, 'a', 'b', 'c']
# del list2[0] # 删除列表中索引为0的元素
# print(list2) # [2, 3, 'a', 'b', 'c']
#
# # list.remove(value)
# list2.remove(3) # 删除列表中值为3的元素
# print(list2) # [1, 2, 'a', 'b', 'c']
#
# # list.pop([index])
# res1 = list2.pop(0) # 删除列表中索引为0的元素
# print(res1) # 1
# print(list2)
# res2 = list2.pop() # 删除列表中最后一个元素
# print(res2) # 'c'
# print(list2)

# 列表的修改
# list3 = [1, 2, 3, 'a', 'b', 'c']
# list3[0] = 0 # 修改列表中索引为0的元素
# print(list3) # [0, 2, 3, 'a', 'b

# 列表的遍历查询
# list4 = [1, 2, 3, 'a', 'b', 'c']
# res = list4[2]
# print(res)

# 列表的排序
# list5 = [3, 2, 1, 5, 4]
# list5.sort() # 列表排序
# print(list5)  # [1, 2, 3, 4, 5]
# list5.sort(reverse=True) # 列表逆序排序
# print(list5)  # [5, 4, 3, 2, 1]

# # 列表的切片
# list6 = [1, 2, 3, 'a', 'b', 'c']
# # 列表中截取2到4的元素
# res1 = list6[1:4]
# print(res1)
# # 列表中从第3个元素开始截取
# res2 = list6[2:]
# print(res2)
# # 列表中从开头截取到索引3
# res3 = list6[:3]
# print(res3)

# 列表的反转
# list7 = [1, 2, 3, 'a', 'b', 'c']
# res7 = list7[::-1]
# print(res7)

# list7.reverse() # 列表反转
# print(list7)

# 列表的长度
# list8 = [1, 2, 3, 'a', 'b', 'c']
# print(len(list8))

# 列表的排序
# list9 = [3, 2, 1, 5, 4]  # 列表必须全部是数字，才能从大到小或者从小到大
# list9.sort()
# print(list9) #默认从小到大
# list9.sort(reverse=True)
# print(list9) #反转从大到小

# 统计列表中某个元素出现的次数
# list10 = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
# print(list10.count(1))
# print(list10.count(2))

# 列表的拼接 列表必须全部是字符串，才能拼接 join()
list11 = ['s1','2','3a', 'a', 'b', 'c']
res = ' '.join(list11) # 列表必须全部是字符串，才能拼接
print(res)
