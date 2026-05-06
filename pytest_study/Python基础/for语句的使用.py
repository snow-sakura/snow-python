#for循环遍历序列
#for循环遍历字符串
# str1 = 'hello world!'
# for a in str1:
#     print(a+"*")
#     print('当前的字母是：{}'.format(a))
#for循环遍历列表
from ftplib import print_line

list1 = ['apple','banana','dog','cat']
# for a in list1:
#     print(a+'*')
#     print('当前的数字是：{}'.format(a))
#for循环获取索引和值
# for i,v in enumerate(list1):
#     print('获取到的索引是：{}'.format(i))
#     print('获取到的值是：{}'.format(v))

#for和range()
#需求：获取0-10之间的偶数(含10)
# for i in range(0,11,2):
#     print('获取到的偶数是：{}'.format(i))        

#打印99乘法表
for i in range(1,10):
    for j in range(1,i+1):
        value = i*j
        print('{}*{}={}'.format(i,j,value),end=" ")
    print(' ')